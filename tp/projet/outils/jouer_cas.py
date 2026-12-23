"""Joue les cas de test d'un fichier CSV et écrit les résultats.

python outils/jouer_cas.py [cas/cas-de-test.csv] [--priorite 1]
Les lignes qui ont le même identifiant forment un seul cas, joué dans l'ordre.
Les données sont remises à zéro avant chaque cas.
"""
import argparse
import csv
import sys
import urllib.error
from itertools import groupby
from pathlib import Path
from xml.etree import ElementTree as ET

from appel import appeler, valeur


def champs_du_corps(texte):
    """« source=C-100, montant=50 » devient un dictionnaire."""
    return {k.strip(): valeur(v.strip())
            for k, v in (m.split("=", 1) for m in texte.split(",") if m.strip())}


def jouer_etape(ligne):
    """Renvoie un texte d'écart, ou une chaîne vide si tout est conforme."""
    corps, brut = ligne["corps"].strip(), None
    if corps.startswith("brut:"):
        corps, brut = "", corps[5:]
    statut, reponse, _ = appeler(ligne["methode"], ligne["chemin"], ligne["client"],
                                 champs_du_corps(corps), ligne["cle"], brut)
    if statut != int(ligne["statut_attendu"]):
        return f"statut {statut} au lieu de {ligne['statut_attendu']}"
    champ = ligne["champ"].strip()
    if champ and reponse.get(champ) != valeur(ligne["valeur_attendue"]):
        return f"{champ} = {reponse.get(champ)} au lieu de {ligne['valeur_attendue']}"
    return ""


def principal():
    p = argparse.ArgumentParser(description="Joue des cas de test écrits en CSV.")
    p.add_argument("fichier", nargs="?", default="cas/cas-de-test.csv")
    p.add_argument("--priorite", help="ne jouer que cette priorité (1, 2 ou 3)")
    a = p.parse_args()
    with open(a.fichier, encoding="utf-8-sig", newline="") as f:
        lignes = list(csv.DictReader(f, delimiter=";"))
    # Un ancien résultat ne doit jamais passer pour celui d'aujourd'hui.
    Path("resultats/resultats.csv").unlink(missing_ok=True)
    if a.priorite:
        lignes = [x for x in lignes if x["priorite"] == a.priorite]
    if not lignes:
        sys.exit("Aucun cas à jouer : vérifie le fichier et le filtre.")
    resultats = []
    for numero, etapes in groupby(lignes, key=lambda x: x["id"]):
        etapes = list(etapes)
        appeler("POST", "/test/reinitialiser")
        ecart = ""
        for n, etape in enumerate(etapes, 1):
            ecart = jouer_etape(etape)
            if ecart:
                ecart = f"étape {n} : {ecart}" if len(etapes) > 1 else ecart
                break
        t = etapes[0]
        resultats.append(dict(id=numero, titre=t["titre"], regle=t["regle"],
                              priorite=t["priorite"], resultat="ECHEC" if ecart else "OK",
                              ecart=ecart))
        print(f"{'ECHEC' if ecart else 'OK   '} {numero} P{t['priorite']} {t['titre']}"
              + (f"\n      -> {ecart}" if ecart else ""))
    echecs = sum(r["resultat"] == "ECHEC" for r in resultats)
    print(f"\n{len(resultats)} cas, {len(resultats) - echecs} réussis, {echecs} en échec")
    ecrire(resultats, echecs)
    return 1 if echecs else 0


def ecrire(resultats, echecs):
    dossier = Path("resultats")
    dossier.mkdir(exist_ok=True)
    with open(dossier / "resultats.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, list(resultats[0]), delimiter=";")
        w.writeheader()
        w.writerows(resultats)
    suite = ET.Element("testsuite", name="api-virement", tests=str(len(resultats)),
                       failures=str(echecs))
    for r in resultats:
        cas = ET.SubElement(suite, "testcase", classname=r["regle"],
                            name=f"{r['id']} {r['titre']}")
        if r["ecart"]:
            ET.SubElement(cas, "failure", message=r["ecart"])
    ET.ElementTree(suite).write(dossier / "junit.xml", encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(principal())
    except urllib.error.URLError:
        sys.exit("API injoignable : lance d'abord  python api/serveur.py")
