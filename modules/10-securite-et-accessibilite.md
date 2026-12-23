# 10. Sécurité et accessibilité de base
> Intégrer les contrôles de sécurité et d'accessibilité essentiels dans ton travail de tous les jours.

=== titre | Sécurité et accessibilité
Protéger tout le monde, n'exclure personne
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Deux sujets font souvent peur aux testeurs, et finissent repoussés à la dernière semaine : la sécurité et l'accessibilité. Pourtant, tu peux déjà trouver beaucoup de problèmes avec des gestes simples. Ce module te donne ces gestes, et aussi les limites à ne pas dépasser.

=== comparaison | Deux sujets, une même question
## Sécurité
- Qui peut entrer sans y être invité ?
- On pense à la personne malveillante
## Accessibilité
- Qui reste dehors alors qu'il est invité ?
- On pense à la personne empêchée
@@ Pourquoi réunir ces deux sujets ? Parce qu'ils parlent tous les deux d'une porte.
@@[g] La sécurité se demande qui peut entrer sans y être invité. On imagine une personne curieuse, ou franchement malveillante, qui n'utilise pas l'application comme prévu.
@@[d] L'accessibilité se demande qui reste dehors, alors qu'il est invité. Une personne aveugle, une personne qui n'utilise pas de souris, ou simplement quelqu'un en plein soleil avec un écran illisible.
@@ Dans les deux cas, l'équipe a imaginé un seul type d'utilisateur : quelqu'un comme elle. Ton rôle est d'inviter les autres dans la discussion.

=== points | Première règle : ne jamais dépasser le cadre
- Seulement sur un système autorisé
- Accord écrit, périmètre et dates
- Pas de données réelles copiées
- Une faille se signale en privé
@@ Commençons par la règle la plus importante. Tester la sécurité d'un système sans autorisation est interdit, même avec de bonnes intentions.
@@ Tu testes donc uniquement un système dont ton équipe est responsable, ou pour lequel tu as reçu un accord. La curiosité n'est pas une autorisation.
@@ Pour tout ce qui ressemble à une attaque, comme un balayage automatique, il faut un accord écrit. Il précise ce que tu as le droit de toucher, et à quelles dates.
@@ Si tu découvres que tu peux lire les données d'un client, arrête-toi. Une seule preuve suffit. N'en télécharge pas mille pour impressionner.
@@ Et signale la faille en privé, à la bonne personne. Pas dans le canal général de l'entreprise. Une faille publiée avant sa correction est un cadeau pour les attaquants.

=== schema | Tester un droit avec deux comptes
```mermaid
flowchart LR
  S["Sara"] -->|"son compte"| A["C-100"]
  S -->|"compte d'Omar"| B["C-200"]
  V["Visiteur"] --> A
  A --> R1["200 pour Sara, 401 sans jeton"]
  B --> R2["403 attendu"]
```
@@ Voici le test de sécurité le plus rentable du métier. Il ne demande aucun outil spécial, seulement deux comptes d'essai.
@@[S,A,R1] Sara lit son propre compte : c'est permis. Un visiteur sans jeton essaie la même adresse : c'est refusé. Jusqu'ici, presque toutes les équipes y pensent.
@@[S,B,R2] Maintenant, Sara reste connectée, et elle change simplement le numéro du compte dans l'adresse. Elle demande celui d'Omar. On attend un refus. Dans notre API école, elle obtient le solde. Tu l'as vu dès le premier module.
@@ Ce problème s'appelle un contrôle d'accès défaillant. Il occupe la première place du Top dix de l'OWASP, dans son édition deux mille vingt-cinq. L'OWASP est une organisation de référence qui classe les grands risques des applications web. Fais ce test pour chaque adresse qui contient un numéro.

=== tableau | Six contrôles de sécurité à ta portée
| Contrôle | Comment | Attendu |
|---|---|---|
| Droits | Changer un numéro | Refus |
| Session | Se déconnecter, revenir en arrière | Page protégée |
| Essais répétés | Dix mots de passe faux | Ralentissement ou blocage |
| Messages | Compte connu ou inconnu | Même message |
| Saisie | Texte avec des balises | Affiché tel quel |
| Journaux | Chercher un mot de passe | Rien trouvé |
@@ Voici six contrôles que tu peux ajouter dès demain à tes tests, sur un système autorisé.
@@[1,2] Les droits, nous venons de les voir. Pour la session, déconnecte-toi, puis utilise le bouton retour du navigateur. Les données privées ne doivent plus être accessibles. C'est important sur un ordinateur partagé.
@@[3,4] Entre dix fois un mauvais mot de passe. L'application doit ralentir ou bloquer, sinon un programme peut en essayer des milliers. Et le message ne doit pas révéler si le compte existe. Identifiants incorrects suffit largement.
@@[5] Écris du texte contenant des balises, celles que les pages web utilisent. L'application doit l'afficher comme du simple texte. Si elle l'exécute, un attaquant peut glisser son propre programme dans la page des autres.
@@[6] Enfin, regarde dans les journaux de l'application. Aucun mot de passe et aucun numéro de carte ne doit s'y trouver.

=== schema | Des contrôles tout au long de la chaîne
```mermaid
flowchart LR
  C["Code"] --> S["Analyse du code"]
  C --> D["Bibliothèques connues"]
  S --> R["Recette"]
  D --> R
  R --> W["Balayage autorisé"]
  W --> X["Test par un expert"]
```
@@ Tes contrôles à la main ne suffisent pas. La chaîne automatique peut en faire d'autres, à chaque version.
@@[C,S] Un outil lit le code et signale les constructions dangereuses. On parle d'analyse statique, car le programme n'est pas lancé.
@@[D] Un autre regarde les bibliothèques utilisées. Une application moderne contient beaucoup de code écrit par d'autres. Si l'une de ces briques possède une faille connue, il faut la mettre à jour.
@@[R,W] En recette, un outil peut explorer l'application en marche et chercher des faiblesses classiques. Toujours avec un accord.
@@[X] Et pour les systèmes sensibles, on fait appel à un expert en tests d'intrusion. Tu ne le remplaces pas. Mais grâce à ton travail, il passera son temps sur les problèmes difficiles, et pas sur les évidences.

=== points | Les secrets dans tes propres tests
- Aucun mot de passe écrit dans le code
- Des secrets rangés dans le coffre de la CI
- Des comptes de test avec peu de droits
- Un secret publié se remplace, il ne s'efface pas
@@ Un mot sur nos propres erreurs. Les tests aussi peuvent ouvrir une porte aux attaquants.
@@ N'écris jamais un vrai mot de passe dans un test. Le code est copié sur tous les ordinateurs de l'équipe, et parfois publié par accident.
@@ Les outils de CI possèdent un coffre pour les secrets. Le test demande la valeur au moment de l'exécution, et elle n'apparaît pas dans le code.
@@ Donne à tes comptes de test uniquement les droits nécessaires. Un compte de test administrateur, avec un mot de passe facile, est une invitation.
@@ Et si un secret est parti dans le dépôt, le supprimer ne suffit pas. L'historique le garde. Il faut le désactiver, puis en créer un nouveau. Préviens l'équipe tout de suite, sans chercher un coupable.

=== quiz | Un message trop bavard
La page de connexion affiche : « Ce compte existe, mais le mot de passe est faux. » Quel est le problème ?
A. Le message est trop long
B. Il confirme à un attaquant que le compte existe
C. Aucun, il aide l'utilisateur
Réponse : B
@@ Une page de connexion affiche ce message : ce compte existe, mais le mot de passe est faux. Où est le problème ? Il est trop long ? Il confirme à un attaquant que le compte existe ? Ou il n'y a aucun problème, puisqu'il aide l'utilisateur ?
@@ Imagine un programme qui essaie un million d'adresses, une par une.
@@ C'est la réponse B. Le programme obtient la liste des comptes réels, et il peut ensuite se concentrer sur eux. La réponse C n'est pas absurde : il y a bien un équilibre à trouver entre aide et protection. Un message neutre, avec un lien vers la récupération du mot de passe, répond aux deux besoins.

=== definition | L'accessibilité
Accessibilité numérique
Permettre à toute personne, avec ou sans handicap, d'utiliser un service : le percevoir, le comprendre et agir.
Repères : les règles internationales WCAG et, en France, le RGAA.
@@ Passons à l'autre côté de la porte. L'accessibilité permet à chacun d'utiliser un service : le percevoir, le comprendre, et agir dessus.
@@ Elle aide les personnes en situation de handicap, et beaucoup d'autres. Celui qui a un bras dans le plâtre, celle qui porte un enfant, ou toi, avec un vieux téléphone au soleil. Il existe des règles internationales, appelées WCAG, et une méthode de contrôle française, le RGAA. En Europe, une loi s'applique à de nombreux produits et services depuis juin deux mille vingt-cinq.

=== exercice | Un test de deux minutes
- Ouvre un site que tu utilises souvent.
- Pose ta souris et n'y touche plus.
- Avance avec Tab, valide avec Entrée.
- Essaie d'aller jusqu'à une action utile.
@@ Voici mon test préféré, car il change le regard en deux minutes. Ouvre un site que tu utilises souvent, puis éloigne ta souris. Avance avec la touche tabulation, reviens avec majuscule et tabulation, et valide avec entrée.
@@ Essaie d'atteindre une action utile, comme une recherche ou un achat. Note l'endroit où tu te perds. Mets la vidéo en pause, et lance-toi.

=== points | Ce que tu as sans doute remarqué
- Où suis-je ? Le repère visuel est invisible
- L'ordre saute d'un bout à l'autre de la page
- Une fenêtre s'ouvre et te retient prisonnier
- Un bouton ne répond qu'à la souris
@@ Alors, jusqu'où es-tu allé ? Voici les quatre problèmes les plus courants.
@@ Tu ne sais plus où tu es. L'élément actif devrait être entouré d'un cadre bien visible. Certains sites le suppriment pour faire joli.
@@ L'ordre n'a aucun sens. Tu passes du menu au pied de page, puis tu reviens au milieu.
@@ Une fenêtre s'ouvre, et la touche échap ne la ferme pas. Pour une personne sans souris, la visite s'arrête ici.
@@ Un élément ressemble à un bouton, mais le clavier l'ignore. Techniquement, ce n'est pas un vrai bouton. C'est un défaut comme un autre : il se décrit, il se corrige et il se reteste.

=== comparaison | Le ticket d'accessibilité
## Trop vague
- Le site n'est pas accessible
- À améliorer pour les personnes aveugles
## Utile
- Le bouton Payer est ignoré par la touche Tab
- Sans souris, impossible de terminer l'achat
- Attendu : bouton atteint, activé par Entrée
@@ Comment signaler un tel problème ? Exactement comme les autres.
@@[g] Dire que le site n'est pas accessible ne mène à rien. Le développeur ne sait pas par où commencer, et le ticket dormira pendant des mois.
@@[d] Décris plutôt un fait précis. Le bouton payer est ignoré par le clavier. Puis l'impact : sans souris, personne ne peut acheter. Écrit ainsi, ce n'est plus un petit détail de confort. C'est un parcours vital bloqué, donc une sévérité haute.

=== code | Un champ muet, un champ qui parle
```html
<!-- Muet : un lecteur d'écran ne sait pas à quoi sert ce champ -->
<input type="text" placeholder="Montant">

<!-- Clair : l'étiquette est reliée au champ par le même identifiant -->
<label for="montant">Montant du virement, en euros</label>
<input id="montant" type="text" inputmode="decimal"
       aria-describedby="aide-montant">
<p id="aide-montant">De 1 à 5 000 euros</p>
```
@@ Regardons un exemple dans le code d'une page. Une personne aveugle utilise un lecteur d'écran, un logiciel qui lit la page à voix haute.
@@[1-2] Le premier champ contient seulement un texte gris, qui disparaît dès que l'on commence à écrire. Selon les outils, il sera mal annoncé, ou pas du tout. Et même une personne qui voit très bien peut oublier ce qu'elle devait saisir.
@@[4-5] Le second possède une vraie étiquette, reliée au champ. Elle est toujours visible, et le logiciel la lit. En plus, cliquer sur l'étiquette active le champ, ce qui aide sur un téléphone.
@@[6-8] L'aide est reliée elle aussi. La personne entend la règle avant de se tromper. Ce petit changement ne coûte presque rien, si l'on y pense dès le début.

=== tableau | Outil automatique ou contrôle humain
| Point | Un outil voit | Un humain vérifie |
|---|---|---|
| Image | Texte présent ou non | Le texte est-il juste ? |
| Contraste | Le rapport des couleurs | Est-ce lisible au soleil ? |
| Champ | Une étiquette existe | Est-elle claire ? |
| Clavier | Peu de choses | Le parcours complet |
@@ Peut-on automatiser tout cela ? En partie. Des outils gratuits analysent une page en quelques secondes, et on peut les brancher dans la chaîne de CI.
@@[1] Un outil voit qu'une image possède un texte de remplacement. Il ne voit pas que ce texte dit image numéro trois, ce qui n'aide personne.
@@[2,3] Il mesure le contraste entre deux couleurs, et il repère un champ sans étiquette. Ce sont des vérifications précieuses, et il ne se lasse pas.
@@[4] En revanche, il ne parcourt pas l'application au clavier comme une vraie personne. Un score de cent sur cent ne prouve donc pas que ton site est accessible. L'outil nettoie le terrain, l'humain fait le chemin. Et si tu le peux, invite des personnes concernées à essayer.

=== points | À retenir
- Teste seulement ce que tu as le droit de tester
- Deux comptes suffisent pour contrôler les droits
- Pose la souris pendant deux minutes
- Prochain module : indicateurs et livraison
@@ La sécurité commence par le respect du cadre. Sans autorisation, on ne teste pas.
@@ Avec deux comptes d'essai, tu peux déjà trouver le défaut de sécurité le plus courant : lire les données de quelqu'un d'autre.
@@ Avec un clavier et deux minutes, tu sais si une personne sans souris peut utiliser ton application.
@@ Tu sais maintenant tester sous tous les angles. Il reste à répondre à la question que tout le monde attend : peut-on livrer ? Le prochain module parle d'indicateurs et de décision.
