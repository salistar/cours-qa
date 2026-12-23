## 1. Le rôle et la mission du QA

**Auteur : Idriss Kriouile, ingénieur QA senior, Tech Lead Automation et QA chez ALTEN.** Plus de huit ans d'expérience dans la banque, la monétique, l'ERP industriel et le retail ; huit ingénieurs encadrés et plus de vingt collègues formés.

Ce support accompagne les douze modules vidéo. Son fil rouge est une petite API de virements, fournie dans `tp/projet`, avec huit défauts volontaires. Elle tourne sur ton ordinateur, sans installation autre que Python. Les sorties montrées viennent de vraies exécutions ; les études de cas sont inventées et annoncées comme telles.

### Prévenir et contrôler

:::def Assurance qualité (QA)
Ensemble des actions sur la **façon de travailler** qui évitent les défauts : relecture des exigences, règles d'équipe, formation.
:::

:::def Contrôle qualité (QC)
Ensemble des actions sur le **produit** qui trouvent les défauts : tests, inspections, mesures. Le test en fait partie.
:::

Un défaut trouvé pose toujours une seconde question : comment éviter qu'il revienne ? C'est là que le testeur devient QA. De même, **vérifier** compare le produit à ce qui était écrit, et **valider** se demande s'il répond au vrai besoin. Un virement conforme, mais étalé sur huit écrans incompréhensibles, est vérifié et pourtant inutile.

```mermaid Le QA agit à chaque étape
flowchart LR
  A["Idée"] --> B["Exigence"]
  B --> C["Code"]
  C --> D["Test"]
  D --> E["Livraison"]
  E --> F["Production"]
  F -->|"retours"| A
```

| Étape | Ce que fait le QA |
|---|---|
| Exigence | Pose des questions, demande des exemples et des cas de refus |
| Développement | Prépare cas et données, aide à rendre l'application testable |
| Test | Exécute, explore, analyse, décrit les défauts |
| Livraison | Donne un avis argumenté |
| Production | Suit les incidents et en tire des leçons |

La qualité appartient à toute l'équipe. Le QA la rend visible et la rend possible. Quatre attitudes comptent autant que la technique : la curiosité, la précision, le sens du risque et la diplomatie.

:::retenir
- Tester, c'est comparer un résultat obtenu avec un résultat attendu.
- Un test montre qu'un défaut existe. Il ne prouve jamais qu'il n'en reste aucun.
- Une question posée avant le code coûte une conversation.
:::

:::exo 1.1 | Prévention ou contrôle | facile
Classe : a) relire une demande avant le code ; b) jouer la régression ; c) interdire la fusion sans test ; d) mesurer un temps de réponse ; e) organiser un atelier sur les causes des incidents.
:::

## 2. Stratégie et plan de test

La **stratégie** décrit une façon de tester durable : niveaux, outils, règles. Le **plan** l'applique à une version : périmètre, personnes, dates, critères. Une petite équipe peut réunir les deux sur une page.

```mermaid De l'objectif à la décision
flowchart TD
  A["Objectifs métier"] --> B["Analyse des risques"]
  B --> C["Stratégie"]
  C --> D["Plan"]
  D --> E["Tests"]
  E --> F["Mesures"]
  F --> G["Avis de livraison"]
  F -->|"ajuster"| B
```

### Un plan en une page

| Rubrique | Question | Exemple sur l'API Virement |
|---|---|---|
| Objectif | Que veut-on réussir ? | Virer de l'argent sans perte ni doublon |
| Inclus | Que teste-t-on ? | Création, lecture, annulation, droits |
| Exclu | Que laisse-t-on, et pourquoi ? | Écrans mobiles, pas encore développés |
| Risques | De quoi a-t-on peur ? | Double débit, accès au compte d'un autre |
| Approche | Comment ? | 20 cas par l'API, 1 heure d'exploration |
| Entrée | Quand commence-t-on ? | L'API répond à la demande de santé |
| Sortie | Quand s'arrête-t-on ? | Priorité 1 réussie, aucun défaut critique ou majeur ouvert |

Le périmètre **exclu** évite plus de disputes que le périmètre inclus. Un critère utile se vérifie par oui ou par non : « tous les cas de priorité 1 sont réussis », et pas « l'application est de bonne qualité ».

### Estimer

Découpe le travail, donne trois durées et annonce une fourchette. L'estimation à trois points donne plus de poids au cas probable :

`E = (optimiste + 4 x probable + pessimiste) / 6`

Avec 12, 20 et 40 jours : (12 + 80 + 40) / 6 = **22 jours**. L'écart type approché est (40 - 12) / 6 = 4,7 jours : j'annonce donc « environ 22 jours, plutôt entre 17 et 27 », avec mes hypothèses.

:::piege Le modèle de quarante pages
Un plan recopié, écrit seul et jamais rouvert ne sert à rien. Fais relire une page par un développeur et par le métier, puis révise-la à chaque changement important.
:::

:::exo 2.1 | Écrire un périmètre | moyen
Un site ajoute le paiement en plusieurs fois. Écris trois éléments inclus et deux exclus ou réduits, avec leur raison.
:::

## 3. Bons cas de test et scénarios Gherkin

:::def Cas de test
Une situation de départ, une action, des données et un résultat attendu vérifiable.
:::

Un bon cas a **un seul objectif**, un lien vers une règle ou un risque, des données écrites, un résultat attendu tiré de la règle, et il ne dépend d'aucun autre cas.

| Faible | Solide |
|---|---|
| Tester le virement | Montant maximal accepté |
| Faire un virement | Virer 5 000 de C-100 vers C-200 |
| Ça marche | Statut 201, virement en attente |

### Choisir les valeurs

Les erreurs se cachent aux frontières. Pour un montant de 1 à 5 000 inclus :

```axe Montant d'un virement
Refusé | moins de 1 | | ko
Accepté | 1 | 5 000 | ok
Refusé | plus de 5 000 | | ko
0,99 ! ko
1 ! ok
5 000 ! ok
5 000,01 ! ko
```

Pour un objet qui change d'état, teste les passages permis **et** interdits :

```mermaid La vie d'un virement
stateDiagram-v2
  direction LR
  [*] --> EnAttente : plus de 3 000
  [*] --> Execute : 3 000 ou moins
  EnAttente --> Annule : annulation
  Execute --> Execute : annulation refusée
```

### Gherkin, pour que le métier relise

:::def Gherkin
Façon structurée d'écrire un comportement en langage courant, avec `Étant donné`, `Quand` et `Alors`. Un outil comme Cucumber peut relier chaque phrase à du code.
:::

```gherkin
# language: fr
Fonctionnalité: Virement entre deux comptes

  Règle: Le solde doit couvrir le montant

    Scénario: Solde insuffisant
      Étant donné que Sara a un compte avec un solde de 50 euros
      Quand elle demande un virement de 60 euros
      Alors le virement est refusé
      Et le solde du compte est toujours de 50 euros
```

`Étant donné` décrit un état déjà vrai, `Quand` une seule action, `Alors` un résultat observable. Décris l'intention, pas les clics : la phrase resterait-elle vraie dans une agence, avec un employé derrière un guichet ? Les bons exemples naissent d'un **atelier des trois amis** (métier, développement, test), une demi-heure avant le développement.

:::piege Du Gherkin sans discussion
Écrit seul par un testeur et jamais relu par le métier, un scénario n'est qu'une couche de texte de plus.
:::

:::exo 3.1 | Un scénario de frais | moyen
Au-dessus de 1 000 euros, un virement coûte 1,50. Une cliente premium ne paie jamais de frais. Écris un plan de scénario avec le minimum de lignes utiles.
:::

## 4. Rapport de bug et priorisation par les risques

Un bon ticket se corrige **sans te rappeler**. Il contient un titre (où, dans quelle condition, quoi), le contexte et la version, des étapes minimales, l'obtenu, l'attendu avec sa source, la fréquence, l'impact et une preuve sans donnée personnelle. Un seul défaut par ticket.

| Champ | Exemple réel du fil rouge |
|---|---|
| Titre | Virement : même clé rejouée, deux débits |
| Étapes | Envoyer deux fois 50 avec la clé K1 |
| Obtenu | V-1 et V-2, solde 5 900 |
| Attendu | V-1 seul, solde 5 950 (règle R5) |
| Impact | Le client paie deux fois |

Pour trouver les étapes minimales, reproduis à l'identique, puis change **un seul** détail à la fois. Un virement de 5 000 échoue, un virement de 4 999,99 passe : tu tiens la condition.

```mermaid La vie d'un défaut
stateDiagram-v2
  direction LR
  [*] --> Nouveau
  Nouveau --> Accepte : tri
  Nouveau --> Clos : doublon ou voulu
  Accepte --> Corrige : correction
  Corrige --> Clos : retest réussi
  Corrige --> Accepte : retest échoué
  Accepte --> Differe : décision
```

:::def Sévérité et priorité
La **sévérité** mesure l'effet du défaut ; le testeur la propose avec une grille. La **priorité** donne l'ordre de correction ; elle se décide avec le métier.
:::

### Le risque avant le défaut

`Score du risque = probabilité (1 à 5) x impact (1 à 5)`

```matrice Que faire selon le risque
Probabilité | Impact
Fort | [2] Test ciblé | [3] Test approfondi | [4] Priorité absolue
Moyen | [1] Test léger | [2] Test ciblé | [3] Test approfondi
Faible | [1] Accepter | [1] Test léger | [2] Test ciblé
= Rare | Possible | Fréquente
```

La probabilité monte avec la nouveauté, la complexité et l'historique. L'impact regarde l'argent, la sécurité, la loi, le nombre d'utilisateurs et l'image. La discussion compte plus que le nombre, et ce qui reste **hors budget** doit être annoncé puis accepté.

:::exo 4.1 | Réécrire un ticket | facile
« Le site plante quand je paie. C'est encore cassé !! » Réécris ce ticket avec des détails plausibles, une sévérité et une priorité.
:::

:::exo 4.2 | Trente heures | moyen
Il reste 30 heures. Lots (probabilité, impact, effort) : paiement (4, 5, 12 h), connexion (3, 5, 6 h), tableau de bord (4, 2, 8 h), export fiscal (2, 4, 5 h), recherche (4, 3, 7 h), aide (2, 1, 3 h), remboursement (3, 4, 6 h). Que testes-tu, et que dis-tu ?
:::

## 5. Tester une API

:::def API
Interface qui permet à un programme de demander un service à un autre programme.
:::

Une requête HTTP contient une méthode, une adresse, des en-têtes (dont l'identité) et parfois un corps. La réponse contient un statut et un corps.

| Méthode | Sens | Répéter la même demande |
|---|---|---|
| GET | Lire | Ne change rien |
| POST | Créer | Peut créer un doublon |
| PUT | Remplacer | Même état final |
| DELETE | Supprimer | Même état final |

| Statut | Ce qu'il dit |
|---|---|
| 200, 201 | C'est fait, ou c'est créé |
| 400, 422 | Demande illisible, ou refusée par une règle (selon le contrat) |
| 401 | Je ne sais pas qui tu es |
| 403 | Je te connais, mais tu n'as pas le droit |
| 404 | Cela n'existe pas |
| 409 | Conflit avec l'état actuel |
| 500 | Le serveur a échoué : toujours un défaut |

Vérifie toujours trois choses : **statut, contenu, effet**. Sur l'API école, un virement vers un compte inconnu répond 500. Le plus grave est ailleurs : le solde a baissé de 10 euros.

La liste de contrôle : succès, règles et frontières, droits, entrées bizarres, répétition, pannes.

:::def Idempotence
Propriété d'une opération que l'on peut répéter en laissant le système dans le même état qu'après un seul appel. Pour un paiement en POST, une clé unique permet au serveur de reconnaître une demande rejouée.
:::

```mermaid Une réponse perdue, un seul débit
sequenceDiagram
  participant C as Client
  participant A as API
  C->>A: virement 50, clé K1
  A--xC: réponse perdue
  C->>A: virement 50, clé K1
  A-->>C: même virement V-1, un seul débit
```

```python
from appel import appeler

appeler("POST", "/test/reinitialiser")
demande = {"source": "C-100", "cible": "C-999", "montant": 10}

statut, corps, _ = appeler("POST", "/virements", "sara", demande)
_, compte, _ = appeler("GET", "/comptes/C-100", "sara")

assert statut == 404, f"statut {statut}"
assert corps["code"] == "compte_inconnu"
assert compte["solde"] == 6000, "argent débité à tort"
```

Le **contrat** (souvent au format OpenAPI) fixe adresses, champs, types et statuts. Un test de contrat vérifie, à chaque changement, que le fournisseur tient toujours sa promesse.

:::exo 5.1 | Cinq tests d'annulation | moyen
Un virement en attente s'annule et rend montant et frais. Un virement exécuté ne s'annule pas. Écris cinq tests pour `DELETE /virements/V-1`.
:::

## 6. Données de test et environnements

Un test bien écrit donne un résultat faux si la scène est mal préparée. Avant de tester, contrôle cinq points : la **version**, une **réponse simple**, les **dépendances**, les **données**, l'**heure**.

```mermaid Le même paquet avance, seule la configuration change
flowchart LR
  D["Poste"] --> I["Intégration"]
  I --> R["Recette"]
  R --> P["Production"]
  R -.- S["Services simulés"]
```

| Origine des données | Avantage | Limite |
|---|---|---|
| Créées par le test | Isolées, fraîches | Demande un accès |
| Synthétiques, en masse | Aucune vraie personne | Moins réalistes |
| Copie masquée | Réaliste | Risque de fuite, contrôle strict |
| Jeu de référence restauré | Répétable | Vieillit |

Le partage d'un même compte est la première cause de tests qui échouent au hasard. Donne à chaque test sa propre donnée, avec un nom unique qui commence par `Test-` et une adresse en `example.test`, un domaine réservé aux essais.

Pense aux données méchantes : accents, apostrophes, noms très longs ou d'une lettre, 29 février, changement d'heure, liste vide, dix mille lignes.

:::piege Copier la production en recette
Le RGPD s'applique aussi aux tests. N'utilise que le nécessaire, et des numéros de carte d'essai fournis par le prestataire. Remplacer les noms par des numéros en gardant la table de correspondance est une **pseudonymisation** : les données restent personnelles.
:::

Un service externe peut être remplacé par une **doublure** qui répond normalement, lentement ou pas du tout. Garde quelques contrôles avec le vrai service, sinon la doublure te rassure à tort le jour où il change.

:::exo 6.1 | La recette en désordre | moyen
Recette en panne deux jours par semaine, quatre testeurs pour dix comptes partagés, version inconnue. Propose trois actions dans l'ordre.
:::

## 7. Stratégie d'automatisation

Automatise ce qui est **répété, stable, important et vérifiable par une machine**. Garde l'humain pour l'exploration, le confort d'usage et ce qui bouge encore.

```pyramide La pyramide des tests
Écran | quelques parcours vitaux
API et intégration | règles, droits, contrats
Unitaires | calculs, nombreux et rapides
```

La règle : tester au niveau le plus bas capable de montrer le défaut. La forme exacte dépend de l'application, il n'y a pas de pourcentage magique. À l'envers, la pyramide devient un cornet de glace : lente, fragile, bientôt ignorée.

Le test unitaire des frais trouve le défaut D-03 immédiatement :

```console
FAIL: test_frais [...] (client='sara', montant='1000.00')
AssertionError: Decimal('1.50') != Decimal('0.00')
```

### Compter honnêtement

Exemple inventé : 48 h de régression manuelle par mois ; 240 h pour construire ; 14 h par mois de maintenance et d'analyse ; 8 h par mois restent manuelles. Gain net : 48 - 14 - 8 = **26 h par mois**. Seuil : 240 / 26 = **9,2 mois**.

```courbe Heures cumulées : manuel contre automatisé
Mois | Heures cumulées
0 | 3 | 6 | 9 | 12 | 18 | 24
Manuel | 0 | 144 | 288 | 432 | 576 | 864 | 1152
Automatisé | 240 | 306 | 372 | 438 | 504 | 636 | 768
```

### Garder la confiance

:::def Test instable (flaky)
Test qui réussit puis échoue sans changement du code ni du test. Causes fréquentes : attente fixe, donnée partagée, ordre d'exécution.
:::

Avec 200 tests indépendants qui échouent chacun par hasard une fois sur cent, la suite entière n'est verte que 13 % du temps (0,99 puissance 200). Attends un **événement**, pas une durée. Isole le test fautif avec un responsable et une date limite, puis cherche la cause : elle peut être un vrai défaut du produit.

:::exo 7.1 | Le premier mois | moyen
Un site de vente sans test automatique, trois jours de régression manuelle, un automaticien, un mois. Que construis-tu, et dans quel ordre ?
:::

## 8. La qualité dans la CI/CD

La **CI** construit et vérifie chaque changement automatiquement. La **CD** prépare ou réalise la livraison de la même façon. On place les contrôles du plus rapide au plus lent, et on promeut **le même paquet** d'un environnement à l'autre.

| Moment | Contrôles | Bloquant ? |
|---|---|---|
| Chaque changement | Unitaires, contrats, analyse du code | Oui |
| Après installation | Santé, API, parcours vitaux | Oui |
| La nuit | Régression complète | Alerte, tri le matin |
| Avant une grande version | Charge, sécurité | Selon les critères |
| Après la production | Contrôle rapide, surveillance | Retour arrière |

:::def Porte qualité (quality gate)
Ensemble de seuils décidés à l'avance et vérifiés par une machine, qui autorisent ou bloquent la suite.
:::

Une bonne porte est claire, fiable et courte. Celle du TP 3 vérifie quatre règles :

```console
[OK] Cas joués                      20   attendu >= 15
[KO] Taux de réussite (%)         55.0   attendu >= 95
[KO] Échecs de priorité 1            5   attendu = 0
[KO] Défauts graves ouverts          6   attendu = 0

NO GO : livraison bloquée
```

Le nombre minimal de cas est indispensable : sans lui, ne lancer aucun test donnerait « zéro échec ». Le programme rend le code de sortie 1, le seul signal que lit l'outil de CI.

```yaml
steps:
  - uses: actions/checkout@v7
  - uses: actions/setup-python@v6
    with:
      python-version: "3.12"
  - run: sh ci/porte.sh
  - if: always()
    uses: actions/upload-artifact@v7
    with:
      name: resultats
      path: resultats/
```

GitLab CI (`.gitlab-ci.yml`) et Jenkins (`Jenkinsfile`) posent les mêmes questions : quand lancer, sur quelle machine, quelle commande, quoi conserver. Les trois fichiers sont dans `tp/projet/ci`.

```mermaid Livrer sans tout risquer
flowchart LR
  N["Nouvelle version"] --> C["Petite part des clients"]
  C --> Q{"Erreurs en hausse ?"}
  Q -->|"non"| T["Tous les clients"]
  Q -->|"oui"| R["Retour arrière"]
```

:::exo 8.1 | Une porte pour lundi | moyen
300 tests dont 20 instables, chaîne rouge un jour sur deux, direction qui veut une porte bloquante lundi. Que réponds-tu ?
:::

## 9. Tester la performance avec JMeter

Commence par les objectifs : combien de personnes, que font-elles, quel temps, combien d'erreurs. Par exemple : 95 % des pages en moins de 2 s et moins de 1 % d'erreurs.

| Test | Question |
|---|---|
| Charge | Tient-on l'objectif prévu ? |
| Stress | Où casse-t-on, et comment revient-on ? |
| Pic | Et si tout le monde arrive d'un coup ? |
| Endurance | Et après huit heures ? |

Un plan JMeter contient un groupe d'utilisateurs, un fichier de données, des requêtes, un temps de réflexion et des vérifications du contenu. L'interface graphique sert à construire ; le tir se lance sans elle :

```powershell
jmeter -n -t virement.jmx -l resultats.jtl -Jutilisateurs=300 -e -o rapport
```

:::def Loi de Little
`utilisateurs = débit x (temps de réponse + temps de réflexion)`. Avec 3 000 utilisateurs, 1 s de réponse et 29 s de lecture : 3 000 / 30 = 100 pages par seconde.
:::

### Lire un résultat

Dix temps, en ms : 100, 110, 120, 120, 130, 130, 140, 150, 900, 4 100. La moyenne vaut 600, la médiane 130. La moyenne ne décrit personne. Utilise le **p95** : 95 % des réponses sont aussi rapides ou plus rapides.

Voici un vrai tir du mini outil du TP 4 :

| Utilisateurs | Débit | Moyenne | p95 | Erreurs |
|---|---|---|---|---|
| 1 | 18/s | 57 ms | 63 ms | 0 % |
| 4 | 70/s | 57 ms | 75 ms | 0 % |
| 20 | 78/s | 251 ms | 274 ms | 0 % |

De 4 à 20 utilisateurs, le débit plafonne et l'attente est multipliée par plus de quatre : une ressource est saturée. Ici, l'API accepte quatre lectures simultanées de 50 ms, soit 80 par seconde au maximum. Pour chercher un goulot, observe le serveur, change **un seul** réglage et rejoue le **même** tir.

:::piege Tirer sans autorisation
Une charge non annoncée peut faire tomber un système et ressemble à une attaque. Il faut un accord écrit, un horaire et un moyen d'arrêt.
:::

:::exo 9.1 | Combien d'utilisateurs | moyen
1 800 commandes par heure, 6 pages par commande, 0,8 s de réponse et 9,2 s de lecture par page. Combien d'utilisateurs simultanés ?
:::

## 10. Sécurité et accessibilité de base

La sécurité demande qui peut entrer sans être invité. L'accessibilité demande qui reste dehors alors qu'il est invité.

**Règle d'or :** ne teste que ce que tu as le droit de tester. Une seule preuve suffit, et une faille se signale en privé.

| Contrôle | Comment | Attendu |
|---|---|---|
| Droits | Deux comptes, changer le numéro dans l'adresse | Refus |
| Session | Se déconnecter puis revenir en arrière | Page protégée |
| Essais répétés | Dix mots de passe faux | Ralentissement ou blocage |
| Messages | Compte connu ou inconnu | Même message neutre |
| Saisie | Texte contenant des balises | Affiché tel quel |
| Journaux | Chercher un mot de passe | Rien |

Le contrôle d'accès défaillant est en tête du Top 10 OWASP 2025. C'est le défaut D-04 de l'API école : Sara lit le compte d'Omar et reçoit un statut 200. La chaîne automatique ajoute l'analyse du code, celle des bibliothèques et un balayage autorisé de la recette. Un expert reste nécessaire pour les tests d'intrusion.

Tes propres tests ne doivent contenir aucun secret : range-les dans le coffre de la CI. Un secret publié se désactive et se remplace ; l'effacer ne suffit pas, car l'historique le garde.

### Deux minutes sans souris

Avance avec `Tab`, reviens avec `Maj + Tab`, valide avec `Entrée`. Le repère est-il visible ? L'ordre est-il logique ? Peux-tu fermer une fenêtre ? Chaque bouton répond-il ? Les références sont les WCAG et, en France, le RGAA. L'acte européen sur l'accessibilité s'applique à de nombreux produits et services depuis le 28 juin 2025.

```html
<label for="montant">Montant du virement, en euros</label>
<input id="montant" type="text" inputmode="decimal"
       aria-describedby="aide-montant">
<p id="aide-montant">De 1 à 5 000 euros</p>
```

Un outil automatique voit qu'une étiquette existe. Seul un humain dit si elle est claire. Un score de 100 ne prouve pas qu'un site est accessible.

:::exo 10.1 | Tests de droits | moyen
Écris les tests de droits de `GET /comptes/C-200` avec Omar, Sara, un visiteur sans jeton et un jeton inconnu.
:::

## 11. Indicateurs et décision de livraison

Un indicateur sert à décider. Si le chiffre double demain et que rien ne change, supprime-le.

| Indicateur | Calcul | Décision possible |
|---|---|---|
| Défauts échappés | Production / total | Renforcer une zone |
| Risques couverts | Risques vérifiés / risques importants | Compléter ou accepter |
| Tests instables | Exécutions instables / total | Réparer d'abord |
| Durée de la chaîne | Médiane et p95 | Paralléliser |
| Tickets rouverts | Rouverts / corrigés | Revoir les causes |

Méfie-toi du nombre de tests exécutés, du nombre de bugs par personne et de la couverture de code prise seule. Un test sans vérification peut couvrir 100 % du code.

Avant un avis, réponds à quatre questions : l'essentiel est-il vérifié sur la bonne version ? Que reste-t-il, avec quel effet ? Qu'est-ce qui n'a pas été testé ? Sait-on revenir en arrière ?

```mermaid Trois réponses possibles
flowchart TD
  C["Critères atteints ?"] -->|"oui"| R["Risques acceptables ?"]
  C -->|"non"| G["Écart grave ?"]
  G -->|"oui"| N["NO GO"]
  G -->|"non"| R
  R -->|"oui"| O["GO"]
  R -->|"avec mesures"| S["GO sous conditions"]
  R -->|"non"| N
```

Une condition a un responsable et une date, sinon c'est un vœu. Tu donnes un avis ; la décision revient à la personne responsable du risque pour l'entreprise.

:::astuce Un NO GO qui ouvre une porte
« NO GO. Un client peut lire le compte d'un autre, et une demande rejouée débite deux fois. Pour livrer : corriger les trois défauts critiques et les trois majeurs, rejouer les 20 cas. Non testé : les demandes simultanées. Prochain point demain à 14 h. »
:::

En cas d'incident : limiter l'effet, vérifier le retour, chercher les causes sans coupable, puis fixer peu d'actions datées. La question du QA : pourquoi nos contrôles ne l'ont-ils pas vu ?

:::exo 11.1 | Donner un avis | difficile
220 tests prévus, 210 joués, 204 réussis. Un défaut majeur connu : export comptable faux dans un cas, correction manuelle possible. Dix tests non joués sur un ancien navigateur. Retour arrière essayé. Ton avis ?
:::

## 12. Devenir QA Lead

Avant, ta réussite dépend de toi. Après, elle passe par les autres. Quatre terrains : stratégie et risques, équipe, moyens, avis de livraison.

Une **matrice de compétences** (0 : je ne connais pas, 3 : je peux former) montre les dépendances. Si une seule personne maîtrise un sujet critique, crée un binôme sur une vraie tâche. Pour faire grandir quelqu'un : montrer, faire ensemble, laisser faire, puis confier un domaine entier. Le retour se donne vite, en privé, sur des faits.

En cas de conflit : écouter chacun, revenir aux faits, rappeler l'objectif commun, écrire un accord observable, le revoir à deux semaines. Un fait grave, comme un harcèlement, va immédiatement aux ressources humaines.

| Interlocuteur | Message sur le double débit |
|---|---|
| Développeur | Même clé, deux débits, voici les étapes |
| Product Owner | Un client peut payer deux fois si le réseau coupe |
| Direction | Deux jours de retard évitent des remboursements |

```mermaid Les 90 premiers jours
flowchart LR
  A["Mois 1 : écouter, lire les incidents"] --> B["Mois 2 : règles et parcours vitaux"]
  B --> C["Mois 3 : automatiser, montrer"]
```

### L'entretien

Réponds en trois couches : une réponse courte, un développement, un exemple vécu. Raconte avec **STAR** : situation, tâche, action, résultat, et ajoute ce que tu as appris. Un chiffre se justifie (période, base, mesure) ou se retire. Si tu ne connais pas un outil, dis-le, cite un outil proche et ton plan pour apprendre.

L'IA propose des cas et résume des journaux ; tu relis tout, tu ne lui donnes aucune donnée confidentielle sans accord, et tu vérifies qu'un test généré sait échouer.

:::exo 12.1 | Deux minutes à l'oral | moyen
« Vous arrivez sur un produit sans tests. Que faites-vous ? » Prépare trois idées, enregistre-toi deux minutes, réécoute.
:::

## 13. Corrigés

:::sol 1.1
Prévention : a, c, e. Contrôle : b, d. La règle « pas de fusion sans test » agit sur la façon de travailler, même si elle parle de tests.
:::

:::sol 2.1
Inclus : calcul des échéances (argent), refus par l'organisme (fréquent), remboursement partiel (règle complexe). Réduit : paiement en une fois, non modifié mais proche, avec une régression courte. Exclu : système interne de l'organisme, testé par lui. L'erreur fréquente est d'exclure sans raison, ou d'oublier l'échange avec l'organisme quand il ne répond pas.
:::

:::sol 3.1
Trois lignes suffisent : (standard, 1000, 0), (standard, 1000.01, 1.50), (premium, 1000.01, 0).

```gherkin
Plan du scénario: Frais selon le montant et le profil
  Étant donné une cliente <profil> avec un solde de 6000 euros
  Quand elle demande un virement de <montant> euros
  Alors les frais sont de <frais> euros

  Exemples:
    | profil   | montant | frais |
    | standard | 1000    | 0     |
    | standard | 1000.01 | 1.50  |
    | premium  | 1000.01 | 0     |
```

Deux scénarios séparés sont acceptables. Une ligne à 500 euros n'apporte rien de plus que la ligne à 1 000.
:::

:::sol 4.1
Titre : page blanche après un paiement avec code promo. Étapes : panier de 40, code promo, payer. Obtenu : page blanche, commande absente, carte débitée. Attendu : confirmation affichée (critère 3 de la demande). Sévérité critique, priorité haute. Aucun jugement, un seul défaut.
:::

:::sol 4.2
Scores : paiement 20, connexion 15, remboursement 12, recherche 12, export 8, tableau de bord 8, aide 2. Paiement, connexion et remboursement prennent 24 h. Avec les 6 h restantes : recherche réduite à l'essentiel (choix par le risque), ou export complet (5 h) s'il sert bientôt. Le reste est annoncé au Product Owner, qui accepte ou change le périmètre.
:::

:::sol 5.1
1) En attente : annulé, et solde revenu à 6 000, frais compris. 2) Exécuté : 409, soldes inchangés. 3) Virement d'Omar annulé par Sara : 403. 4) Identifiant inconnu : 404. 5) Annuler deux fois : un seul remboursement. L'API d'origine échoue au premier test, car elle oublie les frais.
:::

:::sol 6.1
1) Afficher la version et contrôler la santé avant tout test : on arrête de chercher de faux défauts. 2) Donner des comptes séparés, puis les créer par script. 3) Noter dès aujourd'hui les heures perdues : 4 personnes x 2 jours = 8 journées par semaine. Ce coût permet de demander des moyens.
:::

:::sol 7.1
Semaine 1 : choisir les parcours vitaux, savoir créer des données. Semaine 2 : trois parcours stables, lancés à chaque version. Semaine 3 : règles et droits par l'API. Semaine 4 : mesurer, former, décider. L'erreur fréquente est de viser trente parcours par l'écran.
:::

:::sol 8.1
Oui, par étapes : lundi, trente tests stables sur les parcours vitaux deviennent bloquants ; le reste alerte. Les vingt tests instables ont chacun un responsable et une date. Un test entre dans la porte après avoir prouvé sa stabilité.
:::

:::sol 9.1
1 800 x 6 = 10 800 pages par heure, soit 3 pages par seconde. 3 x (0,8 + 9,2) = **30 utilisateurs**. On confond souvent commandes par heure et utilisateurs simultanés. Il faut ajouter les visiteurs qui n'achètent pas.
:::

:::sol 10.1
Omar : 200 avec son solde. Sara : 403, sans solde dans la réponse. Visiteur sans jeton : 401. Jeton inconnu : 401. Contrôle aussi `/comptes/C-200/releve` : une même donnée accessible par une autre adresse doit suivre la même règle.
:::

:::sol 11.1
D'abord, expliquer les six échecs : un seul défaut est connu. S'ils ont tous la même cause, **GO sous conditions** : comptabilité prévenue et chaque export contrôlé par une personne nommée ; usage de l'ancien navigateur mesuré, tests joués s'il est notable ; correction datée. Si l'export sert à une déclaration légale proche, l'avis devient NO GO.
:::

:::sol 12.1
Trois idées : comprendre les risques et les incidents ; protéger cinq parcours vitaux ; automatiser le stable et rendre les progrès visibles. Termine par une question sur leur dernier incident. À éviter : « j'installe un outil la première semaine ».
:::

## 14. Glossaire

:::glossaire
Assertion :: vérification écrite dans un test automatique
Canari :: livraison à une petite part des clients avant d'ouvrir à tous
Centile (p95) :: temps sous lequel se trouvent 95 % des réponses
Contrat d'API :: description des adresses, champs, types et statuts promis
Critère de sortie :: condition vérifiable pour arrêter de tester
Défaut échappé :: défaut trouvé en production
Doublure :: faux service qui remplace un vrai pendant un test
Idempotence :: répéter une opération laisse le même état qu'une seule fois
Porte qualité :: seuils vérifiés par une machine, qui bloquent ou autorisent
Régression :: ce qui marchait et ne marche plus après un changement
Retest :: rejouer le test d'un défaut après sa correction
Risque :: problème possible, estimé par sa probabilité et son impact
Smoke test :: contrôle rapide qui dit si une version mérite d'être testée
Test exploratoire :: recherche libre avec un but, une durée et des notes
Test instable :: test qui change de résultat sans changement du code
:::
