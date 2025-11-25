import sqlite3
def get_db():
    conn = sqlite3.connect("notes.db", check_same_thread=False)
    return conn

db = get_db()
cursor = db.cursor()

# Создание таблиц
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tg_id INTEGER UNIQUE,
    name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    text TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

db.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS category (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER,
    text TEXT,
    FOREIGN KEY (category_id) REFERENCES category(id)
)
""")
db.commit()


def get_or_create_user(tg_id, name):
    cursor.execute("SELECT * FROM users WHERE tg_id = ?", (tg_id,))
    user = cursor.fetchone()

    if user:
        return user

    cursor.execute("INSERT INTO users (tg_id, name) VALUES (?, ?)", (tg_id, name))
    db.commit()

    cursor.execute("SELECT * FROM users WHERE tg_id = ?", (tg_id,))
    return cursor.fetchone()

def category_add(user_id, text):
    cursor.execute("INSERT INTO category (user_id, text) VALUES (?, ?)", (user_id, text))
    db.commit()
def add_note(user_id, text):
    cursor.execute("INSERT INTO notes (user_id, text) VALUES (?, ?)", (user_id, text))
    db.commit()

def get_notes(user_id):
    cursor.execute("SELECT id, text, created_at FROM notes WHERE user_id = ?", (user_id,))
    return cursor.fetchall()
def category_list(user_id):
    cursor.execute("SELECT id, text, created_at FROM category WHERE user_id = ?", (user_id))
    return cursor.fetchall()

def delete_note(note_id, user_id):
    cursor.execute("DELETE FROM notes WHERE id = ? AND user_id = ?", (note_id, user_id))
    db.commit()
def category_del(category_id, user_id):
    cursor.execute("DELETE FROM category WHERE id = ? AND user_id = ?", (category_id, user_id))
    db.commit()
