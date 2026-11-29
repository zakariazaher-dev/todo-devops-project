import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB = os.environ.get("TODO_DB", "todo.db")
PRIORITIES = ("haute", "moyenne", "basse")


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS tasks ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "title TEXT NOT NULL, "
            "done INTEGER NOT NULL DEFAULT 0)"
        )
        columns = [row["name"] for row in conn.execute("PRAGMA table_info(tasks)")]
        if "priority" not in columns:
            conn.execute(
                "ALTER TABLE tasks ADD COLUMN priority TEXT NOT NULL DEFAULT 'moyenne'"
            )


@app.route("/")
def index():
    current = request.args.get("filter", "all")
    with get_db() as conn:
        all_tasks = conn.execute(
            "SELECT * FROM tasks ORDER BY done ASC, "
            "CASE priority WHEN 'haute' THEN 0 WHEN 'moyenne' THEN 1 ELSE 2 END, "
            "id DESC"
        ).fetchall()

    if current == "active":
        tasks = [t for t in all_tasks if not t["done"]]
    elif current == "done":
        tasks = [t for t in all_tasks if t["done"]]
    else:
        current = "all"
        tasks = all_tasks

    total = len(all_tasks)
    done_count = sum(1 for t in all_tasks if t["done"])
    return render_template(
        "index.html",
        tasks=tasks,
        current=current,
        total=total,
        done_count=done_count,
    )


@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    priority = request.form.get("priority", "moyenne")
    if priority not in PRIORITIES:
        priority = "moyenne"
    if title:
        with get_db() as conn:
            conn.execute(
                "INSERT INTO tasks (title, priority) VALUES (?, ?)", (title, priority)
            )
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    with get_db() as conn:
        conn.execute("UPDATE tasks SET done = 1 - done WHERE id = ?", (task_id,))
    return redirect(request.referrer or url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return redirect(request.referrer or url_for("index"))


@app.route("/clear", methods=["POST"])
def clear_done():
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE done = 1")
    return redirect(url_for("index"))


init_db()

if __name__ == "__main__":
    app.run(debug=True, port=5001)