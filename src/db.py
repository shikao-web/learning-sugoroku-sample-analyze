import os
import sqlite3
from dotenv import load_dotenv
    
load_dotenv()

def connect():
    conn = sqlite3.connect(
        os.getenv("DATABASE_PATH")
    )
    return conn

def select(sql, params=()):
    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
        return rows
    finally:
        conn.close()


def select_one(sql, params=()):
    rows = select(sql, params)
    if len(rows) == 0:
        return None
    return rows[0]


def execute(sql, params=()):
    conn = connect()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()