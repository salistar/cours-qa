# Contrat de l'API école « Virement »

Adresse : `http://localhost:8085`. Corps et réponses en JSON. Données fictives, en mémoire.

## Identification
En-tête `Authorization: Bearer <jeton>`. Trois jetons fictifs : `sara`, `omar`, `lina`. Lina est cliente premium.

| Compte | Client | Solde de départ |
|---|---|---|
| C-100 | sara | 6000,00 |
| C-101 | sara | 50,00 |
| C-200 | omar | 300,00 |
| C-300 | lina | 9000,00 |

## Adresses
| Appel | Rôle | Succès |
|---|---|---|
| `GET /sante` | Savoir si l'API répond (sans jeton) | 200 |
| `GET /comptes/{numero}` | Lire le solde d'un de ses comptes | 200 |
| `GET /comptes/{numero}/releve` | Lire le relevé (réponse plus lente) | 200 |
| `POST /virements` | Créer un virement : `source`, `cible`, `montant` | 201 |
| `GET /virements/{id}` | Lire un de ses virements | 200 |
| `DELETE /virements/{id}` | Annuler un virement en attente | 200 |
| `POST /test/reinitialiser` | Remettre les données de départ (pour les tests) | 200 |

## Règles
- **R1 Montant** : de 1,00 à 5000,00 inclus, deux décimales au maximum. Sinon 422.
- **R2 Solde** : le solde doit couvrir le montant et les frais. Sinon 409, et rien n'est débité.
- **R3 Frais** : 1,50 si le montant est strictement supérieur à 1000,00. Gratuit sinon, et toujours gratuit pour une cliente premium.
- **R4 Droits** : sans jeton connu, 401. Compte ou virement d'une autre personne, 403.
- **R5 Clé d'idempotence** : en-tête facultatif `Idempotency-Key`. Même clé et même corps : même réponse, aucun nouveau débit. Même clé et corps différent : 409.
- **R6 Compte inconnu** : 404, et rien n'est débité.
- **R7 JSON illisible** : 400.
- **R8 Annulation** : un virement de plus de 3000,00 attend une validation (`en_attente`). Il peut être annulé : le montant ET les frais sont rendus. Un virement `execute` ne s'annule pas : 409.

Une erreur a toujours la forme `{"code": "...", "message": "..."}`. Un statut 500 est toujours un défaut.
