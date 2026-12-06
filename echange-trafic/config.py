import hashlib, random, sqlite3
from flask import session

DB_PATH = "liens.db"
REQUIRED_SECONDS = 10
POINTS_PER_VIEW = 10
POINTS_PER_CYCLE = 10
SIGNUP_BONUS_POINTS = 1000

TARIFFS = [
    {"id": "pack_10", "price": "10€", "points": 100000, "lifetime": False, "label": "100 000 points"},
    {"id": "pack_15", "price": "15€", "points": 300000, "lifetime": False, "label": "300 000 points"},
    {"id": "pack_20", "price": "20€", "points": 1000000, "lifetime": False, "label": "1 000 000 points"},
    {"id": "pack_50", "price": "50€", "points": 0, "lifetime": True, "label": "Liens visibles à vie sans points"},
]

def hp(pw): return hashlib.sha256(pw.encode()).hexdigest()
def valid_url(u): return u.startswith("http://") or u.startswith("https://")
def gen_captcha():
    session["captcha_a"] = random.randint(1, 9)
    session["captcha_b"] = random.randint(1, 9)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, points INTEGER NOT NULL DEFAULT 1000, has_paid INTEGER NOT NULL DEFAULT 0, lifetime_links INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL)")
    conn.execute("CREATE TABLE IF NOT EXISTS links (id INTEGER PRIMARY KEY AUTOINCREMENT, owner_email TEXT NOT NULL, site_name TEXT NOT NULL, url TEXT NOT NULL, description TEXT, views_left INTEGER NOT NULL DEFAULT 1, is_priority INTEGER NOT NULL DEFAULT 0, is_lifetime INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL)")
    conn.commit(); conn.close()

def current_user():
    em = session.get("email")
    if not em: return None
    conn = sqlite3.connect(DB_PATH); conn.row_factory = sqlite3.Row
    u = conn.execute("SELECT * FROM users WHERE email = ?", (em,)).fetchone()
    conn.close(); return u

def add_points(email, delta):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE users SET points = MAX(0, points + ?) WHERE email = ?", (delta, email))
    conn.commit(); conn.close()
