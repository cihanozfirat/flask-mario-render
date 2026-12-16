import sqlite3
from pathlib import Path
from flask import g

DATABASE = str(Path(__file__).resolve().parent / "pyramids.db")


def get_db():
    db = getattr(g, "_database", None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db


def close_connection(exception):
    db = getattr(g, "_database", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            height INTEGER NOT NULL,
            pyramid TEXT NOT NULL
        )
    """)
    db.commit()


def insert_submission(name, height, pyramid):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO submissions (name, height, pyramid) VALUES (?, ?, ?)",
        (name, height, pyramid),
    )
    db.commit()


def get_submissions():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT name, height, pyramid FROM submissions ORDER BY id DESC")
    return cursor.fetchall()
