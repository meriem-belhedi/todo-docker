import os
import time
import psycopg2
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )

def init_db():
    for _ in range(10):
        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS tasks (id SERIAL PRIMARY KEY, title TEXT NOT NULL)")
            conn.commit()
            conn.close()
            return
        except psycopg2.OperationalError:
            time.sleep(2)
    raise RuntimeError("Base de données inaccessible")

PAGE = """
<h1>Ma liste de tâches</h1>
<form method="post" action="/add">
  <input name="title" placeholder="Nouvelle tâche" required>
  <button>Ajouter</button>
</form>
<ul>
{% for t in tasks %}
  <li>{{ t[1] }}
    <form method="post" action="/delete/{{ t[0] }}" style="display:inline">
      <button>Supprimer</button>
    </form>
  </li>
{% endfor %}
</ul>
"""

@app.route("/")
def index():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title FROM tasks ORDER BY id")
    tasks = cur.fetchall()
    conn.close()
    return render_template_string(PAGE, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (title) VALUES (%s)", (request.form["title"],))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.commit()
    conn.close()
    return redirect("/")

init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
