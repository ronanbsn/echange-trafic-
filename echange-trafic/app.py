import sqlite3, time
from datetime import datetime
from flask import Flask, request, redirect, url_for, render_template_string, session, jsonify
from config import DB_PATH, REQUIRED_SECONDS, POINTS_PER_VIEW, POINTS_PER_CYCLE, SIGNUP_BONUS_POINTS, TARIFFS, hp, valid_url, gen_captcha, init_db, current_user, add_points
from pages import STYLE, HOME, LINKS, TARIFF, ADD

app = Flask(__name__)
app.secret_key = "change-cette-cle-secrete-en-production"

@app.route("/")
def index(): return render_template_string(HOME, s=STYLE, u=current_user(), err=request.args.get("err"), msg=request.args.get("msg"))

@app.route("/register", methods=["POST"])
def register():
    em, pw = request.form.get("email","").strip().lower(), request.form.get("password","")
    if "@" not in em or len(pw) < 4: return redirect(url_for("index", err="E-mail ou mot de passe invalide."))
    conn = sqlite3.connect(DB_PATH)
    if conn.execute("SELECT 1 FROM users WHERE email=?", (em,)).fetchone():
        conn.close(); return redirect(url_for("index", err="E-mail déjà utilisé."))
    conn.execute("INSERT INTO users (email,password_hash,points,created_at) VALUES (?,?,?,?)", (em, hp(pw), SIGNUP_BONUS_POINTS, datetime.now().strftime("%d/%m/%Y %H:%M")))
    conn.commit(); conn.close(); session["email"] = em
    return redirect(url_for("links_page", msg="Inscription réussie ! +1000 points."))

@app.route("/login", methods=["POST"])
def login():
    em, pw = request.form.get("email","").strip().lower(), request.form.get("password","")
    conn = sqlite3.connect(DB_PATH); conn.row_factory = sqlite3.Row
    u = conn.execute("SELECT * FROM users WHERE email=?", (em,)).fetchone(); conn.close()
    if not u or u["password_hash"] != hp(pw): return redirect(url_for("index", err="Identifiants incorrects."))
    session["email"] = em; return redirect(url_for("links_page", msg="Connecté !"))

@app.route("/logout")
def logout(): session.pop("email", None); return redirect(url_for("index", msg="Déconnecté."))

@app.route("/liens")
def links_page():
    u = current_user()
    if not u: return redirect(url_for("index", err="Connectez-vous d'abord."))
    if "captcha_a" not in session: gen_captcha()
    conn = sqlite3.connect(DB_PATH); conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM links ORDER BY is_lifetime DESC, is_priority DESC, id DESC").fetchall(); conn.close()
    return render_template_string(LINKS, s=STYLE, u=u, links=rows, a=session.get("captcha_a"), b=session.get("captcha_b"), err=request.args.get("err"), msg=request.args.get("msg"))

@app.route("/tarif")
def tariff_page():
    u = current_user()
    if not u: return redirect(url_for("index"))
    return render_template_string(TARIFF, s=STYLE, u=u, tariffs=TARIFFS)

@app.route("/tarif/<pid>", methods=["POST"])
def buy_tariff(pid):
    u = current_user()
    if not u: return redirect(url_for("index"))
    t = next((x for x in TARIFFS if x["id"] == pid), None)
    if not t: return redirect(url_for("tariff_page"))
    conn = sqlite3.connect(DB_PATH)
    if t["lifetime"]:
        conn.execute("UPDATE users SET has_paid=1, lifetime_links=1 WHERE email=?", (u["email"],))
        conn.execute("UPDATE links SET is_priority=1, is_lifetime=1 WHERE owner_email=?", (u["email"],))
        msg = "Offre 50€ activée : liens visibles à vie en tête de liste !"
    else:
        conn.execute("UPDATE users SET has_paid=1, points=points+? WHERE email=?", (t["points"], u["email"]))
        conn.execute("UPDATE links SET is_priority=1 WHERE owner_email=?", (u["email"],))
        msg = f"Offre {t['price']} activée : +{t['points']} points et priorité activée !"
    conn.commit(); conn.close(); return redirect(url_for("links_page", msg=msg))

@app.route("/ajouter-lien")
def add_link_page():
    u = current_user()
    if not u: return redirect(url_for("index"))
    return render_template_string(ADD, s=STYLE, u=u, err=request.args.get("err"))

@app.route("/add", methods=["POST"])
def add_link():
    u = current_user()
    if not u: return redirect(url_for("index"))
    name, url, desc = request.form.get("site_name","").strip(), request.form.get("url","").strip(), request.form.get("description","").strip()
    if not name or not valid_url(url): return redirect(url_for("add_link_page", err="Nom ou URL invalide."))
    prio = 1 if (u["has_paid"] or u["lifetime_links"]) else 0
    conn = sqlite3.connect(DB_PATH)
    if u["lifetime_links"]:
        conn.execute("INSERT INTO links (owner_email,site_name,url,description,views_left,is_priority,is_lifetime,created_at) VALUES (?,?,?,?, -1,1,1,?)", (u["email"],name,url,desc,datetime.now().strftime("%d/%m/%Y %H:%M")))
        conn.commit(); conn.close(); return redirect(url_for("links_page", msg="Lien ajouté à vie !"))
    v = int(request.form.get("views","1")); cost = v * POINTS_PER_VIEW
    if v < 1 or cost > u["points"]: conn.close(); return redirect(url_for("add_link_page", err="Points insuffisants."))
    conn.execute("INSERT INTO links (owner_email,site_name,url,description,views_left,is_priority,is_lifetime,created_at) VALUES (?,?,?,?,?,?,0,?)", (u["email"],name,url,desc,v,prio,datetime.now().strftime("%d/%m/%Y %H:%M")))
    conn.commit(); conn.close(); add_points(u["email"], -cost)
    return redirect(url_for("links_page", msg=f"Lien ajouté ({v} vue(s), -{cost} points)."))

@app.route("/start-visit/<int:lid>", methods=["POST"])
def start_visit(lid):
    session["visit_started_at"] = time.time(); session["visited_link_id"] = lid; gen_captcha()
    return jsonify({"ok": True, "q": f"Combien font {session['captcha_a']} + {session['captcha_b']} ?"})

@app.route("/cancel-visit", methods=["POST"])
def cancel_visit():
    session.pop("visit_started_at", None); session.pop("visited_link_id", None); return jsonify({"ok": True})

@app.route("/verify-captcha", methods=["POST"])
def verify_captcha():
    u = current_user()
    if not u: return redirect(url_for("index"))
    st, lid = session.get("visit_started_at"), session.get("visited_link_id")
    if not st or (time.time() - st) < REQUIRED_SECONDS:
        session.pop("visit_started_at", None); return redirect(url_for("links_page", err="Restez au moins 10s sur le lien."))
    try: ans = int(request.form.get("ans","").strip())
    except ValueError: gen_captcha(); return redirect(url_for("links_page", err="Réponse invalide."))
    if ans == session.get("captcha_a",0) + session.get("captcha_b",0):
        if lid:
            conn = sqlite3.connect(DB_PATH)
            r = conn.execute("SELECT views_left,is_lifetime FROM links WHERE id=?", (lid,)).fetchone()
            if r and not r[1] and r[0] > 0: conn.execute("UPDATE links SET views_left=views_left-1 WHERE id=?", (lid,)); conn.commit()
            conn.close()
        add_points(u["email"], POINTS_PER_CYCLE); session.pop("visit_started_at", None); session.pop("visited_link_id", None)
        return redirect(url_for("links_page", msg="+10 points ajoutés !"))
    gen_captcha(); return redirect(url_for("links_page", err="Mauvaise réponse au CAPTCHA."))

if __name__ == "__main__":
    init_db(); app.run(host="0.0.0.0", port=5000, debug=True)
