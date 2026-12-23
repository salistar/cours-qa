# 9. Tester la performance avec JMeter
> Préparer un tir de charge réaliste, le lancer et lire les résultats sans se tromper.

=== titre | Tester la performance
Quand tout le monde arrive en même temps
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Pour le Groupe Rocher, via VISEO, j'ai travaillé sur des tests de charge avec JMeter, avec plus de trois mille utilisateurs. Dans ce module, je te montre la démarche complète : fixer un objectif, construire une charge crédible, tirer, et surtout lire les résultats correctement.

=== points | Une question, avant l'outil
- Combien de personnes, au moment le plus chargé ?
- Que font-elles exactement ?
- Quel temps de réponse est acceptable ?
- Combien d'erreurs peut-on tolérer ?
@@ Imagine un pont. Avant de l'ouvrir, on ne se demande pas s'il est solide. On se demande combien de camions il doit porter, et à quelle vitesse. Pour une application, c'est pareil. Quatre questions, à poser au métier.
@@ Combien de personnes en même temps, à l'heure la plus chargée ? Regarde les statistiques réelles, pas les rêves du service commercial.
@@ Que font-elles ? Sur un site de vente, la plupart regardent, quelques-unes cherchent, et une petite partie achète. Un test où tout le monde achète ne ressemble à rien.
@@ Quel temps est acceptable ? Vite n'est pas une réponse. Quatre-vingt-quinze pour cent des pages en moins de deux secondes, voilà un objectif que l'on peut vérifier.
@@ Et combien d'erreurs ? Zéro est rarement réaliste sous une forte charge. Moins d'une demande sur cent, par exemple. Écris ces nombres avant le tir. Sinon, chacun lira les résultats à sa façon.

=== tableau | Quatre tests, quatre questions
| Test | Question | Forme |
|---|---|---|
| Charge | Tient-on l'objectif prévu ? | Montée, puis plateau |
| Stress | Où casse-t-on ? | Toujours plus haut |
| Pic | Et si tout le monde arrive ? | Montée brutale |
| Endurance | Et après huit heures ? | Plateau très long |
@@ On dit souvent test de charge pour tout. En réalité, il existe plusieurs tests, et chacun répond à une question différente.
@@[1] Le test de charge vérifie l'objectif. On monte doucement jusqu'au nombre prévu, puis on reste à ce niveau pendant un moment.
@@[2] Le test de stress continue de monter jusqu'à la rupture. On veut savoir où elle se trouve, et surtout comment le système revient à la normale.
@@[3] Le test de pic imite l'ouverture des soldes, ou la vente de billets d'un grand concert. Tout le monde arrive à la même minute. La question n'est pas seulement de tenir, mais aussi de rester poli : une file d'attente claire vaut mieux qu'une page blanche.
@@[4] L'endurance garde une charge normale pendant des heures. Elle révèle les fuites lentes : une mémoire qui se remplit, un disque qui sature, des connexions jamais refermées. Un tir de dix minutes ne montre rien de tout cela.

=== schema | L'intérieur d'un plan JMeter
```mermaid
flowchart TD
  P["Plan de test"] --> G["Groupe d'utilisateurs"]
  G --> C["Fichier de données CSV"]
  G --> R["Requêtes HTTP"]
  R --> T["Temps de réflexion"]
  R --> V["Vérifications"]
  P --> J["Fichier de résultats"]
```
@@ JMeter est un outil libre, écrit en Java, très utilisé dans les entreprises. Il imite des utilisateurs en envoyant leurs requêtes. Attention, ce n'est pas un navigateur : il ne dessine pas les pages.
@@[P,G] Tout est rangé dans un plan de test. Dedans, un groupe d'utilisateurs fixe trois réglages : combien ils sont, en combien de temps ils arrivent, et combien de temps ils restent.
@@[C,R] Les requêtes décrivent ce qu'ils font, étape par étape. Un fichier de données donne à chacun son propre compte. Si tout le monde utilise le même produit et le même compte, le serveur répond de mémoire, et tes résultats seront bien trop beaux.
@@[T,V] Le temps de réflexion imite une vraie personne, qui lit avant de cliquer. Et les vérifications contrôlent le contenu. Une page d'erreur renvoyée en dix millisecondes est très rapide, et parfaitement inutile.
@@[J] Enfin, un fichier de résultats garde la durée de chaque requête. C'est lui que tu vas analyser.

=== code | Lancer le tir sans l'interface
```powershell
# -n : sans interface graphique     -t : le plan de test
# -l : le fichier de résultats      -e -o : créer le rapport HTML
# -J : donner une valeur au plan, ici le nombre d'utilisateurs
jmeter -n -t virement.jmx -l resultats.jtl -Jutilisateurs=300 -e -o rapport

# Dans le plan, le groupe lit cette valeur ainsi :
#   ${__P(utilisateurs,10)}      10 est la valeur par défaut
```
@@ L'interface graphique de JMeter sert à construire et à essayer le plan, avec deux ou trois utilisateurs. Pour le vrai tir, on passe par la ligne de commande. L'interface consomme elle-même beaucoup de ressources, et elle fausserait la mesure.
@@[1-4] Les options se lisent facilement. La première coupe l'interface. Les suivantes donnent le plan et le fichier de résultats. Les deux dernières fabriquent un rapport sous forme de pages web. Le dossier du rapport doit être vide ou ne pas exister.
@@[6-7] On peut aussi envoyer une valeur au plan, comme le nombre d'utilisateurs. Le même plan sert alors pour dix utilisateurs le matin, et pour trois cents le soir, sans être modifié.

=== schema | Moins d'utilisateurs, plus de vérité
```mermaid
flowchart LR
  A["3 000 utilisateurs"] --> B["1 s de réponse"]
  A --> C["29 s de réflexion"]
  B --> D["1 page toutes les 30 s"]
  C --> D
  D --> E["100 pages par seconde"]
```
@@ Trois mille utilisateurs, est-ce beaucoup ? Tout dépend de ce qu'ils font. Faisons le calcul ensemble, sur un exemple.
@@[A,B,C] Chaque personne attend la page pendant une seconde, puis elle la lit pendant vingt-neuf secondes avant de cliquer à nouveau.
@@[D,E] Elle demande donc une page toutes les trente secondes. Trois mille personnes divisées par trente, cela donne cent pages par seconde. Voilà la vraie charge du serveur.
@@ Maintenant, supprime le temps de réflexion. Chacun redemande une page dès qu'il a reçu la précédente. La même foule envoie jusqu'à trois mille pages par seconde, trente fois plus. Beaucoup de catastrophes annoncées viennent simplement de cet oubli. Cette relation porte un nom, la loi de Little : le nombre d'utilisateurs est égal au débit multiplié par la durée totale, réponse et réflexion comprises. Nous allons nous en servir tout à l'heure.

=== comparaison | La moyenne te ment
## Moyenne : 600 ms
- Huit réponses entre 100 et 150
- Une réponse à 900
- Une réponse à 4 100
## Ce que vit l'utilisateur
- Médiane : 130, la plupart sont contents
- Le plus lent attend 4 secondes
- La moyenne ne décrit personne
@@ Passons à la lecture des résultats. Voici dix temps de réponse, en millisecondes, dans un exemple préparé.
@@[g] La moyenne vaut six cents millisecondes. Tu pourrais annoncer que chacun attend un peu plus d'une demi-seconde. Regarde pourtant les valeurs : aucune n'est proche de six cents.
@@[d] La médiane, c'est la valeur du milieu. Ici, cent trente. La moitié des gens attend moins. Mais une personne attend plus de quatre secondes, et c'est elle qui appelle le support.
@@ Voilà pourquoi on utilise les centiles. Le quatre-vingt-quinzième centile, écrit p quatre-vingt-quinze, donne le temps sous lequel se trouvent quatre-vingt-quinze pour cent des réponses. Il parle des gens qui attendent, au lieu de les cacher.

=== terminal | Un vrai petit tir
```console
PS> python outils/charge.py --paliers 1,4,20 --secondes 5
Utilisateurs  Requêtes      Débit     Moyenne         p95   Erreurs
           1        88         18/s       57 ms       63 ms     0.0 %
           4       352         70/s       57 ms       75 ms     0.0 %
          20       408         78/s      251 ms      274 ms     0.0 %
```
@@ Pour t'entraîner sans rien installer, le cours fournit un mini outil de charge, écrit en Python. Voici un tir réel sur notre API, lancé sur un ordinateur ordinaire. Tes valeurs seront un peu différentes.
@@[3-4] Avec un utilisateur, dix-huit demandes par seconde. Avec quatre, soixante-dix, et le temps de réponse n'a pas bougé. Quatre fois plus de monde, presque quatre fois plus de travail. Tout va bien.
@@[5] Avec vingt utilisateurs, le débit atteint soixante-dix-huit, et il ne monte presque plus. En revanche, le temps de réponse est multiplié par quatre. Les demandes font la queue. Aucune erreur, aucun plantage, et pourtant la limite est atteinte.

=== quiz | Où est la limite ?
De 4 à 20 utilisateurs, le débit reste presque fixe et l'attente quadruple. Que se passe-t-il ?
A. Le réseau est coupé
B. Une ressource est saturée, les demandes attendent
C. L'outil de charge est trop rapide
Réponse : B
@@ Interprétons ce résultat. Entre quatre et vingt utilisateurs, le débit ne bouge presque plus, et l'attente est multipliée par quatre. Le réseau est coupé ? Une ressource est saturée, et les demandes attendent ? Ou l'outil est trop rapide ?
@@ Pense à un supermarché avec quatre caisses. Que se passe-t-il quand vingt clients arrivent ?
@@ C'est la réponse B. Les caisses travaillent toutes, donc le nombre de clients servis à la minute ne monte plus. Seule la file s'allonge. Dans notre API, la base accepte exactement quatre lectures à la fois, et je l'ai programmée ainsi. Un réseau coupé donnerait des erreurs. Et l'outil ne fait qu'attendre les réponses.

=== points | Chercher le goulot
- Regarder le serveur pendant le tir
- Trouver la première ressource pleine
- Changer une seule chose
- Rejouer exactement le même tir
@@ Tu as trouvé une limite. Comment découvrir sa cause ? On parle de goulot d'étranglement, comme dans une bouteille : la partie la plus étroite décide du débit.
@@ Pendant le tir, quelqu'un regarde le serveur : processeur, mémoire, disque, base de données. Sans ces mesures, tu sais que c'est lent, mais tu ne sais pas pourquoi.
@@ Cherche la première ressource pleine. Si le processeur est tranquille alors que tout attend, regarde du côté des connexions à la base, ou d'un service extérieur.
@@ Modifie un seul réglage. Si tu en changes trois et que cela va mieux, tu ne sauras pas lequel a servi. Peut-être même que l'un des trois ralentit.
@@ Et rejoue le même tir, avec les mêmes données. Une amélioration se prouve par comparaison, pas par une impression.

=== points | Les erreurs qui faussent un tir
- Tirer depuis une machine trop faible
- Oublier de vérifier le contenu des réponses
- Tester une recette dix fois plus petite
- Viser un système sans autorisation écrite
@@ Quatre erreurs reviennent sans cesse. La dernière peut même t'attirer de gros ennuis.
@@ La machine qui envoie la charge s'essouffle avant le serveur. Surveille-la aussi. Pour de grands tirs, on répartit les utilisateurs sur plusieurs machines.
@@ Le contenu n'est pas vérifié. Tous les temps sont excellents, parce que le serveur renvoie la même page d'erreur à tout le monde.
@@ La recette est beaucoup plus petite que la production. Le résultat reste utile pour comparer deux versions. Mais il ne te permet pas de promettre un nombre d'utilisateurs en production.
@@ Et l'autorisation. Envoyer une charge vers un système sans accord écrit peut le faire tomber, et cela ressemble à une attaque. Préviens les équipes, fixe un horaire, et garde un moyen d'arrêter tout de suite.

=== exercice | À toi : combien d'utilisateurs ?
- Objectif : 1 800 commandes par heure.
- Une commande demande 6 pages.
- Par page : 0,8 s de réponse et 9,2 s de lecture.
- Combien d'utilisateurs simultanés faut-il ?
@@ Un petit calcul, comme avant un vrai projet. On veut mille huit cents commandes par heure. Chaque commande demande six pages. Pour chaque page, il faut compter huit dixièmes de seconde de réponse, et neuf secondes et deux dixièmes de lecture. Combien d'utilisateurs dois-tu simuler en même temps ?
@@ Commence par le nombre de pages par seconde. Mets la vidéo en pause, et prends une feuille.

=== points | Correction : trente utilisateurs
- 1 800 commandes x 6 = 10 800 pages par heure
- 10 800 / 3 600 = 3 pages par seconde
- 3 x (0,8 + 9,2) = 30 utilisateurs
@@ La réponse surprend souvent. Déroulons-la.
@@ Mille huit cents commandes de six pages, cela fait dix mille huit cents pages par heure.
@@ Une heure contient trois mille six cents secondes. On arrive donc à trois pages par seconde.
@@ Chaque utilisateur demande une page toutes les dix secondes. Il en faut donc trente pour obtenir trois pages par seconde. Trente, et pas mille huit cents. Voilà pourquoi on calcule avant de tirer. Si l'on ajoute les visiteurs qui n'achètent pas, il faudra bien sûr en prévoir davantage.

=== points | À retenir
- Un objectif chiffré avant le premier tir
- Des utilisateurs qui prennent le temps de lire
- Le p95 plutôt que la moyenne
- Prochain module : sécurité et accessibilité
@@ Pas de tir sans objectif. Écris le nombre d'utilisateurs, le temps acceptable et le taux d'erreurs.
@@ Imite de vraies personnes, avec des données variées et un temps de réflexion.
@@ Regarde les centiles, le débit et les erreurs ensemble. La moyenne seule cache ceux qui souffrent.
@@ Ton application est juste, et elle est rapide. Est-elle sûre ? Et tout le monde peut-il l'utiliser, même sans souris ou sans voir l'écran ? C'est le programme du prochain module.
