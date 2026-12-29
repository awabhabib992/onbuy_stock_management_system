"""Understands SKUs: product code, size, colour, pack quantity, and combined (a+b) SKUs."""
import re

PARSER_VERSION = "8"   # change this number whenever the reading rules change
FILLER = {"SET", "PACK", "OF", "PAIR"}   # pack words, never part of a colour
BASE_NOISE = {"SF", "ON", "MBL", "FBA"}
COLOUR_VOCAB = set("""black white offwhite beige brown burgundy charcoal silver teal pink rose ochre yellow grey gray gold blue navy
cream red green orange purple lilac lavender ivory sage mustard natural magenta emerald crimson copper bronze taupe tan plum rust lime aqua cyan
wine mink jade onyx ecru buff fawn mint nude blush coral peach turquoise denim stone sand slate smoke cocoa chocolate camel khaki olive maroon
violet indigo amber champagne pearl linen oatmeal duck egg multi neutral antique brushed""".split())
SIZE1 = re.compile(r"^(\d{1,3})X(\d{1,3})([A-Z]*)$")
SIZE2 = re.compile(r"^(\d{4,6})([A-Z]*)$")
QTY = re.compile(r"^(?:X(\d{1,3})|(\d{1,3})X)$")

def squash(s): return re.sub(r"[^a-z0-9]", "", str(s).lower())
def toks(text): return [t for t in re.split(r"[^A-Za-z0-9]+", str(text).upper()) if t]
def title(words): return " ".join(w.title() for w in words)

STOP = {"the", "and", "for", "with", "pack", "set", "of", "pair", "in", "a"}
BED = {(90, 190): "single", (91, 191): "single", (135, 190): "double", (137, 190): "double", (150, 200): "king", (152, 203): "king", (180, 200): "super king"}
TSIZE = re.compile(r"(\d{1,3})\s*(?:cm|\"|\u201d|in|inch|inches)?\s*[x\u00d7*]\s*(\d{1,3})", re.I)

class Ctx:
    def __init__(self, aliases=None, noise=(), store_words=(), prod_alias=None, skumap=None, colour_names=(), pnames=None):
        self.aliases = aliases or {}                      # squash(code) -> colour display name
        self.noise = {n.upper() for n in noise}
        self.store_words = [w.upper() for w in store_words]
        self.prod_alias = prod_alias or {}                # squash(alias) -> PRODUCT CODE
        self.codes = set(self.prod_alias.values())
        self.subcodes = {k: v for k, v in self.prod_alias.items() if len(k) >= 4}   # codes of 4+ letters are found anywhere inside a SKU
        self.pnames = pnames or {}                        # product code -> product name, used to read titles
        self.skumap = skumap or {}                        # exact SKU -> {prod,size,colour,qty}
        self.vocab = COLOUR_VOCAB | {squash(c) for c in colour_names} | set(self.aliases)
        self.tvocab = self.vocab | {squash(v) for v in self.aliases.values()}

    def noisy(self, t):
        return t in BASE_NOISE or t in self.noise or (len(t) >= 3 and any(w.startswith(t) for w in self.store_words))

def size_of(t):
    m = SIZE1.match(t)
    if m: return f"{int(m[1])}x{int(m[2])}", m[3]
    m = SIZE2.match(t)
    if m:
        d, n = m[1], len(m[1])
        cut = {4: 2, 5: 2, 6: 3}.get(n)
        if cut: return f"{int(d[:cut])}x{int(d[cut:])}", m[2]
    return "", ""

def qty_of(t):
    m = QTY.match(t)
    return int(m[1] or m[2]) if m else None

def digit_id(t):   # the other system adds a random 7-character id such as PK6QHJF
    return len(t) == 7 and t.isalnum() and any(c.isdigit() for c in t)

def letter_id(t, ctx):   # some ids have no digits (PBBSYDK); only trust them at the very end of a SKU
    return len(t) == 7 and t.isalpha() and t.lower() not in ctx.vocab

NAMED = {"SINGLE": "single", "DOUBLE": "double", "KING": "king", "SUPERKING": "super king", "QUEEN": "queen"}
def named_size(ts):
    """Bed sizes written as words (Single, Double, King, S.King). Returns (size, first index, last index)."""
    for i, t in enumerate(ts):
        if t in ("S", "SUPER") and i + 1 < len(ts) and ts[i + 1] == "KING": return "super king", i, i + 1
        if t in NAMED: return NAMED[t], i, i

def parse_comp(text, ctx, ids=True):
    ts = toks(text); size, glued, si, qty = "", "", None, None
    for i, t in enumerate(ts):
        s, g = size_of(t)
        if s: size, glued, si = s, g, i; break
    last, named = si, False
    if si is None:
        nz = named_size(ts)
        if nz: size, si, last = nz; named = True
    for t in ts:
        if qty_of(t): qty = qty_of(t)
    usable = lambda t: not (ctx.noisy(t) or qty_of(t) or t.isdigit() or digit_id(t))
    prod = ""
    if si is not None:
        before = [t for t in ts[:si] if usable(t)]
        for n in (2, 1):   # codes made of two parts, e.g. DP_SET
            k = squash("".join(before[-n:])) if len(before) >= n else ""
            if k in ctx.prod_alias: prod = ctx.prod_alias[k]; break
        if not prod and before:
            prod = before[-1]
            k = squash(prod + ts[si])
            if named and k in ctx.prod_alias: prod, size = ctx.prod_alias[k], ""   # DP_SINGLE is a product, not a bed size
        after = ts[last + 1:]
    else:
        raw = [(i, t) for i, t in enumerate(ts) if not (ctx.noisy(t) or qty_of(t) or t.isdigit() or digit_id(t))]
        prod, after = "", []
        if raw:
            two = squash(raw[0][1] + raw[1][1]) if len(raw) > 1 else ""
            if two in ctx.prod_alias: prod, after = ctx.prod_alias[two], ts[raw[1][0] + 1:]
            else: prod, after = raw[0][1], ts[raw[0][0] + 1:]
    cw = [glued] if glued else []
    for k, t in enumerate(after):
        if digit_id(t): break
        if ids and letter_id(t, ctx) and all(ctx.noisy(x) or digit_id(x) or letter_id(x, ctx) for x in after[k + 1:]): break
        if usable(t) and t not in FILLER: cw.append(t)
    return {"prod": prod, "size": size, "qty": qty, "cwords": cw}

def resolve_colour(cw, ctx):
    """-> (display, key1, key2, unresolved_token)"""
    sq, tok = squash("".join(cw)), ""
    if not sq: return "", "", "", ""
    if sq in ctx.aliases: disp = ctx.aliases[sq]
    elif len(sq) >= 5 or sq in ctx.vocab or any(squash(w) in ctx.vocab for w in cw): disp = title(cw)
    else: disp, tok = title(cw), sq   # a short unknown code: kept as written, and the title may say better
    return disp, squash(disp), "".join(sorted(squash(w) for w in disp.split())), tok

def keys_for(disp): return squash(disp), "".join(sorted(squash(w) for w in str(disp).split()))

def parse_title(text, ctx):
    """Size, colour and product from a listing title, for SKUs that cannot be read on their own."""
    out, t = {"size": "", "colour": "", "prod": ""}, str(text or "")
    for m in TSIZE.finditer(t):
        a, b = int(m[1]), int(m[2])
        if a >= 10 and b >= 10: out["size"] = BED.get((a, b)) or f"{a}x{b}"; break
    if not out["size"]:
        nz = named_size(toks(t))
        if nz: out["size"] = nz[0]
    ts = toks(t)
    for i in range(len(ts)):
        hit = next((n for n in (4, 3, 2, 1) if squash("".join(ts[i:i + n])) in ctx.tvocab), 0)
        if hit:
            key = squash("".join(ts[i:i + hit])); out["colour"] = ctx.aliases.get(key) or title(ts[i:i + hit]); break
    sq, best = squash(t), 0
    for code, name in ctx.pnames.items():
        ws = [squash(w) for w in re.findall(r"[A-Za-z0-9]+", name) if w.lower() not in STOP and len(w) > 1]
        if ws and all(w in sq for w in ws) and len(ws) > best: out["prod"], best = code, len(ws)
    return out

def parse_sku(sku, ctx, ttl=""):
    """One row per component of a combined SKU (a+b+c): idx, prod, size, c1, c2, qty, status, tok."""
    out = []
    for i, part in enumerate(str(sku).split("+")):
        d = parse_comp(part, ctx); prod = ctx.prod_alias.get(squash(d["prod"]), d["prod"])
        if prod and prod not in ctx.codes:   # FTS25IMP is FTS25 plus a store code
            for c in sorted(ctx.codes, key=len, reverse=True):
                if prod.startswith(c) and len(prod) > len(c) and ctx.noisy(prod[len(c):]): prod = c; break
        ids = {t for t in toks(part) if digit_id(t) or letter_id(t, ctx)}
        flat = squash("".join(t for t in toks(part) if t not in ids))
        hit = max((k for k in ctx.subcodes if k in flat), key=len, default="")   # SFTS40SKGO and FTS25IMP both contain their code
        if hit and (prod not in ctx.codes or len(hit) > len(prod)):
            if d["prod"] != hit.upper() and not d["cwords"]:
                rest = squash(d["prod"]).replace(hit, "", 1).upper()
                if rest and rest != squash(d["prod"]).upper(): d["cwords"] = [rest]
            prod = ctx.subcodes[hit]
        disp, c1, c2, tok = resolve_colour(d["cwords"], ctx)
        size, qty = d["size"], d["qty"]
        if i == 0 and sku in ctx.skumap:                      # a person or the records file said so
            m = ctx.skumap[sku]
            prod, size, qty = m["prod"] or prod, m["size"] or size, m["qty"] or qty
            if m["colour"]: disp = m["colour"]; c1, c2 = keys_for(disp); tok = ""
        if i == 0 and ttl:                                    # complicated SKU: the title has the size and the colour
            t, unsure = parse_title(ttl, ctx), prod not in ctx.codes     # unsure: the SKU did not name a product we know
            if unsure and t["prod"]: prod = t["prod"]
            if not size and t["size"]: size = t["size"]
            if (not c1 or tok or unsure) and t["colour"]: disp = t["colour"]; c1, c2 = keys_for(disp); tok = ""
        if i and not prod: continue                           # random id part, nothing to learn
        status = "product" if not prod else "colour" if tok else "ok"
        out.append((i, prod, size, c1, c2, qty, status, tok))
    return out

def known_products(ctx, codes):
    m = dict(ctx.prod_alias)
    for c in codes: m.setdefault(squash(c), c)
    return m

def parse_query(text, ctx, prods):
    """Understand what a person typed, e.g. PVCC_18x18_Teal. Returns None when no known product is in it."""
    ts = toks(text); size, used, prod = "", set(), ""
    for i, t in enumerate(ts):
        s, g = size_of(t)
        if s and not g: size = s; used.add(i); break
    if not size:
        nz = named_size(ts)
        if nz: size = nz[0]; used |= set(range(nz[1], nz[2] + 1))
    for n in (4, 3, 2, 1):
        for i in range(len(ts) - n + 1):
            if used & set(range(i, i + n)): continue
            code = prods.get(squash("".join(ts[i:i + n])))
            if code: prod = code; used |= set(range(i, i + n)); break
        if prod: break
    prods = [prod] if prod else []
    if not prod:   # "stripe fitted sheet 40cm": find the product by the words of its name
        qw = [(i, squash(t)) for i, t in enumerate(ts) if len(t) >= 3 and not size_of(t)[0] and not qty_of(t)]
        hits = {code: {i for i, w in qw if w in squash(name)} for code, name in ctx.pnames.items()}
        top = max((len(v) for v in hits.values()), default=0)
        if top >= 2:
            cand = [c for c, v in hits.items() if len(v) == top]
            full = [c for c in cand if top >= len([w for w in re.findall(r"[A-Za-z0-9]+", ctx.pnames[c]) if len(w) > 1 and w.lower() not in STOP])]   # name fully typed
            prods = (full or cand)[:8]; prod = prods[0]
            for c in prods: used |= hits[c]
    if not prod: return None
    cw = [t for i, t in enumerate(ts) if i not in used and not ctx.noisy(t) and not qty_of(t) and not t.isdigit()]
    disp, c1, c2, tok = resolve_colour(cw, ctx)
    if tok: disp, c1, c2 = title(cw), *keys_for(" ".join(cw))
    return {"prod": prod, "prods": prods, "size": size, "colour": disp, "keys": [k for k in {c1, c2, tok} if k]}


# Listing validation and SKU imports
"""Validation for the two-option UK product format, and SKU worksheet matching."""

import csv
import io
import re
import zipfile
from datetime import datetime
from urllib.parse import urlsplit

import nh3

TAGS = {"p", "div", "br", "b", "strong", "em", "i", "u", "ul", "ol", "li", "h2", "h3", "s", "blockquote"}
AXES = {"colour", "size", "material", "capacity", "style", "pack quantity", "length", "width"}


def clean_html(value):
    return nh3.clean(value, tags=TAGS, attributes={})


def ean_ok(code):
    return (
        bool(re.fullmatch(r"[0-9]{13}", code))
        and sum(int(n) * (1 if i % 2 == 0 else 3) for i, n in enumerate(code)) % 10 == 0
    )


def image_ok(value):
    try:
        url = urlsplit(value)
        return (
            url.scheme == "https"
            and url.hostname
            and "." in url.hostname
            and not url.username
            and not re.search(r"\s", value)
        )
    except ValueError:
        return False


def text(value):
    return value.strip() if isinstance(value, str) else ""


def validate(payload):
    """Return issues grouped by wizard step. Reject fields the wizard cannot review."""
    issues, warnings = [], []

    def check(ok, step, message):
        if not ok and [step, message] not in issues:
            issues.append([step, message])

    def fields(obj, names):
        if not isinstance(obj, dict) or set(obj) - set(names.split()):
            raise ValueError("Unexpected fields")

    def name(obj):
        fields(obj, "name")
        return text(obj.get("name"))

    def images(obj, label):
        extra = obj.get("additional_images", [])
        check(image_ok(text(obj.get("default_image"))), 2, label + " needs a valid HTTPS main image.")
        check(
            isinstance(extra, list) and all(image_ok(text(i)) for i in extra),
            2,
            label + " has an invalid additional image URL.",
        )

    def positive(n):
        return bool(re.fullmatch(r"[0-9]{1,10}(?:\.[0-9]{1,5})?", text(n))) and float(n) > 0

    def money(n):
        return positive(str(n)) and bool(re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", str(n)))

    fields(payload, "site_id products")
    if payload["site_id"] != 2000 or len(payload["products"]) != 1:
        raise ValueError("Expected one UK product")
    p = payload["products"][0]
    fields(
        p,
        "product_name category_id brand_name description default_image additional_images published variant_1 variant_2 variants",
    )
    check(type(p["published"]) is int and p["published"] in (0, 1), 6, "Choose a publication mode.")
    check(text(p["brand_name"]), 0, "Enter the brand name.")
    check(re.fullmatch(r"[1-9][0-9]*", text(p["category_id"])), 0, "Enter a positive category ID.")
    check(
        text(p["product_name"]) and len(p["product_name"]) <= 100,
        0,
        "Enter a title of 1 to 100 characters.",
    )
    a, b = (name(p[k]).casefold() for k in ("variant_1", "variant_2"))
    check(a and b and a != b, 0, "Give the variations two different names.")
    if {a, b} - AXES:
        warnings.append(
            "OnBuy may list custom names separately. Its supported groups are Colour, Size, Material, Capacity, Style, Pack Quantity, Length and Width."
        )
    images(p, "The product")
    p["description"] = clean_html(text(p["description"]))
    check(re.sub(r"<[^>]+>|&nbsp;", "", p["description"]).strip(), 4, "Write a product description.")
    rows = p["variants"]
    if not isinstance(rows, list) or len(rows) > 1000:
        raise ValueError("Too many variations")
    pairs, skus, eans = set(), set(), set()
    for v in rows:
        fields(
            v,
            "product_codes variant_1 variant_2 listings default_image additional_images summary_points technical_detail",
        )
        x, y = name(v["variant_1"]), name(v["variant_2"])
        label = f"{x} / {y}"
        pair = (x.casefold(), y.casefold())
        check(x and y and pair not in pairs, 1, label + " needs unique, non-empty option values.")
        pairs.add(pair)
        fields(v["listings"], "new")
        offer = v["listings"]["new"]
        fields(
            offer,
            "sku price stock group_sku boost_marketing_commission sale_price sale_start_date sale_end_date",
        )
        sku = text(offer["sku"])
        check(
            sku and sku == offer["sku"] and sku.casefold() not in skus, 3, label + " needs a unique SKU."
        )
        skus.add(sku.casefold())
        codes = v["product_codes"]
        code = text(codes[0]) if isinstance(codes, list) and len(codes) == 1 else ""
        check(
            ean_ok(code) and code not in eans and code == codes[0],
            3,
            label + " needs a unique EAN-13 with a valid check digit.",
        )
        eans.add(code)
        images(v, label)
        points = v["summary_points"]
        check(
            isinstance(points, list) and len(points) == 5 and all(map(text, points)),
            4,
            label + " needs five summary points.",
        )
        check(money(offer["price"]), 5, label + " needs a positive price with up to two decimal places.")
        check(
            type(offer["stock"]) is int and 0 <= offer["stock"] <= 2147483647,
            5,
            label + " needs a whole stock quantity of zero or more.",
        )
        check(text(offer["group_sku"]), 5, "Enter a group SKU.")
        commission = offer.get("boost_marketing_commission", 0)
        check(
            type(commission) in (int, float) and 0 <= commission <= 100,
            5,
            "Check the commission percentage.",
        )
        if any(k.startswith("sale_") for k in offer):
            sale = offer.get("sale_price")
            try:
                start, end = (
                    datetime.strptime(offer[k], "%Y-%m-%d %H:%M:%S")
                    for k in ("sale_start_date", "sale_end_date")
                )
                valid = (
                    start < end
                    and money(sale)
                    and money(offer["price"])
                    and float(sale) < float(offer["price"])
                )
            except (KeyError, ValueError, TypeError):
                valid = False
            check(valid, 5, label + " needs a lower sale price and valid sale dates.")
        details = {}
        for d in v["technical_detail"]:
            fields(d, "detail_id value unit")
            key = d["detail_id"]
            if type(key) is not int or key in details or key <= 0:
                raise ValueError("Invalid technical detail")
            details[key] = text(d["value"])
            if key in (1, 2, 3, 145):
                check(
                    positive(details[key]) and text(d.get("unit")),
                    1,
                    label + " needs positive measurements with units.",
                )
        check(details.get(11), 5, "Enter a material.")
        check(details.get(145), 1, label + " needs a weight.")
        if "colour" in (a, b) or "color" in (a, b):
            check(details.get(274), 1, label + " needs a technical colour.")
    check(
        rows and len(rows) == len({x for x, y in pairs}) * len({y for x, y in pairs}),
        1,
        "Complete the variation grid.",
    )
    return issues, warnings


def sheet_rows(file):
    if file.filename.lower().endswith(".xlsx"):
        from openpyxl import load_workbook

        with zipfile.ZipFile(file) as archive:
            if sum(x.file_size for x in archive.infolist()) > 24000000:
                raise ValueError("Workbook too large")
        file.seek(0)
        book = load_workbook(file, read_only=True, data_only=True)
        try:
            sheet = book.worksheets[0]
            if (sheet.max_row or 0) > 20001 or (sheet.max_column or 0) > 150:
                raise ValueError("Workbook too large")
            for row in sheet.iter_rows(values_only=True):
                yield [str(v).strip() if v is not None else "" for v in row]
        finally:
            book.close()
    else:
        data = file.read().decode("utf-8-sig")
        delim = max(",\t;", key=data.splitlines()[0].count)
        for row in csv.reader(io.StringIO(data), delimiter=delim):
            yield [v.strip() for v in row]


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.casefold().replace("×", "x").replace("color", "colour"))


def match_value(values, explicit, hint):
    needle = norm(explicit or hint)
    if not needle:
        return None
    hits = []
    parts = re.findall(r"[a-z0-9]+", hint.casefold())
    for i, value in enumerate(values):
        token = norm(value)
        if not token:
            continue
        size = re.match(r"^(\d+)x(\d+)(?:cm|$)", token)
        if token == needle:
            hits.append(i)
        elif size:
            # Some exported batches use 120170, others 120X170 for the same size.
            width, length = size.groups()
            labels = {width + "x" + length, width + length}
            if explicit:
                found = needle.removesuffix("cm") in labels
            else:
                found = any(re.search(r"(?<!\d)" + x + r"(?!\d)", needle) for x in labels)
            if found:
                hits.append(i)
        elif not explicit:
            if len(token) <= 3 or token.isdigit():
                found = token in parts
            else:
                found = token in needle
            if found:
                hits.append(i)
    return hits[0] if len(hits) == 1 else None


def map_sheet(file, axes):
    rows = sheet_rows(file)
    header = [norm(c) for c in next(rows)]

    def column(*names):
        return next((header.index(norm(k)) for k in names if norm(k) in header), None)

    sku_col = column("generated sku", "sku code", "sku", "seller sku", "product sku")
    if sku_col is None:
        raise ValueError("Missing SKU")
    ean_col = column("ean", "ean13", "product code", "barcode", "gtin")
    options = [column(axis["name"], f"variant {i+1}", f"variation {i+1}") for i, axis in enumerate(axes)]
    hints = [column(k) for k in ("product sku", "product name", "title")]
    out = []
    for i, row in enumerate(rows):
        if i >= 20000:
            raise ValueError("Too many rows")

        def get(j):
            return row[j] if j is not None and j < len(row) else ""

        sku = get(sku_col)
        if not sku:
            continue
        hint = " ".join(get(j) for j in hints + [sku_col])
        a, b = [match_value(axis["values"], get(j), hint) for axis, j in zip(axes, options)]
        out.append(dict(sku=sku, ean=get(ean_col), a=a, b=b))
    if not out:
        raise ValueError("No rows")
    return out
