import os
from flask import Flask, render_template, request, redirect, url_for
from flask_wtf.csrf import CSRFProtect
from database import init_db, get_db_connection

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise ValueError("SECRET_KEY не задан")

csrf = CSRFProtect(app)

init_db()


@app.route("/")
def home():
    conn = get_db_connection()

    tasks = conn.execute("""
    SELECT * FROM tasks
    ORDER BY
        CASE priority
            WHEN 'high' THEN 1
            WHEN 'medium' THEN 2
            WHEN 'low' THEN 3
            ELSE 4
        END
""").fetchall()

    total_tasks = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]

    completed_tasks = conn.execute(
        "SELECT COUNT(*) FROM tasks WHERE completed = 1"
    ).fetchone()[0]

    active_tasks = total_tasks - completed_tasks

    conn.close()

    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        active_tasks=active_tasks,
        completed_tasks=completed_tasks,
    )


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    priority = request.form.get("priority", "medium")

    if priority not in ["high", "medium", "low"]:
        priority = "medium"

    if len(title) > 150:
        return redirect(url_for("home"))

    if title:
        conn = get_db_connection()

        conn.execute(
            "INSERT INTO tasks (title, priority) VALUES (?, ?)", (title, priority)
        )

        conn.commit()
        conn.close()

    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    conn = get_db_connection()

    conn.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


@app.route("/edit/<int:task_id>", methods=["POST"])
def edit_task(task_id):
    new_title = request.form.get("title", "").strip()

    if not new_title or len(new_title) > 150:
        return redirect(url_for("home"))

    conn = get_db_connection()

    conn.execute("UPDATE tasks SET title = ? WHERE id = ?", (new_title, task_id))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    conn = get_db_connection()

    conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
