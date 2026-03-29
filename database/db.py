import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / 'database.db'

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            login TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            surname TEXT NOT NULL,
            name TEXT NOT NULL,
            middlename TEXT,
            role TEXT NOT NULL DEFAULT 'user'
        )
    ''')

    conn.commit()
    conn.close()

init_db()