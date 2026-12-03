"""One data layer: a single SQLite database shared by every workflow."""
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY, name TEXT, email TEXT, phone TEXT);
CREATE TABLE IF NOT EXISTS products  (id INTEGER PRIMARY KEY, name TEXT, unit TEXT, shelf_life_days INTEGER, on_hand REAL DEFAULT 0);
CREATE TABLE IF NOT EXISTS transactions (id INTEGER PRIMARY KEY, date TEXT, amount REAL, description TEXT,
    vendor TEXT, category TEXT, confidence REAL, source TEXT);
CREATE TABLE IF NOT EXISTS invoices (id INTEGER PRIMARY KEY, customer_id INTEGER, issued TEXT, due TEXT,
    amount REAL, paid_on TEXT, status TEXT DEFAULT 'open');
CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, customer_id INTEGER, job_type TEXT, est_hours REAL,
    actual_hours REAL, est_materials REAL, actual_materials REAL, quote_total REAL, won INTEGER);
CREATE TABLE IF NOT EXISTS market_sales (id INTEGER PRIMARY KEY, date TEXT, market TEXT, crop TEXT,
    brought REAL, sold REAL, price REAL);
CREATE TABLE IF NOT EXISTS approvals (id INTEGER PRIMARY KEY, created TEXT, workflow TEXT, kind TEXT,
    payload TEXT, status TEXT DEFAULT 'pending', decided TEXT, reason TEXT);
CREATE TABLE IF NOT EXISTS audit_log (id INTEGER PRIMARY KEY, ts TEXT, actor TEXT, action TEXT, detail TEXT);
"""

def connect(path: str | Path = "openworks.db") -> sqlite3.Connection:
    conn = sqlite3.connect(str(path), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn
