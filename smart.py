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
