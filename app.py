import base64, csv, hashlib, hmac, io, json, os, re, secrets, smtplib, sqlite3, time
from email.message import EmailMessage
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from decimal import Decimal, ROUND_HALF_UP
REPORT_ZONE=ZoneInfo(os.environ.get('APP_TZ','Asia/Karachi'))
from functools import wraps
import requests
from flask import Flask, Response, g, jsonify, request, session, render_template_string, redirect
from werkzeug.security import check_password_hash, generate_password_hash
from smart import parse_title, PARSER_VERSION, COLOUR_VOCAB, Ctx, keys_for, known_products, parse_comp, parse_query, parse_sku, resolve_colour, size_of, squash, title
from ui_page import PAGE
from smart import validate, map_sheet
from uuid import uuid4
import ui_page

API, SITE = "https://api.onbuy.com/v2", 2000   # 2000 = OnBuy UK
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
DB_URL = os.environ.get("DATABASE_URL") or os.environ.get("POSTGRES_URL")   # set on Vercel; empty = local SQLite
os.environ.setdefault("TZ", os.environ.get("APP_TZ", "Asia/Karachi"))
if hasattr(time, "tzset"): time.tzset()
NOW = lambda: int(time.time())
stamp = lambda: time.strftime("%Y-%m-%d %H:%M:%S")

raw = os.environ.get("STORES_JSON")
configured = json.loads(raw) if raw else (json.load(open(P("stores.json"))) if os.path.exists(P("stores.json")) else [])
STORES = [s for s in configured if all(str(s.get(k) or "").strip() not in ("", "...") for k in ("name", "consumer_key", "secret_key"))]
NAMES = {s["name"]: s for s in STORES}

if len(NAMES) != len(STORES):
    raise ValueError("Store names must be unique")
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
# Connections are kept open and reused: opening a new one for every query is slow.
_idle=[]
if DB_URL:
    import psycopg
    from psycopg.rows import dict_row

def _connect():
    # prepare_threshold=None keeps transaction poolers (Supabase, PgBouncer) working on reused connections.
    return psycopg.connect(DB_URL,row_factory=dict_row,autocommit=True,prepare_threshold=None,connect_timeout=10)

def _checkout():
    try: c,used=_idle.pop()
    except IndexError: return _connect()
    if time.time()-used>30:   # the server may have dropped an idle connection
        try: c.execute("select 1")
        except Exception:
            c.close(); return _connect()
    return c

def _checkin(c):
    if c.closed or c.broken or len(_idle)>=8: c.close()
    else: _idle.append((c,time.time()))

def q(sql, args=(), one=False, many=False):
    if DB_URL:
        c, sql = _checkout(), sql.replace("?", "%s")
        try:
            cur = c.cursor()
            if many:
                with c.transaction(): cur.executemany(sql, args)
            else: cur.execute(sql, args)
            rows = [dict(r) for r in cur.fetchall()] if cur.description else []
        finally:
            _checkin(c)
    else:
        c = sqlite3.connect(P("stock.db"), timeout=20); c.row_factory = sqlite3.Row
        try:
            cur = c.cursor()
            cur.executemany(sql, args) if many else cur.execute(sql, args)
            rows = [dict(r) for r in cur.fetchall()] if cur.description else []
            c.commit()
        finally:
            c.close()
    return (rows[0] if rows else None) if one else rows

ID = "bigserial" if DB_URL else "integer"
schema = [
    "create table if not exists listing_opc(store text,sku text,opc text,primary key(store,sku))",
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
    "create table if not exists prodhide(code text primary key)",
    "create table if not exists prodmerge(code text primary key, target text)",
    "create table if not exists ordcache(k text primary key, ts bigint, data text)",
    "create table if not exists tokens(store text primary key, token text, exp bigint)",
    "create table if not exists throttle(k text, ts bigint)",
    "create index if not exists t_k on throttle(k)",
    "create table if not exists otp(email text primary key, code_hash text, exp bigint, tries integer, tok_hash text, tok_exp bigint)",
]
if DB_URL:
    _c=_checkout()
    with _c.pipeline():
        for ddl in schema: _c.execute(ddl)
    _checkin(_c)
else:
    for ddl in schema: q(ddl)

SEED = """FTS25|25cm Plain Fitted Sheet|Bedding|Fitted Sheets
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
    if (q("select v from meta where k='seed'", one=True) or {}).get("v") == "4": return
    cat, wrd = [], []
    for line in SEED.strip().splitlines():
        codes, name, main, sub = [x.strip() for x in line.split("|")]
        cl = [re.sub(r"[^A-Z0-9]", "", c.upper()) for c in codes.split("/")]
        cat.append((cl[0], name, main, sub)); wrd += [(squash(a), cl[0]) for a in cl + [name]]
    q("insert into catalog(code, name, main, sub) values(?,?,?,?) on conflict(code) do nothing", cat, many=True)
    q("insert into words values('product',?,?,'seed') on conflict(kind, alias) do nothing", wrd, many=True)
    tie = [(pre + t, "Tie Dye " + d, "seed") for pre in ("tiedye", "tyedye") for t, d in
           (("grey", "Grey"), ("lightgrey", "Light Grey"), ("teal", "Teal"), ("lilac", "Lilac"), ("beige", "Beige"), ("cream", "Cream"))]
    q("insert into words values('colour',?,?,?) on conflict(kind, alias) do nothing", [(a, c, s) for a, c, s in tie], many=True)
    opts = [("SGIR", "size", v, v, "add") for v in "50x80 60x110 60x220 80x150 80x300 120x120 140x200 160x230 200x290".split()]
    opts += [("SGIR", "colour", squash(v), v, "add") for v in ["Beige", "Black", "Cream", "Grey", "Navy", "Ochre", "Pink", "Rust", "Tie Dye Grey",
                                                              "Tie Dye Light Grey", "Tie Dye Teal", "Tie Dye Lilac", "Tie Dye Beige", "Tie Dye Cream"]]
    q("insert into prodopt values(?,?,?,?,?) on conflict(code, kind, key) do nothing", opts, many=True)
    q("update catalog set name='25cm Plain Fitted Sheet' where code='FTS25' and name='25cm Fitted Sheet'")
    q("insert into meta values('seed','4') on conflict(k) do update set v=excluded.v")
seed()

for _alter in ("alter table users add column pages text", "alter table catalog add column cover text"):
    try: q(_alter)
    except Exception: pass   # the column is already there

PAGES = {"create": "Listing Manager", "dash": "Dashboard", "analytics": "Analytics", "orders": "Orders", "prod": "Products", "stock": "Stock Manager", "act": "Activity", "rep": "Reports", "stores": "Stores", "users": "Users"}
STAFF_DEFAULT = ["dash", "analytics", "orders", "prod", "stock", "act", "rep"]
def allowed(row):
    if row["role"] == "admin": return list(PAGES)
    own = [x for x in (row["pages"] or "").split(",") if x in PAGES and x not in ("stores", "users")]
    return own or STAFF_DEFAULT

def blocked(key, limit, window):
    return q("select count(*) n from throttle where k=? and ts>?", (key, NOW() - window), one=True)["n"] >= limit
def hit(key):
    q("delete from throttle where ts<?", (NOW() - 3600,)); q("insert into throttle values(?,?)", (key, NOW()))
ip = lambda: (request.headers.get("x-forwarded-for", "").split(",")[0].strip() or request.remote_addr or "?")

# ---------- users, login, password reset ----------
def need(admin=False, page=None):
    def deco(f):
        @wraps(f)
        def w(*a, **k):
            u = session.get("u")
            row = u and q("select * from users where username=? and active=1", (u,), one=True)
            if not row: return jsonify(error="login"), 401
            if admin and row["role"] != "admin": return jsonify(error="Admins only"), 403
            if page and not set(page if isinstance(page, tuple) else (page,)) & set(allowed(row)): return jsonify(error="You do not have access to this page"), 403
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
    q("insert into users(username, email, hash, role, active, created) values(?,?,?,?,1,?)", (name, email, generate_password_hash(pw), role, stamp()))

@app.get("/api/me")
def me():
    if not q("select 1 from users limit 1", one=True): return jsonify(setup=True)
    u = session.get("u")
    row = u and q("select * from users where username=? and active=1", (u,), one=True)
    if not row: return jsonify(error="login"), 401
    return jsonify(user=row["username"], email=row["email"], role=row["role"], pages=allowed(row), stores=[s["name"] for s in STORES])

@app.post("/api/setup")
def setup():
    if q("select 1 from users limit 1", one=True): return jsonify(error="Already set up"), 400
    b, key = request.get_json(), os.environ.get("SETUP_KEY", "")
    if demo():
        return jsonify(error="Configure a store before creating an admin."),403
    if (DB_URL or key or request.remote_addr not in ("127.0.0.1", "::1")) and (not key or not hmac.compare_digest(key.encode(), str(b.get("setup_key", "")).encode())):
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
def users(): return jsonify([{**dict(r), "pages": allowed(r)} for r in q("select username, email, role, active, created, pages, 0 as x from users order by created")])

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
    if "pages" in b:
        pg = [x for x in b["pages"] if x in PAGES and x not in ("stores", "users")]
        if not pg: return jsonify(error="Pick at least one page"), 400
        q("update users set pages=? where username=?", (",".join(pg), name))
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

# Persist OnBuy creation receipts and apply approved stock and prices.
def register_publishing(app, q, need, stores, auth, api):
    q("""create table if not exists creation_jobs(
        id text primary key, owner text, store text, title text, created bigint,
        state text, note text, queue_id text, offers text, next_check bigint, fingerprint text)""")
    q("""create unique index if not exists creation_active on creation_jobs(fingerprint)
          where state != 'rejected'""")
    q("create table if not exists submission_detail(id text primary key, payload text, url text, removed integer default 0)")
    q("create table if not exists listing_audit(id text primary key, variants integer)")
    for row in q("""select d.id,d.payload from submission_detail d left join listing_audit a on a.id=d.id
                    where a.id is null and d.payload is not null"""):
        count=len(json.loads(row["payload"])["products"][0]["variants"])
        q("insert into listing_audit values(?,?) on conflict do nothing",(row["id"],count))
    public = "id,store,title,created,state,note,queue_id,next_check"

    def get(job):
        return dict(q(f"select {public} from creation_jobs where id=?", (job,), one=True))

    def save(job, state, note, queue="", remaining=None, delay=0):
        q(
            """update creation_jobs set state=?,note=?,queue_id=?,offers=coalesce(?,offers),
            next_check=? where id=?""",
            (
                state,
                note[:3000],
                queue,
                json.dumps(remaining) if remaining is not None else None,
                int(time.time()) + delay,
                job,
            ),
        )
        return get(job)

    def remote(store, method, path, **args):
        response = requests.request(
            method, api + path, headers=auth(store), timeout=(8, 45), allow_redirects=False, **args
        )
        if response.status_code == 401 and method == "GET":
            # A new token sometimes takes a few seconds to propagate.
            time.sleep(2)
            response = requests.request(
                method, api + path, headers=auth(store), timeout=(8, 45), allow_redirects=False, **args
            )
        if response.status_code == 401:
            q("delete from tokens where store=?", (store["name"],))
        if 300 <= response.status_code < 400:
            raise ValueError("Unexpected redirect from marketplace")
        response.raise_for_status()
        return response.json()

    def problem(result):
        return str(result.get("error") or result.get("message") or "Rejected by OnBuy")[:250]

    @app.post("/api/create/publish")
    @need(page="create")
    def publish():
        body = request.get_json()
        store = (
            stores.get(body.get("store"))
            if isinstance(body, dict) and isinstance(body.get("store"), str)
            else None
        )
        if not store or body.get("confirm") != store["name"] or body.get("live") is not True:
            return jsonify(error="Select and confirm a configured store."), 400
        payload = body.get("payload")
        try:
            issues, _ = validate(payload)
            p = payload["products"][0]
            if issues or p["published"] != 1:
                return jsonify(error="Correct the listing before publishing.", issues=issues), 400
        except (KeyError, TypeError, ValueError, IndexError, AttributeError):
            return jsonify(error="Invalid product data."), 400
        offers = [v["listings"]["new"] for v in p["variants"]]
        name = store["name"]
        signature = json.dumps([name, sorted(o["sku"].casefold() for o in offers)])
        fingerprint = hashlib.sha256(signature.encode()).hexdigest()
        job = uuid4().hex
        inserted = q(
            """insert into creation_jobs values(?,?,?,?,?,'checking','Checking for existing SKUs','',?,0,?)
                        on conflict do nothing returning id""",
            (
                job,
                g.user["username"],
                name,
                p["product_name"],
                int(time.time()),
                json.dumps(offers),
                fingerprint,
            ),
            one=True,
        )
        if not inserted:
            return (
                jsonify(
                    error="These SKUs have already been submitted to this store. Check submissions before trying again."
                ),
                409,
            )
        q("insert into listing_audit values(?,?)",(job,len(offers)))
        q("insert into submission_detail(id,payload) values(?,?)",(job,json.dumps(payload)))
        try:
            for i in range(0, len(offers), 20):
                skus = [o["sku"] for o in offers[i : i + 20]]
                result = remote(
                    store,
                    "GET",
                    "/listings",
                    params={"site_id": 2000, "filter[sku]": skus, "limit": 100},
                )
                if (
                    not isinstance(result.get("results"), list)
                    or result.get("error")
                    or result.get("success") is False
                ):
                    raise ValueError()
                if result["results"]:
                    return jsonify(
                        save(
                            job,
                            "rejected",
                            "Already listed or conflicting SKUs returned by OnBuy. Check "
                            + ", ".join(str(r["sku"]) for r in result["results"]),
                        )
                    )
        except Exception:
            return jsonify(
                save(
                    job,
                    "rejected",
                    "Could not check existing SKUs. Verify store credentials and retry. Nothing submitted.",
                )
            )
        save(job, "sending", "Sending product. If interrupted, check the seller panel before retrying.")
        try:
            result = remote(store, "POST", "/products", json=payload)
            row = result["results"][0]
            if row.get("success") is False or row.get("error"):
                return jsonify(save(job, "rejected", problem(row)))
            queue = str(row.get("queue_id") or "")
            if row.get("success") is not True or not re.fullmatch(r"[a-zA-Z0-9_-]+", queue):
                raise ValueError()
            return jsonify(
                save(job, "queued", "Waiting for OnBuy to create the product.", queue, delay=30)
            )
        except requests.HTTPError as err:
            if err.response.status_code in (400, 401, 403, 422, 429):
                try:
                    detail = problem(err.response.json())
                except Exception:
                    detail = "Check the product and store permissions."
                return jsonify(save(job, "rejected", f"OnBuy {err.response.status_code} · {detail}"))
        except Exception:
            pass
        return jsonify(
            save(job, "unknown", "Submission could not be confirmed. Check OnBuy before resubmitting.")
        )

    def advance(job, manual=False):
        now = int(time.time())
        states = "('queued','partial')" if manual else "('queued')"
        r = q(
            f"""update creation_jobs set next_check=? where id=? and state in {states}
                and next_check<=? returning *""",
            (now + 270, job, now),
            one=True,
        )
        if not r:
            return get(job)
        queue = r["queue_id"]
        store = stores.get(r["store"])
        offers = json.loads(r["offers"])
        if not store:
            return save(job, r["state"], "Store is no longer configured.", queue, delay=60)
        if r["state"] == "queued":
            try:
                result = remote(store, "GET", "/queues/" + queue, params={"site_id": 2000})["results"]
                if str(result["queue_id"]) != queue:
                    raise ValueError()
                status = result["status"].lower()
                if status in ("failed", "failure", "error"):
                    return save(job, "rejected", problem(result), queue)
                if status != "success":
                    return save(job, "queued", "OnBuy queue status · " + status, queue, delay=60)
                url=result.get("product_url","")
                if re.match(r"^https://(?:www\.)?onbuy\.com/",url or ""):
                    q("update submission_detail set url=? where id=?",(url,job))
                if "variant_opcs" in result and len(result["variant_opcs"]) != len(offers):
                    return save(
                        job,
                        "unknown",
                        "The number of created variants differs. Check OnBuy before activating.",
                        queue,
                    )
            except Exception:
                return save(
                    job, "queued", "Could not read the queue yet. Will check again.", queue, delay=60
                )
        save(job, "activating", "Applying approved prices and stock. Check OnBuy if interrupted.", queue)
        try:
            result = remote(store, "PUT", "/listings/by-sku", json={"site_id": 2000, "listings": offers})
            by_sku = (
                {row["sku"]: row for row in result["results"]} if result.get("success") is True else {}
            )
            failed, reasons = [], []
            for offer in offers:
                sku = offer["sku"]
                row = by_sku.get(sku)
                if not row or row.get("error") or row.get("success") is False:
                    failed.append(offer)
                    reasons.append(f"{sku} · " + (problem(row) if row else "No confirmation"))
            if failed:
                return save(
                    job,
                    "partial",
                    f"{len(failed)} unconfirmed. " + " / ".join(reasons),
                    queue,
                    failed,
                    30,
                )
            return save(
                job,
                "accepted",
                "OnBuy accepted the stock and prices. Check visibility in the seller panel.",
                queue,
                [],
            )
        except Exception:
            return save(
                job,
                "partial",
                "Price and stock update unconfirmed. Check OnBuy before retrying.",
                queue,
                offers,
                60,
            )

    @app.get("/api/create/jobs")
    @need(page="create")
    def jobs():
        where, args = ("", ()) if g.user["role"] == "admin" else ("where owner=?", (g.user["username"],))
        where+=(" and " if where else " where ")+"id not in (select id from submission_detail where removed=1)"
        return jsonify(
            [
                dict(r)
                for r in q(
                    f"select {public} from creation_jobs {where} order by created desc", args
                )
            ]
        )

    @app.get("/api/create/jobs/<job>")
    @need(page="create")
    def detail(job):
        r=q("""select j.owner, j.offers,d.payload,d.url from creation_jobs j left join submission_detail d on d.id=j.id
            where j.id=? and coalesce(d.removed,0)=0""",(job,),one=True)
        if not r or (g.user["role"]!="admin" and r["owner"]!=g.user["username"]):
            return jsonify(error="Submission unavailable."),404
        return jsonify(payload=json.loads(r["payload"] or "null"),offers=json.loads(r["offers"]),url=r["url"])

    @app.post("/api/create/remove")
    @need(admin=True)
    def remove():
        target=request.get_json().get("id")
        if not target: return jsonify(error="Select a submission."),400
        q("""insert into submission_detail(id,removed) select id,1 from creation_jobs
          where (id=? or ?='all') and state not in ('sending','checking','queued','activating')
          on conflict(id) do update set removed=1,payload=null,url=null""",(target,target))
        return jsonify(ok=True)

    @app.post("/api/create/jobs/<job>")
    @need(page="create")
    def check(job):
        body = request.get_json()
        row = q("select owner, store from creation_jobs where id=?", (job,), one=True)
        if not row or (g.user["role"] != "admin" and row["owner"] != g.user["username"]):
            return jsonify(error="Submission unavailable."), 404
        return jsonify(advance(job, body.get("retry") == row["store"]))

    def tick():
        for row in q(
            "select id from creation_jobs where state='queued' and next_check<=? order by next_check limit 2",
            (int(time.time()),),
        ):
            advance(row["id"])

    return tick


advance_listings = register_publishing(app, q, need, NAMES, auth, API)


def num(v):
    try: return int(float(v))
    except (TypeError, ValueError): return None

def words(t): return " " + " ".join(re.findall(r"[a-z0-9.]+", str(t).lower())) + " "

def view(r):
    img = r.get("image_url") or r.get("image") or ""
    if not img and isinstance(r.get("images"), list) and r["images"]: img = r["images"][0]
    return {"sku": str(r.get("sku") or "").strip(), "stock": num(r.get("stock")), "image": img if isinstance(img, str) and img.startswith("http") else "",
            "name": str(r.get("name") or r.get("product_name") or r.get("title") or r.get("product title") or r.get("product name") or r.get("listing title") or "")[:200], "group": r.get("group_sku") or ""}

def opc_of(row):
    return str(row.get("opc") or row.get("product_encoded_id") or "").strip().upper()


@app.get("/api/products/deleted.csv")
@need(admin=True)
def deleted_csv():
    # Reuse the durable activity ledger, including earlier successful deletions.
    rows=q("""select ts, "user", store, sku, note, old_stock from activity
              where action='delete' and status='ok' order by id desc""")
    output=io.StringIO(newline="")
    writer=csv.writer(output)
    writer.writerow(["Deleted at","User","Store","SKU","OPC","Previous stock"])
    def cell(value):
        if isinstance(value,str) and value.lstrip().startswith(("=","+","-","@")):
            return "'"+value
        return value
    for row in rows:
        writer.writerow([cell(row[k]) for k in ("ts","user","store","sku","note","old_stock")])
    return Response("\ufeff"+output.getvalue(),content_type="text/csv; charset=utf-8",
                    headers={"Content-Disposition":"attachment; filename=deleted-skus.csv",
                             "Cache-Control":"private, no-store"})


@app.post("/api/products/find")
@need(admin=True)
def find_listings():
    body=request.get_json()
    store=NAMES.get(body.get("store"))
    term=str(body.get("term") or "").strip()
    if not store or not term or len(term)>150:
        return jsonify(error="Select a store and enter an OPC, SKU or product keyword."),400
    offset=body.get("offset",0)
    if type(offset) is not int or not 0<=offset<=2147483647:
        return jsonify(error="Invalid search offset."),400
    if body.get("live"):
        try:
            data=call("GET","/listings",headers=auth(store),store=store,
                      params={"site_id":SITE,"filter[opc]":term.upper(),"limit":100,"offset":offset})
            rows=[dict(view(r),opc=opc_of(r)) for r in data["results"] if opc_of(r)==term.upper()]
            total=(data.get("metadata") or {}).get("total_rows")
            more=offset+len(rows)<int(total) if total is not None else len(rows)==100
            return jsonify(rows=rows,more=bool(rows and more))
        except Exception:
            return jsonify(error="Could not check OnBuy. Check your connection and retry."),502
    match="%"+term.lower().replace("!","!!").replace("%","!%").replace("_","!_")+"%"
    rows=q("""select l.sku,l.name,l.stock,l.image,coalesce(o.opc,'') opc
              from listing l left join listing_opc o on l.store=o.store and l.sku=o.sku
              where l.store=? and (lower(l.sku) like ? escape '!' or lower(l.name) like ? escape '!'
              or lower(o.opc) like ? escape '!' or l.norm like ? escape '!')
              order by case when lower(l.sku)=? or lower(o.opc)=? then 0 else 1 end,l.sku limit 101 offset ?""",
           (store["name"],match,match,match,match,term.lower(),term.lower(),offset))
    return jsonify(rows=rows[:100],more=len(rows)>100)


def listing_error(data, fallback):
    if isinstance(data,dict):
        for field in ("error","errors","message","detail"):
            if data.get(field):
                return str(data[field])[:220]
    return fallback


def inspect_listings(headers, skus):
    # One exact filter per request avoids repeated query keys being collapsed.
    def lookup(sku):
        try:
            response=requests.request("GET",API+"/listings",headers={**headers,"Cache-Control":"no-cache"},
                params={"site_id":SITE,"filter[sku]":sku,"limit":100},timeout=(4,10),allow_redirects=False)
            data=response.json()
            rows=data.get("results")
            if (response.status_code!=200 or data.get("success") is False or data.get("error")
                or data.get("errors") or str(data.get("status","")).lower() in ("error","failed","failure")
                or not isinstance(rows,list)):
                return None,listing_error(data,f"OnBuy lookup failed (HTTP {response.status_code}).")
            total=(data.get("metadata") or {}).get("total_rows")
            if total is not None and int(total)!=len(rows):
                return None,"Incomplete OnBuy results."
            if not rows:
                return None,None
            if len(rows)!=1 or str(rows[0].get("sku"))!=sku or not opc_of(rows[0]):
                return None,"OnBuy did not return one exact SKU with an OPC."
            return rows[0],None
        except (requests.RequestException,ValueError,TypeError,AttributeError):
            return None,"Could not read the OnBuy listing. Check your connection and API access."
    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(zip(skus,pool.map(lookup,skus)))


@app.post("/api/products/review")
@app.post("/api/products/delete")
@need(admin=True)
def delete_listings():
    review=request.path.endswith("/review")
    body=request.get_json()
    name=body.get("store")
    store=NAMES.get(name)
    items=body.get("items")
    if (not store or not isinstance(items,list) or not 1<=len(items)<=20
        or any(not isinstance(x,dict) or not isinstance(x.get("sku"),str)
               or not x["sku"].strip() or not isinstance(x.get("opc",""),str) for x in items)):
        return jsonify(error="Select a store and 1–20 valid listings."),400
    selected={x["sku"]:opc_of(x) for x in items}
    if len(selected)!=len(items):
        return jsonify(error="Duplicate selection."),400
    if not review and (body.get("confirm")!="DELETE "+name or not all(selected.values())):
        return jsonify(error="Review the live OPCs and confirm the store."),400
    try:
        headers=auth(store)
    except Exception:
        return jsonify(error="Could not authenticate this store with OnBuy. Nothing deleted."),502
    live,blocked=[],{}
    for sku,(row,reason) in inspect_listings(headers,selected).items():
        if reason or not row:
            blocked[sku]=reason or "SKU not found on OnBuy. Sync this store."
        elif selected[sku] and selected[sku]!=opc_of(row):
            blocked[sku]="OPC changed. Sync this store and review the new listing."
        else:
            live.append(row)
    if review:
        return jsonify(items=[dict(view(r),opc=opc_of(r),sku=r["sku"]) for r in live],blocked=blocked)
    if blocked:
        return jsonify(error="Nothing deleted. "+" ".join(f"{k} — {v}" for k,v in blocked.items())),409
    # Send the destructive request exactly once, even if the connection drops.
    statuses={}
    problem="OnBuy did not confirm this SKU. Check the store before retrying."
    try:
        response=requests.request("DELETE",API+"/listings/by-sku",headers=headers,
                    json={"site_id":SITE,"skus":list(selected)},timeout=(8,30),allow_redirects=False)
        try:
            result=response.json()
        except ValueError:
            result={}
        if not isinstance(result,dict):
            result={}
        if not 200<=response.status_code<300:
            problem=f"OnBuy HTTP {response.status_code} — "+listing_error(result,"Check store permissions and API limits.")
        else:
            problem=listing_error(result,problem)
            statuses=result.get("results",{})
            if isinstance(statuses,list):
                statuses={str(r["sku"]):r for r in statuses if isinstance(r,dict) and "sku" in r}
            if not isinstance(statuses,dict):
                statuses={}
    except requests.RequestException:
        problem="Connection lost during deletion. Check OnBuy before retrying."
    done,failed=[],{}
    for sku in selected:
        item=statuses.get(sku)
        if not isinstance(item,dict):
            item={}
        if item.get("error") or item.get("errors") or item.get("success") is False:
            failed[sku]=listing_error(item,"OnBuy rejected this SKU.")
        elif str(item.get("status","")).lower()!="ok" and item.get("success") is not True:
            failed[sku]=listing_error(item,problem)
    accepted=[k for k in selected if k not in failed]
    if accepted:
        after=inspect_listings(headers,accepted)
        pending=[k for k,(row,reason) in after.items() if row]
        if pending:
            time.sleep(1)
            after.update(inspect_listings(headers,pending))
        for sku,(row,reason) in after.items():
            if reason or row:
                failed[sku]="Deletion unverified. "+(reason or "Still listed on OnBuy.")+" Check the store before retrying."
            else:
                done.append(sku)
    q("""insert into activity(ts,"user",store,sku,old_stock,new_stock,action,status,note)
         values(?,?,?,?,?,?,'delete',?,?)""",
      [(stamp(),g.user["username"],name,r["sku"],num(r.get("stock")),None,
        "ok" if r["sku"] in done else "failed",failed.get(r["sku"],opc_of(r))) for r in live],many=True)
    if done:
        for table in ("listing","lparse","listing_opc"):
            q(f"delete from {table} where store=? and sku=?",[(name,k) for k in done],many=True)
    return jsonify(deleted=done,failed=failed)


def put(store, rows, ver):
    mappings=[(store,view(r)["sku"],opc_of(r)) for r in rows if view(r)["sku"] and opc_of(r)]
    if mappings:
        q("""insert into listing_opc values(?,?,?) on conflict(store,sku)
             do update set opc=excluded.opc""",mappings,many=True)
    data = [(store, v["sku"], words(v["sku"]) + words(v["group"]), v["stock"], v["name"], v["image"], ver)
            for v in map(view, rows) if v["sku"]]
    q("""insert into listing values(?,?,?,?,?,?,?) on conflict(store, sku) do update set norm=excluded.norm,
         stock=excluded.stock, name=excluded.name, image=excluded.image, ver=excluded.ver""", data, many=True)

def finish(store, ver):
    q("delete from listing where store=? and ver<?", (store, ver))
    q("insert into storeinfo values(?,?) on conflict(store) do update set loaded=excluded.loaded", (store, NOW()))
    reparse(store=store)

def listing_page(s,head,pos,ver):
    result=call("GET","/listings",store=s,headers=head,params={"site_id":SITE,"limit":100,"offset":pos,"sort[last_created]":"asc"})
    rows=result.get("results")
    meta=result.get("metadata") or {}
    total=num(meta.get("total_rows"))
    if (not isinstance(rows,list) or result.get("error") or result.get("success") is False
        or num(meta.get("offset",pos))!=pos or any(not view(r)["sku"] for r in rows)):
        raise ValueError("Invalid OnBuy page. Saved listings retained.")
    if rows:
        if len({view(r)["sku"] for r in rows})!=len(rows):
            raise ValueError("Duplicate SKU in listing page. Check the store export.")
        put(s["name"],rows,ver)
    end=pos+len(rows)
    done=not rows or total==end
    if done or pos:
        count=q("select count(*) n from listing where store=? and ver=?",(s["name"],ver),one=True)["n"]
        if count!=end or (done and total is not None and total!=end) or (not end and total is None):
            raise ValueError("Incomplete or repeated listing page. Refresh again. Older listings retained.")
    if total is not None and end>total:
        raise ValueError("Listing count changed. Restart the download.")
    return end,done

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
            offset,done = listing_page(s,head,offset,ver)
            if done: break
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
        pos,done = listing_page(s,head,pos,ver)
        if done: break
        q("update sync set pos=? where store=?", (pos, name))
    if done: finish(name, ver); q("update sync set done=1 where store=?", (name,))
    return {"store": name, "listings": pos, "finished": done}

@app.get("/api/cron/sync")   # called every evening by Vercel Cron
def cron_sync():
    key = os.environ.get("CRON_SECRET", "")
    if not key or not hmac.compare_digest(request.headers.get("Authorization", "").encode(), ("Bearer " + key).encode()):
        return jsonify(error="Unauthorized"), 401
    advance_listings()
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
               {r["sku"]: dict(r) for r in q("select * from skumap")} if with_skumap else {},
               pnames={r["code"]: r["name"] for r in q("select code, name from catalog")})

def reparse(store=None, pairs=None):
    """Work out product / size / colour for listings again (after a new list or a new rule)."""
    c = load_ctx()
    if pairs is None: found = q("select store, sku, name from listing" + (" where store=?" if store else ""), (store,) if store else ())
    else: found = [{"store": a, "sku": b, "name": ""} for a, b in pairs]
    targets = [(r["store"], r["sku"]) for r in found]
    rows = [(r["store"], r["sku"], *comp) for r in found for comp in parse_sku(r["sku"], c, r["name"] or "")]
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
@need(page="stock")
def search():
    raw = request.get_json()["sku"]; term = squash(raw)
    ensure_parsed()
    ctx = load_ctx(False)
    pq = parse_query(raw, ctx, known_products(ctx, [r["prod"] for r in q("select distinct prod from lparse where prod<>''")]))
    found = {}
    if pq:
        sql, args = ("select l.store, l.sku, l.stock, l.name, l.image, min(p.idx) idx from lparse p join listing l "
                     "on l.store=p.store and l.sku=p.sku where p.prod in (%s)" % ",".join("?" * len(pq["prods"]))), list(pq["prods"])
        if pq["size"]: sql += " and p.size=?"; args.append(pq["size"])
        if pq["keys"]:
            ph = ",".join("?" * len(pq["keys"])); sql += f" and (p.c1 in ({ph}) or p.c2 in ({ph}) or p.tok in ({ph}))"; args += pq["keys"] * 3
        for r in q(sql + " group by l.store, l.sku, l.stock, l.name, l.image order by l.store, l.sku", args):
            found[(r["store"], r["sku"])] = {**{k: r[k] for k in ("sku", "stock", "name", "image")}, "store": r["store"], "extra": r["idx"] > 0}
    if term.strip():
        sql = """select store,sku,stock,name,image from listing where lower(sku)=?
                 or replace(replace(norm,' ',''),'.','') like ? or lower(name) like ?"""
        args=[raw.strip().lower(),"%"+term+"%","%"+" ".join(re.findall("[a-z0-9]+",raw.lower()))+"%"]
        for r in q(sql + " order by store, sku", args):
            found.setdefault((r["store"],r["sku"]),dict(r,extra=False))
    cn = {squash(r["canon"]): r["canon"] for r in q("select canon from words where kind='colour'")}
    keys, attrs = list(found), {}
    for i in range(0, len(keys), 400):   # size and colour of each result, so the page can narrow them down
        part = keys[i:i + 400]
        for r in q("select store, sku, size, c1 from lparse where idx=0 and sku in (%s)" % ",".join("?" * len(part)), [k[1] for k in part]): attrs[(r["store"], r["sku"])] = (r["size"], r["c1"])
    for k, v in found.items():
        sz, c1 = attrs.get(k, ("", "")); v["size"], v["colour"] = sz or "", (cn.get(c1) or c1.title()) if c1 else ""
    tot = {r["store"]: r["n"] for r in q("select store, count(*) n from listing group by store")}
    info = {r["store"]: r["loaded"] for r in q("select * from storeinfo")}
    names = {r["alias"]: r["canon"] for r in q("select alias, canon from words where kind='pname'")}
    out = [{"store": s["name"], "items": [v for v in found.values() if v["store"] == s["name"]], "total": tot.get(s["name"], 0),
            "loaded": when(info.get(s["name"])) or "not loaded"} for s in STORES]
    for o in out:
        for v in o["items"]: v.pop("store")
    und = pq and {"product": ", ".join(names.get(c) or c for c in pq["prods"][:3]) + (" and more" if len(pq["prods"]) > 3 else ""), "size": pq["size"] or "any size", "colour": pq["colour"] or "any colour"}
    return jsonify(understood=und, stores=out)

@app.get("/api/catalog")
@need(page=("prod", "dash", "analytics", "create"))
def catalog():
    ensure_parsed()
    st = {r["code"]: r for r in q("""select p.prod code, count(*) n, min(l.name) sample, sum(case when l.stock=0 then 1 else 0 end) outn from lparse p
          join listing l on l.store=p.store and l.sku=p.sku where p.idx=0 and p.prod<>'' group by p.prod""")}
    cat = {r["code"]: dict(r) for r in q("select code, name, main, sub, case when cover is null or cover='' then 0 else length(cover) end clen from catalog")}
    hid, mer = {r["code"] for r in q("select code from prodhide")}, {r["code"]: r["target"] for r in q("select code, target from prodmerge")}
    rows = [{"code": c, "name": cat.get(c, {}).get("name") or "", "main": cat.get(c, {}).get("main") or "Uncategorised",
             "sub": cat.get(c, {}).get("sub") or "Other", "sample": (st[c]["sample"] or "")[:90] if c in st else "", "n": int(st[c]["n"]) if c in st else 0,
             "out": int(st[c]["outn"] or 0) if c in st else 0, "clen": cat.get(c, {}).get("clen") or 0, "hidden": c in hid, "into": mer.get(c), "merged": sorted(k for k, v in mer.items() if v == c)}
            for c in set(st) | set(cat) | set(mer) | hid]
    return jsonify(sorted(rows, key=lambda r: (r["main"], r["sub"], r["code"])))

def clean(c): return re.sub(r"[^A-Z0-9]", "", str(c or "").upper())

@app.get("/api/cover")
@need()
def cover():
    r = q("select cover from catalog where code=?", (clean(request.args.get("code")),), one=True)
    if not r or not r["cover"]: return "", 404
    resp = Response(base64.b64decode(r["cover"].split(",", 1)[1]), mimetype="image/jpeg"); resp.headers["Cache-Control"] = "private, max-age=86400"; return resp

def read_table(name, raw):
    """Rows of a .csv or .xlsx file as dictionaries with lower-case column names."""
    if name.endswith(".xlsx"):
        from openpyxl import load_workbook
        rows = list(load_workbook(io.BytesIO(raw), read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True))
        head = [str(c or "").strip().lower() for c in (rows[0] if rows else [])]
        return [{h: ("" if v is None else str(v).strip()) for h, v in zip(head, r) if h} for r in rows[1:]]
    text = raw.decode("utf-8-sig", errors="replace")
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(io.StringIO(text))]

@app.post("/api/skufile")   # an export from your other system: it says which size and colour every generated SKU is
@need(admin=True)
def sku_file():
    b = request.get_json(); name = str(b.get("name", "")).lower()
    if not name.endswith((".xlsx", ".csv")): return jsonify(error="Please upload an .xlsx or .csv file"), 400
    try: rows = read_table(name, base64.b64decode(str(b.get("data", "")).split(",")[-1]))
    except Exception: return jsonify(error="That file could not be read"), 400
    first = lambda r, *keys: next((r[k] for k in keys if r.get(k)), "")
    ctx, data, learned, prods = load_ctx(), [], 0, {}
    if not any(first(r, "generated sku", "sku code", "sku") for r in rows): return jsonify(error="The file needs a 'Generated SKU' column (or 'SKU Code')"), 400
    for r in rows:
        code = first(r, "generated sku", "sku code", "sku")
        if not code: continue
        readable, pname, sub_cat = first(r, "product sku"), first(r, "product name", "title"), first(r, "sub category", "category")
        prod = size = colour = ""; qty = num(first(r, "pack quantity"))
        if readable:
            d = parse_comp(readable, ctx, ids=False); prod = ctx.prod_alias.get(squash(d["prod"]), d["prod"]); size, colour, qty = d["size"], title(d["cwords"]), qty or d["qty"]
        t = parse_title(pname, ctx) if pname else {}
        prod, size, colour = prod or t.get("prod", ""), size or t.get("size", ""), colour or t.get("colour", "")
        _, _, _, tok = resolve_colour(parse_comp(code.split("+")[0], ctx)["cwords"], ctx)
        if tok and colour and tok not in ctx.aliases: upsert_word("colour", tok, colour, "file"); ctx.aliases[tok] = colour; learned += 1
        if prod and prod not in ctx.pnames and sub_cat: prods[prod] = sub_cat.title()
        data.append((code, prod, size, colour, qty))
    q("insert into skumap values(?,?,?,?,?,'file') on conflict(sku) do update set prod=excluded.prod, size=excluded.size, colour=excluded.colour, qty=excluded.qty, src='file'", data, many=True)
    if prods: q("insert into catalog(code, name, main, sub) values(?,?,'Uncategorised',?) on conflict(code) do nothing", [(c, n, n) for c, n in prods.items()], many=True)
    reparse()
    return jsonify(linked=len(data), learned=learned, products=len(prods))

@app.post("/api/catalog/remove")
@need(admin=True)
def catalog_remove():
    q("insert into prodhide values(?) on conflict(code) do nothing", (clean(request.get_json().get("code")),)); return jsonify(ok=True)

@app.post("/api/catalog/restore")
@need(admin=True)
def catalog_restore():
    q("delete from prodhide where code=?", (clean(request.get_json().get("code")),)); return jsonify(ok=True)

@app.post("/api/catalog/merge")
@need(admin=True)
def catalog_merge():
    b = request.get_json(); code, into = clean(b.get("code")), clean(b.get("into"))
    into = (q("select target from prodmerge where code=?", (into,), one=True) or {"target": into})["target"]
    if not code or not into or code == into: return jsonify(error="Pick a different product to merge into"), 400
    q("update prodmerge set target=? where target=?", (into, code))
    q("insert into prodmerge values(?,?) on conflict(code) do update set target=excluded.target", (code, into))
    q("update words set canon=? where kind='product' and canon=?", (into, code))
    upsert_word("product", squash(code), into, "merge")
    reparse()
    return jsonify(ok=True)

@app.post("/api/catalog/unmerge")
@need(admin=True)
def catalog_unmerge():
    code = clean(request.get_json().get("code")); q("delete from prodmerge where code=?", (code,))
    upsert_word("product", squash(code), code, "merge")
    row = q("select name from catalog where code=?", (code,), one=True)
    if row: upsert_word("product", squash(row["name"]), code, "catalog")
    reparse()
    return jsonify(ok=True)

@app.post("/api/catalog")
@need(admin=True)
def catalog_save():
    b = request.get_json(); code, name = re.sub(r"[^A-Z0-9]", "", str(b.get("code", "")).upper()), str(b.get("name", "")).strip()[:100]
    if not code or not name: return jsonify(error="A short code and a product name are needed"), 400
    q("insert into catalog(code, name, main, sub) values(?,?,?,?) on conflict(code) do update set name=excluded.name, main=excluded.main, sub=excluded.sub",
      (code, name, str(b.get("main") or "Uncategorised").strip()[:60], str(b.get("sub") or "Other").strip()[:60]))
    q("insert into words values('product',?,?,'catalog') on conflict(kind, alias) do update set canon=excluded.canon", (squash(name), code))
    img = str(b.get("cover") or "")
    if img:
        if not img.startswith("data:image/jpeg;base64,") or len(img) > 600000: return jsonify(error="Please use a smaller picture"), 400
        q("update catalog set cover=? where code=?", (img, code))
    return jsonify(ok=True)

@app.get("/api/grid")
@need(page="prod")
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
    show = {t: set(cnt[t]) for t in cnt}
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

@app.post("/api/catalog/import")
@need(admin=True)
def catalog_import():
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(io.StringIO(str(request.get_json().get("csv", "")).lstrip("\ufeff")))]
    data = [(re.sub(r"[^A-Z0-9]", "", r.get("code", "").upper()), r.get("name", "")[:100], r.get("main") or "Uncategorised", r.get("sub") or "Other") for r in rows]
    data = [d for d in data if d[0] and d[1]]
    if not data: return jsonify(error="The file needs the columns code, name, main, sub"), 400
    q("insert into catalog(code, name, main, sub) values(?,?,?,?) on conflict(code) do update set name=excluded.name, main=excluded.main, sub=excluded.sub", data, many=True)
    q("insert into words values('product',?,?,'catalog') on conflict(kind, alias) do update set canon=excluded.canon", [(squash(d[1]), d[0]) for d in data], many=True)
    return jsonify(saved=len(data))

@app.post("/api/update")
@need(page="stock")
def update():
    b = request.get_json(); qty, picked = b.get("stock"), b.get("picked")
    if type(qty)!=int or not isinstance(picked,dict) or not picked or any(
        name not in NAMES or not isinstance(ids,list) or not ids or not all(isinstance(k,str) and k.strip() for k in ids)
        for name,ids in picked.items()):
        return jsonify(error="Check quantity, stores and SKUs."),400
    if not 0 <= qty <= 100000: return jsonify(error="Bad quantity"), 400
    user, action, res_all = g.user["username"], "out" if qty == 0 else "in", []
    for name, skus in picked.items():
        s = NAMES.get(name)
        if not s: continue
        skus, old, bad, err = list(dict.fromkeys(map(str, skus))), {}, {}, None
        for i in range(0, len(skus), 400):
            part = skus[i:i + 400]
            for r in q("select sku, stock from listing where store=? and sku in (%s)" % ",".join("?" * len(part)), [name] + part): old[r["sku"]] = r["stock"]
        ok=[]
        for i in range(0,len(skus),500):
            part=skus[i:i+500]
            try:
                if any(k not in old for k in part):
                    raise ValueError("Unknown SKU. Refresh this store before retrying.")
                res=call("PUT","/listings/by-sku",store=s,headers=auth(s),json={
                    "site_id":SITE,"listings":[{"sku":k,"stock":qty} for k in part]})
                rows={str(x.get("sku")):x for x in res.get("results") or []}
                for k in part:
                    x=rows.get(k,{})
                    if (res.get("success") is False or res.get("error") or x.get("error")
                        or x.get("success") is False or str(x.get("stock"))!=str(qty)):
                        bad[k]=str(x.get("error") or res.get("error") or "Stock not confirmed")[:160]
                    else: ok.append(k)
            except Exception as e:
                for k in part: bad[k]=str(e)[:160]
        q("update listing set stock=? where store=? and sku=?", [(qty, name, k) for k in ok], many=True)
        t = stamp()
        q("insert into activity(ts,\"user\",store,sku,old_stock,new_stock,action,status,note) values(?,?,?,?,?,?,?,?,?)",
          [(t, user, name, k, old.get(k), qty, action, "ok" if k in ok else "failed", err or bad.get(k, "")) for k in skus], many=True)
        res_all.append({"store": name, "sent": len(ok), "failed": len(skus) - len(ok),
                        "note": (", ".join(k+" · "+bad[k] for k in list(bad)[:4])) if len(ok) < len(skus) else ""})
    return jsonify(res_all)

# ---------- analytics & reports ----------
def since(days): return "" if days <= 0 else time.strftime("%Y-%m-%d", time.localtime(time.time() - (days - 1) * 86400))

@app.get("/api/category-stats")
@need(page=("dash","analytics"))
def category_stats():
    return jsonify(q("""select coalesce(c.main,'Uncategorised') main,count(*) n,
        sum(case when l.stock=0 then 1 else 0 end) as out_count from listing l
        left join lparse p on l.store=p.store and l.sku=p.sku and p.idx=0
        left join catalog c on p.prod=c.code group by coalesce(c.main,'Uncategorised')"""))

@app.get("/api/stats")
@need(page=("dash", "analytics"))
def stats():
    if request.args.get("quick"):
        today=time.strftime("%Y-%m-%d")
        rows=q("""select t.*,i.loaded loaded_at from (
            select store,count(*) total,sum(case when stock=0 then 1 else 0 end) out_now
            from listing group by store) t left join storeinfo i on i.store=t.store""")
        changes=q("""select store,action,count(distinct sku) n from activity
            where ts>=? and status='ok' group by store,action""",(today,))
        counts={(r["store"],r["action"]):r["n"] for r in changes}
        by_store={r["store"]:r for r in rows}
        return jsonify(stores=[dict(store=n,total=by_store.get(n,{}).get("total",0),
            out_now=int(by_store.get(n,{}).get("out_now") or 0),loaded=n in by_store,
            loaded_at=when(by_store.get(n,{}).get("loaded_at")),in_today=counts.get((n,"in"),0),
            out_today=counts.get((n,"out"),0)) for n in NAMES])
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
@need(page=("act", "dash","analytics"))
def activity():
    store, args = request.args.get("store", ""), [since(int(request.args.get("days", 7)))]
    sql = 'select ts, "user" as user, store, sku, old_stock, new_stock, action, status, note from activity where ts>=?'
    if store: sql += " and store=?"; args.append(store)
    return jsonify([dict(r) for r in q(sql + " order by id desc limit " + str(min(int(request.args.get("limit", 500)), 2000)), args)])

def safe(v): v = "" if v is None else str(v); return "'" + v if v.startswith(("=", "+", "-", "@")) else v

@app.get("/report/<kind>")
@need(page="rep")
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

def each_store(fn, stores):   # runs one job per store at the same time; a failing store reports its own error
    def safe(s):
        try: return {"store": s["name"], **fn(s)}
        except Exception as e: return {"store": s["name"], "error": str(e)[:200]}
    with ThreadPoolExecutor(max(len(stores), 1)) as pool: return list(pool.map(safe, stores))

def ts(s):
    d=datetime.fromisoformat(str(s).replace("Z","+00:00"))
    return int((d if d.tzinfo else d.replace(tzinfo=timezone.utc)).timestamp())

def norm_order(store, o):
    ps = o.get("products") or o.get("items") or []
    tot = o.get("price_total") or o.get("total") or o.get("price") or (o.get("totals") or {}).get("total") if isinstance(o.get("totals") or {}, dict) else o.get("total")
    if o.get("price_total") is not None: tot=o["price_total"]
    buyer = o.get("buyer") if isinstance(o.get("buyer"), dict) else {}
    return {"id": str(o.get("order_id") or o.get("id") or ""), "store": store, "status": str(o.get("status") or ""),
            "created": str(o.get("date") or o.get("created_at") or o.get("created") or o.get("order_date") or ""),
            "total": "" if tot in (None, "") else str(tot), "buyer": str(buyer.get("name") or o.get("buyer_name") or "")[:60],
            "items": [{"sku": str(x.get("sku") or ""), "name": str(x.get("name") or x.get("product_name") or "")[:90], "qty": x.get("quantity") or x.get("qty") or 1}
                      for x in ps if isinstance(x, dict)][:20]}

ORDER_WORKERS=max(1,int(os.environ.get("ORDER_WORKERS","3")))   # pages downloaded at the same time, per list
SALES_FULL_TTL=int(os.environ.get("SALES_FULL_TTL","1800"))      # how often all 30 days are downloaded again

def fetch_orders(s, status=None, pages=5, since=None):
    head = auth(s)
    def get_page(offset):
        params = {"site_id": SITE, "limit": 100, "offset": offset, "sort[created]": "desc"}
        params["filter[status]"] = status or "all"
        if since:params["filter[date_from]"]=datetime.fromtimestamp(since,timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        result=call("GET", "/orders", store=s, headers=dict(head), params=params)
        rows=result["results"]
        if result.get("error") or result.get("success") is False or not isinstance(rows,list):
            raise ValueError("Order download was not confirmed.")
        page=[norm_order(s["name"],o) for o in rows]
        for o in page:
            if not o["id"]: raise ValueError("Order ID missing")
            o["created"]=datetime.fromtimestamp(ts(o["created"]),REPORT_ZONE).isoformat()
        return page, num((result.get("metadata") or {}).get("total_rows"))
    out, used, step, total, finished = [], 0, 0, None, False
    with ThreadPoolExecutor(ORDER_WORKERS) as pool:
        while not finished and used < pages:
            if used and step and total is not None:
                offsets=list(range(len(out), total, step))[:min(ORDER_WORKERS, pages-used)]
            else:
                offsets=[len(out)]
            for page, total in pool.map(get_page, offsets):
                used+=1
                if not page:
                    if total is not None and len(out)<total:
                        raise ValueError("Order download stopped early. Refresh the dashboard.")
                    finished=True; break
                if out and page[-1]["id"]==out[-1]["id"]:raise ValueError("Repeated order page. Refresh to retry.")
                out+=page
                if (total is not None and len(out)>=total) or (since and ts(out[-1]["created"])<since):
                    finished=True; break
                short=bool(step) and len(page)<step
                step=step or len(page)
                if short: break   # the next offsets no longer line up; ask again from here
    if not finished and (since or status=="awaiting_dispatch") and (total is None or len(out)<total):
        raise ValueError("Order range incomplete. Choose a shorter period.")
    return list({o["id"]:o for o in out}.values())

class NotSaved(Exception): pass

def snapshot(key, fetch, ttl, refresh=False, saved=False):
    """-> (time fetched, rows). saved=True only reads what is stored and never contacts OnBuy."""
    r = q("select ts, data from ordcache where k=?", (key,), one=True)
    if r and (saved or (not refresh and r["ts"] > NOW() - ttl)): return r["ts"], json.loads(r["data"])
    if saved: raise NotSaved()
    started, data = NOW(), fetch()
    q("insert into ordcache values(?,?,?) on conflict(k) do update set ts=excluded.ts, data=excluded.data", (key, started, json.dumps(data)))
    return started, data

STATUS = {"partial": "partially_dispatched", "dispatched": "dispatched", "complete": "complete", "cancelled": "cancelled"}
def order_day(o):
    return datetime.fromtimestamp(ts(o["created"]),REPORT_ZONE).date()

def sale_pence(o):
    if re.search("cancel|^refunded|fully.refunded",o["status"],re.I):
        return 0
    amount=Decimal(o["total"].replace("£","").replace(",","").strip())
    return int((amount*100).quantize(Decimal("1"),rounding=ROUND_HALF_UP))

def waiting_orders(s,refresh=False,saved=False):
    return snapshot(s["name"]+"|dispatch-v3",lambda:fetch_orders(s,"awaiting_dispatch",200),180,refresh,saved)

def day_start(day):
    return datetime.combine(day,datetime.min.time(),REPORT_ZONE).timestamp()

def recent_orders(s,today,refresh=False,saved=False):
    """30 days of orders. The full download is rare; today and yesterday are fetched often and laid over it."""
    name=s["name"]+"|"+str(REPORT_ZONE)
    full_key,new_key="sales-v4|"+name,"sales-new-v4|"+name
    full=snapshot(full_key,lambda:fetch_orders(s,None,200,day_start(today-timedelta(days=29))),SALES_FULL_TTL,False,saved)
    parts=[full]
    if saved:
        try: parts.append(snapshot(new_key,None,0,saved=True))
        except NotSaved: pass
    elif refresh or full[0]<=NOW()-180:
        parts.append(snapshot(new_key,lambda:fetch_orders(s,None,200,day_start(today-timedelta(days=1))),180,refresh))
    parts.sort(key=lambda p:p[0])   # newer copies of an order replace older ones
    merged={o["id"]:o for _,rows in parts for o in rows}
    return parts[-1][0],sorted(merged.values(),key=lambda o:ts(o["created"]),reverse=True)

def order_list(s,tab,refresh=False,saved=False):
    now=NOW()
    today=datetime.fromtimestamp(now,REPORT_ZONE).date()
    if tab in ("awaiting","priority","ypriority"):
        at,rows=waiting_orders(s,refresh,saved)
        if tab=="priority": rows=[o for o in rows if ts(o["created"])<now-86400]
        if tab=="ypriority": rows=[o for o in rows if order_day(o)==today-timedelta(days=1)]
    elif tab in ("today","yesterday","last24"):
        at,rows=recent_orders(s,today,refresh,saved)
        if tab=="last24": rows=[o for o in rows if now-86400<=ts(o["created"])<=now]
        else: rows=[o for o in rows if order_day(o)==today-timedelta(days=int(tab=="yesterday"))]
    else:
        at,rows=snapshot(s["name"]+"|v3|"+tab,lambda:fetch_orders(s,STATUS[tab],1),180,refresh,saved)
    return at,rows

def stores_for(job, stores, saved):
    """Run job for every store. A store with nothing saved yet is marked pending."""
    def one(s):
        try: return job(s)
        except NotSaved: return {"pending":True}
    if not saved: return each_store(one,stores)
    out=[]   # saved data is only database reads, so no threads are needed
    for s in stores:
        try: out.append({"store":s["name"],**one(s)})
        except Exception as e: out.append({"store":s["name"],"error":str(e)[:200]})
    return out

@app.get("/api/orders")
@need(page="orders")
def orders():
    tab,name=request.args.get("tab","awaiting"),request.args.get("store","")
    if tab not in STATUS and tab not in ("awaiting","priority","last24","ypriority","today","yesterday"):
        return jsonify(error="Unknown tab"),400
    refresh,saved=bool(request.args.get("refresh")),bool(request.args.get("saved"))
    def job(s):
        at,rows=order_list(s,tab,refresh,saved)
        return {"at":at,"orders":rows}
    res=stores_for(job,[s for s in STORES if not name or s["name"]==name],saved)
    rows=sorted([o for r in res for o in r.get("orders",[])],key=lambda o:ts(o["created"]),reverse=True)
    return jsonify(orders=rows,errors={r["store"]:r["error"] for r in res if "error" in r},
                   pending=[r["store"] for r in res if r.get("pending")],
                   at=when(min((r["at"] for r in res if "at" in r),default=0)))

def sales_summary(s,now,refresh=False,saved=False):
    today=datetime.fromtimestamp(now,REPORT_ZONE).date()
    yesterday=today-timedelta(days=1)
    daily={}
    totals=dict(today=0,yesterday=0,week=0,month=0,last24=0,revenue24=0)
    with ThreadPoolExecutor(1) as side:   # waiting orders download alongside the sales
        waiting=side.submit(waiting_orders,s,refresh,saved)
        at,recent=recent_orders(s,today,refresh,saved)
    for o in recent:
        placed=ts(o["created"])
        day=order_day(o)
        age=(today-day).days
        if not 0<=age<30 or placed>now:continue
        value=sale_pence(o)
        if placed>=now-86400:
            totals["last24"]+=1
            totals["revenue24"]+=value
        totals["month"]+=value
        if age<7:totals["week"]+=value
        if age==0:totals["today"]+=value
        if age==1:totals["yesterday"]+=value
        d=daily.setdefault(str(day),dict(orders=0,sales=0,waiting=0))
        d["orders"]+=1
        d["sales"]+=value
        d["waiting"]+=int(o["status"].lower().replace(" ","_")=="awaiting_dispatch")
    try:
        waited_at,aw=waiting.result()
        at=min(at,waited_at)
        yp=[o for o in aw if order_day(o)==yesterday]
        totals.update(awaiting=len(aw),priority=sum(ts(o["created"])<now-86400 for o in aw),
                      ypriority=len(yp),awaitingValue=sum(map(sale_pence,aw)),priorityValue=sum(map(sale_pence,yp)))
    except NotSaved:
        raise
    except Exception as exc:
        totals["dispatchError"]=str(exc)[:180]
    return dict(daily=daily,at=at,**totals)

@app.get("/api/orders/summary")
@app.get("/api/performance")
@need(page=("dash","analytics","orders"))
def performance():
    days=num(request.args.get("days"))
    if days not in (1,7,30):days=7
    now=NOW()
    refresh,saved=bool(request.args.get("refresh")),bool(request.args.get("saved"))
    today=datetime.fromtimestamp(now,REPORT_ZONE).date()
    dates=[str(today-timedelta(days=i)) for i in reversed(range(days))]
    data=stores_for(lambda s:sales_summary(s,now,refresh,saved),STORES,saved)
    for r in data:
        if "daily" in r:r["daily"]={k:v for k,v in r["daily"].items() if k in dates}
    return jsonify(days=dates,zone=str(REPORT_ZONE),stores=data,
                   at=when(min((r["at"] for r in data if "at" in r),default=0)))

@app.get("/api/cron/orders")   # call every few minutes so the pages always have recent data saved
def cron_orders():
    key = os.environ.get("CRON_SECRET", "")
    if not key or not hmac.compare_digest(request.headers.get("Authorization", "").encode(), ("Bearer " + key).encode()):
        return jsonify(error="Unauthorized"), 401
    def job(s):
        r=sales_summary(s,NOW())
        return {k:r[k] for k in ("awaiting","today","dispatchError") if k in r}
    return jsonify(each_store(job,STORES))

@app.get("/api/listing-activity")
@need(page="act")
def listing_activity():
    days=num(request.args.get("days",7))
    name=request.args.get("store","")
    args=[int(datetime.combine(datetime.fromtimestamp(NOW(),REPORT_ZONE).date()-timedelta(days=days-1),datetime.min.time(),REPORT_ZONE).timestamp()) if days else 0]
    sql="""select j.owner,j.title,j.store,j.created,j.state,j.queue_id,a.variants
           from creation_jobs j left join listing_audit a on j.id=a.id where j.created>=?"""
    if name:
        sql+=" and j.store=?"
        args.append(name)
    rows=q(sql+" order by j.created desc",args)
    for r in rows:
        r["placed"]=datetime.fromtimestamp(r["created"],REPORT_ZONE).strftime("%d %b %Y, %H:%M:%S %Z")
    return jsonify(rows)

@app.get("/api/store")
@need(page=("analytics","dash"))
def store_detail():
    n = request.args.get("name", "")
    if n not in NAMES: return jsonify(error="Unknown store"), 404
    t = q("select count(*) n, sum(case when stock=0 then 1 else 0 end) outn from listing where store=?", (n,), one=True)
    cats = q("""select coalesce(c.main,'Uncategorised') main, count(*) n, sum(case when l.stock=0 then 1 else 0 end) outn from lparse p
             join listing l on l.store=p.store and l.sku=p.sku left join catalog c on c.code=p.prod where p.idx=0 and l.store=? group by coalesce(c.main,'Uncategorised')""", (n,))
    oos = q("select sku, name from listing where store=? and stock=0 order by sku limit 300", (n,))
    return jsonify(total=int(t["n"]), out=int(t["outn"] or 0), cats=[{"main": r["main"], "n": int(r["n"]), "out": int(r["outn"] or 0)} for r in cats], oos=[dict(r) for r in oos])

@app.get("/")
def home():
    return redirect("/listing") if demo() else Response(PAGE, mimetype="text/html")


def demo():
    return not DB_URL and not STORES and not q("select 1 from users limit 1",one=True)


def builder_access(f):
    protected = need(page="create")(f)
    @wraps(f)
    def wrapped():
        if demo():
            return f()
        if request.method == "GET" and not session.get("u"):
            return redirect("/#create")
        return protected()
    return wrapped


# Embedded so the Vercel deployment only needs these four source files.
STUDIO_ASSETS = {
    "studio.css": (ui_page.STUDIO_CSS, "text/css"),
    "app.js": (ui_page.STUDIO_JS, "application/javascript"),
    "mark.svg": (ui_page.MARK, "image/svg+xml"),
    "package.svg": (ui_page.PACKAGE, "image/svg+xml"),
    "inter.woff2": (base64.b64decode(ui_page.INTER_FONT), "font/woff2"),
    "Inter-LICENSE.txt": (ui_page.INTER_LICENSE, "text/plain"),
}


@app.get("/studio-assets/<name>")
def studio_asset(name):
    if name not in STUDIO_ASSETS:
        return Response(status=404)
    data, mime = STUDIO_ASSETS[name]
    return Response(data, mimetype=mime, headers={"Cache-Control": "public, max-age=0, must-revalidate"})


@app.get("/listing")
@builder_access
def studio():
    user = getattr(g,"user",None)
    return render_template_string(ui_page.STUDIO_HTML, admin=bool(user and user["role"]=="admin"), user=user["username"] if user else "", stores=list(NAMES),
                           back=next((p for p in allowed(user) if p != "create"), "") if user else "")


@app.get("/api/create/categories")
@need(page="create")
def categories():
    term=request.args.get("q","").strip()[:120]
    if not term or not STORES: return jsonify([])
    for store in STORES:
        try:
            params={"site_id":SITE,"limit":100,"filter[can_list_in]":1,
                "filter[category_id]" if term.isdigit() else "filter[name]":term}
            rows=call("GET","/categories",headers=auth(store),store=store,params=params)["results"]
            return jsonify([dict(id=str(r["category_id"]),name=r["name"],tree=r.get("category_tree",""))
                            for r in rows if str(r.get("can_list_in")).lower() in ("1","true") and str(r["category_id"]).isdigit()])
        except Exception: continue
    return jsonify(error="Category lookup failed. Enter the ID manually or check store credentials."),502

@app.post("/api/create/preview")
@builder_access
def preview():
    payload = request.get_json()
    try:
        issues,warnings = validate(payload)
    except (KeyError, TypeError, ValueError, IndexError, AttributeError):
        return jsonify(error="Check your listing format and use up to 1,000 variations."),400
    return jsonify(payload=payload,issues=issues,warnings=warnings)


@app.post("/api/create/sku")
@builder_access
def upload_skus():
    try:
        axes = json.loads(request.form["axes"])
        if len(axes)!=2 or not 0 < len(axes[0]["values"])*len(axes[1]["values"]) <= 1000:
            raise ValueError()
        return jsonify(map_sheet(request.files["file"], axes))
    except Exception:
        return jsonify(error="Use a CSV or XLSX with a SKU column and up to 20,000 data rows on the first sheet."),400

@app.after_request
def headers(r):
    r.headers.update({"X-Frame-Options": "DENY", "X-Content-Type-Options": "nosniff",
        "Referrer-Policy": "no-referrer", "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
        "Cross-Origin-Opener-Policy": "same-origin",
        "Content-Security-Policy": "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' https: data: blob:; "
                                   "connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"})
    r.headers.setdefault("Cache-Control", "no-store")
    if DB_URL: r.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return r

if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=5000)
