# QA : du test au pilotage de la qualité

**Auteur : Idriss Kriouile**, ingénieur QA senior, Tech Lead Automation et QA chez ALTEN. Plus de huit ans d'expérience dans la banque, la monétique, l'ERP industriel et le retail.

Un cours vidéo en français, en 12 modules d'environ 10 minutes, avec un support écrit et quatre travaux pratiques. Il part de zéro et va jusqu'à la décision de livraison et au rôle de QA Lead. Il complète un cours de préparation à l'ISTQB sans le refaire.


[![Couverture du cours](support/couverture.jpg)](https://salistar.com/formation/qa)

- **Suivre le cours en ligne** : https://salistar.com/formation/qa
- **Support écrit** : [PDF, 22 pages](support/cours-qa.pdf)
- **Travaux pratiques et corrigés** : [archive ZIP](support/tp-qa.zip) ou dossier [tp](tp)
- **Vidéos** : 12 modules, 1 h 57 au total, dans la [publication « videos »](../../releases/tag/videos), sous-titres dans [sous-titres](sous-titres)

## Programme

| N° | Module | Objectif |
|---|---|---|
| 1 | Le rôle et la mission du QA | Savoir expliquer ce que fait un QA, à quel moment il agit et ce qu'il apporte à l'équipe. |
| 2 | Stratégie et plan de test | Construire une stratégie courte et un plan d'une page qui aident vraiment à décider. |
| 3 | Bons cas de test et scénarios Gherkin | Écrire des cas de test que tout le monde peut rejouer, puis des scénarios que le métier peut relire. |
| 4 | Rapport de bug et priorisation par les risques | Décrire un défaut que l'on peut corriger sans te rappeler, et choisir quoi tester quand le temps manque. |
| 5 | Tester une API : HTTP, statuts et contrats | Comprendre un échange HTTP et tester une API au-delà du simple « 200 OK ». |
| 6 | Données de test et environnements | Préparer des données sûres et un environnement stable, pour des résultats auxquels on peut croire. |
| 7 | Stratégie d'automatisation et pyramide des tests | Décider quoi automatiser, à quel niveau, et garder une suite de tests fiable dans le temps. |
| 8 | La qualité dans la CI/CD | Placer les bons contrôles au bon moment et construire une porte qualité que l'équipe respecte. |
| 9 | Tester la performance avec JMeter | Préparer un tir de charge réaliste, le lancer et lire les résultats sans se tromper. |
| 10 | Sécurité et accessibilité de base | Intégrer les contrôles de sécurité et d'accessibilité essentiels dans ton travail de tous les jours. |
| 11 | Indicateurs et décision de livraison | Choisir quelques indicateurs utiles, éviter les chiffres trompeurs et donner un avis de livraison clair. |
| 12 | Devenir QA Lead : équipe, communication, entretien | Organiser une équipe, faire grandir les personnes, communiquer avec clarté et réussir un entretien. |

## Comment suivre

1. Regarde un module, et mets la vidéo en pause à chaque exercice.
2. Relis le chapitre du même numéro dans `cours.md`.
3. Fais les TP dans l'ordre : le 1 après le module 5, le 2 après le module 7, le 3 après le module 8, le 4 après le module 9.

## Travaux pratiques

Il faut Python 3.10 ou plus récent, un terminal et un tableur. Aucune bibliothèque à installer.

| TP | Sujet | Durée |
|---|---|---|
| [1](tp/tp-1-explorer-une-api.md) | Explorer une API et trouver huit défauts volontaires | 1 h 30 |
| [2](tp/tp-2-cas-de-test-en-csv.md) | Prioriser, écrire des cas en CSV et les automatiser | 1 h 30 |
| [3](tp/tp-3-porte-qualite.md) | Construire une porte qualité et la brancher sur la CI | 1 h |
| [4](tp/tp-4-mini-tir-de-charge.md) | Lancer un mini tir de charge et lire les résultats | 45 min |

Démarrage rapide, depuis `tp/projet` :

```powershell
# Fenêtre 1 : démarre l'API école sur le port 8085
python api/serveur.py
# Fenêtre 2 : joue les trois cas fournis
python outils/jouer_cas.py
```

L'API est volontairement défectueuse et n'écoute que sur ta machine. Ne l'installe jamais sur un serveur public.

## Structure

```text
modules/        texte des 12 modules (diapos et narration)
cours.md        support écrit, un chapitre par module, exercices corrigés
infos.json      titre, prérequis, acquis et liste des modules
lexique.txt     prononciation des mots anglais pour la voix de synthèse
tp/             quatre TP pas à pas
tp/projet/      API école, outils, cas de test, fichiers de CI
tp/projet/solution/   API corrigée, cas et défauts du corrigé
```

## À savoir

- Les données, les jetons et les études de cas sont fictifs.
- L'API, les scripts et `ci/porte.sh` ont été exécutés en local. Les fichiers GitHub Actions, GitLab CI et Jenkins sont des points de départ, non exécutés sur un serveur. La commande JMeter n'a pas été exécutée.

## Crédits

Cours conçu par Idriss Kriouile, Ingénieur QA Senior, Test Automation et Qualité en CI/CD, aujourd'hui Tech Lead Automation & QA chez ALTEN. Textes préparés avec l'aide d'outils d'IA. Narration en voix de synthèse Kokoro, entraînée sur la voix française SIWIS (CC BY 4.0). Sous-titres synchronisés avec Whisper.
