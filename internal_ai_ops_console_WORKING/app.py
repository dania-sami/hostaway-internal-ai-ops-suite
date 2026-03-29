from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB = "data.db"

def conn():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def init_db():
    db = conn()
    cur = db.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS leads (id INTEGER PRIMARY KEY, name TEXT, company TEXT, summary TEXT, priority TEXT, created_at TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, name TEXT, message TEXT, category TEXT, created_at TEXT)")

    db.commit()
    db.close()

@app.route("/")
def dashboard():
    db = conn()
    leads = db.execute("SELECT * FROM leads").fetchall()
    messages = db.execute("SELECT * FROM messages").fetchall()
    db.close()
    return render_template("dashboard.html", leads=leads, messages=messages)

@app.route("/add_lead", methods=["POST"])
def add_lead():
    name = request.form["name"]
    company = request.form["company"]
    summary = request.form["summary"]
    priority = "High" if "api" in summary.lower() else "Medium"

    db = conn()
    db.execute("INSERT INTO leads (name, company, summary, priority, created_at) VALUES (?, ?, ?, ?, ?)",
               (name, company, summary, priority, now()))
    db.commit()
    db.close()
    return redirect("/")

@app.route("/add_message", methods=["POST"])
def add_message():
    name = request.form["name"]
    message = request.form["message"]
    category = "Bug" if "error" in message.lower() else "General"

    db = conn()
    db.execute("INSERT INTO messages (name, message, category, created_at) VALUES (?, ?, ?, ?)",
               (name, message, category, now()))
    db.commit()
    db.close()
    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
