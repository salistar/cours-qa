# TP 1. Explorer l'API Virement et trouver huit défauts

**Auteur : Idriss Kriouile, Tech Lead Automation et QA.**

**Durée :** 1 h 30. **Modules liés :** 1, 4 et 5. **Il te faut :** Python 3.10 ou plus récent, un terminal, un tableur. Rien d'autre à installer.

Tu vas tester une petite API de virements qui contient **huit défauts volontaires**. Elle tourne seulement sur ton ordinateur, avec des données fictives. N'ouvre pas `api/serveur.py` avant la fin : tu testes comme un utilisateur, à partir du contrat.

## 1. Préparer

Place-toi dans le projet. Toutes les commandes du TP partent de ce dossier. Remplace le chemin par le tien.

```powershell
Set-Location "C:\chemin\vers\qa\tp\projet"
```

*Résultat : aucune ligne, mais l'invite montre maintenant le dossier `projet`.*

Vérifie que Python répond.

```powershell
python --version
```

*Résultat attendu : `Python 3.10` ou un nombre plus grand. Si Windows ouvre le Microsoft Store, Python n'est pas installé.*

Démarre l'API. Cette fenêtre reste occupée : garde-la ouverte.

```powershell
python api/serveur.py
```

```console
API école démarrée : http://localhost:8085  (Ctrl+C pour arrêter)
```

*L'API attend tes demandes. Un message `Address already in use` ou `WinError 10048` signifie qu'un autre programme utilise le port 8085.*

Ouvre une **deuxième** fenêtre, reviens dans le dossier `projet`, puis demande à l'API si elle va bien.

```powershell
python outils/appel.py GET /sante
```

```console
Statut : 200   (10 ms)
{
  "etat": "ok"
}
```

*Le statut 200 veut dire « réussi ». La durée varie d'un essai à l'autre. Si tu lis « API injoignable », la première fenêtre est fermée.*

> Dans Git Bash, écris d'abord `export MSYS_NO_PATHCONV=1`. Sinon Git Bash transforme `/sante` en chemin Windows. PowerShell n'a pas ce problème.

## 2. Lire le contrat

Ouvre `api/CONTRAT.md`. Il contient quatre comptes, sept adresses et huit règles, de R1 à R8. Pour chaque règle, écris sur une feuille une chose permise et une chose interdite. C'est ta liste de tests.

Voici la forme d'une commande :

```text
python outils/appel.py METHODE CHEMIN client champ=valeur --cle K1
```

## 3. Deux exemples guidés

### Exemple A : un droit

Sara lit son compte. On vérifie d'abord que le cas normal fonctionne.

```powershell
python outils/appel.py GET /comptes/C-100 sara
```

```console
Statut : 200   (9 ms)
{
  "compte": "C-100",
  "solde": 6000.0
}
```

*Le compte C-100 appartient à Sara : réponse conforme.*

Sara demande maintenant le compte d'Omar. La règle R4 exige un refus.

```powershell
python outils/appel.py GET /comptes/C-200 sara
```

```console
Statut : 200   (9 ms)
{
  "compte": "C-200",
  "solde": 300.0
}
```

*Le statut attendu était 403. Sara voit le solde d'une autre personne : premier défaut, et il est critique.*

### Exemple B : un effet caché

Remets les données de départ, pour partir d'un solde connu.

```powershell
python outils/appel.py POST /test/reinitialiser
```

*Résultat attendu : statut 200 et `donnees_initiales`.*

Envoie 10 euros vers un compte qui n'existe pas. La règle R6 exige un statut 404, sans débit.

```powershell
python outils/appel.py POST /virements sara source=C-100 cible=C-999 montant=10
```

```console
Statut : 500   (12 ms)
{
  "code": "erreur_interne",
  "message": "Erreur du serveur."
}
```

*Un statut 500 est toujours un défaut. La fenêtre de l'API affiche aussi `ERREUR INTERNE KeyError: 'C-999'`, un indice à joindre au ticket.*

Ne t'arrête pas au statut : relis le solde.

```powershell
python outils/appel.py GET /comptes/C-100 sara
```

*Tu obtiens `5990.0` au lieu de `6000.0`. L'argent est parti et n'est arrivé nulle part. C'est l'effet le plus grave.*

## 4. À toi : les six défauts restants

Explore pendant 45 minutes avec cette charte :

> **Explorer** les virements et les annulations, **avec** les valeurs limites, les répétitions et les entrées invalides, **pour découvrir** des pertes d'argent ou des refus injustifiés.

Règles du jeu :

1. Réinitialise les données avant chaque essai.
2. Après chaque virement, vérifie le solde.
3. Note chaque défaut dans `cas/defauts.csv` : une ligne par défaut. Les colonnes sont déjà là, séparées par des points-virgules. Sévérités possibles : `critique`, `majeure`, `mineure`. État : `ouvert`.

Pour envoyer un corps qui n'est pas du JSON valide, utilise `--brut`.

```powershell
python outils/appel.py POST /virements sara --brut "{oups"
```

*Compare le statut obtenu avec la règle R7.*

**Indices, à lire seulement si tu bloques :** les deux frontières de R1 ; trois décimales ; la frontière de R3 ; la même clé deux fois ; annuler un virement de 4 000, puis relire le solde.

## 5. Solution

| N° | Règle | Commande utile (client `sara`) | Obtenu | Attendu | Sévérité |
|---|---|---|---|---|---|
| D-01 | R1 | montant=5000 | 422 | 201 | majeure |
| D-02 | R1 | montant=10.005 | 201, arrondi à 10.0 | 422 | mineure |
| D-03 | R3 | montant=1000 | frais 1.5 | frais 0 | majeure |
| D-04 | R4 | GET /comptes/C-200 | 200 | 403 | critique |
| D-05 | R5 | montant=50 `--cle K1`, deux fois | V-1 et V-2, solde 5900 | V-1 seul, solde 5950 | critique |
| D-06 | R6 | cible=C-999 | 500, solde 5990 | 404, solde 6000 | critique |
| D-07 | R7 | `--brut "{oups"` | 500 | 400 | mineure |
| D-08 | R8 | montant=4000, puis DELETE /virements/V-1 | solde 5998.5 | solde 6000 | majeure |

Les tickets complets sont dans `solution/cas/defauts.csv`. Tes sévérités peuvent différer d'un cran : l'important est de les justifier par l'effet sur le client.

**Pourquoi les outils ne suffisent pas.** D-05 et D-06 ne se voient qu'en relisant le solde. D-04 ne produit aucune erreur. Sans résultat attendu, ces trois défauts critiques passent pour des succès.

**Pour aller plus loin.** Envoie un montant négatif, un montant en texte, puis annule deux fois le même virement. Que dit le contrat ? Que fait l'API ?

Garde l'API ouverte pour le TP 2, ou arrête-la avec `Ctrl+C`.
