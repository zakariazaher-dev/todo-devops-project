# To-do List : projet DevOps

![CI](https://github.com/zakariazaher-dev/todo-devops-project/actions/workflows/ci.yml/badge.svg)

Application web de gestion de tâches, construite pour mettre en pratique un cycle DevOps complet : code versionné, tests automatisés, conteneurisation et intégration continue.

## Aperçu

<img width="1433" height="799" alt="screenshot" src="https://github.com/user-attachments/assets/8708a112-751b-4e6d-8b7e-de336bed59cd" />


## Fonctionnalités

- Ajouter, terminer et supprimer des tâches
- Priorités (haute, moyenne, basse) avec tri automatique
- Filtres : toutes, en cours, terminées
- Barre de progression et suppression des tâches terminées

## Stack technique

| Domaine | Outils |
|---|---|
| Backend | Python, Flask |
| Base de données | SQLite |
| Tests | pytest |
| Conteneurisation | Docker, Gunicorn |
| CI/CD | GitHub Actions |

## Pipeline CI/CD

    git push  ->  GitHub Actions  ->  Tests (pytest)  ->  Build de l'image Docker

À chaque push sur `main`, le workflow installe les dépendances, exécute les tests, puis construit l'image Docker. Si une étape échoue, le pipeline s'arrête.

## Lancer le projet en local

    git clone https://github.com/zakariazaher-dev/todo-devops-project.git
    cd todo-devops-project
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements-dev.txt
    python app.py

L'application est disponible sur http://127.0.0.1:5001

## Lancer avec Docker

    docker build -t todo-app .
    docker run -d --name todo -p 8080:5001 -v todo-data:/data todo-app

L'application est disponible sur http://localhost:8080 (les données sont conservées dans un volume Docker).

## Lancer les tests

    pytest

## Structure du projet

    .
    ├── app.py                  # application Flask
    ├── templates/index.html    # interface
    ├── tests/test_app.py       # tests automatisés
    ├── Dockerfile              # image Docker
    ├── requirements.txt        # dépendances de production
    ├── requirements-dev.txt    # dépendances de développement
    └── .github/workflows/ci.yml  # pipeline CI

## Prochaines étapes

- Déploiement automatique sur un hébergeur cloud
- Infrastructure as Code avec Terraform
- Monitoring avec Prometheus et Grafana

## Auteur

Zakariae Zaher
