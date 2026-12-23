# 3. Bons cas de test et scénarios Gherkin
> Écrire des cas de test que tout le monde peut rejouer, puis des scénarios que le métier peut relire.

=== titre | Bons cas de test et scénarios Gherkin
Écrire pour être compris et rejoué
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Tu as un plan. Maintenant, il faut écrire les tests eux-mêmes. Dans ce module, tu vas apprendre à écrire un cas de test clair, à choisir les bonnes valeurs, puis à décrire un comportement en langage courant avec Gherkin.

=== definition | Le cas de test
Cas de test
Une situation de départ, une action, des données et un résultat attendu que l'on peut vérifier.
Avec un solde de 50, un virement de 50,01 est refusé et le solde reste à 50.
@@ Un cas de test, c'est une petite histoire en quatre morceaux : d'où l'on part, ce que l'on fait, avec quelles données, et ce que l'on doit obtenir.
@@ L'exemple affiché contient les quatre. Il contient surtout deux vérifications : le refus, et le fait que l'argent n'a pas bougé. Un débutant s'arrête au message d'erreur. Un professionnel vérifie aussi ce qui se passe derrière.

=== comparaison | Un cas faible, un cas solide
## Cas faible
- Titre : tester le virement
- Étape : faire un virement
- Attendu : ça marche
## Cas solide
- Titre : montant maximal accepté
- Étape : virer 5 000 de C-100 vers C-200
- Attendu : statut 201, virement en attente
@@ Comparons deux versions du même test. Demande-toi à chaque fois si une personne qui arrive demain dans l'équipe pourrait le jouer sans te déranger.
@@[g] À gauche, le titre ne dit pas ce que l'on cherche. L'étape laisse tout deviner : quel compte, quel montant ? Et ça marche ne veut rien dire. Deux testeurs pourraient donner deux verdicts opposés.
@@[d] À droite, le titre annonce une règle précise. Les données sont écrites. Le résultat attendu se vérifie sans discussion. Si ce test échoue, tu sais déjà dans quelle direction chercher.

=== points | Les cinq qualités d'un bon cas
- Un seul objectif
- Un lien vers une règle ou un risque
- Des données écrites noir sur blanc
- Un résultat attendu vérifiable
- Indépendant des autres cas
@@ Voici ta liste de contrôle. Garde-la près de toi quand tu relis tes cas.
@@ Un seul objectif. Si le titre contient le mot et, tu as probablement deux cas. Quand un cas teste cinq choses et qu'il échoue, il faut une enquête pour savoir laquelle.
@@ Un lien vers une règle. Si tu ne sais pas pourquoi ce cas existe, personne n'osera le supprimer, et ta liste grossira pour rien.
@@ Des données écrites. Un montant valide, ce n'est pas une donnée. Cinq mille, c'est une donnée.
@@ Un résultat attendu vérifiable, qui vient de la règle, et pas de ce que l'application affiche aujourd'hui. Sinon, tu transformes le défaut en référence.
@@ Et l'indépendance. Si le cas deux a besoin du cas un, un seul échec en fait tomber vingt. Chaque cas prépare donc sa propre situation. Dans nos travaux pratiques, le script remet les comptes à zéro avant chaque cas, pour cette raison.

=== schema | Choisir les valeurs aux frontières
```mermaid
flowchart LR
  A["0,99"] --> R1["Refusé"]
  B["1,00"] --> O["Accepté"]
  C["5 000,00"] --> O
  D["5 000,01"] --> R2["Refusé"]
```
@@ Quelles données choisir ? Notre règle accepte un virement de un à cinq mille euros inclus. Impossible d'essayer tous les montants. Heureusement, les erreurs aiment les frontières.
@@[A,R1,B,O] Au bas de l'échelle, on prend la dernière valeur refusée, quatre-vingt-dix-neuf centimes, et la première acceptée, un euro.
@@[C,O,D,R2] En haut, on prend cinq mille, encore accepté, et cinq mille euros et un centime, refusé. Pourquoi ces valeurs ? Parce qu'un développeur peut facilement écrire plus petit que, au lieu de plus petit ou égal. Seule la valeur exacte de la frontière révèle cette erreur.
@@ Cette technique s'appelle l'analyse des valeurs limites. Elle est détaillée dans mon cours sur la certification ISTQB. Ici, retiens le réflexe : dès que tu lis un nombre dans une règle, teste ce nombre et son voisin.

=== schema | Suivre les changements d'état
```mermaid
flowchart LR
  N["Nouveau"] -->|"plus de 3 000"| A["En attente"]
  N -->|"3 000 ou moins"| E["Exécuté"]
  A -->|"annulation"| X["Annulé"]
  E -.->|"interdit"| X
```
@@ Les nombres ne font pas tout. Certains objets ont une vie : une commande, une carte bancaire, un virement. On dessine alors leurs états, et on teste les passages de l'un à l'autre.
@@[N,A,E] Dans notre API, un virement de plus de trois mille euros attend une validation. Les autres partent tout de suite. Cela donne déjà deux cas, et encore une frontière à tester.
@@[A,X] Un virement en attente peut être annulé. Le client doit alors récupérer son montant, et aussi les frais. On vérifie donc le nouvel état et le solde.
@@[E,X] La flèche en pointillé est la plus intéressante. Un virement déjà exécuté ne s'annule pas. On essaie quand même, exprès, et on s'attend à un refus. Un testeur prudent teste les chemins permis, et tout autant les chemins interdits.

=== quiz | Quelle valeur manque ?
Un âge est accepté de 18 à 65 ans. Tu as testé 17, 18 et 66. Que manque-t-il ?
A. 40
B. 65
C. 100
Réponse : B
@@ Un petit quiz. Un âge est accepté de dix-huit à soixante-cinq ans inclus. Tu as déjà testé dix-sept, dix-huit et soixante-six. Quelle valeur ajoutes-tu en premier : quarante, soixante-cinq, ou cent ?
@@ Regarde les deux frontières, celle du bas et celle du haut, et demande-toi si chacune est bien encadrée.
@@ C'est la réponse B, soixante-cinq. C'est la dernière valeur acceptée, et aucun de tes tests ne la couvre. Quarante est au milieu du groupe accepté, déjà représenté par dix-huit. Cent est refusé pour la même raison que soixante-six. Ces deux valeurs t'apprendraient donc peu de choses.

=== tableau | Des cas dans un simple tableur
| id | Titre | Donnée | Attendu |
|---|---|---|---|
| CT-03 | Sous le minimum | 0,99 | 422 |
| CT-04 | Maximum accepté | 5 000 | 201 |
| CT-08 | Solde insuffisant | 50,01 | 409, solde 50 |
| CT-09 | Frais à 1 000 pile | 1 000 | Frais 0 |
| CT-13 | Compte d'un autre | C-200 | 403 |
@@ Pas besoin d'un outil cher pour commencer. Un tableur fait très bien l'affaire. Voici cinq cas tirés de nos travaux pratiques, un par ligne. Les colonnes sont toujours les mêmes, ce qui rend la relecture rapide.
@@[1,2] Les deux premiers viennent des frontières que nous venons de voir. Le statut quatre cent vingt-deux signifie que la donnée est refusée. Le statut deux cent un, que le virement est créé.
@@[3,4] Le cas huit contrôle le refus et le solde. Le cas neuf vise une autre frontière : les frais s'appliquent au-dessus de mille euros, donc pas à mille pile.
@@[5] Le dernier vérifie un droit, pas un calcul. On oublie souvent cette famille. Dans le fichier fourni, ces lignes sont lues puis jouées par un script. Ton tableur devient donc un test automatique.

=== terminal | Le tableur devient un test
```console
PS> python outils/jouer_cas.py solution/cas/cas-de-test.csv
OK    CT-01 P1 Virement simple exécuté
OK    CT-02 P2 Montant minimal accepté
OK    CT-03 P2 Montant juste sous le minimum refusé
ECHEC CT-04 P1 Montant maximal accepté
      -> statut 422 au lieu de 201
OK    CT-05 P1 Montant juste au-dessus du maximum refusé
[...]
20 cas, 11 réussis, 9 en échec
```
@@ Voici le résultat réel sur notre API école. J'ai seulement coupé le milieu de la liste.
@@[5-6] Regarde le cas quatre. Cinq mille euros devraient être acceptés, et l'API les refuse. Le message donne la valeur obtenue et la valeur attendue. En une ligne, tu as la matière d'un rapport de bug.
@@[9] Au total, vingt cas, dont neuf en échec. Avec trois cas seulement, tout était vert. Un résultat vert ne dit rien si les cas sont trop gentils.

=== points | Pourquoi écrire en Gherkin
- Le métier relit la règle avant le code
- Le même texte sert de documentation
- Le texte peut être relié à un test automatique
@@ Un tableur convient bien aux testeurs. Mais comment faire relire une règle par une personne du métier ? C'est là que Gherkin intervient. Gherkin est une façon structurée d'écrire un comportement avec des mots de tous les jours.
@@ Premier intérêt, la relecture. Le Product Owner voit un exemple concret, et il te dit tout de suite si tu as mal compris.
@@ Deuxième intérêt, la documentation. Le scénario décrit la règle, et il reste à jour, parce qu'il échoue dès que le produit change sans lui.
@@ Troisième intérêt, l'automatisation. Un outil comme Cucumber relie chaque phrase à un morceau de code. Mais fais attention à l'ordre. La discussion vient d'abord. Écrire du Gherkin tout seul, sans jamais parler au métier, ajoute une couche de texte et rien d'autre.

=== code | Un scénario complet en français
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
@@ Voici un scénario complet. Lis-le lentement : même sans connaître l'outil, tu comprends tout.
@@[1-4] La première ligne indique que l'on écrit en français. Ensuite viennent la fonctionnalité, puis la règle illustrée. La règle est abstraite, le scénario va la rendre concrète.
@@[6-7] Étant donné décrit une situation déjà vraie. Sara a cinquante euros. On ne dit pas comment on l'a préparée, car ce n'est pas le sujet.
@@[8] Quand décrit l'action, une seule. C'est le moment où quelque chose se passe.
@@[9-10] Alors décrit ce que l'on peut observer. Le virement est refusé, et le solde n'a pas bougé. Les deux nombres suffisent à expliquer le refus : soixante, c'est plus que cinquante.

=== comparaison | Décrire le quoi, pas le comment
## À éviter
- Quand je clique sur le champ montant
- Et je saisis 60
- Et je clique sur le bouton bleu
- Alors la zone rouge apparaît
## À préférer
- Quand elle demande un virement de 60 euros
- Alors le virement est refusé
@@ L'erreur la plus fréquente, c'est de raconter les clics.
@@[g] À gauche, chaque phrase parle de l'écran. Le jour où le bouton devient vert, le scénario est faux, alors que la règle n'a pas changé. Et le métier s'endort à la troisième ligne.
@@[d] À droite, on décrit l'intention et le résultat. Voici un bon test : est-ce que la phrase resterait vraie dans une agence bancaire, avec un employé derrière un guichet ? Si oui, tu décris bien une règle, et pas un écran.

=== schema | L'atelier des trois amis
```mermaid
flowchart TD
  M["Métier : quel besoin ?"] --> E["Exemples"]
  D["Développement : comment ?"] --> E
  T["Test : et si ça échoue ?"] --> E
  E --> Q["Questions à trancher"]
  E --> S["Scénarios"]
```
@@ D'où viennent les bons exemples ? D'une courte discussion à trois, avant le développement. On l'appelle l'atelier des trois amis.
@@[M,D,T] Le métier explique le besoin. Le développeur dit ce qui est possible. Et toi, tu demandes ce qui se passe quand cela tourne mal, ou juste à la limite. Une demi-heure par sujet suffit largement. Pour animer, une seule phrase magique : donne-moi un exemple. Elle transforme une idée floue en situation que l'on peut tester.
@@[E,Q,S] On repart avec des exemples, que l'on mettra en forme ensuite, et avec des questions sans réponse. Ces questions sont précieuses. Chacune est un défaut que l'on vient d'éviter, avant même d'avoir écrit une ligne de code.

=== exercice | À toi : un scénario à écrire
- Règle : au-dessus de 1 000 euros, les frais sont de 1,50.
- Règle : une cliente premium ne paie jamais de frais.
- Écris deux scénarios, sans parler d'écran.
@@ À toi d'écrire. Au-dessus de mille euros, un virement coûte un euro cinquante de frais. Mais une cliente premium ne paie jamais de frais. Écris deux scénarios qui montrent ces deux règles.
@@ Choisis bien tes montants, et ne parle ni de bouton ni de page. Mets la vidéo en pause, et prends cinq minutes.

=== code | Correction de l'exercice
```gherkin
# language: fr
Fonctionnalité: Frais de virement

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
@@ Tu as peut-être écrit deux scénarios séparés, et c'est très bien. Je te montre une variante, le plan du scénario. Il rejoue les mêmes phrases avec plusieurs lignes de données.
@@[4-7] Les mots entre chevrons sont des cases à remplir. À chaque ligne du tableau, l'outil les remplace et joue un scénario de plus.
@@[10-13] Trois lignes suffisent. Mille pile, sans frais. Un centime de plus, avec frais. Et le même montant pour une cliente premium, sans frais. Chaque ligne peut révéler une erreur que les autres ne montrent pas. Si une ligne n'apporte rien, supprime-la.

=== points | À retenir
- Un cas : un objectif, des données, un attendu
- Les défauts aiment les frontières
- Gherkin décrit la règle, pas les clics
- Prochain module : bugs et risques
@@ Un bon cas de test a un seul objectif, des données précises et un résultat attendu que personne ne peut discuter.
@@ Dès que tu vois un nombre dans une règle, teste ce nombre et la valeur juste à côté.
@@ Un scénario Gherkin raconte une règle avec des mots du métier. Il naît d'une discussion, pas d'un outil.
@@ Tes tests vont maintenant trouver des défauts. Encore faut-il savoir les raconter, et décider lesquels comptent le plus. C'est le programme du prochain module.
