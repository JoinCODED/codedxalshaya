# -*- coding: utf-8 -*-
"""Find every translatable piece of text in a built page, and put the Arabic back in its place.

A segment is a run of text plus the inline tags inside it. Inline tags with attributes become <1>, <2> ... so
the dictionary (strings.json) stays readable: {"English with <b>bold</b>": "Arabic with <b>bold</b>"}.
"""
import html, json, re

INLINE = {"b", "i", "em", "strong", "code", "br", "span", "a", "small", "kbd", "u", "sup", "sub"}
SKIP   = {"style", "script", "svg"}
ATTRS  = ("placeholder", "title", "aria-label", "alt", "content", "data-fb")
TOKEN  = re.compile(r"<!--.*?-->|<[^>]+>|[^<]+", re.S)
LETTER = re.compile(r"[A-Za-z]{2,}")
# text that is the same in both languages
SAME = re.compile(r"^(CODED|ALSHAYA|×|CODED × Alshaya|Claude|Esc|Pg Dn|Pg Up|Space|KWD|HR|BD|[A-Z]\d?(\.\d)?|\W|\d)*$")

def tname(t):
    m = re.match(r"</?\s*([a-zA-Z0-9]+)", t)
    return m.group(1).lower() if m else ""

def needs(s):
    return bool(LETTER.search(re.sub(r"<[^>]+>|&\w+;", "", s))) and not SAME.match(re.sub(r"<[^>]+>|&\w+;", "", s))

def _balance(run):
    """Trim edge tokens so the segment has no unmatched tag; returns (before, core, after)."""
    lo, hi = 0, len(run)
    while True:
        while lo < hi and not (run[lo][0] != "<" and run[lo].strip()) and _unneeded(run, lo, hi, True): lo += 1
        while hi > lo and not (run[hi-1][0] != "<" and run[hi-1].strip()) and _unneeded(run, lo, hi, False): hi -= 1
        break
    return run[:lo], run[lo:hi], run[hi:]

def _match(run, i, lo, hi):
    """index of the tag matching run[i] inside [lo,hi) or None"""
    t = run[i]; n = tname(t)
    if n == "br": return i
    step = -1 if t.startswith("</") else 1
    d, j = 0, i
    while lo <= j < hi:
        u = run[j]
        if u[0] == "<" and tname(u) == n:
            d += step * (-1 if u.startswith("</") else 1)
            if d == 0: return j
        j += step
    return None

def _unneeded(run, lo, hi, left):
    i = lo if left else hi - 1
    if run[i][0] != "<": return True              # whitespace
    if tname(run[i]) == "br": return True
    j = _match(run, i, lo, hi)
    if j is None: return True                     # unmatched at this edge
    return False

def split(run):
    """Break a run at tags left unmatched in the middle, so every core is balanced."""
    b, core, a = _balance(run)
    for k, t in enumerate(core):
        if t[0] == "<" and _match(core, k, 0, len(core)) is None:
            return split(b + core[:k]) + [("raw", t)] + split(core[k+1:] + a)
    # whole core wrapped in one tag pair: unwrap it
    if core and core[0][0] == "<" and tname(core[0]) != "br" and _match(core, 0, 0, len(core)) == len(core) - 1:
        return [("raw", "".join(b) + core[0])] + split(core[1:-1]) + [("raw", core[-1] + "".join(a))]
    return [("raw", "".join(b)), ("seg", core), ("raw", "".join(a))]

def encode(core):
    out, tags, stack = [], [], []
    for t in core:
        if t[0] != "<": out.append(re.sub(r"\s+", " ", t) if not encode.pre else t); continue
        n = tname(t)
        if t.startswith("</"):
            out.append(stack.pop())
        elif n == "br": out.append("<br>")
        elif re.fullmatch(r"<\w+>", t): out.append(t); stack.append(f"</{n}>")
        else:
            tags.append((t, f"</{n}>")); k = len(tags); out.append(f"<{k}>"); stack.append(f"</{k}>")
    return "".join(out), tags
encode.pre = False

def decode(s, tags):
    for k, (o, c) in enumerate(tags, 1):
        s = s.replace(f"<{k}>", o).replace(f"</{k}>", c)
    return s

def convert(page, tr):
    """page: HTML. tr(english) -> arabic (called for every translatable segment and attribute)."""
    out, run, skip = [], [], None
    def flush():
        nonlocal run
        if run:
            for kind, v in split(run):
                if kind == "raw": out.append(v); continue
                s, tags = encode(v)
                out.append(decode(tr(s), tags) if needs(s) else "".join(v))
        run = []
    def attrs(t):
        def f(m):
            v = m.group(2)
            if m.group(1) == "content" and "width=" in v or v in ("noindex, nofollow",): return m.group(0)
            return f'{m.group(1)}="{html.escape(tr(html.unescape(v)), quote=True)}"' if needs(v) else m.group(0)
        return re.sub(r'\b(' + "|".join(ATTRS) + r')="([^"]*)"', f, t)
    pre = 0
    for t in TOKEN.findall(page):
        if skip:
            out.append(t)
            if t.startswith("</") and tname(t) == skip: skip = None
            continue
        if t[0] == "<":
            n = tname(t)
            if t.startswith("<!"): flush(); out.append(t); continue
            t = attrs(t)
            if n in SKIP: flush(); skip = None if t.startswith("</") or t.endswith("/>") else n; out.append(t); continue
            if n in INLINE: run.append(t); continue
            flush()
            if "nb-copy" in t: encode.pre = True
            elif t.startswith("</div"): encode.pre = False
            out.append(t)
        else: run.append(t)
    flush()
    return "".join(out)

def walk(o, tr, skip_keys=("key", "href", "norm", "h", "opts_id")):
    """Translate every string value of a JSON structure (lab tasks)."""
    if isinstance(o, dict): return {k: (v if k in skip_keys else walk(v, tr, skip_keys)) for k, v in o.items()}
    if isinstance(o, list): return [walk(v, tr, skip_keys) for v in o]
    if isinstance(o, str) and needs(o): return tr(o)
    return o
