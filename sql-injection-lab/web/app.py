from flask import Flask, request, render_template_string, g
import sqlite3
import os

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), "data", "users.db")

def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DB_PATH)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()

@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>SQL Injection Learning Lab</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f4f7fb; margin: 0; padding: 0; }
            .container {
                max-width: 700px; margin: 80px auto; background: white; padding: 30px;
                border-radius: 12px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            }
            h1 { text-align: center; color: #222; }
            ul { list-style: none; padding: 0; }
            ul li { margin: 15px 0; }
            a {
                display: block; padding: 14px 20px; background: #0059ff; color: white;
                text-decoration: none; border-radius: 8px; transition: 0.2s;
            }
            a:hover { background: #003fcc; }
            .safe { background: #00a84f; }
            .safe:hover { background: #007e3a; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>SQL Injection Learning Lab</h1>
            <ul>
                <li><a href="/search">🔎 Search Users (Vulnerable)</a></li>
                <li><a href="/login">🔐 Login (Vulnerable)</a></li>
                <li><a class="safe" href="/safe-login">🛡 Safe Login (Parameterized)</a></li>
            </ul>
        </div>
    </body>
    </html>
    """

@app.route("/search", methods=["GET", "POST"])
def search():
    query = ""
    results = []
    if request.method == "POST":
        query = request.form.get("q", "")
        db = get_db()
        sql = f"SELECT id, username, email FROM users WHERE username LIKE '%{query}%'"
        try:
            cur = db.execute(sql)
            results = cur.fetchall()
        except Exception as e:
            results = [{"error": str(e)}]

    template = """
    <html>
    <head>
        <style>
            body { font-family: Arial; background: #f4f7fb; }
            .card {
                width: 500px; margin: 50px auto; padding: 25px; background: white;
                border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            }
            input {
                padding: 10px; width: 70%; border-radius: 6px;
                border: 1px solid #aaa; margin-right: 10px;
            }
            button {
                padding: 10px 20px; background: #0059ff; color: white;
                border: none; border-radius: 6px; cursor: pointer;
            }
            button:hover { background: #003fcc; }
            a { color: #0059ff; }
            pre { background: #eee; padding: 10px; border-radius: 6px; }
        </style>
    </head>
    <body>
        <div class="card">
            <h2>Search Users (VULNERABLE)</h2>
            <form method="post">
                <input name="q" placeholder="search username">
                <button type="submit">Search</button>
            </form>
            <pre>{{results}}</pre>
            <a href="/">⬅ Back</a>
        </div>
    </body>
    </html>
    """
    return render_template_string(template, results=[dict(r) for r in results])

@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        username = request.form.get("username","")
        password = request.form.get("password","")
        db = get_db()
        sql = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        cur = db.execute(sql)
        user = cur.fetchone()
        if user:
            message = f"Welcome {user['username']} — email: {user['email']}"
        else:
            message = "Invalid credentials"

    template = """
    <html>
    <head>
        <style>
            body { font-family: Arial; background: #f4f7fb; }
            .card {
                width: 500px; margin: 60px auto; padding: 25px; background: white;
                border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            }
            input {
                padding: 10px; width: 90%; margin-bottom: 10px;
                border-radius: 6px; border: 1px solid #aaa;
            }
            button {
                padding: 10px 20px; background: #d90000; color: white;
                border: none; border-radius: 6px; cursor: pointer;
            }
            button:hover { background: #a30000; }
            a { color: #0059ff; }
        </style>
    </head>
    <body>
        <div class="card">
            <h2>Login (VULNERABLE)</h2>
            <form method="post">
                <input name="username" placeholder="username"><br>
                <input name="password" placeholder="password"><br>
                <button type="submit">Login</button>
            </form>
            <p>{{message}}</p>
            <a href="/">⬅ Back</a>
        </div>
    </body>
    </html>
    """
    return render_template_string(template, message=message)

@app.route("/safe-login", methods=["GET", "POST"])
def safe_login():
    message = ""
    if request.method == "POST":
        username = request.form.get("username","")
        password = request.form.get("password","")
        db = get_db()
        sql = "SELECT * FROM users WHERE username = ? AND password = ?"
        cur = db.execute(sql, (username, password))
        user = cur.fetchone()
        if user:
            message = f"(SAFE) Welcome {user['username']} — email: {user['email']}"
        else:
            message = "(SAFE) Invalid credentials"

    template = """
    <html>
    <head>
        <style>
            body { font-family: Arial; background: #f4f7fb; }
            .card {
                width: 500px; margin: 60px auto; padding: 25px; background: white;
                border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            }
            input {
                padding: 10px; width: 90%; margin-bottom: 10px;
                border-radius: 6px; border: 1px solid #aaa;
            }
            button {
                padding: 10px 20px; background: #00a84f; color: white;
                border: none; border-radius: 6px; cursor: pointer;
            }
            button:hover { background: #007e3a; }
            a { color: #0059ff; }
        </style>
    </head>
    <body>
        <div class="card">
            <h2>Login (SAFE - PARAMETERIZED)</h2>
            <form method="post">
                <input name="username" placeholder="username"><br>
                <input name="password" placeholder="password"><br>
                <button type="submit">Login</button>
            </form>
            <p>{{message}}</p>
            <a href="/">⬅ Back</a>
        </div>
    </body>
    </html>
    """
    return render_template_string(template, message=message)
