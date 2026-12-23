"""API école « Virement ». Python standard, aucune installation.

Lancer :  python api/serveur.py          (port 8085)
          python api/serveur.py 9000     (autre port)
Données en mémoire : elles reviennent à zéro à chaque démarrage.
"""
import json
import re
import sys
import threading
import time
from decimal import Decimal, InvalidOperation
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MINI = Decimal("1.00")
MAXI = Decimal("5000.00")
SEUIL_FRAIS = Decimal("1000.00")
FRAIS = Decimal("1.50")
SEUIL_ATTENTE = Decimal("3000.00")

# Jetons fictifs, propres à cette API école.
JETONS = {"sara": "sara", "omar": "omar", "lina": "lina"}
PREMIUM = {"lina"}

verrou = threading.Lock()
# La « base » n'accepte que 4 lectures de relevé à la fois.
connexions = threading.BoundedSemaphore(4)
base = {}


def reinitialiser():
    base.clear()
    base["comptes"] = {
        "C-100": {"client": "sara", "solde": Decimal("6000.00")},
        "C-101": {"client": "sara", "solde": Decimal("50.00")},
        "C-200": {"client": "omar", "solde": Decimal("300.00")},
        "C-300": {"client": "lina", "solde": Decimal("9000.00")},
    }
    base["virements"] = {}
    base["cles"] = {}


class Erreur(Exception):
    def __init__(self, statut, code, message):
        self.statut, self.code, self.message = statut, code, message


def vue_compte(numero):
    return {"compte": numero, "solde": base["comptes"][numero]["solde"]}


def lire_compte(client, numero):
    compte = base["comptes"].get(numero)
    if compte is None:
        raise Erreur(404, "compte_inconnu", "Ce compte n'existe pas.")
    if compte["client"] != client:
        raise Erreur(403, "acces_refuse", "Ce compte n'est pas le tien.")
    return vue_compte(numero)


def lire_montant(corps):
    valeur = corps.get("montant")
    if isinstance(valeur, bool) or not isinstance(valeur, (int, Decimal)):
        raise Erreur(422, "montant_invalide", "Le montant doit être un nombre.")
    try:
        montant = Decimal(valeur)
        arrondi = montant.quantize(Decimal("0.01"))
    except InvalidOperation:
        raise Erreur(422, "montant_invalide", "Le montant est illisible.")
    if montant != arrondi:
        raise Erreur(422, "montant_invalide", "Deux décimales au maximum.")
    if montant < MINI or montant > MAXI:
        raise Erreur(422, "montant_hors_limites", "Montant accepté : de 1 à 5000.")
    return arrondi


def calculer_frais(client, montant):
    if client in PREMIUM:
        return Decimal("0.00")
    return FRAIS if montant > SEUIL_FRAIS else Decimal("0.00")


def creer_virement(client, corps, cle):
    demande = json.dumps(corps, sort_keys=True, default=str)
    if cle and (client, cle) in base["cles"]:
        ancienne, virement = base["cles"][(client, cle)]
        if ancienne != demande:
            raise Erreur(409, "cle_reutilisee", "Clé déjà utilisée pour un autre virement.")
        return 201, virement
    source, cible = corps.get("source"), corps.get("cible")
    if source not in base["comptes"] or cible not in base["comptes"]:
        raise Erreur(404, "compte_inconnu", "Ce compte n'existe pas.")
    if base["comptes"][source]["client"] != client:
        raise Erreur(403, "acces_refuse", "Ce compte n'est pas le tien.")
    if source == cible:
        raise Erreur(422, "comptes_identiques", "Choisis deux comptes différents.")
    montant = lire_montant(corps)
    frais = calculer_frais(client, montant)
    if base["comptes"][source]["solde"] < montant + frais:
        raise Erreur(409, "solde_insuffisant", "Le solde ne suffit pas.")
    attente = montant > SEUIL_ATTENTE
    base["comptes"][source]["solde"] -= montant + frais
    if not attente:
        base["comptes"][cible]["solde"] += montant
    numero = f"V-{len(base['virements']) + 1}"
    virement = {"id": numero, "source": source, "cible": cible, "montant": montant,
                "frais": frais, "etat": "en_attente" if attente else "execute"}
    base["virements"][numero] = virement
    if cle:
        base["cles"][(client, cle)] = (demande, virement)
    return 201, virement


def trouver_virement(client, numero):
    virement = base["virements"].get(numero)
    if virement is None:
        raise Erreur(404, "virement_inconnu", "Ce virement n'existe pas.")
    if base["comptes"][virement["source"]]["client"] != client:
        raise Erreur(403, "acces_refuse", "Ce virement n'est pas le tien.")
    return virement


def annuler_virement(client, numero):
    virement = trouver_virement(client, numero)
    if virement["etat"] != "en_attente":
        raise Erreur(409, "annulation_impossible", "Ce virement n'est plus en attente.")
    base["comptes"][virement["source"]]["solde"] += virement["montant"] + virement["frais"]
    virement["etat"] = "annule"
    return virement


class Api(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def repondre(self, statut, contenu):
        texte = json.dumps(contenu, ensure_ascii=False, default=float).encode("utf-8")
        self.send_response(statut)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(texte)))
        self.end_headers()
        self.wfile.write(texte)

    def lire_corps(self):
        brut = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        try:
            corps = json.loads(brut or b"{}", parse_float=Decimal)
        except ValueError:
            raise Erreur(400, "json_invalide", "Le corps n'est pas du JSON valide.")
        if not isinstance(corps, dict):
            raise Erreur(400, "json_invalide", "Le corps doit être un objet JSON.")
        return corps

    def client(self):
        entete = self.headers.get("Authorization") or ""
        client = JETONS.get(entete.removeprefix("Bearer ").strip())
        if client is None:
            raise Erreur(401, "non_identifie", "Jeton absent ou inconnu.")
        return client

    def traiter(self, methode):
        try:
            corps = self.lire_corps()
            chemin = self.path.split("?")[0]
            if (methode, chemin) == ("GET", "/sante"):
                return self.repondre(200, {"etat": "ok"})
            if (methode, chemin) == ("POST", "/test/reinitialiser"):
                with verrou:
                    reinitialiser()
                return self.repondre(200, {"etat": "donnees_initiales"})
            client = self.client()
            m = re.fullmatch(r"/comptes/([\w-]+)/releve", chemin)
            if m and methode == "GET":
                with connexions:
                    time.sleep(0.05)
                with verrou:
                    return self.repondre(200, lire_compte(client, m[1]))
            with verrou:
                m = re.fullmatch(r"/comptes/([\w-]+)", chemin)
                if m and methode == "GET":
                    return self.repondre(200, lire_compte(client, m[1]))
                if (methode, chemin) == ("POST", "/virements"):
                    cle = self.headers.get("Idempotency-Key")
                    return self.repondre(*creer_virement(client, corps, cle))
                m = re.fullmatch(r"/virements/([\w-]+)", chemin)
                if m and methode == "GET":
                    return self.repondre(200, trouver_virement(client, m[1]))
                if m and methode == "DELETE":
                    return self.repondre(200, annuler_virement(client, m[1]))
            raise Erreur(404, "route_inconnue", "Cette adresse n'existe pas.")
        except Erreur as e:
            self.repondre(e.statut, {"code": e.code, "message": e.message})
        except Exception as e:
            print(f"ERREUR INTERNE {type(e).__name__}: {e}", flush=True)
            self.repondre(500, {"code": "erreur_interne", "message": "Erreur du serveur."})

    def do_GET(self):
        self.traiter("GET")

    def do_POST(self):
        self.traiter("POST")

    def do_DELETE(self):
        self.traiter("DELETE")

    def log_message(self, *_):
        pass


class Serveur(ThreadingHTTPServer):
    # File d'attente assez longue pour le TP de charge.
    request_queue_size = 128


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8085
    reinitialiser()
    print(f"API école démarrée : http://localhost:{port}  (Ctrl+C pour arrêter)", flush=True)
    try:
        Serveur(("127.0.0.1", port), Api).serve_forever()
    except KeyboardInterrupt:
        print("API arrêtée.")
