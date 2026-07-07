# -*- coding: utf-8 -*-

import sqlite3
import hashlib
from pathlib import Path

# ─────────────────────────────────────────────
# DATABASE PATH
# ─────────────────────────────────────────────
DB_PATH = Path(__file__).parent.parent / "furnistyle.db"


# ─────────────────────────────────────────────
# DATABASE CLASS
# ─────────────────────────────────────────────
class Database:

    @staticmethod
    def connect():
        conn = sqlite3.connect(str(DB_PATH))
        conn.row_factory = sqlite3.Row
        return conn


# ─────────────────────────────────────────────
# CREATE TABLE
# ─────────────────────────────────────────────
def init_db():
    conn = Database.connect()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'Employee',
            created TEXT DEFAULT (datetime('now', 'localtime'))
        )
        """
    )
    conn.commit()
    conn.close()


# ─────────────────────────────────────────────
# HASH PASSWORD
# ─────────────────────────────────────────────
def _hash(password: str):
    return hashlib.sha256(password.encode()).hexdigest()


# ─────────────────────────────────────────────
# REGISTER USER
# ─────────────────────────────────────────────
def register_user(
    nombre: str,
    apellido: str,
    email: str,
    password: str,
    role: str,
):
    init_db()

    try:
        conn = Database.connect()
        conn.execute(
            """
            INSERT INTO users (
                first_name,
                last_name,
                email,
                password,
                role
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                nombre.strip(),
                apellido.strip(),
                email.strip().lower(),
                _hash(password),
                role,
            ),
        )
        conn.commit()
        conn.close()

        return {
            "success": True,
            "message": "Account created successfully."
        }

    except sqlite3.IntegrityError:
        return {
            "success": False,
            "message": "This email is already registered."
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"Error: {e}"
        }


# ─────────────────────────────────────────────
# LOGIN USER
# ─────────────────────────────────────────────
def login_user(email: str, password: str):
    init_db()

    conn = Database.connect()
    row = conn.execute(
        """
        SELECT * FROM users
        WHERE email = ?
        AND password = ?
        """,
        (
            email.strip().lower(),
            _hash(password),
        ),
    ).fetchone()
    conn.close()

    if row:
        return {
            "success": True,
            "usuario": {
                "id":              row["id"],
                "nombre":          row["first_name"],
                "apellido":        row["last_name"],
                "nombre_completo": f"{row['first_name']} {row['last_name']}",  # ← AGREGADO
                "username":        row["email"],                                # ← AGREGADO
                "email":           row["email"],
                "role":            row["role"],
                "rol":             row["role"],                                 # ← AGREGADO (main.py usa 'rol')
            },
        }

    return {
        "success": False,
        "message": "Invalid email or password."
    }