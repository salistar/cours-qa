# 7. Stratégie d'automatisation et pyramide des tests
> Décider quoi automatiser, à quel niveau, et garder une suite de tests fiable dans le temps.

=== titre | Stratégie d'automatisation
Automatiser moins, mais mieux
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. L'automatisation est mon métier. J'ai mis en place des tests automatisés avec Cypress et Robot Framework, avec une couverture de quatre-vingt-cinq pour cent sur un ERP, un logiciel de gestion industrielle. Et la première leçon va peut-être te surprendre : il ne faut pas tout automatiser.

=== comparaison | La machine et l'humain
## La machine excelle
- À répéter sans se lasser
- À comparer des valeurs
- À travailler la nuit
## L'humain excelle
- À remarquer l'inattendu
- À juger si c'est agréable
- À poser une question nouvelle
@@ Un test automatique est un excellent soldat, et un très mauvais détective.
@@[g] Il répète cent fois le même contrôle, à trois heures du matin, sans fatigue. Il voit la différence entre un euro cinquante et un euro cinquante et un. Mais il ne regarde que ce qu'on lui a demandé de regarder.
@@[d] Un humain remarque que le bouton a disparu, que la page saute, que la phrase est vexante. Personne ne l'avait écrit dans un test. C'est pour cela que l'exploration à la main reste indispensable, même avec mille tests automatiques.
@@ L'automatisation ne remplace donc pas le testeur. Elle lui rend ses journées, pour qu'il fasse ce que la machine ne sait pas faire.

=== tableau | Automatiser ou non ?
| Situation | Choix | Raison |
|---|---|---|
| Calcul de frais | Oui, en unitaire | Stable et précis |
| Droits d'accès | Oui, par l'API | Risque élevé, répété |
| Achat complet | Oui, par l'écran | Parcours vital |
| Écran refait chaque semaine | Pas encore | Trop mouvant |
| Migration faite une fois | Script de contrôle | Pas de répétition |
| Confort de lecture | Non | Jugement humain |
@@ Quatre questions pour choisir. Est-ce répété souvent ? Est-ce stable ? Est-ce important ? Et une machine peut-elle vérifier le résultat ? Appliquons-les à six situations.
@@[1,2] Un calcul de frais coche toutes les cases, et il se teste au plus près du code. Les droits d'accès aussi, mais par l'API, car c'est elle qui refuse ou qui accepte.
@@[3] L'achat complet mérite un test par l'écran. Il est lent, mais si ce parcours tombe, l'entreprise ne vend plus rien.
@@[4,5] Un écran refait chaque semaine ? Attends qu'il se calme, sinon tu réécriras le test en permanence. Une migration de données qui n'a lieu qu'une fois ? Un petit script de contrôle suffit, sans construire toute une suite.
@@[6] Et le confort de lecture ? Demande à des humains. Aucune assertion ne te dira qu'une page est désagréable.

=== schema | La pyramide des tests
```mermaid
flowchart TD
  E["Écran : quelques parcours vitaux"]
  A["API : règles, droits, contrats"]
  U["Unitaires : calculs, très nombreux"]
  E --- A
  A --- U
```
@@ Voici le schéma le plus célèbre du métier. On l'appelle la pyramide des tests, car la base est large et le sommet est étroit.
@@[U] En bas, les tests unitaires. Ils vérifient un petit morceau de code, tout seul. Ils sont très rapides, et quand l'un d'eux échoue, on sait exactement où regarder. On en veut beaucoup.
@@[A] Au milieu, les tests d'API et d'intégration. Ils vérifient que les morceaux se parlent correctement. C'est mon étage préféré pour un QA : proche des règles du métier, sans la fragilité de l'écran.
@@[E] Au sommet, les tests par l'écran. Ils voient tout, comme un vrai utilisateur, mais ils sont lents et sensibles. Quelques parcours vitaux suffisent.
@@ Certaines équipes construisent la pyramide à l'envers, avec presque tout sur l'écran. On appelle cela le cornet de glace. Il fond vite : la suite dure des heures, elle casse sans arrêt, et tout le monde finit par l'ignorer. Et ne cherche pas de pourcentages magiques : la bonne forme dépend de ton application.

=== schema | Descendre un test d'un étage
```mermaid
flowchart LR
  Q["8 tests de frais par l'écran"] --> U["7 cas en unitaire"]
  Q --> E["1 seul parcours par l'écran"]
  U --> V["Retour en secondes"]
  E --> P["Preuve que tout est relié"]
```
@@ Comment réparer une pyramide à l'envers ? On fait descendre les tests, un par un. Prends huit tests qui vérifient les frais, tous par l'écran.
@@[Q] Chacun ouvre un navigateur, se connecte, remplit un formulaire, et tout cela pour contrôler une multiplication. C'est comme prendre l'avion pour traverser la rue.
@@[U,V] On déplace sept cas vers le calcul lui-même. Les frontières, le profil premium, les arrondis. Ils répondent en quelques secondes au lieu de quelques minutes.
@@[E,P] Et on garde un seul parcours à l'écran. Il ne vérifie plus le calcul. Il vérifie que le bon résultat arrive bien jusqu'aux yeux du client.

=== code | Un test unitaire des frais
```python
CAS = [
    ("sara", "1000.00", "0.00"),   # à la frontière
    ("sara", "1000.01", "1.50"),   # juste au-dessus
    ("lina", "1000.01", "0.00"),   # cliente premium
]


class TestFrais(unittest.TestCase):
    def test_frais(self):
        for client, montant, attendu in CAS:
            with self.subTest(client=client, montant=montant):
                frais = calculer_frais(client, Decimal(montant))
                self.assertEqual(frais, Decimal(attendu))
```
@@ Voici à quoi ressemblent ces cas une fois descendus. C'est un vrai test de notre fil rouge, en Python. J'ai seulement coupé les lignes d'importation.
@@[1-5] Le tableau contient les trois cas utiles : mille pile, un centime de plus, puis le même montant pour une cliente premium. Pour ajouter un cas, tu ajoutes une ligne. Pas besoin de recopier du code.
@@[8-13] La boucle appelle directement la fonction de calcul, sans réseau et sans navigateur. Chaque ligne devient un petit test, avec son propre message.

=== terminal | Il trouve le défaut tout de suite
```console
PS> python -m unittest tests.test_frais
FAIL: test_frais [...] (client='sara', montant='1000.00')
AssertionError: Decimal('1.50') != Decimal('0.00')
Ran 1 test in 0.001s
FAILED (failures=1)
```
@@ Voici les lignes importantes de sa sortie réelle.
@@[2-3] L'échec nomme le client et le montant. À mille pile, les frais valent un euro cinquante au lieu de zéro. Le développeur a écrit supérieur ou égal, à la place de supérieur.
@@[4-5] Et tout cela en une milliseconde environ. Le même défaut, cherché par l'écran, aurait demandé un navigateur, une connexion, un formulaire, et plusieurs secondes. Voilà ce que veut dire tester au bon étage.

=== tableau | Cela vaut-il le coût ?
| Poste | Heures |
|---|---|
| Régression manuelle | 48 par mois |
| Construction des tests | 240, une fois |
| Maintenance et analyse | 14 par mois |
| Partie restée manuelle | 8 par mois |
| Gain net | 26 par mois |
@@ Automatiser coûte de l'argent. Une direction te demandera quand elle le récupère. Voici un exemple de calcul, avec des nombres inventés.
@@[1,2] L'équipe passe quarante-huit heures par mois à rejouer les mêmes tests à la main. Construire l'automatisation demande deux cent quarante heures, une seule fois.
@@[3,4] Ensuite, il faut quatorze heures par mois pour entretenir les tests et lire les résultats. Et huit heures restent manuelles. Beaucoup de projets oublient ces deux lignes, et c'est là que les promesses s'effondrent.
@@[5] Le gain réel est donc de vingt-six heures par mois. Deux cent quarante divisé par vingt-six : on devient gagnant après un peu plus de neuf mois. Est-ce un bon investissement ? Oui, si le produit vit plusieurs années. Non, s'il disparaît dans six mois.

=== schema | Une suite rangée en couches
```mermaid
flowchart TD
  T["Tests : l'intention"] --> P["Pages et actions"]
  T --> D["Données créées par l'API"]
  P --> O["Outil : Cypress, Playwright..."]
  O --> S["Application"]
  D --> S
```
@@ Une suite de tests, c'est du code. Et du code en désordre devient vite impossible à maintenir. Voici un rangement simple, qui marche avec tous les outils.
@@[T] En haut, le test exprime une intention, avec les mots du métier : Sara fait un virement, et elle voit la confirmation. Aucun détail technique ici.
@@[P,O] En dessous, les pages et les actions savent où cliquer. Si un bouton change de nom, tu corriges un seul fichier, et cinquante tests repartent.
@@[D,S] Sur le côté, les données. On les crée par l'API, pas en remplissant dix formulaires. Le test gagne du temps, et il ne casse pas à cause d'un écran qui n'est même pas son sujet.

=== definition | Le test instable
Test instable
Un test qui réussit puis échoue, alors que ni le code ni le test n'ont changé.
On dit aussi « flaky ». Causes fréquentes : attente fixe, donnée partagée, ordre des tests.
@@ Il existe un ennemi qui détruit les suites de tests de l'intérieur. C'est le test instable, que l'on appelle aussi flaky. Il passe, il échoue, il repasse, sans que personne n'ait rien modifié.
@@ Est-ce si grave ? Prends deux cents tests, et suppose que chacun échoue par hasard une fois sur cent. La chance d'avoir une suite entièrement verte tombe à treize pour cent. Presque chaque matin, il y a du rouge pour rien. Au bout d'un mois, l'équipe ne regarde plus, et le jour d'un vrai défaut, personne ne le voit.

=== comparaison | Attendre une durée ou un événement
## Fragile
- Attendre 3 secondes, toujours
- Trop court les jours lents
- Trop long tous les autres jours
## Solide
- Attendre que le total s'affiche
- S'adapte à la vitesse réelle
- Échoue avec un message clair
@@ La cause la plus fréquente, c'est l'attente fixe. Tu veux vérifier un total, mais la page met un peu de temps à le calculer.
@@[g] La mauvaise idée, c'est de dire au test : dors trois secondes. Un jour, le serveur est lent, il en faut quatre, et le test échoue. Tous les autres jours, tu perds deux secondes et demie, multipliées par des centaines de tests.
@@[d] La bonne idée, c'est d'attendre un événement : le total est affiché, la réponse est arrivée. Dès que c'est vrai, on continue. Si cela n'arrive jamais, le test échoue en expliquant ce qu'il attendait. Les outils récents, comme Cypress et Playwright, attendent ainsi par défaut.

=== quiz | Le test rouge une fois sur dix
Un test échoue une fois sur dix, sans changement. Que fais-tu ?
A. Je le relance jusqu'au vert et j'oublie
B. Je le supprime tout de suite
C. Je l'isole, je cherche la cause, avec une date limite
Réponse : C
@@ Voici un cas concret. Un test échoue une fois sur dix, sans aucun changement. Tu le relances jusqu'à ce qu'il passe ? Tu le supprimes tout de suite ? Ou tu l'isoles, le temps de chercher la cause, avec une date limite ?
@@ Avant de répondre, demande-toi ce qu'un échec intermittent peut révéler sur le produit lui-même.
@@ C'est la réponse C. L'échec cache peut-être un vrai défaut, par exemple deux actions qui se croisent une fois sur dix. Relancer en boucle masque ce signal, donc la réponse A est dangereuse. Supprimer sans comprendre retire une protection. Et la date limite compte : une mise à l'écart sans date devient un cimetière de tests.

=== exercice | À toi : le premier mois
- Cas d'école : un site de vente, aucun test automatique.
- La régression manuelle dure trois jours.
- Tu as un mois et un automaticien.
- Que construis-tu, et dans quel ordre ?
@@ À toi de décider. Un site de vente n'a aucun test automatique. Avant chaque livraison, deux personnes rejouent tout à la main pendant trois jours. Tu disposes d'un mois et d'un automaticien. Que construis-tu, et dans quel ordre ?
@@ Souviens-toi des risques, de la pyramide, et de la confiance qu'il faut gagner. Mets la vidéo en pause.

=== points | Correction : un mois, quatre étapes
- Semaine 1 : lister les parcours vitaux, vérifier les données
- Semaine 2 : trois parcours stables, lancés à chaque version
- Semaine 3 : les règles et les droits par l'API
- Semaine 4 : mesurer, former, décider de la suite
@@ Voici mon plan. Il n'est pas le seul possible, mais chaque semaine produit quelque chose de visible.
@@ La première semaine, on n'écrit presque pas de test. On choisit les parcours qui rapportent de l'argent, et on vérifie que l'on sait créer des données propres.
@@ La deuxième semaine, on automatise trois parcours : se connecter, acheter, annuler. Pas dix. Et on les branche tout de suite pour qu'ils tournent à chaque version. Un test qui dort sur un ordinateur ne protège personne.
@@ La troisième semaine, on descend d'un étage. Les règles de prix, les droits, les refus passent par l'API. On en écrit beaucoup plus, beaucoup plus vite.
@@ La quatrième semaine, on mesure le temps gagné et le nombre d'échecs inutiles. On montre à toute l'équipe comment lire un échec. La régression manuelle ne disparaît pas encore, mais elle raccourcit, et tu peux le prouver.

=== points | À retenir
- Automatise ce qui est répété, stable et risqué
- Teste au niveau le plus bas possible
- Un test instable se répare vite
- Prochain module : la CI/CD
@@ On automatise ce qui est répété, stable, important, et vérifiable par une machine. Le reste mérite un humain curieux.
@@ Une règle se teste au niveau le plus bas capable de montrer le défaut. L'écran est réservé aux grands parcours.
@@ Un test instable est un problème urgent, car il abîme la confiance dans tous les autres.
@@ Tes tests existent. Mais qui les lance, et quand ? Dans le prochain module, nous les plaçons dans une chaîne automatique, avec une porte qui sait dire non.
