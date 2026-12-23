# 12. Devenir QA Lead : équipe, communication, entretien
> Organiser une équipe, faire grandir les personnes, communiquer avec clarté et réussir un entretien.

=== titre | Devenir QA Lead
Une équipe, une voix, un entretien
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Voici le dernier module de ce cours. J'ai encadré huit ingénieurs et formé plus de vingt collègues. Ce passage de la technique à l'équipe demande de nouveaux réflexes. Nous allons les voir ensemble, puis nous préparerons ton entretien.

=== comparaison | Ce qui change quand tu deviens Lead
## Avant
- Je trouve des défauts
- Je termine mes tâches
- Je connais mon outil
## Après
- L'équipe trouve les bons défauts
- Les autres peuvent avancer
- Je choisis et j'explique
@@ Devenir Lead, ce n'est pas être le meilleur testeur avec un titre en plus. Le travail change de nature.
@@[g] Avant, ta réussite dépend de toi. Tu trouves des défauts, tu finis tes tâches, tu maîtrises ton outil. C'est confortable, car tu vois ton résultat chaque soir.
@@[d] Après, ta réussite passe par les autres. Si tu fais tout toi-même parce que cela va plus vite, l'équipe ne grandit pas, et tu deviens le goulot d'étranglement. Oui, le même que dans le module sur la performance. Ta nouvelle question du matin devient : qui est bloqué, et comment puis-je l'aider ?

=== schema | Les quatre terrains du QA Lead
```mermaid
flowchart TD
  L["QA Lead"] --> S["Stratégie et risques"]
  L --> E["Équipe et compétences"]
  L --> M["Moyens : outils, environnements"]
  L --> D["Avis de livraison"]
```
@@ Tu vas jouer sur quatre terrains en même temps. Tu en connais déjà trois.
@@[S,D] La stratégie et les risques, tu les as vus aux modules deux et quatre. L'avis de livraison, au module onze. C'est le début et la fin de ton travail.
@@[M] Les moyens, ce sont les outils, les environnements, les données et le budget. Tu ne les construis plus toujours toi-même, mais tu t'assures que l'équipe les possède.
@@[E] Et l'équipe. C'est le terrain le plus nouveau, celui où l'on fait le plus d'erreurs au début. Commençons par lui.

=== tableau | Voir les compétences d'un coup d'œil
| Personne | API | Écran | Performance |
|---|---|---|---|
| Amine | 3 | 1 | 0 |
| Bianca | 1 | 3 | 0 |
| Carla | 2 | 2 | 0 |
| David | 0 | 1 | 3 |
@@ Prenons une équipe fictive de quatre personnes. On note chaque compétence de zéro, je ne connais pas, à trois, je peux former les autres. Fais remplir ce tableau par les personnes elles-mêmes, puis discutez-en.
@@[4] Regarde la dernière ligne et la dernière colonne. David est le seul à connaître la performance. S'il tombe malade la semaine du grand tir, tu n'as aucun plan de secours. C'est un vrai risque de projet.
@@[1,3] Amine peut former Carla sur l'API, elle a déjà de bonnes bases. En deux mois, ils seront deux à maîtriser ce sujet.
@@ Et pour la performance, on crée un binôme avec David, sur une vraie tâche. Demande aussi qui en a envie. Ce tableau ne sert pas à noter les gens. Il sert à voir les dépendances et à construire un plan.

=== points | Faire grandir une personne
- Partir de son niveau réel sur cette tâche
- Montrer, faire ensemble, laisser faire
- Donner un retour vite, en privé, sur des faits
- Confier un vrai domaine, pas des miettes
@@ Comment aide-t-on quelqu'un à progresser ? Quatre idées, simples à dire, et plus longues à appliquer.
@@ Pars de son niveau sur la tâche précise. Une même personne peut être experte sur les API et débutante en performance. Elle a besoin d'autonomie dans un cas, et d'un guide dans l'autre.
@@ Montre une fois. Faites-le ensemble la deuxième. Laisse-la faire la troisième, et reste disponible. Beaucoup de responsables sautent directement de la première à la dernière étape.
@@ Donne ton retour rapidement. Voici un fait, voici son effet, voici ce que je te propose. Les critiques se font en privé. Les réussites peuvent se dire devant tout le monde, si la personne aime cela.
@@ Et confie un domaine entier, par exemple tout le paiement. On grandit en prenant des décisions, pas en exécutant une liste écrite par quelqu'un d'autre.

=== schema | Quand deux personnes ne s'entendent plus
```mermaid
flowchart LR
  E["Écouter chacun"] --> F["Revenir aux faits"]
  F --> O["Objectif commun"]
  O --> A["Accord écrit"]
  A --> R["Revoir à 2 semaines"]
  E -->|"fait grave"| H["Ressources humaines"]
```
@@ Tôt ou tard, un conflit apparaîtra. Un silence en réunion, des messages secs, deux personnes qui s'évitent. N'attends pas que cela passe tout seul.
@@[E,F] Écoute d'abord chacun séparément, sans juger. Puis réunis-les autour des faits. Non pas il est désagréable, mais la relecture a attendu quatre jours.
@@[O,A,R] Rappelle ce que les deux veulent obtenir. Cherche un accord que l'on peut observer, par exemple une relecture en moins d'une journée. Écris-le, et prends rendez-vous dans deux semaines pour vérifier.
@@[H] Il existe une exception. Si tu découvres un fait grave, comme du harcèlement ou de la discrimination, ce n'est plus une simple dispute. Tu alertes les ressources humaines immédiatement. Tu n'improvises pas une médiation.

=== tableau | Le même problème, trois messages
| Interlocuteur | Ce qui l'intéresse | Ton message |
|---|---|---|
| Développeur | Reproduire | Même clé, deux débits, voici les étapes |
| Product Owner | L'effet client | Un client peut payer deux fois |
| Direction | Coût, délai, image | Deux jours de retard évitent des remboursements |
@@ La communication est ton deuxième métier. Reprenons le double débit de notre API, et racontons-le à trois personnes.
@@[1] Au développeur, tu donnes les étapes, les données et la preuve. Il veut le voir se produire sur son écran.
@@[2] Au Product Owner, tu parles de l'effet : un client qui paie deux fois, quand son réseau est mauvais. Il peut alors choisir une priorité.
@@[3] À la direction, tu parles de coût, de délai et d'image, en une phrase. Et tu arrives avec une solution, pas seulement avec un problème.
@@ Les faits ne changent pas. Tu ne mens à personne, et tu ne caches rien. Tu choisis simplement la porte d'entrée qui convient à chacun.

=== points | Tes 90 premiers jours
- Mois 1 : écouter, lire les incidents, ne rien imposer
- Mois 2 : écrire les règles, protéger les parcours vitaux
- Mois 3 : automatiser l'essentiel, montrer les progrès
@@ Question classique en entretien : vous arrivez dans une équipe sans vraie organisation de test. Que faites-vous pendant les trois premiers mois ?
@@ Le premier mois, tu écoutes. Tu rencontres les développeurs, le métier, le support. Tu lis les derniers incidents. Tu mets tout de même en place un petit contrôle rapide à chaque version, pour montrer que tu es utile.
@@ Le deuxième mois, tu poses les fondations : une stratégie d'une page, un modèle de ticket, des critères clairs. Et tu couvres les parcours qui ne doivent jamais tomber.
@@ Le troisième mois, tu automatises ce qui est stable, tu le branches dans la chaîne, et tu montres deux ou trois mesures. Celui qui répond j'installe un outil dès la première semaine fait peur. Il propose un remède avant d'avoir vu le malade.

=== schema | Raconter une expérience avec STAR
```mermaid
flowchart LR
  S["Situation"] --> T["Tâche"]
  T --> A["Action"]
  A --> R["Résultat"]
  R --> P["Appris"]
```
@@ Passons à l'entretien. On te demandera de raconter une situation vécue. Sans structure, on se perd. La méthode STAR te donne un chemin.
@@[S,T] La situation et ta tâche. En vingt secondes, le contexte et ta responsabilité à toi. Beaucoup de candidats passent trois minutes ici, et le recruteur décroche.
@@[A] L'action, c'est le cœur. Dis je, et pas toujours nous. Explique tes choix, et pourquoi tu les as faits dans cet ordre.
@@[R,P] Le résultat, avec un chiffre si tu peux le justifier. On te demandera sur quelle période, et mesuré comment. Prépare la réponse, ou retire le chiffre. J'ajoute toujours une dernière étape : ce que tu fais autrement depuis. C'est elle qui montre ta maturité.

=== points | Toi aussi, pose des questions
- Quel a été le dernier incident important ?
- Qui décide quand la QA et le produit ne sont pas d'accord ?
- Que doit-il avoir changé dans six mois ?
@@ Un entretien va dans les deux sens. À la fin, on te demandera si tu as des questions. Répondre non est une occasion manquée. En voici trois.
@@ Le dernier incident important, et ce qui a changé ensuite. La réponse te dira si cette entreprise apprend de ses erreurs, ou si elle cherche des coupables.
@@ Qui décide en cas de désaccord avant une livraison ? Tu découvriras ainsi le vrai poids de la qualité, au-delà des belles phrases de l'annonce.
@@ Et ce qui doit avoir changé dans six mois. Tu sauras alors ce que l'on attend vraiment de toi, et tu pourras décider si cette mission te convient.

=== quiz | La question que tu ne connais pas
On te demande si tu maîtrises un outil que tu n'as jamais utilisé. Que réponds-tu ?
A. Oui, bien sûr
B. Non
C. Pas encore, voici un outil proche que je connais et mon plan
Réponse : C
@@ Un moment délicat. Le recruteur te demande si tu maîtrises un outil que tu n'as jamais utilisé. Réponds-tu oui, bien sûr ? Réponds-tu simplement non ? Ou réponds-tu pas encore, en citant un outil proche et un plan pour apprendre ?
@@ Pense à la question suivante du recruteur, celle qui viendra juste après ta réponse.
@@ C'est la réponse C. Tu es honnête, et tu montres comment tu raisonnes. La réponse A tombera à la première question précise, et avec elle, toute la confiance. La réponse B est honnête, mais elle ferme la discussion. Personne ne connaît tous les outils. En revanche, on attend d'un Lead qu'il sache comment combler un manque.

=== points | L'IA, une assistante à surveiller
- Elle propose des idées, tu vérifies
- Elle ne reçoit aucune donnée confidentielle
- Un test généré doit savoir échouer
@@ On te parlera sûrement d'intelligence artificielle. Prépare une réponse nuancée, sans peur et sans rêve.
@@ Elle peut proposer des cas oubliés, résumer un journal, ébaucher un script. Mais elle invente parfois une règle avec beaucoup d'assurance. Compare toujours sa proposition à la demande écrite.
@@ Ne lui envoie ni donnée de client, ni code confidentiel, sans autorisation de ton entreprise.
@@ Et méfie-toi des tests trop dociles. Pour vérifier qu'un test généré est utile, casse volontairement l'application, dans un environnement à toi. S'il reste vert, il ne protège rien. Ce conseil vaut d'ailleurs aussi pour les tests écrits par des humains.

=== exercice | À toi : ta réponse en deux minutes
- Question : « Vous arrivez sur un produit sans tests. Que faites-vous ? »
- Prépare trois idées, pas plus.
- Enregistre-toi pendant deux minutes.
- Écoute : était-ce clair, concret, honnête ?
@@ Dernier exercice du cours. Voici la question : vous arrivez sur un produit sans aucun test, que faites-vous ? Prépare trois idées, puis enregistre-toi avec ton téléphone, pendant deux minutes maximum.
@@ Écoute-toi ensuite comme si tu étais le recruteur. C'est désagréable les premières fois, et terriblement efficace. Mets la vidéo en pause, et fais-le vraiment.

=== points | Une réponse modèle
- D'abord comprendre les risques et les incidents
- Ensuite protéger cinq parcours vitaux
- Enfin automatiser et rendre visible
@@ Voici un exemple, que tu adapteras à ton vécu. Je le dis comme je le dirais à voix haute.
@@ Je commence par écouter. Quels sont les derniers incidents, et qu'est-ce qui ferait le plus mal à l'entreprise ? En deux semaines, j'ai une carte des risques partagée avec le métier.
@@ Puis je protège l'essentiel. Avec l'équipe, je choisis cinq parcours vitaux, vérifiés à chaque version, à la main s'il le faut.
@@ Enfin, j'automatise ce qui est stable, au bon niveau, et je montre l'évolution avec deux ou trois mesures. Et je termine par une question : quel a été votre dernier incident important ? Cette question transforme un interrogatoire en conversation entre collègues.

=== points | Le chemin parcouru
- Prévenir, écrire, trouver et raconter un défaut
- Automatiser, mesurer et protéger
- Conseiller une décision et guider une équipe
- La suite : les travaux pratiques, sur l'API Virement
@@ Prenons un instant pour regarder le chemin parcouru depuis le premier module.
@@ Tu sais poser les bonnes questions avant le code, écrire un cas clair, trouver un défaut et le raconter pour qu'il soit corrigé.
@@ Tu sais choisir quoi automatiser, placer une porte qualité dans la chaîne, lire un tir de charge, contrôler un droit d'accès, et poser ta souris pendant deux minutes.
@@ Tu sais transformer des résultats en un avis clair, et tu connais les premiers gestes d'un QA Lead : écouter, faire grandir, et parler à chacun dans sa langue.
@@ Maintenant, pratique. Les travaux pratiques t'attendent, avec l'API Virement et ses huit défauts. Trouve-les, écris-les, automatise leur détection, et fais passer la porte au vert. C'est en testant que l'on devient testeur. Merci de m'avoir suivi jusqu'ici, et bonne route dans la qualité.
