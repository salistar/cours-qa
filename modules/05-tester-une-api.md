# 5. Tester une API : HTTP, statuts et contrats
> Comprendre un échange HTTP et tester une API au-delà du simple « 200 OK ».

=== titre | Tester une API
HTTP, statuts, contrats et droits
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. J'ai travaillé sur des tests d'API qui portaient sur plus de deux millions de transactions par jour. À cette échelle, une petite erreur dans une API se répète des milliers de fois. Dans ce module, tu vas apprendre à lire un échange et à l'attaquer avec méthode.

=== definition | L'API
API
Une interface qui permet à un programme de demander un service à un autre programme.
Ton application de météo ne calcule rien : elle interroge une API qui lui renvoie la température.
@@ Pense à un serveur dans un restaurant. Tu ne rentres pas dans la cuisine. Tu passes une commande avec un menu précis, et on t'apporte un plat, ou une explication si le plat n'est plus disponible.
@@ L'API joue ce rôle entre deux programmes. Ton application de météo ne mesure rien du tout. Elle demande la température à une API, elle reçoit un nombre, et elle dessine un joli soleil. Si tu testes l'API, tu testes la cuisine avant de t'occuper de la décoration.

=== schema | Un échange HTTP
```mermaid
sequenceDiagram
  participant C as Client
  participant A as API
  C->>A: POST /virements + jeton + corps
  A->>A: vérifier les règles
  A-->>C: 201 + virement créé
```
@@ HTTP est le langage commun du web. Un échange, c'est toujours une question et une réponse.
@@ La question contient une méthode, ici POST, qui demande de créer quelque chose. Elle contient une adresse, le jeton qui prouve ton identité, et un corps, c'est-à-dire les données du virement.
@@ L'API contrôle ses règles : l'identité, les droits, le montant, le solde. Puis elle répond avec un statut, un nombre de trois chiffres, et un corps. Ton travail de testeur porte sur ces trois choses : le statut, le contenu, et ce qui a vraiment changé derrière.

=== tableau | Les quatre méthodes à connaître
| Méthode | Sens | Exemple | Si on répète ? |
|---|---|---|---|
| GET | Lire | Lire un compte | Rien ne change |
| POST | Créer | Créer un virement | Peut créer un doublon |
| PUT | Remplacer | Mettre à jour une adresse | Même état final |
| DELETE | Supprimer | Annuler un virement | Même état final |
@@ Quatre méthodes couvrent la plupart des besoins. Regarde surtout la dernière colonne, elle cache beaucoup de défauts.
@@[1] GET sert à lire. Il ne doit rien modifier. Si le solde bouge parce que tu l'as consulté, il y a un gros problème.
@@[2] POST sert à créer. Si tu l'envoies deux fois, tu risques d'obtenir deux virements. C'est la méthode la plus dangereuse quand le réseau coupe au mauvais moment.
@@[3,4] PUT remplace, DELETE supprime. Répéter la même demande laisse le système dans le même état qu'une seule. On dit que l'opération est idempotente. Mot compliqué, idée simple : appuyer deux fois sur le bouton de l'ascenseur ne fait pas venir deux ascenseurs.

=== tableau | Lire un statut en une seconde
| Statut | Ce qu'il dit |
|---|---|
| 200, 201 | C'est fait, ou c'est créé |
| 400, 422 | Ta demande est mal formée, ou refusée par une règle |
| 401 | Je ne sais pas qui tu es |
| 403 | Je sais qui tu es, mais tu n'as pas le droit |
| 404 | Cela n'existe pas |
| 409 | Conflit avec l'état actuel |
| 500 | Le serveur a échoué |
@@ Le statut donne le verdict en trois chiffres. Le premier chiffre suffit à s'orienter. Deux, c'est un succès. Quatre, c'est un problème dans la demande. Cinq, c'est un problème du serveur.
@@[1,2] Deux cents et deux cent un sont les bonnes nouvelles. Quatre cents signale une demande illisible. Quatre cent vingt-deux signale une demande lisible, mais refusée par une règle. Certaines équipes utilisent quatre cents pour les deux : c'est le contrat qui décide.
@@[3,4] Quatre cent un et quatre cent trois sont souvent confondus. Au premier, le gardien ne te connaît pas. Au second, il te connaît très bien, et il refuse de t'ouvrir cette porte.
@@[5,6] Quatre cent quatre, la chose n'existe pas. Quatre cent neuf, il y a un conflit : par exemple, le solde ne suffit pas, ou le virement est déjà parti.
@@[7] Et cinq cents. Retiens cette règle simple : quoi que tu envoies, même n'importe quoi, un statut cinq cents est un défaut à signaler. Le serveur doit savoir dire non proprement.

=== quiz | Quel statut attends-tu ?
Omar est connecté. Il demande à lire un compte de Sara, qui existe.
A. 401
B. 403
C. 200, avec un compte vide
Réponse : B
@@ Vérifions. Omar est bien connecté. Il demande à lire un compte qui existe, mais qui appartient à Sara. Attends-tu un statut quatre cent un, un statut quatre cent trois, ou un statut deux cents avec un compte vide ?
@@ Pense au gardien. Est-ce qu'il connaît Omar ? Et est-ce qu'il doit lui ouvrir ?
@@ C'est la réponse B, quatre cent trois. L'API connaît Omar, et lui refuse l'accès. Quatre cent un serait faux, puisqu'il est identifié. Un succès avec un compte vide tromperait tout le monde. Note que certaines API répondent quatre cent quatre, pour ne même pas révéler que le compte existe. C'est acceptable, si le contrat le dit.

=== terminal | Le défaut du compte inconnu
```console
PS> python outils/appel.py GET /comptes/C-100 sara
{ "compte": "C-100", "solde": 5900.0 }
PS> python outils/appel.py POST /virements sara source=C-100
    cible=C-999 montant=10
Statut : 500
{
  "code": "erreur_interne",
  "message": "Erreur du serveur."
}
PS> python outils/appel.py GET /comptes/C-100 sara
{ "compte": "C-100", "solde": 5890.0 }
```
@@ Appliquons cela à notre API. L'affichage est mis en forme pour tenir à l'écran, mais les valeurs viennent d'une vraie exécution. Sara a cinq mille neuf cents euros.
@@[3-8] Elle envoie dix euros vers un compte qui n'existe pas. On attend un statut quatre cent quatre. On reçoit cinq cents. Premier défaut, déjà bon à signaler.
@@[9-10] Mais ne t'arrête pas là. Relis le solde. Il a baissé de dix euros. L'argent a quitté le compte, et il n'est arrivé nulle part. Le vrai défaut n'est pas le statut, c'est l'argent perdu.
@@ Voilà pourquoi je répète toujours la même chose : après chaque refus, vérifie que rien n'a changé. Un test qui regarde seulement le statut aurait classé ce défaut comme mineur.

=== points | La liste de contrôle d'une API
- Le succès : statut, contenu et effet
- Les règles : frontières et combinaisons
- Les droits : sans jeton, avec celui d'un autre
- Les entrées bizarres : vide, texte, négatif
- La répétition : deux fois la même demande
- Les pannes : lenteur, service absent
@@ Comment être sûr de ne rien oublier ? Avec une liste, toujours la même. Six familles, pour chaque adresse de l'API.
@@ Le succès d'abord : le bon statut, le bon contenu, et le bon effet. Le virement est créé, et les deux soldes ont bougé du bon montant.
@@ Les règles ensuite. Tu connais déjà la technique : les frontières, et les combinaisons de conditions, comme le montant et le profil premium.
@@ Les droits. Essaie sans jeton, puis avec le jeton de quelqu'un d'autre. Cette famille est la plus oubliée, et elle cache les défauts les plus graves.
@@ Les entrées bizarres. Un champ absent, un texte à la place d'un nombre, un montant négatif. Un montant négatif accepté, c'est de l'argent volé dans l'autre sens.
@@ La répétition. La même demande, deux fois de suite, puis deux fois au même instant si tu en as les moyens.
@@ Et les pannes. Que se passe-t-il si un service dont l'API dépend met trente secondes à répondre ? Elle doit abandonner proprement, et ne pas laisser le client dans le doute.

=== schema | Rejouer sans débiter deux fois
```mermaid
sequenceDiagram
  participant C as Client
  participant A as API
  C->>A: virement 50, clé K1
  A--xC: réponse perdue
  C->>A: virement 50, clé K1
  A-->>C: même virement V-1, un seul débit
```
@@ Attardons-nous sur la répétition. Sara envoie un virement. L'API le fait, mais la réponse se perd dans un tunnel, quelque part dans le métro. Le téléphone croit que rien ne s'est passé, et il réessaie.
@@ Sans protection, Sara paie deux fois. La solution classique s'appelle une clé d'idempotence. Le téléphone choisit une clé unique, et il la renvoie à chaque nouvel essai.
@@ L'API reconnaît la clé, et elle répond avec le virement déjà créé, sans nouveau débit. Tu dois tester trois situations : même clé et même demande, même clé et montant différent, puis deux envois en même temps. Dans notre API école, le premier cas échoue déjà. Tu en as vu le ticket au module précédent.

=== comparaison | Le contrat : une promesse écrite
## Ce qu'il fixe
- Les adresses et les méthodes
- Les champs et leurs types
- Les statuts possibles
## Ce que tu testes
- Champ obligatoire présent
- Type et format respectés
- Ancien client toujours servi
@@ D'où viennent tous ces résultats attendus ? Du contrat. C'est la promesse que l'API fait aux programmes qui l'utilisent. Il est souvent écrit dans un format standard appelé OpenAPI.
@@[g] Il liste les adresses, les champs, leurs types et les statuts. Lis-le avant de tester. S'il est vague, ta première anomalie concerne le contrat lui-même.
@@[d] Ensuite, tu vérifies que la promesse est tenue. Imagine qu'un développeur renomme le champ solde. L'API marche toujours, mais toutes les applications qui lisaient ce champ se cassent. On appelle cela une rupture de contrat.
@@ Quand plusieurs équipes s'échangent des données, on automatise ce contrôle avec des tests de contrat. Le consommateur décrit ce dont il a besoin, et le fournisseur vérifie, à chaque changement, qu'il le fournit encore.

=== points | Avec quel outil envoyer tes requêtes ?
- Explorer : un client graphique, comme Postman ou Bruno
- Comprendre un vrai site : l'onglet réseau du navigateur
- Rejouer chaque jour : du code, dans le dépôt du projet
@@ Tu te demandes peut-être quel outil utiliser. Cela dépend du moment.
@@ Pour explorer, un client graphique est très confortable. Tu modifies un champ, tu envoies, tu regardes. Tu apprends vite comment l'API réagit.
@@ Pour comprendre un site existant, ouvre les outils de développement de ton navigateur, et regarde l'onglet réseau. Tu verras passer toutes les demandes que la page envoie, avec leurs statuts et leurs durées.
@@ Et pour rejouer les tests chaque jour, écris du code, rangé à côté de l'application. Il est relu, versionné, et lancé automatiquement. L'outil change, mais les questions à poser restent les mêmes.

=== code | Un test d'API qui vérifie l'essentiel
```python
from appel import appeler

appeler("POST", "/test/reinitialiser")
demande = {"source": "C-100", "cible": "C-999", "montant": 10}

statut, corps, _ = appeler("POST", "/virements", "sara", demande)
_, compte, _ = appeler("GET", "/comptes/C-100", "sara")

assert statut == 404, f"statut {statut}"
assert corps["code"] == "compte_inconnu"
assert compte["solde"] == 6000, "argent débité à tort"
```
@@ Voici un test automatique complet, en Python. Une douzaine de lignes, et pourtant il contient tout ce que nous venons de dire.
@@[3-4] On remet les données de départ, puis on prépare la demande. Le compte cible n'existe pas, et c'est voulu.
@@[6-7] On envoie le virement, puis on relit le compte de Sara. Cette deuxième demande est la plus importante du test.
@@[9-11] Trois vérifications. Le statut, le code d'erreur, et le solde. Chaque ligne porte un message clair, pour que la personne qui lira l'échec demain matin comprenne tout de suite. Sur notre API, ce test échoue dès la première vérification. Sur la version corrigée, il passe.

=== exercice | À toi : cinq tests pour une annulation
- Un virement de plus de 3 000 est en attente : on peut l'annuler.
- Le montant et les frais sont alors rendus.
- Un virement exécuté ne s'annule pas.
- Écris cinq tests pour DELETE /virements/V-1.
@@ À toi. Dans notre API, un virement en attente peut être annulé, et le client récupère son montant et ses frais. Un virement déjà exécuté ne s'annule pas. Écris cinq tests pour cette adresse.
@@ Sers-toi de la liste : succès, règles, droits, entrées bizarres, répétition. Mets la vidéo en pause.

=== points | Correction : les cinq tests
- En attente : annulé, solde revenu à 6 000
- Exécuté : refus 409, solde inchangé
- Virement d'Omar annulé par Sara : refus 403
- Virement inexistant : 404
- Annuler deux fois : un seul remboursement
@@ Voici mes cinq tests, un par famille.
@@ Le succès. J'annule, je vérifie le nouvel état, puis je relis le solde. Il doit être revenu exactement au point de départ, frais compris. Notre API oublie les frais, et ce test le montre.
@@ La règle. Un virement déjà exécuté est refusé avec un conflit, et aucun compte ne bouge.
@@ Le droit. Sara essaie d'annuler le virement d'Omar. L'API doit refuser.
@@ L'entrée bizarre. Un numéro de virement qui n'existe pas donne un statut quatre cent quatre, et surtout pas une erreur du serveur.
@@ La répétition. J'annule deux fois. Si l'argent est rendu deux fois, le client s'enrichit à chaque clic.

=== points | À retenir
- Statut, contenu, effet : toujours les trois
- Un 500 est toujours un défaut
- Teste les droits et la répétition
- Prochain module : données et environnements
@@ Devant une API, vérifie toujours trois choses : le statut, le contenu, et l'effet réel.
@@ Un statut cinq cents est un défaut, même si ta demande était absurde.
@@ N'oublie jamais les droits et la répétition. C'est là que se cachent les défauts qui coûtent le plus cher.
@@ Pour rejouer ces tests chaque jour, il te faut des données fiables et un endroit stable où les lancer. C'est exactement le sujet du prochain module.
