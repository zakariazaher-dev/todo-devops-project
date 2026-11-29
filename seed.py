"""Remplit la base avec des tâches d'exemple (démos et captures d'écran)."""
from app import get_db, init_db

SAMPLES = [
    ("Configurer le pipeline GitHub Actions", "haute", 1),
    ("Écrire les tests avec pytest", "haute", 1),
    ("Conteneuriser l'application avec Docker", "haute", 1),
    ("Publier le projet sur LinkedIn", "haute", 0),
    ("Déployer l'application en ligne", "moyenne", 0),
    ("Ajouter le monitoring avec Grafana", "moyenne", 0),
    ("Apprendre Terraform", "basse", 0),
    ("Mettre à jour mon CV", "basse", 0),
]


def seed():
    init_db()
    with get_db() as conn:
        conn.execute("DELETE FROM tasks")
        conn.executemany(
            "INSERT INTO tasks (title, priority, done) VALUES (?, ?, ?)", SAMPLES
        )
    print(f"{len(SAMPLES)} tâches d'exemple ajoutées.")


if __name__ == "__main__":
    seed()
