# Application To-Do avec Docker Compose

## Objectif
Conteneuriser une application web de liste de tâches (Flask) avec une base PostgreSQL et un volume persistant, configurée par variables d'environnement.

## Architecture
Navigateur -> conteneur Flask (port 5000) -> conteneur PostgreSQL -> volume `pgdata`

## Installation
```bash
cp .env.example .env      # puis modifier le mot de passe
docker compose up -d --build
```

## Utilisation
- Accès : http://localhost:5000 (ou http://IP_MACHINE:5000)
- État : `docker compose ps`
- Logs : `docker compose logs -f`
- Arrêter : `docker compose down`
- Relancer : `docker compose up -d`

## Test de persistance
1. Ajouter des tâches dans l'application
2. `docker compose down`
3. `docker compose up -d`
4. Vérifier que les tâches sont toujours présentes

Attention : `docker compose down -v` supprime le volume et donc les données.

## Technologies
Docker, Docker Compose, Flask (Python), PostgreSQL 16
