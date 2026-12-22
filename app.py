import csv, hashlib, hmac, io, json, os, re, secrets, smtplib, sqlite3, time
from email.message import EmailMessage
from concurrent.futures import ThreadPoolExecutor
from functools import wraps
import requests
from flask import Flask, Response, g, jsonify, request, session
from werkzeug.security import check_password_hash, generate_password_hash
from smart import PARSER_VERSION, COLOUR_VOCAB, Ctx, keys_for, known_products, parse_comp, parse_query, parse_sku, resolve_colour, size_of, squash, title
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
app.config.update(MAX_CONTENT_LENGTH=4 * 1024 * 1024, SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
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
    "create table if not exists sync(store text primary key, ver bigint, pos integer, started bigint, done integer)",
    "create table if not exists words(kind text, alias text, canon text, src text, primary key(kind, alias))",
    "create table if not exists skumap(sku text primary key, prod text, size text, colour text, qty integer, src text)",
    "create table if not exists lparse(store text, sku text, idx integer, prod text, size text, c1 text, c2 text, qty integer, status text, tok text, primary key(store, sku, idx))",
    "create index if not exists lp_a on lparse(prod, size)",
    "create table if not exists meta(k text primary key, v text)",
    "create table if not exists catalog(code text primary key, name text, main text, sub text)",
    "create table if not exists prodopt(code text, kind text, key text, val text, mode text, primary key(code, kind, key))",
    "create table if not exists tokens(store text primary key, token text, exp bigint)",
    "create table if not exists throttle(k text, ts bigint)",
    "create index if not exists t_k on throttle(k)",
    "create table if not exists otp(email text primary key, code_hash text, exp bigint, tries integer, tok_hash text, tok_exp bigint)",
]: q(ddl)

SEED = """FTS25|25cm Fitted Sheet|Bedding|Fitted Sheets
FTS30|30cm Fitted Sheet|Bedding|Fitted Sheets
FTS40|40cm Plain Fitted Sheet|Bedding|Fitted Sheets
SFTS40|40cm Stripe Fitted Sheet|Bedding|Fitted Sheets
DBFT40|Dobby Stripe Fitted Sheet|Bedding|Fitted Sheets
FST140|T140 Cotton Flat Sheet|Bedding|Flat Sheets
PCIMP|Plain Pillowcase Pair|Pillows|Pillowcases
STPC|Stripe Pillowcase Pair|Pillows|Pillowcases
SPC|Satin Pillowcase Pair|Pillows|Pillowcases
DPSET/DP_SET|Deluxe Pillow Pair|Pillows|Pillows
DPSINGLE/DP_SINGLE|Deluxe Pillow Single|Pillows|Pillows
MSFP|Stripe Filled Pillow Pair|Pillows|Pillows
MSFPSINGLE/MSFP_SINGLE|Stripe Filled Pillow Single|Pillows|Pillows
QFP|Quilted Filled Pillow|Pillows|Pillows
MFP|Memory Foam Pillow|Pillows|Pillows
SGIR|Shaggy Rug|Rugs|Shaggy Rugs
PRTR|Printed Rug|Rugs|Printed Rugs
CAMR/CR|Cashmere Rug|Rugs|Cashmere Rugs
BUBR|Bubble Rug|Rugs|Bubble Rugs
PSHR|Pashmina Rug|Rugs|Pashmina Rugs
HLR|High Low Rug|Rugs|High Low Rugs
PDC|Plain Duvet Cover|Duvet Covers|Duvet Covers
MSDC|Stripe Duvet Cover|Duvet Covers|Duvet Covers
DDCS|Dyed Duvet Cover Complete Set|Duvet Covers|Duvet Covers
SDCS|Stripe Duvet Complete Set|Duvet Covers|Duvet Covers
PTDC|Pintuck Duvet Cover Set|Duvet Covers|Duvet Covers
MFPDC/FPDC|Printed Duvet Cover Set|Duvet Covers|Duvet Covers
QTIMP|Corovin Duvet Tog|Duvets|Duvets
TBS|Microfiber Duvet Tog|Duvets|Duvets
SVCC|Stripe Velvet Cushion Cover|Cushions|Cushion Covers
PVCC|Plain Velvet Cushion Cover|Cushions|Cushion Covers
EVCC|Embossed Velvet Cushion Cover|Cushions|Cushion Covers
PEVCC|Pebble Embossed Velvet Cushion Cover|Cushions|Cushion Covers
DEVCC|Diamond Embossed Velvet Cushion Cover|Cushions|Cushion Covers
CEVCC|Check Embossed Velvet Cushion Cover|Cushions|Cushion Covers
SVFC|Stripe Velvet Filled Cushion|Cushions|Filled Cushions
PVFC|Plain Velvet Filled Cushion|Cushions|Filled Cushions
EVFC|Embossed Velvet Filled Cushion|Cushions|Filled Cushions
WIO/WE|Cushion Pad (Filler Inner)|Cushions|Cushion Pads
CBM|Chenille Bath Mat|Bathroom|Bath Mats
RMT|Rubber Mat|Bathroom|Bath Mats
FBMT|Foam Bath Mat|Bathroom|Bath Mats
SMT|Shower Mat|Bathroom|Bath Mats
MPSK|Skirt Mattress Protector 30cm|Mattress Protectors|Mattress Protectors
MPSK40|Skirt Mattress Protector 40cm|Mattress Protectors|Mattress Protectors
MPWP|Terry Waterproof Mattress Protector|Mattress Protectors|Mattress Protectors
FBS310|Solid 310 Fleece Blanket|Blankets|Fleece Blankets
SFB|Sherpa Fleece Blanket|Blankets|Fleece Blankets
NSPSC|Spandex Sofa Cover|Sofa Covers|Sofa Covers
NSSC|Waterproof Sofa Cover|Sofa Covers|Sofa Covers
LCRT|A28 Linen Curtains|Curtains|Linen Curtains
BLT312|BLT312 Linen Curtains|Curtains|Linen Curtains
PBRT|Plain Blackout Curtains Ringtop|Curtains|Blackout Curtains
PBPP|Plain Blackout Curtains Pencil Pleat|Curtains|Blackout Curtains
VVCRT|Velvet Ringtop Curtains|Curtains|Velvet Curtains
CRPMB|Plain Metal Rods|Curtain Rods|Curtain Rods
CRBO|Blackout Rods|Curtain Rods|Curtain Rods
CRCL|Cylinder Curtain Rods|Curtain Rods|Curtain Rods
CRSR|Sapphire Curtain Rods|Curtain Rods|Curtain Rods
CRLD|Lamp Design Curtain Rods|Curtain Rods|Curtain Rods"""

def seed():   # your product list; runs once, edit anything on the Products page afterwards
    if (q("select v from meta where k='seed'", one=True) or {}).get("v") == "3": return
    cat, wrd = [], []
    for line in SEED.strip().splitlines():
        codes, name, main, sub = [x.strip() for x in line.split("|")]
        cl = [re.sub(r"[^A-Z0-9]", "", c.upper()) for c in codes.split("/")]
        cat.append((cl[0], name, main, sub)); wrd += [(squash(a), cl[0]) for a in cl + [name]]
    q("insert into catalog values(?,?,?,?) on conflict(code) do nothing", cat, many=True)
    q("insert into words values('product',?,?,'seed') on conflict(kind, alias) do nothing", wrd, many=True)
    tie = [(pre + t, "Tie Dye " + d, "seed") for pre in ("tiedye", "tyedye") for t, d in
           (("grey", "Grey"), ("lightgrey", "Light Grey"), ("teal", "Teal"), ("lilac", "Lilac"), ("beige", "Beige"), ("cream", "Cream"))]
    q("insert into words values('colour',?,?,?) on conflict(kind, alias) do nothing", [(a, c, s) for a, c, s in tie], many=True)
    opts = [("SGIR", "size", v, v, "add") for v in "50x80 60x110 60x220 80x150 80x300 120x120 140x200 160x230 200x290".split()]
    opts += [("SGIR", "colour", squash(v), v, "add") for v in ["Beige", "Black", "Cream", "Grey", "Navy", "Ochre", "Pink", "Rust", "Tie Dye Grey",
                                                              "Tie Dye Light Grey", "Tie Dye Teal", "Tie Dye Lilac", "Tie Dye Beige", "Tie Dye Cream"]]
    q("insert into prodopt values(?,?,?,?,?) on conflict(code, kind, key) do nothing", opts, many=True)
    q("insert into meta values('seed','3') on conflict(k) do update set v=excluded.v")
seed()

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
    reparse(store=store)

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

def sync_store(s, budget):
    """Download one store's listings; progress is saved so a later run can continue."""
    name = s["name"]
    st = q("select * from sync where store=?", (name,), one=True)
    if st and not st["done"] and NOW() - st["started"] < 6 * 3600: ver, pos = st["ver"], st["pos"]
    else:
        ver, pos = NOW(), 0
        q("""insert into sync values(?,?,0,?,0) on conflict(store) do update set ver=excluded.ver, pos=0,
             started=excluded.started, done=0""", (name, ver, ver))
    head, t0, done = auth(s), time.time(), False
    while time.time() - t0 < budget:
        page = call("GET", "/listings", store=s, headers=head, params={"site_id": SITE, "limit": 100, "offset": pos}).get("results", [])
        if not page: done = True; break
        put(name, page, ver); pos += len(page)
        q("update sync set pos=? where store=?", (pos, name))
    if done: finish(name, ver); q("update sync set done=1 where store=?", (name,))
    return {"store": name, "listings": pos, "finished": done}

@app.get("/api/cron/sync")   # called every evening by Vercel Cron
def cron_sync():
    key = os.environ.get("CRON_SECRET", "")
    if not key or not hmac.compare_digest(request.headers.get("Authorization", "").encode(), ("Bearer " + key).encode()):
        return jsonify(error="Unauthorized"), 401
    budget = float(os.environ.get("CRON_SECONDS", "200"))
    def one(s):
        try: return sync_store(s, budget)
        except Exception as e: return {"store": s["name"], "error": str(e)[:200]}
    with ThreadPoolExecutor(max(len(STORES), 1)) as pool: return jsonify(list(pool.map(one, STORES)))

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

# ---------- smart matching: the system learns what each SKU means ----------
def load_ctx(with_skumap=True):
    w = q("select kind, alias, canon from words")
    return Ctx({r["alias"]: r["canon"] for r in w if r["kind"] == "colour"}, [r["alias"] for r in w if r["kind"] == "ignore"],
               [re.split(r"\W+", s["name"].strip())[0] for s in STORES], {r["alias"]: r["canon"] for r in w if r["kind"] == "product"},
               {r["sku"]: dict(r) for r in q("select * from skumap")} if with_skumap else {})

def reparse(store=None, pairs=None):
    """Work out product / size / colour for listings again (after a new list or a new rule)."""
    c = load_ctx()
    if pairs is None: targets = [(r["store"], r["sku"]) for r in q("select store, sku from listing" + (" where store=?" if store else ""), (store,) if store else ())]
    else: targets = pairs
    rows = [(s, k, *comp) for s, k in targets for comp in parse_sku(k, c)]
    if pairs is not None: q("delete from lparse where store=? and sku=?", targets, many=True)
    elif store: q("delete from lparse where store=?", (store,))
    else: q("delete from lparse")
    q("insert into lparse values(?,?,?,?,?,?,?,?,?,?)", rows, many=True)

def ensure_parsed():
    """Lists loaded before smart matching existed, or before the reading rules improved, are read again once."""
    have = q("select v from meta where k='parser'", one=True)
    if q("select 1 from listing limit 1", one=True) and (not have or have["v"] != PARSER_VERSION or not q("select 1 from lparse limit 1", one=True)):
        reparse()
    q("insert into meta values('parser',?) on conflict(k) do update set v=excluded.v", (PARSER_VERSION,))

def upsert_word(kind, alias, canon, src="manual"):
    q("insert into words values(?,?,?,?) on conflict(kind, alias) do update set canon=excluded.canon, src=excluded.src", (kind, alias, canon, src))

@app.post("/api/search")
@need()
def search():
    raw = request.get_json()["sku"]; term = words(raw)
    ensure_parsed()
    ctx = load_ctx(False)
    pq = parse_query(raw, ctx, known_products(ctx, [r["prod"] for r in q("select distinct prod from lparse where prod<>''")]))
    found = {}
    if pq:
        sql, args = ("select l.store, l.sku, l.stock, l.name, l.image, min(p.idx) idx from lparse p join listing l "
                     "on l.store=p.store and l.sku=p.sku where p.prod=?"), [pq["prod"]]
        if pq["size"]: sql += " and p.size=?"; args.append(pq["size"])
        if pq["keys"]:
            ph = ",".join("?" * len(pq["keys"])); sql += f" and (p.c1 in ({ph}) or p.c2 in ({ph}) or p.tok in ({ph}))"; args += pq["keys"] * 3
        for r in q(sql + " group by l.store, l.sku, l.stock, l.name, l.image order by l.store, l.sku limit 3000", args):
            found[(r["store"], r["sku"])] = {**{k: r[k] for k in ("sku", "stock", "name", "image")}, "store": r["store"], "extra": r["idx"] > 0}
    if term.strip():
        # when the system understood the search, a listing it reads as a different colour or size (Milo Neutral vs Milo) stays out
        sql, args = "select l.store, l.sku, l.stock, l.name, l.image from listing l where l.norm like ?", ["%" + term + "%"]
        if pq:
            sql = ("select l.store, l.sku, l.stock, l.name, l.image from listing l left join lparse p on p.store=l.store and p.sku=l.sku and p.idx=0 "
                   "where l.norm like ? and (p.status is null or p.status<>'ok' or p.prod<>?)"); args.append(pq["prod"])
        for r in q(sql + " order by l.store, l.sku limit 3000", args):
            found[(r["store"], r["sku"])] = {**{k: r[k] for k in ("sku", "stock", "name", "image")}, "store": r["store"], "extra": False}
    tot = {r["store"]: r["n"] for r in q("select store, count(*) n from listing group by store")}
    info = {r["store"]: r["loaded"] for r in q("select * from storeinfo")}
    names = {r["alias"]: r["canon"] for r in q("select alias, canon from words where kind='pname'")}
    out = [{"store": s["name"], "items": [v for v in found.values() if v["store"] == s["name"]], "total": tot.get(s["name"], 0),
            "loaded": when(info.get(s["name"])) or "not loaded"} for s in STORES]
    for o in out:
        for v in o["items"]: v.pop("store")
    und = pq and {"product": names.get(pq["prod"]) or pq["prod"], "size": pq["size"] or "any size", "colour": pq["colour"] or "any colour"}
    return jsonify(understood=und, stores=out)

@app.get("/api/mapping")
@need(admin=True)
def mapping():
    ensure_parsed()
    t = q("select count(*) n, sum(case when status='ok' then 1 else 0 end) ok from lparse where idx=0", one=True)
    w = [dict(r) for r in q("select kind, alias, canon, src from words order by kind, alias")]
    cols = {r["canon"] for r in w if r["kind"] == "colour"} | {x.title() for x in COLOUR_VOCAB}
    pnames = {r["alias"]: r["canon"] for r in w if r["kind"] == "pname"}
    unknown = []
    for r in q("select tok, count(*) n, min(sku) sample from lparse where status='colour' group by tok order by n desc limit 150"):
        unknown.append({"tok": r["tok"], "n": r["n"], "sample": r["sample"],
                        "ideas": sorted(c for c in cols if squash(c).startswith(r["tok"][:2]))[:5]})
    return jsonify(total=t["n"], ok=int(t["ok"] or 0), unknown=unknown,
                   irregular=[r["sku"] for r in q("select distinct sku from lparse where idx=0 and status='product' order by sku limit 100")],
                   products=[{"code": r["prod"], "n": r["n"], "sample": r["sample"], "name": pnames.get(r["prod"], "")}
                             for r in q("select prod, count(*) n, min(sku) sample from lparse where idx=0 and prod<>'' group by prod order by n desc limit 300")],
                   words=[x for x in w if x["kind"] != "pname"])

@app.get("/api/catalog")
@need()
def catalog():
    ensure_parsed()
    st = {r["code"]: r for r in q("""select p.prod code, count(*) n, sum(case when l.stock=0 then 1 else 0 end) outn from lparse p
          join listing l on l.store=p.store and l.sku=p.sku where p.idx=0 and p.prod<>'' group by p.prod""")}
    cat = {r["code"]: dict(r) for r in q("select * from catalog")}
    rows = [{"code": c, "name": cat.get(c, {}).get("name") or "", "main": cat.get(c, {}).get("main") or "Uncategorised",
             "sub": cat.get(c, {}).get("sub") or "Other", "n": int(st[c]["n"]) if c in st else 0, "out": int(st[c]["outn"] or 0) if c in st else 0}
            for c in set(st) | set(cat)]
    return jsonify(sorted(rows, key=lambda r: (r["main"], r["sub"], r["code"])))

@app.post("/api/catalog")
@need(admin=True)
def catalog_save():
    b = request.get_json(); code, name = re.sub(r"[^A-Z0-9]", "", str(b.get("code", "")).upper()), str(b.get("name", "")).strip()[:100]
    if not code or not name: return jsonify(error="A short code and a product name are needed"), 400
    q("insert into catalog values(?,?,?,?) on conflict(code) do update set name=excluded.name, main=excluded.main, sub=excluded.sub",
      (code, name, str(b.get("main") or "Uncategorised").strip()[:60], str(b.get("sub") or "Other").strip()[:60]))
    q("insert into words values('product',?,?,'catalog') on conflict(kind, alias) do update set canon=excluded.canon", (squash(name), code))
    return jsonify(ok=True)

@app.get("/api/grid")
@need()
def grid():
    code = request.args.get("code", "")
    cells = q("""select p.size, p.c1 colour, count(*) n, sum(case when l.stock=0 then 1 else 0 end) outn from lparse p join listing l
              on l.store=p.store and l.sku=p.sku where p.idx=0 and p.prod=? group by p.size, p.c1""", (code,))
    names = {squash(r["canon"]): r["canon"] for r in q("select canon from words where kind='colour'")}
    opts = q("select kind, key, val, mode from prodopt where code=?", (code,))
    cnt = {"size": {}, "colour": {}}
    for r in cells:
        if r["size"]: cnt["size"][r["size"]] = cnt["size"].get(r["size"], 0) + r["n"]
        if r["colour"]: cnt["colour"][r["colour"]] = cnt["colour"].get(r["colour"], 0) + r["n"]
    lab = {"size": {}, "colour": {}}
    for k, v in cnt["size"].items(): lab["size"][k] = k
    for k, v in cnt["colour"].items(): lab["colour"][k] = names.get(k) or k.title()
    # the more common sizes and colours are shown; you can add or remove any of them
    show = {t: {k for k, v in cnt[t].items() if v >= 2} or set(cnt[t]) for t in cnt}
    gone = {t: [] for t in cnt}
    for o in opts:
        t, k = o["kind"], o["key"]; lab[t][k] = o["val"]
        if o["mode"] == "add": show[t].add(k)
        else: show[t].discard(k); gone[t].append(o["val"])
    num = lambda s: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", s)]
    return jsonify(sizes=sorted(show["size"], key=num), colours=[{"key": k, "label": lab["colour"].get(k, k)} for k in sorted(show["colour"], key=lambda k: lab["colour"].get(k, k))],
                   cells=[{"size": r["size"] or "-", "key": r["colour"] or "-", "n": int(r["n"]), "out": int(r["outn"] or 0)} for r in cells],
                   removed={"sizes": gone["size"], "colours": gone["colour"]})

@app.post("/api/prodopt")
@need(admin=True)
def prodopt():
    b = request.get_json(); code, kind, val, mode = str(b.get("code", "")), b.get("kind"), str(b.get("val", "")).strip()[:40], b.get("mode")
    if kind not in ("size", "colour") or not val or mode not in ("add", "remove", "reset"): return jsonify(error="Bad request"), 400
    if kind == "size":
        val = re.sub(r"\s+", "", val.lower())
        if not re.fullmatch(r"\d{1,3}x\d{1,3}|single|double|king|super king|queen", val): return jsonify(error="Size looks like 80x150"), 400
    key = val if kind == "size" else squash(val)
    if mode == "reset": q("delete from prodopt where code=? and kind=? and key=?", (code, kind, key))
    else: q("insert into prodopt values(?,?,?,?,?) on conflict(code, kind, key) do update set val=excluded.val, mode=excluded.mode", (code, kind, key, val, mode))
    return jsonify(ok=True)

@app.post("/api/mapping/bulk")   # save many answers at once, read the SKUs again once
@need(admin=True)
def map_bulk():
    b, n = request.get_json(), 0
    for c in b.get("colours", []):
        if str(c.get("alias", "")).strip() and str(c.get("name", "")).strip(): upsert_word("colour", squash(c["alias"]), str(c["name"]).strip()[:60]); n += 1
    for s in b.get("skus", []):
        prod = re.sub(r"[^A-Z0-9]", "", str(s.get("prod", "")).upper())
        if prod and s.get("sku"):
            q("insert into skumap values(?,?,?,?,?,'manual') on conflict(sku) do update set prod=excluded.prod, size=excluded.size, colour=excluded.colour, src='manual'",
              (s["sku"], prod, re.sub(r"\s+", "", str(s.get("size", "")).lower()), str(s.get("colour", "")).strip(), None)); n += 1
    reparse()
    return jsonify(saved=n)

@app.post("/api/catalog/import")
@need(admin=True)
def catalog_import():
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(io.StringIO(str(request.get_json().get("csv", "")).lstrip("\ufeff")))]
    data = [(re.sub(r"[^A-Z0-9]", "", r.get("code", "").upper()), r.get("name", "")[:100], r.get("main") or "Uncategorised", r.get("sub") or "Other") for r in rows]
    data = [d for d in data if d[0] and d[1]]
    if not data: return jsonify(error="The file needs the columns code, name, main, sub"), 400
    q("insert into catalog values(?,?,?,?) on conflict(code) do update set name=excluded.name, main=excluded.main, sub=excluded.sub", data, many=True)
    q("insert into words values('product',?,?,'catalog') on conflict(kind, alias) do update set canon=excluded.canon", [(squash(d[1]), d[0]) for d in data], many=True)
    return jsonify(saved=len(data))

@app.post("/api/mapping/reparse")
@need(admin=True)
def map_reparse(): reparse(); return jsonify(ok=True)

@app.post("/api/mapping/word")
@need(admin=True)
def map_word():
    b = request.get_json(); kind, alias, name = b.get("kind"), str(b.get("alias", "")).strip(), str(b.get("name", "")).strip()
    if kind == "colour":
        if not alias or not name: return jsonify(error="Type the colour name"), 400
        key = squash(alias); upsert_word("colour", key, name)
        reparse(pairs=[(r["store"], r["sku"]) for r in q("select distinct store, sku from lparse where tok=?", (key,))])
    elif kind == "product":
        code = re.sub(r"[^A-Z0-9]", "", alias.upper())
        if not code or not name: return jsonify(error="Type the short code and the product name"), 400
        upsert_word("product", squash(code), code); upsert_word("product", squash(name), code); upsert_word("pname", code, name); reparse()
    elif kind == "ignore":
        if not alias: return jsonify(error="Type the word to ignore"), 400
        upsert_word("ignore", re.sub(r"[^A-Z0-9]", "", alias.upper()), ""); reparse()
    else: return jsonify(error="Unknown kind"), 400
    return jsonify(ok=True)

@app.post("/api/mapping/word/delete")
@need(admin=True)
def map_word_delete():
    b = request.get_json(); q("delete from words where kind=? and alias=?", (b.get("kind"), b.get("alias"))); reparse()
    return jsonify(ok=True)

@app.post("/api/mapping/sku")
@need(admin=True)
def map_sku():
    b = request.get_json(); sku, prod = str(b.get("sku", "")).strip(), re.sub(r"[^A-Z0-9]", "", str(b.get("prod", "")).upper())
    size = re.sub(r"\s+", "", str(b.get("size", "")).lower())
    if size and not re.fullmatch(r"\d{1,3}x\d{1,3}", size):
        size = {"single": "single", "double": "double", "king": "king", "superking": "super king", "queen": "queen"}.get(size, "")
        if not size: return jsonify(error="Size looks like 18x18, or Single / Double / King / Super King"), 400
    if not sku or not prod: return jsonify(error="Product code is needed"), 400
    q("insert into skumap values(?,?,?,?,?,'manual') on conflict(sku) do update set prod=excluded.prod, size=excluded.size, colour=excluded.colour, src='manual'",
      (sku, prod, size, str(b.get("colour", "")).strip(), None))
    reparse(pairs=[(r["store"], r["sku"]) for r in q("select store, sku from listing where sku=?", (sku,))])
    return jsonify(ok=True)

@app.post("/api/mapping/records")   # the file your other system exports: links each SKU to its readable product SKU
@need(admin=True)
def map_records():
    rd = csv.DictReader(io.StringIO(str(request.get_json().get("csv", "")).lstrip("\ufeff")))
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in rd]
    if not rows or "sku code" not in rows[0] or "product sku" not in rows[0]:
        return jsonify(error="The file needs the columns 'SKU Code' and 'Product SKU'"), 400
    ctx, learned, data = load_ctx(), 0, []
    for r in rows:
        code, readable = r["sku code"], r["product sku"]
        if not code or not readable: continue
        rd_ = parse_comp(readable, ctx); colour = title(rd_["cwords"])
        _, _, _, tok = resolve_colour(parse_comp(code.split("+")[0], ctx)["cwords"], ctx)
        if tok and colour and tok not in ctx.aliases:
            upsert_word("colour", tok, colour, "records"); ctx.aliases[tok] = colour; learned += 1
        data.append((code, ctx.prod_alias.get(squash(rd_["prod"]), rd_["prod"]), rd_["size"], colour, num(r.get("pack quantity"))))
    q("insert into skumap values(?,?,?,?,?,'records') on conflict(sku) do update set prod=excluded.prod, size=excluded.size, colour=excluded.colour, qty=excluded.qty, src='records'", data, many=True)
    reparse()
    return jsonify(rows=len(data), learned=learned)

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
    ensure_parsed()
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
    sm = q("select count(*) n, sum(case when status='ok' then 1 else 0 end) ok from lparse where idx=0", one=True)
    return jsonify(stores=out, smart={"total": sm["n"], "ok": int(sm["ok"] or 0)},
                   totals={k: sum(r[k] for r in out) for k in ("total", "out_now", "out_today", "in_today")})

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
    r.headers.update({"X-Frame-Options": "DENY", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "no-referrer", "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
        "Cross-Origin-Opener-Policy": "same-origin",
        "Content-Security-Policy": "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' https: data:; "
                                   "connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"})
    if DB_URL: r.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return r

if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=5000)
