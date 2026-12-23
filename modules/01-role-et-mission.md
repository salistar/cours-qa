# 1. Le rôle et la mission du QA
> Savoir expliquer ce que fait un QA, à quel moment il agit et ce qu'il apporte à l'équipe.

=== titre | Le rôle et la mission du QA
Du test au pilotage de la qualité
@@ Bienvenue dans ce cours sur le métier de QA. QA veut dire assurance qualité. En douze modules, tu vas partir de zéro et aller jusqu'au pilotage : préparer une stratégie, écrire des tests, trouver des défauts, automatiser, puis aider une équipe à décider si elle peut livrer.

=== auteur | Ton formateur
@@ Je suis Idriss Kriouile, ingénieur QA senior, spécialisé en automatisation des tests et en qualité dans la CI/CD. Je suis aujourd'hui Tech Lead Automation et QA chez ALTEN.
@@ J'ai plus de huit ans d'expérience, dans la banque, la monétique, l'ERP industriel et le retail. J'ai encadré huit ingénieurs et formé plus de vingt collègues, et ce cours suit le même chemin : du premier cas de test jusqu'au pilotage d'une équipe.

=== points | Ce que tu sauras faire après ce module
- Distinguer QA, contrôle qualité et test
- Situer ton action à chaque étape d'un projet
- Répondre à la question : à quoi sert un QA ?
- Lancer le mini-projet qui sert de fil rouge
@@ Commençons par ce premier module. Il pose les bases du métier, et il contient déjà une vraie recherche de défaut.
@@ D'abord, trois mots que l'on confond tout le temps : assurance qualité, contrôle qualité, et test. Ils ne désignent pas la même action, et un recruteur te demandera presque sûrement la différence.
@@ Ensuite, nous placerons le QA sur la ligne du temps d'un projet. Tu verras qu'il commence à travailler bien avant que l'application existe.
@@ Tu sauras aussi répondre, en deux phrases simples, à une personne qui te demande à quoi tu sers. C'est plus difficile qu'il n'y paraît.
@@ Enfin, tu découvriras notre fil rouge : une petite API de virements bancaires, avec des défauts placés exprès. Elle tourne sur ton ordinateur, et tu vas l'utiliser pendant tout le cours.

=== comparaison | Prévenir ou contrôler
## Assurance qualité
- Agit sur la façon de travailler
- Cherche à éviter le défaut
- Exemple : relire une exigence avant le code
## Contrôle qualité
- Agit sur le produit
- Cherche à trouver le défaut
- Exemple : jouer les tests de régression
@@ Imagine une cuisine de restaurant. Il y a deux façons de protéger le client.
@@[g] La première, c'est d'organiser le travail : des recettes claires, un frigo à la bonne température, des mains lavées. On agit avant, pour que le problème n'arrive pas. C'est l'assurance qualité. Dans un projet, cela donne des exigences relues, des règles d'équipe et des formations.
@@[d] La seconde, c'est de goûter le plat avant de le servir. On agit sur le produit fini, pour trouver un problème déjà présent. C'est le contrôle qualité. Le test en fait partie, avec les relectures de code ou les mesures de temps de réponse.
@@ Un bon professionnel fait les deux. Si tu ne fais que goûter, tu renverras toujours les mêmes plats en cuisine. Chaque défaut trouvé doit donc te faire poser une question : comment éviter qu'il revienne ?

=== quiz | Prévention ou contrôle ?
L'équipe décide qu'aucun code ne sera fusionné sans test. De quoi s'agit-il ?
A. D'un contrôle du produit
B. D'une action d'assurance qualité
C. D'un test de régression
Réponse : B
@@ Petite vérification. Une équipe décide qu'aucun code ne sera fusionné sans test. Est-ce un contrôle du produit, une action d'assurance qualité, ou un test de régression ?
@@ Prends quelques secondes. Demande-toi si cette règle agit sur le produit ou sur la façon de travailler.
@@ C'est la réponse B, une action d'assurance qualité. La règle change la façon de travailler. Elle ne contrôle encore aucun produit, donc la réponse A est fausse. Et un test de régression, c'est l'exécution d'un test précis, pas une règle d'équipe.

=== definition | Vérifier et valider
Vérifier et valider
Vérifier : le produit respecte ce qui était écrit. Valider : le produit répond au vrai besoin.
Un virement conforme, mais en huit écrans incompréhensibles, est vérifié et pourtant inutile.
@@ Voici un autre couple de mots important. Vérifier, c'est comparer le produit à ce qui était écrit. Le document demande un plafond de cinq mille euros, je contrôle que le plafond est bien là.
@@ Valider, c'est se demander si le produit rend service. Imagine un virement parfaitement conforme, mais étalé sur huit écrans incompréhensibles. Il est vérifié, et personne ne veut l'utiliser. Le QA pose toujours les deux questions : est-ce conforme, et est-ce utile ?

=== schema | Le QA agit à chaque étape
```mermaid
flowchart LR
  A["Idée"] --> B["Exigence"]
  B --> C["Code"]
  C --> D["Test"]
  D --> E["Livraison"]
  E --> F["Production"]
  F -->|"retours"| A
```
@@ Beaucoup de gens placent le QA juste avant la livraison. Regarde ce circuit : en réalité, il a quelque chose à faire à chaque case.
@@[A,B] Au début, il pose des questions. Que se passe-t-il si le solde est insuffisant ? Qui a le droit d'annuler ? Une question posée ici coûte une conversation. La même question posée en production coûte une correction, une nouvelle livraison et des clients mécontents.
@@[C,D] Pendant le développement, il prépare les cas de test et les données, il aide les développeurs à rendre l'application testable, puis il exécute et il analyse. Il ne reste pas assis à attendre une version terminée.
@@[E,F] À la livraison, il donne un avis argumenté. Après, il regarde ce qui se passe pour de vrai : les incidents, les messages d'erreur, les demandes au support. Ces retours nourrissent la version suivante, et la boucle recommence.

=== tableau | Une journée type d'un QA
| Moment | Action | Résultat |
|---|---|---|
| Matin | Lire les résultats de la nuit | Échecs triés |
| Mêlée | Signaler risques et blocages | Aide demandée tôt |
| Midi | Relire une demande future | Questions posées |
| Après-midi | Tester une fonction finie | Défauts décrits |
| Fin de journée | Mettre à jour le suivi | Équipe informée |
@@ À quoi ressemble une journée ? Elle change selon les entreprises, mais voici un exemple réaliste, pour une équipe agile, c'est-à-dire une équipe qui livre par petites étapes.
@@[1] Le matin, on lit les résultats des tests lancés pendant la nuit. On ne se contente pas de compter le rouge. On trie : vrai défaut, test fragile, ou environnement en panne.
@@[2,3] Pendant la courte réunion quotidienne, on signale un risque ou un blocage. Ensuite, on relit une demande qui sera développée la semaine prochaine, et on pose les questions qui manquent.
@@[4,5] L'après-midi, on teste une fonction terminée et on décrit les défauts. Enfin, on met à jour le suivi. Cette dernière action paraît banale, mais un résultat que personne ne connaît ne sert à rien.

=== tableau | Qui fait quoi dans l'équipe
| Rôle | Sa question | Ce que le QA lui apporte |
|---|---|---|
| Product Owner | Quel besoin servir ? | Des exemples et des cas de refus |
| Développeur | Comment le construire ? | Un retour rapide et précis |
| Exploitation | Est-ce que ça tient ? | Des contrôles après livraison |
| QA | Que peut-il mal se passer ? | Une vue claire des risques |
@@ Tu ne travailleras jamais seul. Regardons qui t'entoure, et ce que chacun attend de toi.
@@[1] Le Product Owner, ou responsable du produit, décide de ce que l'on construit. Tu l'aides en demandant des exemples chiffrés, et en évoquant les cas de refus auxquels il n'a pas pensé.
@@[2,3] Le développeur attend un retour rapide et précis, pendant qu'il a encore son code en tête. L'équipe d'exploitation, qui fait tourner le service, attend des contrôles simples pour vérifier que tout va bien après une livraison.
@@[4] Et toi, tu poses la question que les autres oublient quand ils sont pressés : que peut-il mal se passer ? Attention, tu n'es pas le seul responsable de la qualité. C'est toute l'équipe qui la construit. Ton rôle est de la rendre visible, et de la rendre possible.

=== points | Les qualités qui font la différence
- La curiosité : et si je fais l'inverse ?
- La précision : des faits, pas des impressions
- Le sens du risque : l'important d'abord
- La diplomatie : critiquer le produit, pas la personne
@@ La technique s'apprend. Quatre qualités humaines feront pourtant la différence dans ta carrière.
@@ La curiosité, d'abord. Un bon testeur se demande sans cesse ce qui arrive s'il fait autrement : s'il clique deux fois, s'il laisse le champ vide, s'il revient en arrière au milieu du paiement.
@@ La précision, ensuite. Dire que ça ne marche pas n'aide personne. Dire que le virement de cinq mille euros est refusé alors que la règle l'accepte, voilà une information utile.
@@ Le sens du risque vient en troisième. Tu n'auras jamais le temps de tout tester. Il faudra choisir, et savoir expliquer ton choix.
@@ Et enfin, la diplomatie. Tu annonces souvent de mauvaises nouvelles. L'adversaire, c'est le défaut, jamais le développeur. Une équipe qui te fait confiance te parlera de ses doutes, et ces doutes sont une mine d'or.

=== schema | Notre fil rouge : l'API Virement
```mermaid
flowchart LR
  T["Toi"] -->|"requête"| O["Outil appel.py"]
  O --> A["API Virement"]
  A --> R["8 règles"]
  A --> D["4 comptes fictifs"]
  A -->|"réponse"| O
```
@@ Passons à la pratique avec notre fil rouge. Une API, c'est une interface de programmation : une porte par laquelle un programme parle à un autre programme, sans écran. Je t'expliquerai tout cela en détail au module cinq.
@@[T,O] De ton côté, tu utilises un petit outil fourni. Il envoie une demande, et il affiche la réponse. Tu n'as rien à installer, à part le langage Python.
@@[A,R,D] De l'autre côté, l'API gère quatre comptes fictifs et suit huit règles écrites dans un contrat d'une page. Par exemple, un virement est accepté de un à cinq mille euros inclus. J'y ai placé huit défauts. Ton travail sera de les trouver tous.

=== terminal | Un premier défaut, pour de vrai
```console
PS> python outils/appel.py GET /comptes/C-100 sara
Statut : 200
{
  "compte": "C-100",
  "solde": 6000.0
}
PS> python outils/appel.py GET /comptes/C-200 sara
Statut : 200
{
  "compte": "C-200",
  "solde": 300.0
}
```
@@ Voici un vrai échange avec cette API. Seule la durée a été retirée de l'affichage. Le nom Sara indique qui est connecté.
@@[1-6] Première demande : Sara veut lire le compte cent. Il lui appartient. L'API répond avec le statut deux cents, qui veut dire que tout va bien, et un solde de six mille. Rien à signaler.
@@[7-12] Deuxième demande : Sara lit maintenant le compte deux cents. Encore un statut deux cents, encore un solde. Sauf que ce compte est celui d'Omar. Sara voit donc l'argent d'une autre personne.
@@ Aucun message d'erreur, aucun plantage, et pourtant c'est un défaut très grave. Voilà pourquoi le métier ne consiste pas à regarder si ça marche. Il consiste à comparer ce qui se passe avec ce qui devrait se passer.

=== exercice | À toi : ta phrase de présentation
- Un ami te demande : « QA, ça sert à quoi ? »
- Réponds en deux phrases, sans aucun mot technique.
- Ajoute un exemple tiré d'une application que tu utilises.
@@ Un exercice court, mais très utile en entretien. Un ami te demande à quoi sert un QA. Réponds en deux phrases, sans jargon, puis donne un exemple tiré d'une application que tu utilises chaque jour.
@@ Mets la vidéo en pause, écris ta réponse, et lis-la à voix haute. Je te donne ma version juste après.

=== points | Une réponse possible
- J'aide l'équipe à éviter les mauvaises surprises
- Je vérifie ce qui compte le plus pour les gens
- Je dis clairement ce qui reste risqué
@@ Voici une réponse possible. J'aide une équipe à éviter les mauvaises surprises, dès le moment où elle imagine son produit.
@@ Je vérifie ce qui compte le plus pour les utilisateurs. Dans une application de transport, par exemple, je m'intéresse d'abord à l'achat du billet, et seulement ensuite à la couleur du menu.
@@ Et je dis clairement ce qui reste risqué. Remarque ce que je ne dis pas : je ne promets jamais zéro défaut. Un test montre qu'un défaut existe. Il ne prouve jamais qu'il n'en reste aucun.

=== points | À retenir
- L'assurance qualité prévient, le contrôle trouve
- Le QA agit de l'idée jusqu'à la production
- Tester, c'est comparer l'obtenu et l'attendu
- Prochain module : stratégie et plan de test
@@ Résumons ce premier module. L'assurance qualité agit sur la façon de travailler, le contrôle agit sur le produit. Tu as besoin des deux.
@@ Le QA intervient de l'idée jusqu'à la production. Plus il pose ses questions tôt, moins elles coûtent cher.
@@ Tester, c'est comparer un résultat obtenu avec un résultat attendu. Sans résultat attendu, tu regardes, mais tu ne testes pas.
@@ Dans le prochain module, nous répondrons à une question que tout chef de projet te posera : qu'est-ce qu'on teste, comment, et avec quels moyens ? C'est le rôle de la stratégie et du plan de test. À tout de suite.
