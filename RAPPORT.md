# Rapport de Projet : Architecture Microservices (Viveris Carbone)

## 1. Introduction
Ce projet a été réalisé dans le cadre du cours d'Architecture Microservice (temps alloué : 16 heures). Il s'agit du backend de l'application **Viveris Carbone**, une plateforme permettant le suivi de l'empreinte carbone, la gamification écologique, et les interactions communautaires.

L'objectif principal a été de déconstruire un backend initialement monolithique pour le transformer en une véritable **architecture orientée microservices** (shared-nothing) orchestrée par une Gateway.

## 2. Validation du Cahier des Charges

L'API répond à toutes les contraintes techniques exigées par le projet :

- ✅ **Gestion de plusieurs types d'objets** : Nous manipulons des Utilisateurs (`users`), des Défis (`challenges`), des Émissions de carbone (`emissions`), et des Relations d'amitié (`friends`).
- ✅ **Requêtes API classiques** : Implémentation complète des méthodes `GET`, `POST`, `PUT`, et `DELETE` (ex: modification de mot de passe en PUT, suppression de compte en DELETE, création de défi en POST).
- ✅ **Pagination & Filtrage** : Implémentés par exemple sur l'endpoint `GET /api/challenges/recommendations?limit=10&offset=0&category=transport&completed=false`.
- ✅ **Navigation dans l'arborescence** : Structuration hiérarchique des URLs (ex: `GET /api/users/me/stats` ou `POST http://localhost:8080/api/challenges/7c00950e-2c29-48b9-9c45-d6320367acc9/toggle`).
- ✅ **Documentation OpenAPI 3** : Générée dynamiquement via Swagger UI par FastAPI, accessible sur la route `/docs` de chaque microservice.
- ✅ **Validation des données** : Assurée de manière stricte par **Pydantic** (l'équivalent Python de Joi), qui valide les types, les limites (ex: `le=50` pour la limite de pagination) et les schémas d'entrée/sortie.
- ✅ **Conteneurisation Docker** : L'ensemble du projet (API Gateway + 5 microservices + Frontend) est packagé et se lance via une simple commande `docker-compose up --build`.
- ✅ **Tests** : L'API a été rigoureusement testée manuellement via **Postman** (gestion des JWT, headers, CORS, etc.).

## 3. Choix Techniques et Décisions d'Architecture

- **FastAPI (Python 3.11)** : Choisi pour sa rapidité (asynchrone), son intégration native de Pydantic pour la validation des données, et sa génération automatique de la documentation OpenAPI.
- **API Gateway (Nginx)** : Utilisé comme reverse proxy sur le port `8080`. Nginx intercepte toutes les requêtes du frontend et fait du routage dynamique basé sur l'URL (ex: `/auth/` vers `auth-service`, `/api/challenges/` vers `gamification-service`).
- **Authentification JWT "Stateless"** : Pour éviter que le service d'authentification ne devienne un point de défaillance unique (goulot d'étranglement), chaque microservice vérifie les signatures JWT localement via une librairie partagée et la même clé secrète. Aucun appel réseau vers l'API Auth n'est requis pour valider un token.
- **Séparation Stricte (Shared-Nothing)** : Chaque microservice possède son propre `Dockerfile`, son propre fichier `requirements.txt`, et son propre point d'entrée `main.py`.

## 4. Difficultés Rencontrées

1. **Configuration du Contexte Docker** : Lors du passage aux microservices, Docker tentait de charger les environnements virtuels Python locaux (`venv`), ce qui provoquait des erreurs à cause de liens symboliques cassés. La solution a été d'implémenter des règles récursives strictes dans le `.dockerignore` (`**/venv/`, `**/env/`).
2. **Gestion des CORS** : Nous avons eu un conflit où Nginx et FastAPI tentaient tous les deux d'ajouter les headers CORS (`Access-Control-Allow-Origin`), provoquant des erreurs dans le navigateur. La décision architecturale a été de retirer la gestion des CORS d'Nginx et de laisser les Middlewares FastAPI s'en charger.
3. **Routage Nginx vs FastAPI** : Quelques bugs de discordance entre les préfixes de routeurs (ex: FastAPI exposait `/api/challenges/` mais Nginx tentait de router `/api/gamification/`). Un alignement strict des URI a été nécessaire.

## 5. Répartition du Travail

- **Youssef Effat** : Déploiement Docker, configuration de l'API Gateway Nginx, extraction du service d'Authentification.
- **Abdoullah Ichou** : Conception du User Service, mise en place des algorithmes de pagination et de filtrage.
- **Yassine Ammi** : Extraction des services Gamification et Community, gestion de l'authentification Stateless (JWT).
- **Younes Boukhsaye** : Rédaction de la documentation, validation des schémas Pydantic, et tests Postman.

## 6. Retour sur le Cours (Anonyme)

**Les (+) :**
- L'approche très pratique du cours qui permet de se confronter aux vrais problèmes d'infrastructure (orchestration Docker, réseau entre conteneurs).
- La liberté de choisir la stack technique (FastAPI s'est révélé extrêmement adapté).

**Les (-) :**
- Le debug inter-services peut vite devenir laborieux au début, notamment lorsqu'une requête échoue sans que l'on sache si c'est la Gateway ou le microservice sous-jacent qui pose problème. Une introduction plus poussée aux outils de tracing distribué aurait pu être intéressant
