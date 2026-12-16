import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "uk_app.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Создаёт таблицы и наполняет их тестовыми данными (если БД пустая)."""
    conn = get_connection()
    cur = conn.cursor()
    with open(os.path.join(BASE_DIR, "schema.sql"), encoding="utf-8") as f:
        cur.executescript(f.read())

    cur.execute("SELECT COUNT(*) FROM user")
    if cur.fetchone()[0] == 0:
        with open(os.path.join(BASE_DIR, "seed.sql"), encoding="utf-8") as f:
            cur.executescript(f.read())
    conn.commit()
    conn.close()