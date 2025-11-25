import os
import sqlite3

DB_PATH = "data/users.db"

def ensure_db():
    if not os.path.exists(DB_PATH):
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            email TEXT
        )
        """)
        # Insert sample users
        users = [
            ("alice", "alicepass", "alice@example.com"),
            ("bob", "bobpass", "bob@example.com"),
            ("charlie", "charliepass", "charlie@example.com")
        ]
        c.executemany("INSERT INTO users (username, password, email) VALUES (?, ?, ?)", users)
        conn.commit()
        conn.close()
        print("Database created at", DB_PATH)
    else:
        print("Database already exists at", DB_PATH)

if __name__ == "__main__":
    ensure_db()
