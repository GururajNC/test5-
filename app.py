from flask import Flask, render_template, request, redirect, session, send_file
import sqlite3
import os
import random
import string

app = Flask(__name__)
app.secret_key = "very_insecure_key"

DATABASE = "users.db"
UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT,
        role TEXT,
        bio TEXT
    )
    """)

    cursor.execute("DELETE FROM users")

    users = [
        ("admin", "admin123", "admin", "I am admin"),
        ("user1", "pass1", "user", "Hello"),
        ("user2", "pass2", "user", "Hi there"),
    ]

    for u in users:
        cursor.execute("INSERT INTO users (username, password, role, bio) VALUES (?, ?, ?, ?)", u)

    conn.commit()
    conn.close()

init_db()

def random_string(n=10):
    return ''.join(random.choice(string.ascii_letters) for _ in range(n))

@app.route('/')
def home():
    return redirect("/login")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")

        conn = get_db()
        cursor = conn.cursor()

        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        user = cursor.execute(query).fetchone()

        if user:
            session['user'] = username
            session['role'] = user['role']
            return redirect("/dashboard")
        else:
            return "Invalid login"

    return render_template("login.html")

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    user = request.args.get("user", session['user'])
    query = f"SELECT * FROM users WHERE username='{user}'"
    data = cursor.execute(query).fetchone()

    return render_template("dashboard.html", user=data)

@app.route('/admin')
def admin():
    if 'user' not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    users = cursor.execute("SELECT * FROM users").fetchall()

    return "<br>".join([str(dict(u)) for u in users])

@app.route('/search', methods=['GET'])
def search():
    keyword = request.args.get("q", "")

    conn = get_db()
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username LIKE '%{keyword}%'"
    results = cursor.execute(query).fetchall()

    return str([dict(r) for r in results])

@app.route('/update', methods=['POST'])
def update():
    username = request.form.get("username")
    bio = request.form.get("bio")

    conn = get_db()
    cursor = conn.cursor()

    query = f"UPDATE users SET bio='{bio}' WHERE username='{username}'"
    cursor.execute(query)
    conn.commit()

    return "Updated"

@app.route('/delete')
def delete():
    username = request.args.get("user")

    conn = get_db()
    cursor = conn.cursor()

    query = f"DELETE FROM users WHERE username='{username}'"
    cursor.execute(query)
    conn.commit()

    return f"{username} deleted"

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['file']
        filename = file.filename
        path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(path)
        return f"Uploaded {filename}"

    return '''
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="file">
        <button>Upload</button>
    </form>
    '''

@app.route('/files')
def files():
    files = os.listdir(UPLOAD_FOLDER)
    return "<br>".join(files)

@app.route('/download')
def download():
    filename = request.args.get("file")
    path = os.path.join(UPLOAD_FOLDER, filename)
    return send_file(path)

@app.route('/echo')
def echo():
    msg = request.args.get("msg")
    return f"<h1>{msg}</h1>"

@app.route('/profile')
def profile():
    username = request.args.get("user")
    conn = get_db()
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username='{username}'"
    user = cursor.execute(query).fetchone()
    return str(dict(user)) if user else "Not found"

@app.route('/change_password', methods=['POST'])
def change_password():
    username = request.form.get("username")
    new_pass = request.form.get("password")
    conn = get_db()
    cursor = conn.cursor()
    query = f"UPDATE users SET password='{new_pass}' WHERE username='{username}'"
    cursor.execute(query)
    conn.commit()
    return "Password changed"

@app.route('/debug')
def debug():
    return str(session)

@app.route('/logout')
def logout():
    session.clear()
    return redirect("/login")

def useless_function_1():
    data = [random.randint(1, 100) for _ in range(50)]
    return sum(data)

def useless_function_2():
    s = ""
    for i in range(100):
        s += random.choice(string.ascii_letters)
    return s

def useless_function_3():
    d = {}
    for i in range(50):
        d[i] = random.randint(1, 100)
    return d

def useless_function_4():
    return [i*i for i in range(100)]

def useless_function_5():
    return {str(i): i*i for i in range(100)}

if __name__ == "__main__":
    app.run(debug=True)
