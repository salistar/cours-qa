"""Porte qualité : lit les résultats et les défauts, puis dit GO ou NO GO.

python outils/porte.py [porte.json]
Code de sortie : 0 = la livraison peut continuer, 1 = elle est bloquée, 2 = données absentes.
"""
import csv
import json
import sys
from pathlib import Path


def lire(chemin):
    with open(chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def controler(resultats, defauts, regles):
    """Renvoie une liste de (nom, valeur, seuil, conforme)."""
    joues = len(resultats)
    reussis = sum(r["resultat"] == "OK" for r in resultats)
    p1 = sum(r["priorite"] == "1" and r["resultat"] != "OK" for r in resultats)
    ouverts = [d for d in defauts if d["etat"] != "clos"]
    graves = sum(d["severite"] in regles["severites_interdites"] for d in ouverts)
    taux = 100 * reussis / joues if joues else 0
    return [
        ("Cas joués", joues, f">= {regles['cas_minimum']}", joues >= regles["cas_minimum"]),
        ("Taux de réussite (%)", round(taux, 1), f">= {regles['taux_minimum']}",
         taux >= regles["taux_minimum"]),
        ("Échecs de priorité 1", p1, "= 0", p1 == 0),
        ("Défauts graves ouverts", graves, "= 0", graves == 0),
    ]


def principal(fichier="porte.json"):
    regles = json.loads(Path(fichier).read_text(encoding="utf-8"))
    try:
        resultats, defauts = lire(regles["resultats"]), lire(regles["defauts"])
    except FileNotFoundError as e:
        print(f"NO GO : fichier absent, {e.filename}")
        return 2
    lignes = controler(resultats, defauts, regles)
    for nom, valeur, seuil, ok in lignes:
        print(f"[{'OK' if ok else 'KO'}] {nom:26}{valeur:>7}   attendu {seuil}")
    passe = all(x[3] for x in lignes)
    print("\nGO : la livraison peut continuer" if passe else "\nNO GO : livraison bloquée")
    return 0 if passe else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(principal(*sys.argv[1:2]))
