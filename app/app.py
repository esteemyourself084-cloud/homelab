import os

import psycopg
from flask import Flask, redirect, render_template, request
from psycopg.rows import dict_row

app = Flask(__name__)


def get_db():
    return psycopg.connect(
        host="192.168.56.12",
        dbname="jobtracker",
        user="jobtracker",
        password=os.environ["DB_PASSWORD"],
        row_factory=dict_row,
    )




@app.route("/")
def home():
    with get_db() as conn:
        jobs = conn.execute("SELECT * FROM applications ORDER BY id").fetchall()
    return render_template("index.html", jobs=jobs)

@app.route("/add", methods=["POST"])
def add_application():
    with get_db() as conn:
        conn.execute(
            "INSERT INTO applications (company, role) VALUES (%s, %s)",
            (request.form["company"], request.form["role"]),
        )
    return redirect("/")

@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/about")
def about():
    return "Ibraheem"

@app.route("/applications")
def list_applications():
    with get_db() as conn:
        return conn.execute("SELECT * FROM applications ORDER BY id").fetchall()
@app.route("/status/<int:job_id>", methods=["POST"]
           )
def change_status(job_id):
    with get_db() as conn:
        conn.execute(
            "UPDATE applications SET status = %s WHERE id = %s",
            (request.form["status"], job_id),
        )
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
