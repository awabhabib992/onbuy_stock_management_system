import csv, hashlib, hmac, io, json, os, re, secrets, smtplib, sqlite3, time
from email.message import EmailMessage
from functools import wraps
import requests
from flask import Flask, Response, g, jsonify, request, session
from werkzeug.security import check_password_hash, generate_password_hash
from ui_page import PAGE

API, SITE = "https://api.onbuy.com/v2", 2000   # 2000 = OnBuy UK
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
DB_URL = os.environ.get("DATABASE_URL") or os.environ.get("POSTGRES_URL")   # set on Vercel; empty = local SQLite
os.environ.setdefault("TZ", os.environ.get("APP_TZ", "Asia/Karachi"))
if hasattr(time, "tzset"): time.tzset()
NOW = lambda: int(time.time())
stamp = lambda: time.strftime("%Y-%m-%d %H:%M:%S")

raw = os.environ.get("STORES_JSON")
STORES = [s for s in (json.loads(raw) if raw else json.load(open(P("stores.json")))) if s.get("consumer_key")]
NAMES = {s["name"]: s for s in STORES}

app = Flask(__name__)
SECRET = os.environ.get("SECRET_KEY")
if not SECRET:
    if DB_URL: raise RuntimeError("Set the SECRET_KEY environment variable")
    if not os.path.exists(P("secret.key")): open(P("secret.key"), "w").write(secrets.token_hex(32))
    SECRET = open(P("secret.key")).read()
app.secret_key = SECRET
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
                  SESSION_COOKIE_SECURE=bool(DB_URL), PERMANENT_SESSION_LIFETIME=12 * 3600)

# ---------- database (Postgres on Vercel, SQLite on your own computer) ----------
def q(sql, args=(), one=False, many=False):
    if DB_URL:
        import psycopg; from psycopg.rows import dict_row
        c, sql = psycopg.connect(DB_URL, row_factory=dict_row), sql.replace("?", "%s")
    else:
        c = sqlite3.connect(P("stock.db")); c.row_factory = sqlite3.Row
    try:
        cur = c.cursor()
        cur.executemany(sql, args) if many else cur.execute(sql, args)
        rows = cur.fetchall() if cur.description else []
        c.commit()
        return (rows[0] if rows else None) if one else rows
    finally: c.close()

ID = "bigserial" if DB_URL else "integer"
for ddl in [
    "create table if not exists users(username text primary key, email text unique, hash text not null, role text not null, active integer default 1, created text)",
    f"create table if not exists activity(id {ID} primary key, ts text, \"user\" text, store text, sku text, old_stock integer, new_stock integer, action text, status text, note text)",
    "create index if not exists a_ts on activity(ts)",
    "create table if not exists listing(store text, sku text, norm text, stock integer, name text, image text, ver bigint, primary key(store, sku))",
    "create table if not exists storeinfo(store text primary key, loaded bigint)",
    "create table if not exists tokens(store text primary key, token text, exp bigint)",
    "create table if not exists throttle(k text, ts bigint)",
    "create index if not exists t_k on throttle(k)",
    "create table if not exists otp(email text primary key, code_hash text, exp bigint, tries integer, tok_hash text, tok_exp bigint)",
]: q(ddl)

def blocked(key, limit, window):
    return q("select count(*) n from throttle where k=? and ts>?", (key, NOW() - window), one=True)["n"] >= limit
def hit(key):
    q("delete from throttle where ts<?", (NOW() - 3600,)); q("insert into throttle values(?,?)", (key, NOW()))
ip = lambda: (request.headers.get("x-forwarded-for", "").split(",")[0].strip() or request.remote_addr or "?")

# ---------- users, login, password reset ----------
def need(admin=False):
    def deco(f):
        @wraps(f)
        def w(*a, **k):
            u = session.get("u")
            row = u and q("select * from users where username=? and active=1", (u,), one=True)
            if not row: return jsonify(error="login"), 401
            if admin and row["role"] != "admin": return jsonify(error="Admins only"), 403
            g.user = row
            return f(*a, **k)
        return w
    return deco

def clean_email(e):
    e = str(e or "").strip().lower()
    return e if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", e) and len(e) < 200 else ""

def new_user(name, email, pw, role):
    name, email = str(name).strip().lower(), clean_email(email)
    if not re.fullmatch(r"[a-z0-9_.-]{3,30}", name): return "Username: 3-30 letters, numbers, . _ -"
    if not email: return "Enter a valid email address"
    if len(str(pw)) < 8: return "Password must be at least 8 characters"
    if q("select 1 from users where username=? or email=?", (name, email), one=True): return "That username or email is already used"
    q("insert into users values(?,?,?,?,1,?)", (name, email, generate_password_hash(pw), role, stamp()))

@app.get("/api/me")
def me():
    if not q("select 1 from users limit 1", one=True): return jsonify(setup=True)
    u = session.get("u")
    row = u and q("select * from users where username=? and active=1", (u,), one=True)
    if not row: return jsonify(error="login"), 401
    return jsonify(user=row["username"], email=row["email"], role=row["role"], stores=[s["name"] for s in STORES])

@app.post("/api/setup")
def setup():
    if q("select 1 from users limit 1", one=True): return jsonify(error="Already set up"), 400
    b, key = request.get_json(), os.environ.get("SETUP_KEY", "")
    if DB_URL and (not key or not hmac.compare_digest(key, str(b.get("setup_key", "")))):
        return jsonify(error="Wrong setup key (set SETUP_KEY in your hosting settings)"), 403
    err = new_user(b.get("username", ""), b.get("email", ""), b.get("password", ""), "admin")
    return (jsonify(error=err), 400) if err else jsonify(ok=True)

@app.post("/api/login")
def login():
    b = request.get_json(); name = str(b.get("username", "")).strip().lower()
    if blocked("login:" + name, 8, 300) or blocked("loginip:" + ip(), 40, 300):
        return jsonify(error="Too many attempts. Wait 5 minutes."), 429
    row = q("select * from users where username=? and active=1", (name,), one=True)
    if not row or not check_password_hash(row["hash"], str(b.get("password", ""))):
        hit("login:" + name); hit("loginip:" + ip()); return jsonify(error="Wrong username or password"), 401
    session.clear(); session["u"] = row["username"]; session.permanent = True
    return jsonify(ok=True)

@app.post("/api/logout")
def logout(): session.clear(); return jsonify(ok=True)

def send_mail(to, subject, body):
    host = os.environ.get("SMTP_HOST")
    if not host:
        if os.environ.get("DEBUG_OTP"): print(f"[email to {to}] {body}"); return
        raise RuntimeError("Email is not set up")
    m = EmailMessage(); m["To"], m["Subject"] = to, subject
    m["From"] = os.environ.get("SMTP_FROM") or os.environ["SMTP_USER"]; m.set_content(body)
    port = int(os.environ.get("SMTP_PORT", "587"))
    with (smtplib.SMTP_SSL(host, port, timeout=15) if port == 465 else smtplib.SMTP(host, port, timeout=15)) as s:
        if port != 465: s.starttls()
        s.login(os.environ["SMTP_USER"], os.environ["SMTP_PASS"]); s.send_message(m)

mac = lambda *p: hmac.new(SECRET.encode(), ":".join(p).encode(), hashlib.sha256).hexdigest()

@app.post("/api/forgot")
def forgot():
    email = clean_email((request.get_json() or {}).get("email"))
    if not email: return jsonify(error="Enter a valid email address"), 400
    if blocked("otp:" + email, 1, 60) or blocked("otpip:" + ip(), 10, 3600):
        return jsonify(error="Please wait 60 seconds before asking for another code"), 429
    hit("otp:" + email); hit("otpip:" + ip())
    if q("select 1 from users where email=? and active=1", (email,), one=True):
        code = f"{secrets.randbelow(10**6):06d}"
        q("delete from otp where email=?", (email,))
        q("insert into otp values(?,?,?,0,null,null)", (email, mac(email, code), NOW() + 65))   # 60s shown + 5s for network delay
        try: send_mail(email, "Your Stock Control code", f"Your code is {code}\nIt works for 60 seconds. If you didn't ask for it, ignore this email.")
        except Exception as e:
            print("mail error:", e); return jsonify(error="Could not send the email. Ask your admin to check the email settings."), 500
    return jsonify(ok=True, seconds=60)   # same answer whether or not the email exists

@app.post("/api/verify")
def verify():
    b = request.get_json(); email, code = clean_email(b.get("email")), str(b.get("code", "")).strip()
    row = q("select * from otp where email=?", (email,), one=True)
    if not row or not row["code_hash"] or row["exp"] < NOW(): return jsonify(error="Code expired. Ask for a new one."), 400
    if row["tries"] >= 5: q("delete from otp where email=?", (email,)); return jsonify(error="Too many wrong codes. Ask for a new one."), 400
    if not hmac.compare_digest(row["code_hash"], mac(email, code)):
        q("update otp set tries=tries+1 where email=?", (email,)); return jsonify(error="Wrong code"), 400
    token = secrets.token_urlsafe(24)
    q("update otp set code_hash=null, tok_hash=?, tok_exp=? where email=?", (mac(email, token), NOW() + 600, email))
    return jsonify(token=token)

@app.post("/api/reset")
def reset():
    b = request.get_json(); email, pw = clean_email(b.get("email")), str(b.get("password", ""))
    row = q("select * from otp where email=?", (email,), one=True)
    if not row or not row["tok_hash"] or row["tok_exp"] < NOW() or not hmac.compare_digest(row["tok_hash"], mac(email, str(b.get("token", "")))):
        return jsonify(error="This reset link expired. Start again."), 400
    if len(pw) < 8: return jsonify(error="Password must be at least 8 characters"), 400
    q("update users set hash=? where email=?", (generate_password_hash(pw), email)); q("delete from otp where email=?", (email,))
    return jsonify(ok=True)

@app.get("/api/users")
@need(admin=True)
def users(): return jsonify([dict(r) for r in q("select username, email, role, active, created from users order by created")])

@app.post("/api/users")
@need(admin=True)
def add_user():
    b = request.get_json()
    err = new_user(b.get("username", ""), b.get("email", ""), b.get("password", ""), "admin" if b.get("role") == "admin" else "staff")
    return (jsonify(error=err), 400) if err else jsonify(ok=True)

@app.post("/api/users/<name>")
@need(admin=True)
def edit_user(name):
    b = request.get_json()
    if "password" in b:
        if len(str(b["password"])) < 8: return jsonify(error="Password must be at least 8 characters"), 400
        q("update users set hash=? where username=?", (generate_password_hash(b["password"]), name))
    if "email" in b:
        e = clean_email(b["email"])
        if not e: return jsonify(error="Enter a valid email address"), 400
        if q("select 1 from users where email=? and username<>?", (e, name), one=True): return jsonify(error="Email already used"), 400
        q("update users set email=? where username=?", (e, name))
    if "active" in b:
        if name == g.user["username"]: return jsonify(error="You can't disable yourself"), 400
        q("update users set active=? where username=?", (1 if b["active"] else 0, name))
    return jsonify(ok=True)

# ---------- OnBuy ----------
def call(method, path, store=None, **kw):
    for attempt in range(12):
        r = requests.request(method, API + path, timeout=60, **kw)
        if r.status_code == 429: time.sleep(5 * (attempt + 1))
        elif r.status_code == 401 and "Authorization" in kw.get("headers", {}):
            time.sleep(min(attempt + 1, 8))   # a new token can take a few seconds to start working
            if store and attempt % 4 == 2:
                q("delete from tokens where store=?", (store["name"],)); kw["headers"].update(auth(store))
        else: break
    if not r.ok: raise RuntimeError(f"{r.status_code}: {r.text[:200]}")
    return r.json()

def auth(s):
    row = q("select token, exp from tokens where store=?", (s["name"],), one=True)
    if row and row["exp"] > NOW(): return {"Authorization": row["token"]}
    res = call("POST", "/auth/request-token", files={k: (None, s[k].strip()) for k in ("consumer_key", "secret_key")})
    q("""insert into tokens values(?,?,?) on conflict(store) do update set token=excluded.token, exp=excluded.exp""",
      (s["name"], res["access_token"], NOW() + 600))
    return {"Authorization": res["access_token"]}

def num(v):
    try: return int(float(v))
    except (TypeError, ValueError): return None

def words(t): return " " + " ".join(re.findall(r"[a-z0-9.]+", str(t).lower())) + " "

def view(r):
    img = r.get("image_url") or r.get("image") or ""
    if not img and isinstance(r.get("images"), list) and r["images"]: img = r["images"][0]
    return {"sku": str(r.get("sku") or "").strip(), "stock": num(r.get("stock")), "image": img if isinstance(img, str) and img.startswith("http") else "",
            "name": str(r.get("name") or r.get("product_name") or "")[:120], "group": r.get("group_sku") or ""}

def put(store, rows, ver):
    data = [(store, v["sku"], words(v["sku"]) + words(v["group"]), v["stock"], v["name"], v["image"], ver)
            for v in map(view, rows) if v["sku"]]
    q("""insert into listing values(?,?,?,?,?,?,?) on conflict(store, sku) do update set norm=excluded.norm,
         stock=excluded.stock, name=excluded.name, image=excluded.image, ver=excluded.ver""", data, many=True)

def finish(store, ver):
    q("delete from listing where store=? and ver<?", (store, ver))
    q("insert into storeinfo values(?,?) on conflict(store) do update set loaded=excluded.loaded", (store, NOW()))

def when(t): return time.strftime("%d %b %H:%M", time.localtime(t)) if t else ""

@app.post("/api/reload")   # downloads one chunk; the page keeps calling until done
@need(admin=True)
def reload_():
    b = request.get_json(); s = NAMES.get(b.get("store"))
    if not s: return jsonify(error="Unknown store"), 400
    offset, ver, t0, done = int(b.get("offset", 0)), int(b.get("ver") or NOW()), time.time(), False
    try:
        head = auth(s)
        while time.time() - t0 < float(os.environ.get("CHUNK_SECONDS", "20")):
            page = call("GET", "/listings", store=s, headers=head, params={"site_id": SITE, "limit": 100, "offset": offset}).get("results", [])
            if not page: done = True; break
            put(s["name"], page, ver); offset += len(page)
    except Exception as e: return jsonify(error=str(e)), 502
    if done: finish(s["name"], ver)
    return jsonify(offset=offset, ver=ver, done=done)

@app.post("/api/import")
@need(admin=True)
def import_():
    b = request.get_json(); s = NAMES.get(b.get("store"))
    if not s: return jsonify(error="Unknown store"), 400
    rd = csv.DictReader(io.StringIO(str(b.get("csv", "")).lstrip("\ufeff")))
    rows = [{(k or "").strip().lower(): v for k, v in r.items() if k} for r in rd]
    if not rows or "sku" not in rows[0]: return jsonify(error="The file needs a 'sku' column"), 400
    ver = NOW()
    for i in range(0, len(rows), 500): put(s["name"], rows[i:i + 500], ver)
    finish(s["name"], ver)
    return jsonify(count=len(rows))

@app.post("/api/search")
@need()
def search():
    term = words(request.get_json()["sku"])
    out = {s["name"]: [] for s in STORES}
    if term.strip():
        for r in q("select store, sku, stock, name, image from listing where norm like ? order by store, sku limit 3000", ("%" + term + "%",)):
            out[r["store"]].append({k: r[k] for k in ("sku", "stock", "name", "image")})
    tot = {r["store"]: r["n"] for r in q("select store, count(*) n from listing group by store")}
    info = {r["store"]: r["loaded"] for r in q("select * from storeinfo")}
    return jsonify([{"store": n, "items": v, "total": tot.get(n, 0), "loaded": when(info.get(n)) or "not loaded"} for n, v in out.items()])

@app.post("/api/update")
@need()
def update():
    b = request.get_json(); qty, picked = int(b["stock"]), b["picked"]
    if not 0 <= qty <= 100000: return jsonify(error="Bad quantity"), 400
    user, action, res_all = g.user["username"], "out" if qty == 0 else "in", []
    for name, skus in picked.items():
        s = NAMES.get(name)
        if not s: continue
        skus, old, bad, err = list(dict.fromkeys(map(str, skus))), {}, {}, None
        for i in range(0, len(skus), 400):
            part = skus[i:i + 400]
            for r in q("select sku, stock from listing where store=? and sku in (%s)" % ",".join("?" * len(part)), [name] + part): old[r["sku"]] = r["stock"]
        try:
            head = auth(s)
            for i in range(0, len(skus), 1000):
                res = call("PUT", "/listings/by-sku", store=s, headers=head, json={
                    "site_id": SITE, "listings": [{"sku": k, "stock": qty} for k in skus[i:i + 1000]]})
                for x in res.get("results", []):
                    if x.get("success") is False or x.get("error"): bad[x.get("sku")] = str(x.get("error") or x.get("message") or "rejected")[:200]
        except Exception as e: err = str(e)[:200]
        ok = [k for k in skus if not err and k not in bad]
        q("update listing set stock=? where store=? and sku=?", [(qty, name, k) for k in ok], many=True)
        t = stamp()
        q("insert into activity(ts,\"user\",store,sku,old_stock,new_stock,action,status,note) values(?,?,?,?,?,?,?,?,?)",
          [(t, user, name, k, old.get(k), qty, action, "ok" if k in ok else "failed", err or bad.get(k, "")) for k in skus], many=True)
        res_all.append({"store": name, "sent": len(ok), "failed": len(skus) - len(ok),
                        "note": (err or next(iter(bad.values()), "")) if len(ok) < len(skus) else ""})
    return jsonify(res_all)

# ---------- analytics & reports ----------
def since(days): return "" if days <= 0 else time.strftime("%Y-%m-%d", time.localtime(time.time() - (days - 1) * 86400))

@app.get("/api/stats")
@need()
def stats():
    tot = {r["store"]: r for r in q("select store, count(*) total, sum(case when stock=0 then 1 else 0 end) out_now from listing group by store")}
    info = {r["store"]: r["loaded"] for r in q("select * from storeinfo")}
    day = {}
    for r in q("select store, action, count(distinct sku) n from activity where status='ok' and ts>=? group by store, action", (time.strftime("%Y-%m-%d"),)):
        day[(r["store"], r["action"])] = r["n"]
    out = []
    for s in STORES:
        n, t = s["name"], tot.get(s["name"])
        out.append({"store": n, "loaded": bool(t), "loaded_at": when(info.get(n)), "total": int(t["total"]) if t else 0,
                    "out_now": int(t["out_now"] or 0) if t else 0, "out_today": day.get((n, "out"), 0), "in_today": day.get((n, "in"), 0)})
    return jsonify(stores=out, totals={k: sum(r[k] for r in out) for k in ("total", "out_now", "out_today", "in_today")})

@app.get("/api/activity")
@need()
def activity():
    store, args = request.args.get("store", ""), [since(int(request.args.get("days", 7)))]
    sql = 'select ts, "user" as user, store, sku, old_stock, new_stock, action, status, note from activity where ts>=?'
    if store: sql += " and store=?"; args.append(store)
    return jsonify([dict(r) for r in q(sql + " order by id desc limit " + str(min(int(request.args.get("limit", 500)), 2000)), args)])

def safe(v): v = "" if v is None else str(v); return "'" + v if v.startswith(("=", "+", "-", "@")) else v

@app.get("/report/<kind>")
@need()
def report(kind):
    out = io.StringIO(); w = csv.writer(out)
    if kind == "activity":
        w.writerow(["Time", "User", "Store", "SKU", "Old stock", "New stock", "Action", "Status", "Note"])
        for r in q('select ts, "user" as user, store, sku, old_stock, new_stock, action, status, note from activity where ts>=? order by id desc',
                   (since(int(request.args.get("days", 30))),)): w.writerow([safe(v) for v in dict(r).values()])
    elif kind in ("stock", "out_of_stock"):
        w.writerow(["Store", "SKU", "Name", "Stock"])
        for r in q("select store, sku, name, stock from listing " + ("where stock=0 " if kind == "out_of_stock" else "") + "order by store, sku"):
            w.writerow([safe(v) for v in dict(r).values()])
    else: return jsonify(error="Unknown report"), 404
    return Response("\ufeff" + out.getvalue(), mimetype="text/csv",
                    headers={"Content-Disposition": f"attachment; filename={kind}-{time.strftime('%Y-%m-%d')}.csv"})

@app.get("/")
def home(): return Response(PAGE, mimetype="text/html")

@app.after_request
def headers(r):
    r.headers["X-Frame-Options"] = "DENY"; r.headers["Cache-Control"] = "no-store"; return r

if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=5000)
