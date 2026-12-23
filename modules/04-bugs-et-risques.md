# 4. Rapport de bug et priorisation par les risques
> Décrire un défaut que l'on peut corriger sans te rappeler, et choisir quoi tester quand le temps manque.

=== titre | Rapport de bug et priorisation
Raconter juste, choisir bien
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Tu as trouvé un défaut. Bravo, mais le travail commence à peine. Il faut maintenant le raconter pour qu'il soit corrigé, puis décider s'il passe avant les autres. Ce module t'apprend ces deux gestes, qui sont au cœur du métier.

=== comparaison | Deux tickets pour le même défaut
## Ticket inutile
- Titre : bug paiement !!!
- Ça ne marche pas
- C'est encore cassé
## Ticket utile
- Titre : le virement de 5 000 est refusé
- Étapes et données écrites
- Obtenu, attendu, preuve
@@ Un ticket de bug, c'est une lettre envoyée à quelqu'un qui n'a pas vu ce que tu as vu. Comparons deux lettres.
@@[g] La première ne contient qu'une émotion. Le développeur ne sait ni quoi faire, ni où chercher, ni avec quelles données. Il va te répondre par une question, puis une autre, et une demi-journée est perdue. Le mot encore est même un reproche.
@@[d] La seconde lui permet de reproduire le défaut en deux minutes, tout seul. C'est le vrai critère d'un bon ticket : on peut le corriger sans te rappeler.

=== tableau | L'anatomie d'un bon ticket
| Champ | Exemple |
|---|---|
| Titre | Virement : même clé rejouée, deux débits |
| Contexte | API école, version 1, compte C-100 à 6 000 |
| Étapes | Envoyer deux fois 50 avec la clé K1 |
| Obtenu | V-1 et V-2, solde 5 900 |
| Attendu | V-1 seul, solde 5 950, règle R5 |
| Fréquence | 5 fois sur 5 |
| Impact | Le client paie deux fois |
@@ Voici un ticket complet, sur un défaut de notre API école. Quand le réseau est mauvais, un client peut envoyer deux fois la même demande. Une clé unique doit éviter le double débit.
@@[1,2] Le titre dit où, dans quelle condition, et ce qui se passe. On doit comprendre le problème sans ouvrir le ticket. Le contexte donne la version et la situation de départ.
@@[3] Les étapes sont courtes et numérotables. Retire tout ce qui n'est pas nécessaire pour voir le défaut. Si tu peux le reproduire sans te déconnecter, n'en parle pas.
@@[4,5] Ensuite, le résultat obtenu et le résultat attendu, côte à côte. L'attendu cite sa source, ici la règle cinq. Sans source, ce n'est que ton avis contre celui du développeur.
@@[6,7] Pour finir, la fréquence et l'impact. L'impact s'écrit avec les mots du client : il paie deux fois. Pas avec les mots du code.

=== schema | Réduire un défaut avant de l'écrire
```mermaid
flowchart LR
  A["Symptôme observé"] --> B["Le refaire à l'identique"]
  B --> C["Changer un seul détail"]
  C --> D{"Toujours là ?"}
  D -->|"oui"| E["Ce détail ne compte pas"]
  D -->|"non"| F["Tu tiens la condition"]
  E --> C
```
@@ Comment obtenir des étapes aussi courtes ? En réduisant le défaut. C'est une petite enquête, et c'est l'une des parties les plus amusantes du métier.
@@[A,B] Tu commences par refaire exactement la même chose, pour être certain que le symptôme revient. Si tu changes trois choses à la fois, tu ne sauras jamais laquelle comptait.
@@[C,D,E] Ensuite, tu modifies un seul détail. Un virement de cinq mille est refusé. Et avec un autre compte ? Toujours refusé. Donc le compte ne joue aucun rôle, et tu peux l'oublier.
@@[F] Tu continues avec le montant. À quatre mille neuf cent quatre-vingt-dix-neuf euros et quatre-vingt-dix-neuf centimes, le virement passe. Voilà la condition : seul le maximum exact est refusé. Ton titre est trouvé, et le développeur devine déjà quelle comparaison corriger. Tu n'as pas eu besoin de lire le code.

=== points | Avant de cliquer sur Envoyer
- L'as-tu reproduit une deuxième fois ?
- As-tu cherché un ticket identique ?
- As-tu joint la preuve utile ?
- As-tu caché les données personnelles ?
- N'as-tu décrit qu'un seul défaut ?
@@ Prends une minute pour relire. Cinq questions t'éviteront la plupart des allers et retours.
@@ L'as-tu reproduit ? S'il n'apparaît qu'une fois sur dix, écris-le. Un défaut intermittent reste un défaut, et sa fréquence est un indice.
@@ Existe-t-il déjà ? Un doublon fait perdre du temps à deux personnes. Si le ticket existe, ajoute plutôt ton information à l'intérieur.
@@ La preuve est-elle utile ? Une capture recadrée, une réponse complète de l'API ou quelques lignes de journal valent mieux qu'une vidéo de dix minutes.
@@ Y a-t-il un nom, un numéro de carte, un mot de passe dans ta capture ? Masque-les. Un ticket est lu par beaucoup de monde, parfois hors de l'entreprise.
@@ Un seul défaut par ticket, enfin. Sinon, l'un sera corrigé, l'autre oublié, et personne ne saura si l'on peut fermer.

=== schema | La vie d'un défaut
```mermaid
flowchart LR
  N["Nouveau"] --> A["Accepté"]
  N --> C["Clos"]
  A --> K["Corrigé"]
  K -->|"retest réussi"| C
  K -->|"retest échoué"| A
  A --> D["Différé"]
  D --> A
```
@@ Une fois envoyé, le ticket commence sa vie. Les noms changent selon les outils, mais l'idée reste la même.
@@[N,A,C] Il est d'abord trié. Soit on l'accepte, soit on le ferme, parce que c'est un doublon ou parce que le comportement est en réalité voulu. Une fermeture s'explique toujours par une phrase.
@@[A,K,C] Après la correction, quelqu'un rejoue exactement les mêmes étapes. C'est le retest. S'il réussit, on ferme. S'il échoue, le ticket retourne chez le développeur, avec la nouvelle preuve.
@@[A,D] Parfois, l'équipe décide de corriger plus tard. Ce n'est pas un échec, à condition que la décision soit écrite, avec une raison. Un défaut différé que tout le monde a oublié devient un incident surprise.

=== comparaison | Sévérité et priorité
## Sévérité
- L'effet du défaut
- Proposée par le testeur
- Question : est-ce grave ?
## Priorité
- L'ordre de correction
- Décidée avec le métier
- Question : est-ce urgent ?
@@ Deux mots reviennent sans cesse dans ces discussions : sévérité et priorité.
@@[g] La sévérité mesure la gravité de l'effet. De l'argent perdu, c'est critique. Un texte mal aligné, c'est mineur. Le testeur la propose, en suivant une grille écrite à l'avance, et pas selon son humeur du matin.
@@[d] La priorité dit quand on corrige. Elle dépend du métier, des dates, du nombre de personnes touchées. Elle se décide avec le Product Owner.
@@ Les deux peuvent diverger. Le nom de la banque mal écrit sur la page d'accueil ? Sévérité faible, mais priorité haute, car tout le monde le voit. Un plantage dans un écran utilisé une fois par an, avec une solution de secours ? Sévérité haute, mais priorité plus basse.

=== quiz | Où classer ce défaut ?
Le mot de passe des clients apparaît en clair dans les journaux internes. Personne ne s'en plaint.
A. Sévérité faible, car invisible
B. Sévérité haute et priorité haute
C. Sévérité haute, priorité basse
Réponse : B
@@ À toi de classer. Le mot de passe des clients apparaît en clair dans les journaux internes de l'application. Aucun client ne s'en plaint. Sévérité faible, car c'est invisible ? Sévérité et priorité hautes ? Ou bien sévérité haute, mais priorité basse ?
@@ Réfléchis à ce qui arriverait si ces journaux étaient copiés par une personne mal intentionnée.
@@ C'est la réponse B. L'effet possible est énorme, et chaque jour ajoute de nouveaux mots de passe dans les fichiers. Le silence des clients ne veut pas dire que le risque est faible. Il veut seulement dire que personne ne l'a encore vu. La réponse C oublie que l'exposition continue.

=== schema | Le risque : deux questions
```mermaid
flowchart LR
  P["Probabilité"] --> S["Score du risque"]
  I["Impact"] --> S
  S --> H["Fort : tester à fond"]
  S --> M["Moyen : tester l'essentiel"]
  S --> B["Faible : contrôle rapide"]
```
@@ Nous savons classer les défauts trouvés. Mais comment choisir où chercher, avant de les avoir trouvés ? Grâce au risque. Un risque, c'est un problème possible, qui n'est pas encore arrivé.
@@[P] Première question : quelle est la probabilité que cela casse ? Elle monte quand le code est nouveau, complexe, modifié en urgence, ou quand cette zone a déjà eu beaucoup de défauts.
@@[I] Deuxième question : quel serait l'impact ? On pense à l'argent, à la sécurité des personnes, à la loi, au nombre d'utilisateurs et à l'image de l'entreprise.
@@[S,H,M,B] On donne une note de un à cinq à chacune, puis on multiplie. Un nouveau calcul d'intérêts, noté quatre et cinq, obtient vingt. Un bouton qui change de couleur obtient un ou deux. Le score sert à classer et à discuter, rien de plus. Et on ne le calcule jamais seul : le métier connaît l'impact, les développeurs connaissent la fragilité.

=== tableau | Trente heures, sept sujets
| Lot | Score | Effort |
|---|---|---|
| Paiement, nouveau prestataire | 4 x 5 = 20 | 12 h |
| Connexion, bibliothèque à jour | 3 x 5 = 15 | 6 h |
| Remboursement modifié | 3 x 4 = 12 | 6 h |
| Recherche remplacée | 4 x 3 = 12 | 7 h |
| Export fiscal annuel | 2 x 4 = 8 | 5 h |
| Tableau de bord redessiné | 4 x 2 = 8 | 8 h |
| Pages d'aide | 2 x 1 = 2 | 3 h |
@@ Prenons un cas d'école. Il te reste trente heures de test. Sept sujets t'attendent, et leur total dépasse quarante heures. Que fais-tu ?
@@[1,2] Le paiement arrive en tête : le prestataire est nouveau, et une panne coûterait très cher. Ensuite la connexion. Son code n'a pas changé, mais la bibliothèque qu'elle utilise a été mise à jour. Et si la connexion tombe, tout tombe.
@@[3,4] Le remboursement et la recherche ont le même score, douze. Pour les départager, je regarde l'impact. Le remboursement touche l'argent, il passe donc devant.
@@[5,6,7] En bas du tableau, l'export fiscal, le nouveau tableau de bord et les pages d'aide. Tout ne rentrera pas. Il faut l'assumer, et surtout le dire.

=== terminal | Le script propose, toi tu décides
```console
PS> python outils/prioriser.py cas/risques.csv --heures 30
Lot                                Score  Effort  Décision
Paiement, nouveau prestataire         20     12h  tester
Connexion, bibliothèque à jour        15      6h  tester
Remboursement, code modifié           12      6h  tester
Recherche, moteur remplacé            12      7h  HORS BUDGET : [...]
Export fiscal annuel                   8      5h  tester
Tableau de bord redessiné              8      8h  HORS BUDGET : [...]
Pages d'aide                           2      3h  HORS BUDGET : [...]

Budget 30 h, reste 1 h
```
@@ Dans les travaux pratiques, un petit script fait ce calcul. Voici son vrai résultat, avec les fins de ligne raccourcies.
@@[3-5] Les trois premiers sujets prennent vingt-quatre heures. Jusque-là, tout le monde sera d'accord.
@@[6-7] La recherche demande sept heures, et il n'en reste que six. Le script la saute, et prend l'export fiscal, plus court. C'est un calcul, pas une décision. Toi, tu peux proposer mieux : tester la recherche pendant six heures, sur l'essentiel, et garder l'export pour la semaine suivante s'il n'est pas utilisé avant.
@@[8-9] Les deux derniers restent dehors. Tu l'écris, tu l'expliques, et tu demandes au Product Owner s'il accepte ce risque. Une phrase suffit : avec trente heures, nous ne couvrirons pas le nouveau tableau de bord, le risque est un affichage faux, sans perte d'argent. Un risque annoncé est une décision d'équipe. Un risque caché est une faute.

=== exercice | À toi : réécrire un ticket
- « Le site plante quand je paie. C'est encore cassé !! »
- Réécris ce ticket avec un titre, des étapes, l'obtenu et l'attendu.
- Invente des détails plausibles.
- Propose une sévérité et une priorité.
@@ Voici un ticket reçu un lundi matin, dans un cas inventé. Le site plante quand je paie, c'est encore cassé, avec deux points d'exclamation. Transforme-le en ticket utile. Tu peux inventer les détails qui manquent.
@@ N'oublie pas la source du résultat attendu, et propose une sévérité et une priorité. Mets la vidéo en pause pendant cinq minutes.

=== points | Correction du ticket
- Titre : page blanche après un paiement avec code promo
- Étapes : panier de 40, code promo, payer
- Obtenu : page blanche, commande absente, carte débitée
- Attendu : confirmation affichée, critère 3 de la demande
- Sévérité critique, priorité haute
@@ Voici ma version. Compare-la avec la tienne, ligne par ligne.
@@ Le titre nomme le symptôme et la condition. Ce n'est plus tout le paiement qui plante, c'est le paiement avec un code promo. Le développeur sait déjà où regarder.
@@ Les étapes sont au nombre de trois, avec un montant et un code. Rien de superflu.
@@ Le résultat obtenu décrit des faits observés, y compris celui qui fait le plus mal : la carte est débitée, mais la commande n'existe pas.
@@ Le résultat attendu renvoie à un critère écrit de la demande. La discussion porte alors sur un texte, pas sur des opinions.
@@ Sévérité critique, car le client perd de l'argent. Priorité haute, car cela peut toucher chaque nouvelle commande. Et le mot encore a disparu.

=== points | À retenir
- Un bon ticket se corrige sans te rappeler
- Sévérité : l'effet. Priorité : l'ordre
- Le risque guide le temps de test
- Prochain module : tester une API
@@ Un bon ticket contient des faits, des étapes, l'obtenu et l'attendu. On peut le corriger sans te rappeler.
@@ La sévérité parle de l'effet, la priorité parle de l'ordre. Ne mets pas tout en critique, sinon plus personne ne te lira.
@@ Le risque, c'est la probabilité multipliée par l'impact. Il te dit où passer ton temps, et ce que tu dois faire accepter.
@@ Dans le prochain module, nous ouvrons enfin le moteur. Tu vas comprendre le langage du web, HTTP, et tester une API comme un professionnel.
