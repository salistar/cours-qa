"""Envoie UNE requête à l'API et affiche le statut, la durée et la réponse.

python outils/appel.py METHODE CHEMIN [client] [champ=valeur ...] [--cle K1] [--brut TEXTE]
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

# 127.0.0.1 et non localhost : Windows essaie parfois IPv6 d'abord, ce qui ajoute 2 s.
BASE = os.environ.get("API_URL", "http://127.0.0.1:8085")


def valeur(texte):
    """« 50 » devient le nombre 50 ; « C-100 » reste un texte."""
    try:
        return json.loads(texte)
    except ValueError:
        return texte


def appeler(methode, chemin, client="", champs=None, cle="", brut=None):
    entetes = {"Content-Type": "application/json"}
    if client:
        entetes["Authorization"] = f"Bearer {client}"
    if cle:
        entetes["Idempotency-Key"] = cle
    donnees = None
    if brut is not None:
        donnees = brut.encode("utf-8")
    elif champs:
        donnees = json.dumps(champs).encode("utf-8")
    requete = urllib.request.Request(BASE + chemin, donnees, entetes, method=methode)
    debut = time.perf_counter()
    try:
        with urllib.request.urlopen(requete, timeout=10) as r:
            statut, texte = r.status, r.read()
    except urllib.error.HTTPError as e:
        statut, texte = e.code, e.read()
    return statut, json.loads(texte or b"{}"), (time.perf_counter() - debut) * 1000


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Envoie une requête à l'API école.")
    p.add_argument("methode")
    p.add_argument("chemin")
    p.add_argument("client", nargs="?", default="")
    p.add_argument("champs", nargs="*")
    p.add_argument("--cle", default="")
    p.add_argument("--brut")
    a = p.parse_intermixed_args()
    champs = {k: valeur(v) for k, v in (c.split("=", 1) for c in a.champs)}
    try:
        statut, corps, duree = appeler(a.methode.upper(), a.chemin, a.client, champs, a.cle, a.brut)
    except urllib.error.URLError:
        sys.exit("API injoignable : lance d'abord  python api/serveur.py")
    print(f"Statut : {statut}   ({duree:.0f} ms)")
    print(json.dumps(corps, ensure_ascii=False, indent=2))
