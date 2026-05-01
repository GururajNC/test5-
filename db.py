import sqlite3
import random
import string

DB_NAME = "users.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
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
        ("user1", "pass1", "user", "Hello world"),
        ("user2", "pass2", "user", "Testing user"),
        ("guest", "guest", "user", "Guest account"),
    ]

    for u in users:
        cursor.execute(
            "INSERT INTO users (username, password, role, bio) VALUES (?, ?, ?, ?)", u
        )

    conn.commit()
    conn.close()

def generate_random_users(n=50):
    conn = get_connection()
    cursor = conn.cursor()

    for _ in range(n):
        username = ''.join(random.choices(string.ascii_lowercase, k=6))
        password = ''.join(random.choices(string.ascii_letters, k=8))
        role = "user"
        bio = "Random bio"

        cursor.execute(
            "INSERT INTO users (username, password, role, bio) VALUES (?, ?, ?, ?)",
            (username, password, role, bio)
        )

    conn.commit()
    conn.close()

def fetch_all_users():
    conn = get_connection()
    cursor = conn.cursor()
    users = cursor.execute("SELECT * FROM users").fetchall()
    conn.close()
    return users

def delete_user(username):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"DELETE FROM users WHERE username='{username}'"
    cursor.execute(query)
    conn.commit()
    conn.close()

def update_bio(username, bio):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"UPDATE users SET bio='{bio}' WHERE username='{username}'"
    cursor.execute(query)
    conn.commit()
    conn.close()

def search_users(keyword):
    conn = get_connection()
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username LIKE '%{keyword}%'"
    results = cursor.execute(query).fetchall()
    conn.close()
    return results

if __name__ == "__main__":
    init_db()
    generate_random_users(20)
