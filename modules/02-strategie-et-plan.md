# 2. Stratégie et plan de test
> Construire une stratégie courte et un plan d'une page qui aident vraiment à décider.

=== titre | Stratégie et plan de test
Savoir où l'on va avant de courir
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Dans ce deuxième module, nous allons répondre à une question simple en apparence : qu'est-ce qu'on teste, comment, et jusqu'où ? À la fin, tu sauras écrire un plan de test qui tient sur une page, et que les gens lisent.

=== comparaison | Deux documents, deux durées de vie
## Stratégie de test
- L'approche générale
- Valable longtemps
- Pour un produit ou une entreprise
- Quels niveaux, quels outils, quelles règles
## Plan de test
- L'application à un projet
- Valable pour une version
- Périmètre, personnes, dates
- Critères de début et de fin
@@ Commençons par deux mots que l'on mélange souvent : la stratégie et le plan. Pense à une équipe de football.
@@[g] La stratégie, c'est la façon de jouer du club. On défend haut, on forme des jeunes, on joue vite vers l'avant. Elle change rarement. En test, elle dit par exemple que chaque règle de calcul est vérifiée par un test unitaire, et que l'interface graphique reste réservée aux grands parcours.
@@[d] Le plan, c'est la préparation du match de samedi. Quel adversaire, quels joueurs, quelle heure. En test, il parle d'une version précise : ce qu'on couvre, qui s'en occupe, quand, et à quelles conditions on s'arrête.
@@ Une petite équipe peut très bien mettre les deux sur la même page. Ce n'est pas le nombre de documents qui compte, c'est la clarté des choix.

=== schema | De l'objectif à la décision
```mermaid
flowchart LR
  A["Objectifs<br/>métier"] --> B["Analyse<br/>des risques"]
  B --> C["Stratégie"]
  C --> D["Plan"]
  D --> E["Tests"]
  E --> F["Mesures"]
  F --> G["Avis de<br/>livraison"]
  F -->|"ajuster"| B
```
@@ Voici le chemin complet. Il part d'un objectif et il se termine par une décision. Tout ce qui n'aide pas à cette décision est de la décoration.
@@[A,B] On commence par les objectifs du métier. Que veut-on réussir ? Puis on cherche ce qui pourrait l'empêcher : ce sont les risques. Si l'objectif est de permettre des virements en toute confiance, un double débit est un risque majeur. Une couleur un peu pâle, non.
@@[C,D] Les risques guident la stratégie, donc la manière de tester. Le plan transforme cette manière en actions, avec des noms et des dates.
@@[E,F,G] Les tests produisent des mesures, et ces mesures nourrissent un avis de livraison. Remarque la flèche qui remonte vers les risques : quand un test te surprend, tu révises ton analyse. Un plan qui ne change jamais est un plan que personne ne regarde.

=== points | Les questions avant d'écrire
- Pour qui, et pour quel usage ?
- Qu'est-ce qui change dans cette version ?
- Quel serait le pire incident ?
- De quoi dépend-on ?
- Quelle date, et est-elle négociable ?
@@ Avant d'écrire la moindre ligne, va parler aux gens. Cinq questions suffisent pour démarrer.
@@ Pour qui travaille-t-on ? Une application utilisée par dix comptables ne se teste pas comme un site ouvert à tout le pays.
@@ Qu'est-ce qui change ? Les défauts se cachent souvent dans le code récent, et dans ce qui est branché dessus.
@@ Quel serait le pire incident ? Pose cette question au métier, puis tais-toi et écoute. La réponse te donne ta première priorité.
@@ De quoi dépend-on ? Un service de paiement externe, une autre équipe, un serveur partagé. Chaque dépendance peut te bloquer une semaine.
@@ Et enfin, la date. Si elle est fixe, alors c'est le périmètre qui devient négociable. Il faut le dire dès le premier jour, pas la veille de la livraison.

=== tableau | Le plan de test en une page
| Rubrique | Question | Exemple |
|---|---|---|
| Périmètre | Que teste-t-on ? | Création et annulation d'un virement |
| Exclu | Que laisse-t-on ? | L'ancien navigateur |
| Risques | De quoi a-t-on peur ? | Double débit |
| Approche | Comment ? | Règles testées par l'API |
| Moyens | Avec qui, avec quoi ? | 2 testeurs, 1 environnement |
| Critères | Quand s'arrête-t-on ? | Tous les cas critiques réussis |
@@ Voilà la structure que je te propose. Six rubriques, une page. Je l'illustre avec notre API de virements.
@@[1,2] Le périmètre dit ce que l'on teste. La ligne juste en dessous est la plus oubliée : ce que l'on ne teste pas. Écrire que l'ancien navigateur est exclu évite une dispute trois semaines plus tard. Et si quelqu'un n'est pas d'accord, il le dit maintenant.
@@[3,4] Les risques disent de quoi on a peur, l'approche dit comment on y répond. Les deux lignes doivent se correspondre. On craint un double débit ? Alors on rejoue la même demande deux fois et on contrôle le solde.
@@[5,6] Les moyens rassemblent les personnes, les données et l'environnement, c'est-à-dire l'endroit où l'application est installée pour les tests. Enfin, les critères disent quand on peut s'arrêter. Nous y revenons tout de suite.

=== comparaison | Savoir commencer, savoir s'arrêter
## Critères d'entrée
- La version est installée
- Un test rapide a réussi
- Les données sont prêtes
- Les règles sont comprises
## Critères de sortie
- Les cas critiques sont joués
- Aucun défaut bloquant ouvert
- Les risques restants sont écrits
- Quelqu'un les a acceptés
@@ Un critère d'entrée autorise à commencer. Un critère de sortie autorise à s'arrêter. Sans eux, on commence trop tôt, et on ne finit jamais.
@@[g] Avant de tester, je veux une version installée, un test rapide réussi, des données et des règles comprises. Ce test rapide s'appelle un smoke test. Il répond à une seule question : cette version mérite-t-elle qu'on passe la journée dessus ?
@@[d] Pour s'arrêter, je veux que les cas critiques aient été joués, qu'aucun défaut bloquant ne reste ouvert, et surtout que les risques restants soient écrits puis acceptés par une personne qui a le droit de le faire. Ce n'est pas au testeur d'accepter seul un risque pour l'entreprise.
@@ Garde peu de critères. Cinq critères vérifiés à chaque fois valent mieux que vingt lignes dans un document oublié.

=== quiz | Quel critère de sortie est utile ?
Lequel peux-tu vraiment vérifier ?
A. L'application doit être de bonne qualité
B. L'équipe se sent prête
C. Tous les cas de priorité 1 sont joués et réussis
Réponse : C
@@ À toi de choisir. Quel critère de sortie peux-tu vraiment vérifier ? L'application doit être de bonne qualité ? L'équipe se sent prête ? Ou bien, tous les cas de priorité un sont joués et réussis ?
@@ Réfléchis. Imagine deux personnes qui contrôlent le même critère, chacune de leur côté. Trouveraient-elles la même réponse ?
@@ C'est la réponse C. Deux personnes arrivent au même résultat, car il suffit de compter. La réponse A est trop vague : bonne, selon qui ? La réponse B décrit un sentiment. Il est utile d'en parler, mais il ne permet pas de trancher.

=== schema | Choisir où tester
```mermaid
flowchart TD
  Q["Que veut-on vérifier ?"] --> U["Un calcul"]
  Q --> I["Un échange entre services"]
  Q --> P["Un parcours complet"]
  U --> U2["Test unitaire"]
  I --> I2["Test d'API"]
  P --> P2["Test par l'écran"]
```
@@ La stratégie doit aussi dire à quel étage on vérifie chaque chose. La règle est simple : on teste au niveau le plus bas capable de montrer le défaut.
@@[U,U2] Pour un calcul, comme les frais d'un virement, un test unitaire suffit. Il appelle directement un petit morceau de code, et il répond en quelques millisecondes.
@@[I,I2] Pour un échange entre deux programmes, on passe par l'API. On vérifie les refus, les droits et les données, sans ouvrir de navigateur.
@@[P,P2] Et pour un parcours complet, de la connexion jusqu'à la confirmation, on passe par l'écran. C'est le plus proche de l'utilisateur, mais aussi le plus lent et le plus fragile. On en garde donc peu. Nous dessinerons cette pyramide au module sept.

=== points | Estimer sans mentir
- Découper le travail en petites tâches
- Donner trois durées : optimiste, probable, pessimiste
- Annoncer une fourchette, pas un chiffre magique
- Écrire les hypothèses
@@ On va te demander combien de temps il te faut. Voici comment répondre honnêtement.
@@ D'abord, découpe. Comprendre la demande, concevoir les cas, préparer les données, exécuter, vérifier les corrections, rédiger le bilan. On oublie presque toujours les deux dernières tâches.
@@ Ensuite, donne trois durées. Par exemple douze jours si tout va bien, vingt jours en temps normal, quarante si tout se complique. On compte la valeur du milieu quatre fois, on ajoute les deux autres, et on divise le tout par six. Ici, on obtient vingt-deux jours.
@@ Annonce une fourchette autour de ce résultat. Dire entre dix-sept et vingt-sept jours est plus honnête, et plus utile, que d'annoncer vingt-deux jours avec un air sûr de soi.
@@ Enfin, écris tes hypothèses. Ce chiffre suppose un environnement disponible et des règles stables. Si une hypothèse tombe, tout le monde comprend pourquoi la durée bouge.

=== code | Le plan de notre fil rouge
```text
PLAN DE TEST        API Virement, version 1
Objectif    Virer de l'argent sans perte ni doublon
Inclus      Création, lecture, annulation, droits
Exclu       Écrans mobiles (pas encore développés)
Risques     1. Double débit    2. Accès au compte d'un autre
            3. Argent débité, virement échoué
Approche    20 cas par l'API, rejoués à chaque version
            1 heure d'exploration après chaque nouveauté
Moyens      1 testeur, API locale, 4 comptes fictifs
Entrée      L'API répond à la demande de santé
Sortie      Cas de priorité 1 : tous réussis
            Aucun défaut critique ou majeur ouvert
Bilan       Une page, envoyée au Product Owner
```
@@ Regardons un plan complet, celui de notre API. Il tient sur un écran, et tu le retrouveras dans les travaux pratiques.
@@[2-6] L'objectif tient en une phrase. Les trois risques sont écrits avec des mots que le métier comprend. Personne n'a besoin d'être informaticien pour avoir peur d'un double débit.
@@[7-9] L'approche annonce vingt cas rejoués à chaque version, et une heure d'exploration. Explorer, c'est chercher librement, mais avec un but et une durée. Les deux se complètent : les cas protègent ce que l'on connaît, l'exploration découvre ce que l'on n'avait pas prévu.
@@[10-13] Enfin, l'entrée, la sortie et le bilan. Chaque critère se vérifie par oui ou par non. Un script pourrait même le faire à notre place, et c'est exactement ce que nous construirons au module huit.

=== points | Trois erreurs qui tuent un plan
- Recopier un modèle de quarante pages
- L'écrire seul dans son coin
- Ne plus jamais le rouvrir
@@ Avant l'exercice, trois erreurs que je te conseille d'éviter.
@@ Recopier un énorme modèle. Tu passes trois jours à remplir des cases, et le lecteur s'arrête à la page deux.
@@ L'écrire seul. Fais-le relire par un développeur et par le métier. Quinze minutes de discussion révèlent souvent un risque que tu n'avais pas vu.
@@ Et ne plus le rouvrir. Relis-le à chaque changement important. Si le périmètre grandit et que la date ne bouge pas, c'est écrit noir sur blanc, et la discussion devient beaucoup plus calme.

=== exercice | À toi : écrire le périmètre
- Une version ajoute le paiement en plusieurs fois à un site.
- Écris trois éléments à tester.
- Écris deux éléments exclus, avec la raison.
@@ Passons à un exercice, sur un cas d'école. Un site de vente ajoute le paiement en plusieurs fois. Écris trois éléments que tu testes, et deux éléments que tu exclus, avec une raison pour chacun.
@@ Pour les exclusions, ne cherche pas une excuse. Cherche une vraie raison : c'est testé par quelqu'un d'autre, cela ne change pas, ou presque personne ne l'utilise. Mets la vidéo en pause.

=== tableau | Correction : inclus et exclu
| Élément | Choix | Raison |
|---|---|---|
| Calcul des échéances | Inclus | Argent du client |
| Refus par l'organisme | Inclus | Cas fréquent |
| Remboursement partiel | Inclus | Règle complexe |
| Paiement en une fois | Régression courte | Non modifié |
| Système interne de l'organisme | Exclu | Testé par lui |
@@ Voici une correction possible. Tu as peut-être fait d'autres choix. L'important, c'est la raison.
@@[1,2,3] On teste le calcul des échéances, car une erreur d'arrondi touche l'argent du client. On teste le refus par l'organisme de crédit, et le remboursement partiel, où les règles deviennent vite complexes.
@@[4] Le paiement classique n'a pas été modifié, mais il partage du code avec le nouveau. On ne l'exclut pas : on lui réserve une régression courte. La régression, c'est vérifier que ce qui marchait marche encore.
@@[5] Le système interne de l'organisme est exclu, car il le teste lui-même. Nous, nous testons notre échange avec lui, y compris le jour où il ne répond pas.

=== points | À retenir
- La stratégie dure, le plan s'adapte
- Un plan utile tient sur une page
- Le périmètre exclu est aussi important
- Prochain module : cas de test et Gherkin
@@ La stratégie fixe une façon de tester qui dure. Le plan l'applique à une version, avec des personnes et des dates.
@@ Une page suffit, si elle répond aux vraies questions : quoi, pourquoi, comment, avec qui, et jusqu'où.
@@ N'oublie jamais d'écrire ce que tu ne testes pas. C'est cette ligne qui te protège, et qui protège l'équipe des malentendus.
@@ Ton plan est prêt, il faut maintenant le remplir. Dans le prochain module, nous écrirons de bons cas de test, puis des scénarios en langage courant avec Gherkin. À tout de suite.
