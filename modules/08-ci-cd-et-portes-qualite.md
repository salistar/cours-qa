# 8. La qualité dans la CI/CD
> Placer les bons contrôles au bon moment et construire une porte qualité que l'équipe respecte.

=== titre | La qualité dans la CI/CD
Des tests qui se lancent tout seuls
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. J'ai intégré des tests dans Jenkins et dans GitLab CI. Retiens cette idée : un test que l'on doit penser à lancer est un test que l'on finira par oublier. Dans ce module, tu vas apprendre à brancher tes tests sur une chaîne automatique, avec une porte qui sait dire non.

=== definition | CI et CD
CI/CD
CI : intégrer et vérifier chaque changement automatiquement. CD : le livrer, ou le préparer à l'être, de la même façon.
À chaque envoi de code, la chaîne construit l'application, la teste et publie le résultat.
@@ Deux sigles, une seule idée. CI veut dire intégration continue. Dès qu'un développeur envoie son code, une machine le construit et le teste, sans que personne n'appuie sur un bouton.
@@ CD veut dire livraison continue, ou déploiement continu. La même machine prépare la mise en production, et parfois elle la fait. Imagine un tapis roulant dans une usine. Chaque pièce passe devant les mêmes contrôles, dans le même ordre. Une pièce abîmée ne va pas plus loin.

=== schema | Une chaîne et ses contrôles
```mermaid
flowchart LR
  A["Code envoyé"] --> B["Contrôles rapides"]
  B --> C["Construction"]
  C --> D["Recette"]
  D --> E["Tests API et parcours"]
  E --> F{"Porte"}
  F -->|"GO"| G["Production"]
  F -->|"NO GO"| A
```
@@ Suivons un changement le long de cette chaîne. Le principe est simple : du plus rapide au plus lent.
@@[A,B] Le code arrive. En quelques minutes, on vérifie sa forme, les tests unitaires et les bibliothèques dangereuses. Si cela échoue, le développeur le sait avant même d'avoir changé de sujet.
@@[C,D] Ensuite, on construit l'application une seule fois, et on l'installe en recette. C'est ce même paquet qui ira en production, sans être reconstruit.
@@[E] Puis viennent les tests d'API et quelques parcours par l'écran. Ils prennent plus de temps, mais ils voient plus large.
@@[F,G] Et voici la porte. Elle regarde les résultats, et elle répond par oui ou par non. Si c'est non, on revient au code. Pas de discussion à dix-huit heures un vendredi : la règle a été décidée avant.

=== tableau | Quel contrôle, à quel moment ?
| Moment | Contrôles | Bloquant ? |
|---|---|---|
| Chaque changement | Unitaires, contrats, analyse du code | Oui |
| Après installation | Santé, API, parcours vitaux | Oui |
| La nuit | Régression complète | Alerte, tri le matin |
| Avant une grande version | Charge, sécurité | Selon les critères |
| Après la production | Contrôle rapide, surveillance | Retour arrière |
@@ Tout lancer tout le temps serait trop long. On répartit donc les contrôles dans la journée.
@@[1,2] À chaque changement, uniquement du rapide et du fiable. Après l'installation, la santé de l'application, l'API et les parcours vitaux. Ces deux lignes bloquent la suite en cas d'échec.
@@[3] La nuit, la machine a le temps. On lance la régression complète. Le matin, quelqu'un trie les échecs. Écris un prénom à côté de cette tâche, sinon personne ne la fera. Et fais tourner ce rôle chaque semaine, développeurs compris : on écrit de meilleurs tests quand on a dû lire leurs échecs.
@@[4,5] La charge et la sécurité approfondie passent avant les versions importantes. Et après la mise en production, un contrôle rapide confirme que tout va bien. S'il échoue, on revient à la version précédente, sans attendre de comprendre pourquoi.

=== definition | La porte qualité
Porte qualité
Un ensemble de seuils décidés à l'avance, vérifiés par une machine, qui autorisent ou bloquent la suite.
En anglais : quality gate. Exemple : aucun échec sur les cas de priorité 1.
@@ La porte qualité transforme une opinion en règle. Avant, on demandait : tu le sens bien ? Maintenant, on demande : les seuils sont-ils atteints ?
@@ Une bonne porte a trois qualités. Elle est claire, donc on comprend tout de suite pourquoi elle bloque. Elle est fiable, donc elle ne bloque jamais par hasard. Et elle est courte : quatre ou cinq règles, pas trente. Une porte qui se trompe souvent finit toujours par être désactivée, un jour de grande urgence.

=== code | Les règles de notre porte
```json
{
  "resultats": "resultats/resultats.csv",
  "defauts": "cas/defauts.csv",
  "cas_minimum": 15,
  "taux_minimum": 95,
  "severites_interdites": ["critique", "majeure"]
}
```
@@ Construisons la nôtre. Les règles sont rangées dans un petit fichier, séparé du programme. Ainsi, un Product Owner peut les lire et les discuter.
@@[2-3] La porte lit deux sources : les résultats des tests, et la liste des défauts connus. L'une sans l'autre donnerait une image incomplète.
@@[4] Au moins quinze cas joués. Cette règle paraît étrange, mais elle est essentielle. Sans elle, il suffirait de ne lancer aucun test pour n'avoir aucun échec.
@@[5-6] Un taux de réussite d'au moins quatre-vingt-quinze pour cent, et aucun défaut critique ou majeur encore ouvert. Le programme ajoute une dernière règle, non négociable : aucun échec de priorité un.

=== terminal | La porte dit non
```console
PS> python outils/porte.py
[OK] Cas joués                      20   attendu >= 15
[KO] Taux de réussite (%)         55.0   attendu >= 95
[KO] Échecs de priorité 1            5   attendu = 0
[KO] Défauts graves ouverts          6   attendu = 0

NO GO : livraison bloquée
PS> $LASTEXITCODE
1
```
@@ Lançons-la sur notre API, avec ses huit défauts. Voici le résultat obtenu.
@@[2-5] Une ligne par règle, avec la valeur mesurée et la valeur attendue. Vingt cas joués, c'est bon. Mais cinquante-cinq pour cent de réussite, cinq échecs prioritaires et six défauts graves. Personne n'a besoin d'ouvrir un rapport pour comprendre.
@@[7-9] Le verdict est non. Et regarde la dernière ligne, le nombre un. C'est le code de sortie du programme. Zéro veut dire que tout va bien, tout autre nombre veut dire échec. C'est ce petit nombre que la chaîne automatique regarde pour s'arrêter.

=== code | La même porte dans GitHub Actions
```yaml
on: [push, pull_request]
jobs:
  porte-qualite:
    runs-on: ubuntu-latest
    timeout-minutes: 10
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
@@ Branchons maintenant cette porte sur un outil de CI. Commençons par GitHub Actions. Les réglages s'écrivent dans un fichier, rangé avec le code.
@@[1-5] La première ligne dit quand lancer : à chaque envoi de code, et à chaque demande de fusion. Ensuite, on choisit une machine, et on fixe une durée maximale de dix minutes. Sans elle, un test bloqué pourrait occuper la machine pendant des heures.
@@[7-11] Les étapes : récupérer le code, installer Python, puis lancer un script. Ce script démarre l'API, joue les cas et passe la porte. Garder la logique dans un script permet de la rejouer chez soi, sans attendre la CI.
@@[12-16] La dernière étape garde les résultats, même quand tout a échoué. C'est justement dans ce cas que tu en auras besoin.

=== tableau | Un outil change, l'idée reste
| Outil | Fichier | Garder les résultats |
|---|---|---|
| GitHub Actions | .github/workflows/qualite.yml | upload-artifact, if: always() |
| GitLab CI | .gitlab-ci.yml | artifacts, when: always |
| Jenkins | Jenkinsfile | post, always |
@@ Ton entreprise utilise peut-être un autre outil. Aucune inquiétude, les idées sont les mêmes. Les trois fichiers sont fournis avec le cours.
@@[1,2] GitHub Actions et GitLab CI fonctionnent avec un fichier de réglages, dans un format appelé YAML. Attention aux espaces en début de ligne, ils ont un sens. GitLab sait aussi afficher tes résultats dans la demande de fusion, si tu lui donnes un rapport au format JUnit.
@@[3] Jenkins est plus ancien et très répandu dans les grandes entreprises. Il utilise un fichier appelé Jenkinsfile. L'équipe héberge elle-même ses machines, ce qui donne beaucoup de liberté, et aussi plus d'entretien.
@@ Dans les trois cas, tu retrouves les mêmes questions : quand lancer, sur quelle machine, quelle commande, et quoi conserver.

=== quiz | La porte trop facile
Une porte exige « zéro échec ». Un matin, elle est verte, mais aucun test n'a été lancé. Que faut-il ajouter ?
A. Un nombre minimum de cas joués
B. Un taux de réussite de 100 %
C. Une relance automatique
Réponse : A
@@ Une question tirée d'une situation très classique. Une porte exige zéro échec. Un matin, elle est verte. Mais en regardant bien, aucun test n'a été lancé. Que faut-il ajouter ? Un nombre minimum de cas, un taux de réussite de cent pour cent, ou une relance automatique ?
@@ Pense à ce que vaut le nombre d'échecs quand il n'y a aucun test.
@@ C'est la réponse A. Il faut vérifier que les tests ont vraiment tourné. Un taux de réussite ne protège pas forcément : selon le calcul, zéro sur zéro peut passer pour parfait. Et une relance rejouerait le même vide. Méfie-toi toujours du vert trop rapide.

=== schema | Livrer sans tout risquer
```mermaid
flowchart LR
  N["Nouvelle version"] --> C["5 % des clients"]
  C --> Q{"Erreurs en hausse ?"}
  Q -->|"non"| T["Tous les clients"]
  Q -->|"oui"| R["Retour arrière"]
```
@@ La porte ne voit pas tout. Même avec d'excellents tests, la production réserve des surprises. On peut donc livrer de façon progressive.
@@[N,C] Au lieu de donner la nouvelle version à tout le monde, on l'offre d'abord à une petite partie des clients, par exemple cinq pour cent. On appelle cela un déploiement canari, en souvenir des canaris qui prévenaient les mineurs du danger.
@@[Q,T,R] On surveille ensuite quelques mesures : les erreurs, les temps de réponse, les paiements refusés. Tout va bien ? On ouvre à tous. Les erreurs montent ? On revient en arrière. Les seuils sont fixés avant, à froid. Et le retour arrière doit avoir été essayé en recette. Un parachute que l'on n'a jamais ouvert n'est qu'un sac à dos.

=== points | Quand la chaîne devient trop lente
- Mesurer chaque étape avant d'agir
- Supprimer les doublons
- Lancer en parallèle ce qui est indépendant
- Garder en mémoire les installations
- Déplacer le long vers la nuit
@@ Une chaîne qui dure cinquante minutes n'est plus une aide. Les développeurs envoient leur code, partent faire autre chose, et oublient. Vise un premier retour en dix ou quinze minutes. Comment ?
@@ D'abord, mesure. Presque toujours, une ou deux étapes prennent la moitié du temps. Inutile d'optimiser les autres.
@@ Cherche ensuite les doublons. Une règle vérifiée par un test unitaire, par l'API et par l'écran est payée trois fois.
@@ Lance en parallèle. Quatre groupes de cinq minutes valent mieux qu'une file de vingt minutes. C'est possible seulement si tes données sont isolées, comme nous l'avons vu.
@@ Garde en mémoire ce qui ne change pas, comme les bibliothèques téléchargées. On appelle cela un cache.
@@ Et déplace la régression complète vers la nuit. Puis vérifie que tu trouves toujours autant de défauts. Aller vite en ne contrôlant plus rien n'est pas un progrès.

=== exercice | À toi : poser une porte dans une équipe
- Cas d'école : 300 tests, dont 20 instables.
- La chaîne est rouge un jour sur deux.
- La direction veut une porte bloquante lundi.
- Que réponds-tu ?
@@ Mets-toi à la place du responsable. Ton équipe possède trois cents tests, dont vingt sont instables. La chaîne est rouge un jour sur deux. Et la direction te demande une porte bloquante pour lundi. Que réponds-tu ?
@@ Cherche une réponse qui dit oui à l'objectif, sans détruire la confiance de l'équipe. Mets la vidéo en pause.

=== schema | Correction : bloquer par étapes
```mermaid
flowchart LR
  A["Lundi : 30 tests sûrs bloquants"] --> B["Tout le reste : simple alerte"]
  B --> C["Réparer les 20 instables"]
  C --> D["Élargir la porte"]
```
@@ Je réponds oui, mais par étapes. Une porte se gagne, elle ne se décrète pas.
@@[A,B] Dès lundi, trente tests stables, sur les parcours vitaux, deviennent bloquants. Tous les autres continuent de tourner, mais ils envoient seulement une alerte. La direction a sa porte, et l'équipe peut encore travailler.
@@[C] Les vingt tests instables sont mis à l'écart, chacun avec un responsable et une date. On les répare un par un, ou on les supprime.
@@[D] Chaque semaine, on fait entrer dans la porte les tests qui sont restés fiables. En deux mois, elle peut couvrir l'essentiel, et tout le monde lui fait confiance. Un test gagne le droit de bloquer en prouvant qu'il ne ment pas.

=== points | À retenir
- Le rapide d'abord, le lent ensuite
- Une porte claire, fiable et courte
- Vérifie que les tests ont vraiment tourné
- Prochain module : la performance
@@ Dans une chaîne, on place les contrôles rapides au début et les plus lents à la fin.
@@ Une porte qualité repose sur quelques règles que tout le monde comprend, et elle ne bloque jamais par hasard.
@@ Un résultat vert ne vaut que si les tests ont vraiment été lancés. Compte-les.
@@ Ton application fait maintenant ce qu'elle doit faire, à chaque version. Mais le fait-elle encore quand trois mille personnes arrivent en même temps ? C'est la question du prochain module, consacré à la performance.
