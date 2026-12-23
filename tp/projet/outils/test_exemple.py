from appel import appeler

appeler("POST", "/test/reinitialiser")
demande = {"source": "C-100", "cible": "C-999", "montant": 10}

statut, corps, _ = appeler("POST", "/virements", "sara", demande)
_, compte, _ = appeler("GET", "/comptes/C-100", "sara")

assert statut == 404, f"statut {statut}"
assert corps["code"] == "compte_inconnu"
assert compte["solde"] == 6000, "argent débité à tort"
