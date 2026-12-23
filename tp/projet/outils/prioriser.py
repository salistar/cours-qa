"""Classe les risques et répartit un budget d'heures.

python outils/prioriser.py cas/risques.csv --heures 30
"""
import argparse
import csv
import sys

sys.stdout.reconfigure(encoding="utf-8")
p = argparse.ArgumentParser(description="Priorise des lots de test par le risque.")
p.add_argument("fichier", nargs="?", default="cas/risques.csv")
p.add_argument("--heures", type=float, default=30)
a = p.parse_args()
with open(a.fichier, encoding="utf-8-sig", newline="") as f:
    lots = list(csv.DictReader(f, delimiter=";"))
for lot in lots:
    lot["score"] = int(lot["probabilite"]) * int(lot["impact"])
# Le plus risqué d'abord ; à score égal, le plus fort impact.
lots.sort(key=lambda x: (-x["score"], -int(x["impact"])))
reste = a.heures
print(f"{'Lot':34}{'Score':>6}{'Effort':>8}  Décision")
for lot in lots:
    effort = float(lot["effort_h"])
    if effort <= reste:
        reste -= effort
        decision = "tester"
    else:
        decision = "HORS BUDGET : à faire accepter"
    print(f"{lot['lot']:34}{lot['score']:>6}{effort:>7.0f}h  {decision}")
print(f"\nBudget {a.heures:.0f} h, reste {reste:.0f} h")
