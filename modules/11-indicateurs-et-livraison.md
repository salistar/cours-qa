# 11. Indicateurs et décision de livraison
> Choisir quelques indicateurs utiles, éviter les chiffres trompeurs et donner un avis de livraison clair.

=== titre | Indicateurs et décision de livraison
Passer des chiffres à une décision
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Nous sommes jeudi soir. La livraison est prévue demain, et tout le monde se tourne vers toi avec la même question : alors, on peut y aller ? Dans ce module, tu vas apprendre à répondre calmement, avec des faits, quelques chiffres bien choisis, et une recommandation claire.

=== definition | L'indicateur utile
Indicateur
Une mesure suivie dans le temps, qui aide à prendre une décision précise.
Test simple : si ce chiffre double demain, est-ce que nous changeons quelque chose ?
@@ Le tableau de bord d'une voiture montre peu de choses : la vitesse, le carburant, quelques alertes. Il n'affiche pas le nombre de tours de roue depuis ce matin. Ce serait exact, et parfaitement inutile.
@@ Pour chaque indicateur, pose-toi cette question : si le chiffre double demain, est-ce que nous changeons quelque chose ? Si la réponse est non, supprime-le. Un tableau de bord avec cinq mesures lues vaut mieux qu'un écran de trente courbes que tout le monde admire et que personne n'utilise.

=== tableau | Cinq indicateurs qui servent à décider
| Indicateur | Ce qu'il montre | Décision possible |
|---|---|---|
| Défauts échappés | Ce que l'on a raté | Renforcer une zone |
| Risques couverts | Ce que l'on a vérifié | Compléter ou accepter |
| Tests instables | La confiance dans la suite | Réparer d'abord |
| Durée de la chaîne | La vitesse du retour | Paralléliser |
| Tickets rouverts | Les corrections fragiles | Revoir les causes |
@@ Voici ma sélection de départ. Cinq indicateurs, et pour chacun, une décision possible.
@@[1] Les défauts échappés sont ceux que les clients ont trouvés avant nous. Ils font mal, mais ils enseignent beaucoup. S'ils viennent toujours du même endroit, tu sais où renforcer les tests.
@@[2] La couverture des risques dit quelle part des risques importants a été vérifiée. Elle est plus parlante qu'un nombre de tests, car dix tests peuvent vérifier dix fois la même chose. Dire huit risques importants sur dix sont vérifiés, et voici les deux qui manquent, cela ouvre tout de suite une vraie discussion.
@@[3,4] Les tests instables et la durée de la chaîne mesurent la santé de ton outil. Une suite lente ou menteuse ne protège plus personne.
@@[5] Et les tickets rouverts montrent les corrections qui n'ont pas tenu. Un taux élevé invite à parler de la compréhension du besoin, ou des tests unitaires, avec l'équipe de développement.

=== schema | Calculer les défauts échappés
```mermaid
flowchart LR
  A["Avant livraison : 90"] --> T["Total : 100"]
  P["En production : 10"] --> T
  T --> R["Taux : 10 sur 100"]
  R --> Q["Où ? Quelle gravité ?"]
```
@@ Prenons un exemple simple, avec des nombres inventés. Une équipe a trouvé quatre-vingt-dix défauts avant la livraison. Les clients en ont trouvé dix ensuite.
@@[A,P,T,R] Le total est de cent, dont dix échappés. Le taux est donc de dix pour cent. Facile à calculer, facile à montrer.
@@[Q] Mais ne t'arrête pas au nombre. Où sont ces dix défauts ? Sont-ils graves ? Dix fautes d'orthographe ou un seul double paiement, ce n'est pas la même histoire. Et attention à la comparaison : si deux fois plus de clients utilisent la version, ils trouveront davantage de défauts, même si la qualité n'a pas baissé.

=== points | Trois chiffres qui trompent
- Le nombre de tests exécutés
- Le nombre de bugs trouvés par personne
- La couverture de code prise toute seule
@@ Certains chiffres brillent, et ils mènent pourtant dans la mauvaise direction. En voici trois.
@@ Mille tests exécutés, cela impressionne. Mais s'ils vérifient tous la même page, tu n'as presque rien protégé. L'activité n'est pas un résultat.
@@ Compter les bugs par testeur, c'est pire. Chacun va découper un défaut en cinq tickets, ou se battre pour un pixel. Quand une mesure devient un objectif personnel, les gens s'occupent de la mesure, et plus du produit.
@@ La couverture de code indique quelles lignes ont été exécutées par les tests. Elle ne dit pas si le résultat a été vérifié. Un test sans aucune vérification peut couvrir cent pour cent du code. Une couverture basse signale un trou. Une couverture haute ne prouve rien.

=== quiz | La qualité a-t-elle progressé ?
Le taux de défauts échappés passe de 20 % à 10 %. Mais trois fois moins de clients utilisent la version. Que dis-tu ?
A. La qualité a doublé
B. On ne peut pas encore conclure
C. La qualité a baissé
Réponse : B
@@ Un cas d'école. Le taux de défauts échappés passe de vingt à dix pour cent. La direction veut fêter cela. Mais tu remarques que trois fois moins de clients utilisent cette version. La qualité a doublé ? On ne peut pas encore conclure ? Ou elle a baissé ?
@@ Demande-toi qui découvre les défauts en production, et ce qui arrive quand ces personnes sont moins nombreuses.
@@ C'est la réponse B. Moins de clients, c'est moins d'yeux, donc moins de défauts signalés. La baisse vient peut-être de là. Rien ne prouve non plus que la qualité a diminué. Regarde la gravité, compare des périodes semblables, et suis la tendance sur plusieurs versions avant d'ouvrir le champagne.

=== points | Quatre questions avant de livrer
- L'essentiel a-t-il été vérifié, sur la bonne version ?
- Quels défauts restent, avec quel effet ?
- Qu'est-ce qui n'a pas été testé ?
- Sait-on revenir en arrière ?
@@ Revenons à notre jeudi soir. Avant de donner ton avis, réponds à quatre questions. Elles tiennent dans une poche.
@@ L'essentiel a-t-il été vérifié ? Et sur la version exacte qui sera livrée ? Une petite correction ajoutée ce midi change la réponse.
@@ Quels défauts restent ouverts ? Pour chacun, dis l'effet sur le client, et s'il existe une solution de secours. Une liste de numéros de tickets n'aide personne à décider.
@@ Qu'est-ce qui n'a pas été testé ? C'est la question que l'on évite, et la plus importante. Ce que tu caches aujourd'hui te sera reproché demain.
@@ Sait-on revenir en arrière ? Quand le retour prend cinq minutes, on peut accepter un petit risque. Quand il est impossible, par exemple après une transformation des données, on devient beaucoup plus exigeant.

=== schema | Trois réponses possibles
```mermaid
flowchart TD
  C["Critères atteints ?"] -->|"oui"| R["Risques acceptables ?"]
  C -->|"non"| G["Écart grave ?"]
  G -->|"oui"| N["NO GO"]
  G -->|"non"| R
  R -->|"oui"| O["GO"]
  R -->|"avec mesures"| S["GO sous conditions"]
  R -->|"non"| N
```
@@ Beaucoup pensent qu'il n'y a que deux réponses, oui ou non. Il en existe une troisième, et c'est souvent la plus utile.
@@[C,R,O] Si les critères sont atteints et que les risques restants sont acceptables, ton avis est favorable. C'est un go.
@@[C,G,N] Si un critère manque, regarde la gravité. Une faille de sécurité, une perte d'argent ou de données, une obligation légale : l'avis est défavorable. C'est un no go, et tu expliques ce qu'il faut pour en sortir.
@@[R,S] Entre les deux, le go sous conditions. On livre, mais on désactive une fonction, on prévient le support, on surveille un chiffre précis. Chaque condition a un responsable et une date. Sinon, ce n'est pas une condition, c'est un vœu.
@@ Et retiens bien ceci : tu donnes un avis, tu ne portes pas seul la décision. Elle revient à la personne responsable du risque pour l'entreprise. Si elle choisit de livrer malgré ton avis, garde une trace écrite, sans rancune, et aide l'équipe à surveiller.

=== code | Un avis de livraison en une page
```text
AVIS DE LIVRAISON         API Virement, version 1
Avis        NO GO
Pourquoi    1. Un client peut lire le compte d'un autre (D-04)
            2. Une demande rejouée débite deux fois (D-05)
            3. Cible inconnue : argent débité et perdu (D-06)
Vérifié     20 cas joués : 11 réussis, 9 en échec
Non testé   Deux demandes au même instant, écrans mobiles
Pour livrer Corriger les 3 défauts critiques et les 3 majeurs
            Rejouer les 20 cas, sans échec de priorité 1
Prochain point   Demain, 14 h, avec le Product Owner
```
@@ Écrivons l'avis de notre fil rouge, l'API avec ses huit défauts. Il tient sur un écran, et l'avis est tout en haut. Un directeur pressé doit pouvoir s'arrêter à la deuxième ligne.
@@[3-5] Ensuite, les raisons, avec les mots du client. Il peut voir le compte d'un autre, payer deux fois, ou perdre son argent. Personne ne demandera pourquoi la réponse est non.
@@[6-7] Puis les faits : vingt cas joués, onze réussis. Et juste en dessous, ce qui n'a pas été testé. Cette ligne montre ton honnêteté, et elle te protège.
@@[8-10] Pour finir, le chemin vers le oui. Un bon non ouvre toujours une porte. Il dit précisément quoi corriger, quoi rejouer, et quand on en reparle.

=== comparaison | Dire non sans bloquer tout le monde
## Ce qui ferme
- Je bloque la livraison
- C'est votre code qui est mauvais
- Je l'avais dit
## Ce qui ouvre
- Voici le risque pour le client
- Voici deux options et leur délai
- Je recommande la première
@@ Annoncer une mauvaise nouvelle est un art. Les mêmes faits peuvent créer une dispute, ou une décision.
@@[g] À gauche, la phrase installe un combat. Tu deviens le policier, les développeurs se défendent, et le Product Owner cherche comment te contourner.
@@[d] À droite, tu parles du client, et tu proposes. Par exemple : on peut livrer demain sans la fonction d'annulation, ou livrer lundi avec tout. Je recommande la première solution. Tu restes ferme sur le risque, et souple sur les chemins. C'est exactement ce qu'on attend d'une personne qui pilote la qualité.

=== exercice | À toi : donner un avis
- 220 tests prévus, 210 joués, 204 réussis.
- Un défaut majeur : export comptable faux, correction manuelle possible.
- Dix tests non joués : un ancien navigateur.
- Le retour arrière a été essayé.
@@ À toi de décider, sur un cas inventé. Deux cent vingt tests étaient prévus, deux cent dix ont été joués, et deux cent quatre sont réussis. Il reste un défaut majeur : l'export comptable est faux dans un cas particulier, mais on peut le corriger à la main. Dix tests n'ont pas été joués, sur un ancien navigateur. Et le retour en arrière a été essayé avec succès.
@@ Donne ton avis, avec deux ou trois conditions s'il en faut. Mets la vidéo en pause, et écris-le vraiment.

=== points | Correction : un GO sous conditions
- Expliquer les six échecs avant de décider
- Prévenir la comptabilité et contrôler chaque export
- Mesurer l'usage de l'ancien navigateur
- Corriger l'export à une date fixée
@@ Mon avis est favorable, sous conditions. Mais d'abord, il y a un piège dans l'énoncé. L'avais-tu vu ?
@@ Six tests ont échoué, et on ne parle que d'un seul défaut. D'où viennent les autres échecs ? Tant que je ne le sais pas, je ne donne aucun avis. Supposons ici qu'ils ont tous la même cause.
@@ Première condition, la comptabilité est prévenue par écrit, et une personne nommée contrôle chaque export jusqu'à la correction.
@@ Deuxième condition, on regarde combien de clients utilisent encore l'ancien navigateur. S'ils sont très peu, on accepte. S'ils sont nombreux, on joue ces dix tests demain matin.
@@ Et la correction de l'export a une date. Un défaut accepté sans date devient un défaut permanent. Si l'export servait à une déclaration légale la semaine prochaine, mon avis changerait. Le contexte décide, pas le pourcentage.

=== schema | Après la livraison, on apprend
```mermaid
flowchart LR
  I["Incident"] --> L["Limiter l'effet"]
  L --> V["Vérifier le retour"]
  V --> C["Chercher les causes"]
  C --> A["Peu d'actions, datées"]
  A --> T["Tests et règles"]
```
@@ Malgré tout, un incident arrivera un jour. Ce qui compte, c'est la réaction.
@@[I,L,V] D'abord, on limite l'effet : retour en arrière, ou fonction coupée. On ne cherche pas encore la cause. Quand la baignoire déborde, on ferme le robinet avant d'appeler le plombier. Puis tu vérifies que le service est vraiment rétabli.
@@[C] Ensuite, au calme, on cherche les causes, sans désigner de coupable. Demande plusieurs fois pourquoi. Et ajoute la question du QA : pourquoi nos contrôles ne l'ont-ils pas vu ?
@@[A,T] On choisit enfin peu d'actions, chacune avec un nom et une date. Un nouveau test est souvent nécessaire. Il est rarement suffisant. Il faut parfois changer une règle d'équipe, une alerte, ou la manière d'écrire les demandes.

=== points | À retenir
- Un indicateur sert à décider, sinon supprime-le
- Trois avis : GO, GO sous conditions, NO GO
- Dis toujours ce qui n'a pas été testé
- Dernier module : devenir QA Lead
@@ Garde peu d'indicateurs, et relie chacun à une décision. Le reste est du décor.
@@ Tu disposes de trois réponses. Un oui, un oui avec des conditions datées, et un non qui montre le chemin.
@@ Annonce toujours ce qui n'a pas été testé. C'est la base de la confiance entre toi et ceux qui décident.
@@ Tu sais tester, automatiser, mesurer et conseiller. Il reste une dernière marche : emmener une équipe avec toi. Dans le dernier module, nous parlerons du rôle de QA Lead, et de l'entretien qui y mène.
