import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


def connect():
    database_path = os.getenv("DATABASE_PATH")
    if not database_path:
        raise RuntimeError("DATABASE_PATH must be set to a SQLite database file.")

    db_path = Path(database_path).expanduser()
    if not db_path.is_absolute():
        db_path = Path.cwd() / db_path
    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        schema_path = Path(__file__).with_name("init.sql")
        conn.executescript(schema_path.read_text(encoding="utf-8"))
        return conn
    except Exception:
        conn.close()
        raise


def init_db():
    """Create the database and its tables if they do not exist yet."""
    conn = connect()
    conn.close()


def select(sql, params=()):
    conn = connect()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        return cur.fetchall()
    finally:
        conn.close()


def select_one(sql, params=()):
    rows = select(sql, params)
    return rows[0] if rows else None


def execute(sql, params=()):
    conn = connect()
    try:
        cur = conn.cursor()
        cur.execute(sql, params)
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
