# TP 3. Construire une porte qualité et la brancher sur la CI

**Auteur : Idriss Kriouile, Tech Lead Automation et QA.**

**Durée :** 1 h. **Modules liés :** 8 et 11. **Avant :** TP 1 et TP 2. L'API d'origine doit tourner dans une autre fenêtre.

Tu vas passer de « il me semble que c'est bon » à une règle vérifiée par un programme.

## 1. Lire les règles

Ouvre `porte.json`. La livraison est bloquée si l'une de ces règles n'est pas respectée : au moins 15 cas joués, 95 % de réussite, aucun échec de priorité 1, aucun défaut critique ou majeur ouvert.

## 2. Une porte qui bloque

Copie le corrigé des cas et des défauts, pour partir tous de la même situation. Tes propres fichiers seront remplacés : garde-en une copie si tu y tiens.

```powershell
Copy-Item solution\cas\*.csv cas\
```

*Aucune ligne affichée : la copie est faite.*

Joue les vingt cas, afin de produire `resultats/resultats.csv`.

```powershell
python outils/jouer_cas.py
```

*Résultat attendu : `20 cas, 11 réussis, 9 en échec`.*

Passe la porte.

```powershell
python outils/porte.py
```

```console
[OK] Cas joués                      20   attendu >= 15
[KO] Taux de réussite (%)         55.0   attendu >= 95
[KO] Échecs de priorité 1            5   attendu = 0
[KO] Défauts graves ouverts          6   attendu = 0

NO GO : livraison bloquée
```

*Une ligne par règle. `KO` désigne la règle qui bloque.*

Lis le code de sortie, tout de suite après.

```powershell
$LASTEXITCODE
```

*`1` : bloqué. `0` voudrait dire « continuer », `2` « fichier de résultats absent ». Un outil de CI ne lit que ce nombre.*

## 3. Une porte que l'on ne trompe pas

Essaie de tricher : ne joue que les cas de priorité 3.

```powershell
python outils/jouer_cas.py --priorite 3
```

*Un seul cas est joué, CT-18.*

Repasse la porte.

```powershell
python outils/porte.py
```

*La première ligne passe en `KO` : 1 cas joué, 15 attendus. Sans cette règle, il suffirait de lancer peu de tests pour cacher les échecs.*

## 4. Corriger et livrer

Arrête l'API dans la première fenêtre avec `Ctrl+C`, puis démarre la version corrigée **au même endroit**.

```powershell
python solution/api/serveur.py
```

*Le même message de démarrage s'affiche. Les huit défauts sont corrigés dans cette version.*

Dans la deuxième fenêtre, rejoue tout.

```powershell
python outils/jouer_cas.py
```

*Résultat attendu : `20 cas, 20 réussis, 0 en échec`.*

Passe la porte.

```powershell
python outils/porte.py
```

*Encore `NO GO` ! Six défauts graves sont toujours `ouvert` dans `cas/defauts.csv`. Les corrections existent, mais personne n'a fermé les tickets.*

Le retest est réussi : ouvre `cas/defauts.csv`, remplace `ouvert` par `clos` sur les huit lignes, enregistre et ferme le tableur. Repasse la porte.

```powershell
python outils/porte.py
```

```console
[OK] Cas joués                      20   attendu >= 15
[OK] Taux de réussite (%)        100.0   attendu >= 95
[OK] Échecs de priorité 1            0   attendu = 0
[OK] Défauts graves ouverts          0   attendu = 0

GO : la livraison peut continuer
```

*Les quatre règles sont respectées. Le code de sortie vaut maintenant 0.*

## 5. Brancher la CI

Le script `ci/porte.sh` fait tout d'un coup : démarrer l'API, attendre qu'elle réponde, jouer les cas, passer la porte, arrêter l'API. Il lance `api/serveur.py`, donc la version avec défauts, tant que tu ne l'as pas corrigée.

Arrête d'abord ton API (`Ctrl+C`), puis lance le script dans **Git Bash**.

```bash
sh ci/porte.sh
```

*Tu retrouves le `NO GO`. C'est ce que la CI affichera. Corrige `api/serveur.py` et relance, jusqu'au `GO`.*

| Outil | Fichier fourni | Où le copier |
|---|---|---|
| GitHub Actions | `ci/github-actions.yml` | `.github/workflows/qualite.yml` |
| GitLab CI | `ci/gitlab-ci.yml` | `.gitlab-ci.yml` |
| Jenkins | `ci/Jenkinsfile` | `Jenkinsfile`, à la racine |

Place le contenu de `projet` à la racine d'un dépôt d'essai. Le script `porte.sh` a été exécuté en local. Les trois fichiers de CI sont fournis comme point de départ : ils n'ont pas été exécutés sur un serveur, vérifie-les sur ton propre dépôt.

## 6. Exercice : l'avis de livraison

Rédige l'avis pour la version d'origine, en dix lignes : avis, raisons, ce qui est vérifié, ce qui ne l'est pas, conditions pour livrer.

**Solution possible :**

> **NO GO.** Trois défauts critiques : un client lit le compte d'un autre (D-04), une demande rejouée débite deux fois (D-05), un virement vers un compte inconnu fait perdre l'argent (D-06). Vérifié : 20 cas, 11 réussis. Non testé : deux demandes simultanées, la charge. Pour livrer : corriger les trois défauts critiques et les trois majeurs, puis rejouer les 20 cas sans échec de priorité 1. Prochain point demain à 14 h avec le Product Owner.

**Erreur fréquente :** écrire « 55 % de réussite » comme seule raison. Le pourcentage ne dit pas ce que risque le client.
