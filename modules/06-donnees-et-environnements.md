# 6. Données de test et environnements
> Préparer des données sûres et un environnement stable, pour des résultats auxquels on peut croire.

=== titre | Données et environnements
La scène avant le spectacle
@@ Ici Idriss Kriouile, Tech Lead Automation et QA. Un test peut être parfaitement écrit et donner quand même un résultat faux. La cause ? De mauvaises données, ou un environnement en désordre. Dans ce module, tu vas apprendre à préparer la scène avant le spectacle.

=== points | Quand la scène est mal préparée
- Le test passe le matin et échoue l'après-midi
- Deux testeurs modifient le même compte
- La version installée n'est pas la bonne
- Une vraie adresse de client reçoit un message de test
@@ Commençons par quatre situations que beaucoup d'équipes connaissent. Aucune ne vient d'un défaut du produit.
@@ Le test passe le matin et échoue l'après-midi. Entre les deux, quelqu'un a vidé le compte utilisé. Tu vas chercher un défaut qui n'existe pas.
@@ Deux testeurs travaillent sur le même client fictif. L'un change l'adresse, l'autre la vérifie. Chacun pense que l'application est folle.
@@ La version installée est celle de la semaine dernière. Tu passes deux heures à décrire des défauts déjà corrigés.
@@ Et la pire : un message de test part vers un vrai client, parce que la base contenait de vraies adresses. Là, ce n'est plus une perte de temps, c'est un incident.

=== schema | Les environnements d'un projet
```mermaid
flowchart LR
  D["Poste du développeur"] --> I["Intégration"]
  I --> R["Recette"]
  R --> P["Production"]
  R -.- S["Services simulés"]
```
@@ Un environnement, c'est un endroit où l'application est installée, avec sa configuration et ses données. Une version traverse en général plusieurs environnements.
@@[D,I] Elle naît sur le poste du développeur. Puis elle rejoint l'intégration, où l'on rassemble le travail de tout le monde. C'est souvent agité, et c'est normal.
@@[R,S] Ensuite vient la recette. Elle doit ressembler à la production autant que possible. C'est là que l'on joue les tests importants. Les services extérieurs, comme une banque, y sont souvent simulés.
@@[P] Enfin la production, avec les vrais clients. On y fait seulement des contrôles sans danger, prévus à l'avance.
@@ Le point essentiel : c'est exactement le même programme qui avance d'une case à l'autre. Seule la configuration change. Si l'on reconstruit l'application à chaque étape, on ne livre pas ce que l'on a testé.

=== points | Les cinq contrôles avant de tester
- La version affichée est celle attendue
- L'application répond à une demande simple
- Les services dont elle dépend répondent
- Les données de départ sont en place
- L'heure et le fuseau sont corrects
@@ Avant de lancer cent tests, prends une minute pour contrôler la scène. Cinq vérifications, faciles à automatiser.
@@ La version. Une application sérieuse affiche son numéro quelque part. S'il n'est pas visible, demande qu'on l'ajoute. C'est un petit travail qui fait gagner des heures.
@@ Une réponse simple. Notre API école possède une adresse de santé. Si elle ne répond pas, inutile d'aller plus loin.
@@ Les dépendances. L'application peut répondre, alors que la base de données ou le service de paiement est arrêté.
@@ Les données. Le compte de Sara existe-t-il, avec le bon solde ? Sinon, tous les tests qui l'utilisent vont échouer d'un seul coup.
@@ L'heure, enfin. Une horloge décalée fait expirer des jetons et fausse les dates. Quand tout échoue sans raison apparente, pense à elle.

=== tableau | Quatre façons d'obtenir des données
| Méthode | Avantage | Limite |
|---|---|---|
| Créées par le test | Isolées, toujours fraîches | Demande un accès |
| Inventées en masse | Aucune vraie personne | Moins réalistes |
| Copie masquée | Réaliste | Risque de fuite |
| Jeu de référence | Répétable | Vieillit, se partage mal |
@@ D'où viennent les données ? Il existe quatre grandes façons de les obtenir. Souvent, on les combine.
@@[1] Ma préférée : chaque test crée les siennes. Il ouvre un compte tout neuf, avec un nom unique, il fait son travail, et il nettoie. Personne ne peut le gêner. Il faut simplement une adresse d'API ou un script pour créer vite.
@@[2] Les données inventées par un programme remplissent une base avec des milliers de clients imaginaires. C'est idéal pour tester une recherche ou des temps de réponse. Mais la vraie vie est plus tordue que notre imagination.
@@[3] La copie masquée part de la production, et on y remplace les noms, les adresses, les numéros. C'est réaliste, mais dangereux si le masquage est incomplet. Elle demande un contrôle strict.
@@[4] Le jeu de référence est un petit ensemble connu, que l'on restaure avant chaque campagne. C'est exactement ce que fait notre API école, avec ses quatre comptes.

=== comparaison | Données partagées ou isolées
## Partagées
- Un seul compte pour tous
- Les tests se gênent
- L'ordre d'exécution compte
- Échecs incompréhensibles
## Isolées
- Un compte neuf par test
- Tests en parallèle possibles
- Ordre sans importance
- Échec facile à comprendre
@@ Insistons sur l'isolement, car c'est la source la plus fréquente de tests qui échouent au hasard.
@@[g] Imagine une seule brosse à dents pour toute une colonie de vacances. Voilà ce qu'est un compte partagé. Le premier test vire de l'argent, le deuxième trouve un solde inattendu, et il échoue. Lancé seul, il passe. Tu deviens fou.
@@[d] Avec des données isolées, chacun a la sienne. Tu peux lancer dix tests en même temps, dans n'importe quel ordre. Quand un test échoue, tu sais que la cause est à l'intérieur de son histoire, et pas dans celle du voisin.

=== code | Préparer, agir, vérifier
```python
import uuid

def nouveau_client():
    # Une partie aléatoire rend le nom unique à chaque test.
    suffixe = uuid.uuid4().hex[:8]
    return {
        "nom": f"Test-{suffixe}",
        "email": f"test-{suffixe}@example.test",
        "solde": 100,
    }

client = nouveau_client()
print(client["email"])
```
@@ Voici une petite fonction qui fabrique un client unique. Elle est courte, et tu peux la reprendre dans presque tous tes projets.
@@[3-5] À chaque appel, elle tire une suite de lettres et de chiffres au hasard. Deux tests lancés au même instant n'auront pas le même nom.
@@[6-10] Le nom commence par le mot test. Si une donnée reste dans la base par accident, tout le monde voit d'où elle vient, et on peut la supprimer sans crainte.
@@[8] Regarde l'adresse e-mail. Elle se termine par point test. Cette terminaison est réservée aux essais : aucun vrai message ne pourra jamais y arriver. N'invente jamais une adresse chez un vrai fournisseur, elle appartient peut-être à quelqu'un.

=== points | Les données auxquelles on oublie de penser
- Les noms avec accents, tirets et apostrophes
- Les textes très longs, ou d'une seule lettre
- Le 29 février et le changement d'heure
- La liste vide, et la liste de dix mille lignes
@@ Un nom comme Jean Dupont passe partout. C'est justement pour cela qu'il est un mauvais testeur. Voici des données plus méchantes.
@@ Essaie un prénom accentué, un nom composé, une apostrophe. Beaucoup d'applications affichent encore des signes étranges à la place d'un simple accent.
@@ Essaie un nom de soixante lettres, puis un nom d'une seule lettre. Le premier casse souvent la mise en page, le second est parfois refusé, alors qu'il existe vraiment des personnes avec un nom très court.
@@ Pour les dates, pense au vingt-neuf février, au dernier jour de l'année et à la nuit du changement d'heure. Un virement programmé à deux heures trente, cette nuit-là, peut partir deux fois, ou jamais.
@@ Et les quantités. Une liste vide doit afficher un message clair, pas une page blanche. Une liste de dix mille lignes doit rester utilisable. Entre les deux, presque tout fonctionne, et on n'apprend rien.

=== points | Les données personnelles ne sont pas un jouet
- N'utilise que le strict nécessaire
- Ne copie pas la production telle quelle
- Pour les cartes : les numéros d'essai du prestataire
- Pas de vrai client dans un tableur ou un ticket
@@ Parlons maintenant de la loi, et du respect des gens. En Europe, le règlement sur les données personnelles s'appelle le RGPD. Il s'applique aussi aux tests.
@@ Première règle : n'utiliser que le nécessaire. Pour tester un calcul de frais, tu n'as besoin ni d'une date de naissance ni d'une adresse.
@@ Deuxième règle : ne jamais copier la production telle quelle en recette. La recette est moins protégée, et beaucoup plus de personnes y ont accès.
@@ Troisième règle, pour le paiement. Les prestataires fournissent des numéros de carte d'essai. Ils simulent un succès, un refus, une carte expirée. Une vraie carte n'a rien à faire dans un test.
@@ Dernière règle : attention aux copies que tu oublies. Un tableur sur ton bureau, une capture dans un ticket, un message dans la discussion de l'équipe. Les données y vivent des années.

=== quiz | Anonymiser ou presque
On remplace chaque nom par un numéro, et on garde la table de correspondance. Ces données sont-elles anonymes ?
A. Oui, les noms ont disparu
B. Non, on peut retrouver la personne
C. Oui, si la table est dans un autre dossier
Réponse : B
@@ Question piège. Une équipe remplace chaque nom de client par un numéro, et elle garde la table qui permet de retrouver qui est qui. Les données sont-elles anonymes ? Oui, car les noms ont disparu ? Non ? Ou oui, si la table est rangée ailleurs ?
@@ Demande-toi simplement si quelqu'un, quelque part, peut encore retrouver la personne.
@@ C'est la réponse B. Tant qu'un lien existe, ce sont encore des données personnelles. On parle de pseudonymisation. C'est une bonne protection, mais la loi continue de s'appliquer, même si la table est rangée dans un autre dossier. L'anonymisation, elle, est définitive : plus personne ne peut revenir en arrière.

=== schema | Simuler un service extérieur
```mermaid
flowchart LR
  T["Test"] --> A["Application"]
  A --> S["Faux service bancaire"]
  S --> O["Réponse normale"]
  S --> L["Réponse très lente"]
  S --> K["Panne"]
```
@@ Ton application dépend d'une banque. Peux-tu demander à la banque de tomber en panne mardi à dix heures, pour ton test ? Non. Alors tu la remplaces par une doublure.
@@[T,A,S] Le faux service écoute à la même place que le vrai, et il répond comme on le lui demande. L'application ne voit pas la différence.
@@[O,L,K] Tu choisis alors le scénario : une réponse normale, une réponse qui met trente secondes, ou aucune réponse. Tu testes enfin les situations les plus rares, quand tu veux, et autant de fois que tu veux.
@@ Un avertissement, tout de même. La doublure répète ce que tu lui as appris. Si le vrai service change, elle continue de te rassurer. Il faut donc garder quelques contrôles réguliers avec le vrai service.

=== exercice | À toi : la recette en désordre
- Cas d'école : la recette est en panne deux jours par semaine.
- Quatre testeurs partagent dix comptes.
- Personne ne sait quelle version est installée.
- Propose trois actions, dans l'ordre.
@@ Voici un cas d'école, à résoudre comme un responsable. L'environnement de recette tombe en panne deux jours par semaine. Quatre testeurs se partagent dix comptes. Et personne ne sait quelle version est installée. Tu peux lancer trois actions. Lesquelles, et dans quel ordre ?
@@ Pense à ce qui est rapide, et à ce qui permettra de convaincre ta direction. Mets la vidéo en pause.

=== points | Correction : trois actions, dans l'ordre
- Afficher la version, contrôler la santé avant les tests
- Donner des comptes séparés à chaque testeur
- Noter les heures perdues et leur cause
@@ Voici ma proposition. Elle commence par le plus rapide.
@@ Cette semaine, on affiche la version et on ajoute un contrôle de santé. S'il échoue, aucun test ne démarre. On arrête immédiatement de chercher de faux défauts.
@@ La semaine suivante, chacun reçoit ses propres comptes, avec son prénom dans le nom. Plus tard, un script les créera à la demande.
@@ Et dès aujourd'hui, on note les heures perdues. Quatre personnes bloquées deux jours, cela fait huit journées de travail par semaine. Quand tu présentes ce nombre, tu ne te plains plus. Tu montres un coût, et tu proposes une solution. Remarque que je n'ai pas commencé par acheter un nouvel outil.

=== points | À retenir
- Un résultat dépend aussi de la scène
- Chaque test crée ses propres données
- Protège les personnes réelles
- Prochain module : l'automatisation
@@ Un test vaut ce que valent ses données et son environnement. Contrôle la scène avant d'accuser le produit.
@@ Laisse chaque test créer ses propres données, avec un nom unique et facile à reconnaître.
@@ Ne joue jamais avec des données de vraies personnes. Des données inventées font presque toujours l'affaire.
@@ Tu as maintenant de bons cas, de bonnes données et une scène propre. Tu peux passer à la vitesse supérieure : l'automatisation. C'est le prochain module, et il va t'éviter quelques erreurs coûteuses.
