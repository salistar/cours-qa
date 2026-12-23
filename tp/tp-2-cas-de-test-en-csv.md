# TP 2. Des risques aux cas de test, puis au test automatique

**Auteur : Idriss Kriouile, Tech Lead Automation et QA.**

**Durée :** 1 h 30. **Modules liés :** 2, 3, 4, 6 et 7. **Avant :** TP 1. L'API doit tourner dans une autre fenêtre.

Tu vas choisir tes priorités, écrire tes cas dans un tableur et les faire jouer par un script.

## 1. Prioriser sept sujets en 30 heures

Le fichier `cas/risques.csv` contient un cas d'école : sept lots, avec une probabilité et un impact de 1 à 5, et un effort en heures. **Avant** de lancer le script, classe-les à la main.

Compare ensuite avec le calcul.

```powershell
python outils/prioriser.py cas/risques.csv --heures 30
```

```console
Lot                                Score  Effort  Décision
Paiement, nouveau prestataire         20     12h  tester
Connexion, bibliothèque à jour        15      6h  tester
Remboursement, code modifié           12      6h  tester
Recherche, moteur remplacé            12      7h  HORS BUDGET : à faire accepter
Export fiscal annuel                   8      5h  tester
Tableau de bord redessiné              8      8h  HORS BUDGET : à faire accepter
Pages d'aide                           2      3h  HORS BUDGET : à faire accepter

Budget 30 h, reste 1 h
```

*Le score vaut probabilité x impact. À égalité, le plus fort impact passe devant. Le script saute la recherche car il reste 6 heures et elle en demande 7.*

**Question.** Es-tu d'accord avec le script ? **Réponse possible :** non. La recherche a un score plus élevé que l'export fiscal. On peut réduire son périmètre à 6 heures et reporter l'export, s'il ne sert pas avant la prochaine version. Le script calcule, l'équipe décide.

## 2. Comprendre le fichier de cas

Ouvre `cas/cas-de-test.csv` dans ton tableur (séparateur : point-virgule, encodage : UTF-8).

| Colonne | Contenu |
|---|---|
| `id` | Même identifiant sur plusieurs lignes = un seul cas en plusieurs étapes |
| `titre`, `regle`, `priorite` | Ce que l'on vérifie, la règle du contrat, 1 à 3 |
| `methode`, `chemin`, `client`, `cle` | L'appel à envoyer |
| `corps` | `source=C-100, cible=C-200, montant=50`, ou `brut:` suivi d'un texte |
| `statut_attendu` | 200, 201, 422... |
| `champ`, `valeur_attendue` | Facultatif : un champ de la réponse à contrôler |

Joue les trois cas fournis. Le script remet les données à zéro avant chaque cas.

```powershell
python outils/jouer_cas.py
```

```console
OK    CT-01 P1 Virement simple exécuté
OK    CT-02 P2 Montant minimal accepté
OK    CT-03 P2 Montant juste sous le minimum refusé

3 cas, 3 réussis, 0 en échec
```

*Tout est vert, alors que tu connais huit défauts. Trois cas trop gentils ne protègent rien.*

## 3. Écrire tes cas

Ajoute au moins douze cas, pour que chaque règle R1 à R8 en ait un. Méthode :

1. Écris le titre comme une phrase : « Montant maximal accepté ».
2. Tire le résultat attendu du **contrat**, jamais de la réponse actuelle.
3. Pour un effet, ajoute une ligne qui relit le solde, avec le même `id`.
4. Donne la priorité 1 à ce qui touche l'argent ou les droits.

Exemple d'un cas en trois étapes, la même clé rejouée :

```text
CT-15;Même clé rejouée : un seul débit;R5;1;POST;/virements;sara;K1;source=C-100, cible=C-200, montant=50;201;id;V-1
CT-15;Même clé rejouée : un seul débit;R5;1;POST;/virements;sara;K1;source=C-100, cible=C-200, montant=50;201;id;V-1
CT-15;Même clé rejouée : un seul débit;R5;1;GET;/comptes/C-100;sara;;;200;solde;5950
```

Enregistre, **ferme le fichier** dans le tableur, puis relance.

```powershell
python outils/jouer_cas.py
```

*Un échec affiche la valeur obtenue et la valeur attendue. Demande-toi à chaque fois : l'erreur est-elle dans le produit ou dans mon cas ? `PermissionError` signifie que le tableur bloque un fichier.*

Ne joue que les cas prioritaires, comme on le ferait à chaque changement de code.

```powershell
python outils/jouer_cas.py --priorite 1
```

*La liste est plus courte. Le bilan ne compte que les cas de priorité 1.*

## 4. Solution

Joue les vingt cas du corrigé.

```powershell
python outils/jouer_cas.py solution/cas/cas-de-test.csv
```

```console
[...]
ECHEC CT-15 P1 Même clé rejouée : un seul débit
      -> étape 2 : id = V-2 au lieu de V-1
ECHEC CT-16 P2 Même clé, autre montant : refus
      -> étape 2 : statut 201 au lieu de 409
[...]
20 cas, 11 réussis, 9 en échec
```

*Neuf échecs pour huit défauts : CT-15 et CT-16 révèlent la même cause, la clé ignorée. Un échec n'est pas un ticket ; on regroupe par cause.*

## 5. Descendre un cas au niveau unitaire

La règle des frais est un simple calcul. Le fichier `tests/test_frais.py` l'appelle sans passer par HTTP.

```powershell
python -m unittest tests.test_frais
```

*Un échec, pour Sara à 1 000,00 : `Decimal('1.50') != Decimal('0.00')`. Le retour est immédiat, et il désigne la fonction fautive.*

## 6. Écrire deux règles en Gherkin

Sur papier, écris un scénario pour R2 (solde insuffisant) et un pour R8 (annulation). Aucun mot d'écran, une seule action, un résultat observable.

**Solution possible :**

```gherkin
# language: fr
Fonctionnalité: Virements

  Scénario: Le solde ne couvre pas le montant
    Étant donné que Sara a un compte avec un solde de 50 euros
    Quand elle demande un virement de 60 euros
    Alors le virement est refusé
    Et le solde du compte est toujours de 50 euros

  Scénario: Annuler un virement en attente
    Étant donné que Sara a un compte avec un solde de 6000 euros
    Et un virement en attente de 4000 euros depuis ce compte
    Quand elle annule ce virement
    Alors le solde du compte est de 6000 euros
```

**Erreur fréquente :** écrire « Alors ça marche » ou « Quand elle clique sur Annuler ».
