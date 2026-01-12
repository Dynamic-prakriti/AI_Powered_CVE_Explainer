import sqlite3
import os
from datetime import datetime, timedelta
from config import TTL_DAYS

DB_PATH = "kb/vulnerabilities.db"

def init_db():
    os.makedirs("kb", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vulnerabilities (
        cve_id TEXT PRIMARY KEY,
        explanation TEXT,
        created_at TEXT,
        expires_at TEXT
    )
    """)
    conn.commit()
    conn.close()

def save_cve(cve_id, explanation):
    now = datetime.utcnow()
    expires = now + timedelta(days=TTL_DAYS)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    INSERT OR REPLACE INTO vulnerabilities
    VALUES (?, ?, ?, ?)
    """, (cve_id, explanation, now.isoformat(), expires.isoformat()))
    conn.commit()
    conn.close()

def load_cve_if_valid(cve_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    SELECT explanation, expires_at
    FROM vulnerabilities
    WHERE cve_id = ?
    """, (cve_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return None

    explanation, expires_at = row
    if datetime.utcnow() < datetime.fromisoformat(expires_at):
        return explanation

    return None

def list_all_cves():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    SELECT cve_id, explanation, created_at
    FROM vulnerabilities
    ORDER BY created_at DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows
