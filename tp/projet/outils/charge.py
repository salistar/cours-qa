"""Mini tir de charge pédagogique, par paliers d'utilisateurs simultanés.

python outils/charge.py [--paliers 1,4,20] [--secondes 5]
Ne l'utilise que sur ta propre API école, en local.
"""
import argparse
import statistics
import sys
import threading
import time
import urllib.error

from appel import appeler


def utilisateur(fin, mesures):
    while time.perf_counter() < fin:
        try:
            statut, _, duree = appeler("GET", "/comptes/C-100/releve", "sara")
        except (urllib.error.URLError, OSError):
            statut, duree = 0, 0
        mesures.append((statut, duree))


def palier(nombre, secondes):
    mesures = []
    fin = time.perf_counter() + secondes
    fils = [threading.Thread(target=utilisateur, args=(fin, mesures)) for _ in range(nombre)]
    debut = time.perf_counter()
    for f in fils:
        f.start()
    for f in fils:
        f.join()
    total = time.perf_counter() - debut
    durees = sorted(d for s, d in mesures if s == 200)
    erreurs = 100 * (len(mesures) - len(durees)) / len(mesures)
    p95 = durees[max(0, round(0.95 * len(durees)) - 1)] if durees else 0
    moyenne = statistics.mean(durees) if durees else 0
    print(f"{nombre:>12} {len(mesures):>9} {len(durees) / total:>10.0f}/s"
          f" {moyenne:>8.0f} ms {p95:>8.0f} ms {erreurs:>7.1f} %", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Mini tir de charge sur l'API école.")
    p.add_argument("--paliers", default="1,4,20")
    p.add_argument("--secondes", type=float, default=5)
    a = p.parse_args()
    try:
        appeler("GET", "/sante")
    except urllib.error.URLError:
        sys.exit("API injoignable : lance d'abord  python api/serveur.py")
    print("Utilisateurs  Requêtes      Débit     Moyenne         p95   Erreurs")
    for n in a.paliers.split(","):
        palier(int(n), a.secondes)
