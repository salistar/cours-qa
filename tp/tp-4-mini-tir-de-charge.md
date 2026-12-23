# TP 4. Un mini tir de charge et sa lecture

**Auteur : Idriss Kriouile, Tech Lead Automation et QA.**

**Durée :** 45 min. **Module lié :** 9. **Avant :** l'API doit tourner dans une autre fenêtre.

Tu vas trouver la limite d'une API et l'expliquer. L'outil est un petit script Python. Il sert à apprendre la lecture des résultats ; pour un vrai projet, on utilise JMeter ou un outil équivalent.

> Ne vise jamais un site qui n'est pas à toi. Même un petit tir demande une autorisation.

## 1. Mesurer un seul utilisateur

L'adresse `/comptes/C-100/releve` est plus lente que les autres. Appelle-la une fois.

```powershell
python outils/appel.py GET /comptes/C-100/releve sara
```

*Statut 200, en 60 ms environ. C'est le temps de base, sans concurrence.*

## 2. Monter par paliers

Lance trois paliers de cinq secondes : 1, 4, puis 20 utilisateurs simultanés.

```powershell
python outils/charge.py --paliers 1,4,20 --secondes 5
```

```console
Utilisateurs  Requêtes      Débit     Moyenne         p95   Erreurs
           1        88         18/s       57 ms       63 ms     0.0 %
           4       352         70/s       57 ms       75 ms     0.0 %
          20       408         78/s      251 ms      274 ms     0.0 %
```

*Ces valeurs viennent d'un tir réel ; les tiennes seront un peu différentes. Débit : demandes traitées par seconde. p95 : 95 % des réponses sont aussi rapides ou plus rapides.*

**Questions**

1. Entre 1 et 4 utilisateurs, que devient le débit ? Et le temps ?
2. Entre 4 et 20 ?
3. Combien de demandes le serveur traite-t-il à la fois ?
4. Avec 40 utilisateurs, quel temps moyen prévois-tu ?

## 3. Vérifier ta prévision

Lance le palier de 40 utilisateurs.

```powershell
python outils/charge.py --paliers 40 --secondes 5
```

*Compare la moyenne avec ta réponse à la question 4.*

## 4. Solution

1. Le débit est presque multiplié par quatre, et le temps ne bouge pas : le serveur a de la place.
2. Le débit ne monte presque plus et le temps est multiplié par plus de quatre. Les demandes attendent : une ressource est saturée.
3. Quatre. Chaque lecture dure 50 ms, donc quatre lectures à la fois donnent au plus 4 / 0,05 = 80 demandes par seconde. On mesure 78.
4. Loi de Little, sans temps de réflexion : temps = utilisateurs / débit = 40 / 78 = 0,51 s, soit environ 510 ms.

La cause est visible dans `api/serveur.py` : `BoundedSemaphore(4)` limite les lectures simultanées, comme un groupe de connexions à une base de données.

**Exercice.** Passe cette valeur à 8, redémarre l'API et relance les trois paliers. Tu changes **une seule** chose et tu rejoues le **même** tir. Le débit maximal devrait approcher 160 demandes par seconde, si ton ordinateur suit. Remets ensuite la valeur 4.

**Erreur fréquente :** conclure « l'API tient 20 utilisateurs, il n'y a aucune erreur ». Sans objectif de temps écrit avant le tir, cette phrase ne veut rien dire.

## 5. Et avec JMeter ?

Le plan équivalent contient un groupe d'utilisateurs, une requête `GET` avec l'en-tête `Authorization`, une vérification du statut et un temps de réflexion. Le tir se lance sans interface graphique :

```powershell
# -n sans interface, -t plan, -l résultats, -e -o rapport HTML dans un dossier vide
jmeter -n -t releve.jmx -l resultats.jtl -e -o rapport
```

*Cette commande suppose que JMeter est installé et que tu as créé le plan `releve.jmx`. Le rapport s'ouvre avec `rapport/index.html` : regarde d'abord les erreurs, puis le p95, puis le débit.*
