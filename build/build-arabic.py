# -*- coding: utf-8 -*-
"""Arabic site. Run LAST, after every other build: it reads the built English files in site/ and writes an
Arabic twin next to each one, with -ar before the extension (coded-alshaya-day-1-ar.html ...).

    python3 build/build-arabic.py            pages, workbooks and skills
    python3 build/build-arabic.py --media    also the PDF report, certificate and framework images (needs Chrome
                                             and access to fonts.googleapis.com)

It also puts the language button on the English pages (safe to run again).
The build stops and prints the English text when any string has no Arabic in build/arabic/. Add it there.
"""
import base64, html, json, os, pathlib, re, subprocess, sys, zipfile

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent / "site"
AR   = HERE / "arabic"
sys.path.insert(0, str(AR))
import segments, ui

STR   = json.loads((AR / "strings.json").read_text())
PAGES = ["index"] + [f"coded-alshaya-day-{n}{k}" for n in (1, 2, 3) for k in ("", "-deck", "-lab")]
CHROME = os.environ.get("CHROME", "google-chrome")
missing = []

def tr(s):
    if s in STR: return STR[s]
    missing.append(s); return s

# ---------- links and file names ----------
FILES = re.compile(r"(alshaya-(?:quarterly-operations-report|day-2-dataset|payment-certificate|capstone-s\d|skill-[a-z-]+?|quarterly-report-deck|word-example-[a-z]+?)|microsoft-prompt-framework)"
                   r"(?<!-ar)\.(pdf|xlsx|png|zip|pptx|docx)")
PAGE_LINK = re.compile(r'(href=\\?")(index|coded-alshaya-day-\d(?:-deck|-lab)?)\.html')
def localise_links(s):
    s = FILES.sub(r"\1-ar.\2", s)
    return PAGE_LINK.sub(r"\1\2-ar.html", s)

# ---------- styles: left/right swapped, Arabic type ----------
def flip_css(css):
    """Mirror one stylesheet (or one style attribute) for right-to-left."""
    def swap(w): return {"left": "right", "right": "left"}[w]
    def four(v):
        parts = re.findall(r"(?:[^\s(]+\([^)]*\)|[^\s]+)", v)
        return " ".join([parts[0], parts[3], parts[2], parts[1]]) if len(parts) == 4 else v
    def radius(v):
        p = v.split()
        return " ".join([p[1], p[0], p[3], p[2]]) if len(p) == 4 and "/" not in v else v
    def decl(m):
        pre, prop, colon, val = m.groups()
        p = prop.lower()
        if p in ("left", "right"):
            return m.group(0) if val.strip() == "50%" else pre + swap(p) + colon + val
        if re.fullmatch(r"border-(top|bottom)-(left|right)-radius|(margin|padding|border)-(left|right)(-\w+)?", p):
            return pre + re.sub("left|right", lambda x: swap(x.group()), prop) + colon + val
        if p in ("padding", "margin"): return pre + prop + colon + four(val)
        if p == "border-radius": return pre + prop + colon + radius(val)
        if p == "text-align": return pre + prop + colon + re.sub(r"left|right", lambda x: swap(x.group()), val)
        if p == "transition": return pre + prop + colon + re.sub(r"\b(left|right)\b", lambda x: swap(x.group()), val)
        if p == "transform":
            return pre + prop + colon + re.sub(r"translateX\((-?)([\d.]+)(px|%)\)", lambda x: x.group(0) if x.group(2) == "50"
                                               else f"translateX({'' if x.group(1) else '-'}{x.group(2)}{x.group(3)})", val)
        return m.group(0)
    def block(t): return re.sub(r"(^|[;{\s])([a-z-]+)(\s*:\s*)([^;{}]+)", decl, t)
    out, pos = [], 0
    for m in re.finditer(r"@keyframes[^{]*\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}", css):   # drawings keep their direction
        out += [block(css[pos:m.start()]), m.group(0)]; pos = m.end()
    return "".join(out + [block(css[pos:])])

FONT = "'IBM Plex Sans Arabic'"
def arabic_css(css):
    css = flip_css(css)
    css = css.replace("'Space Mono'", FONT).replace("'Manrope'", FONT + ",'Manrope'")
    def rule(m):
        sel, body = m.group(1), m.group(2)
        if "partner" in sel or ".help-row" in sel or "keys" in sel: return m.group(0)
        body = re.sub(r"letter-spacing\s*:\s*[^;}]+", "letter-spacing:0", body)     # spacing breaks joined letters
        body = re.sub(r"text-transform\s*:\s*uppercase", "text-transform:none", body)
        body = re.sub(r"font-size\s*:\s*([\d.]+)px", lambda x: f"font-size:{max(12.0, float(x.group(1))):g}px", body)
        return sel + "{" + body + "}"
    css = re.sub(r"([^{}]*)\{([^{}]*)\}", rule, css)
    def content(m):
        v = m.group(1)
        if v in ui.CSS_CONTENT: return f"content:'{ui.CSS_CONTENT[v]}'"
        if re.search(r"[A-Za-z]{3,}", re.sub(r"\\[0-9a-fA-F]{4}", "", v)): missing.append("CSS content: " + v)
        return m.group(0)
    return re.sub(r"content:'([^']*)'", content, css)

GOOGLE = '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&family=Manrope:wght@500;700;800&display=swap" rel="stylesheet">'
AR_CSS = """
/* ===== Arabic page ===== */
svg,.deck-nav,.keys,.kbd-hint kbd{direction:ltr}
html[lang=ar] body{line-height:1.6}
.st-copy,.st-show,.nb-copy,.prompt,.lw-out{line-height:1.8}
.mega,.cv2-title,.headline,.sec-title,.demo-h,h1,h2{line-height:1.3!important}
.headline{font-size:clamp(38px,5vw,66px)}
.imgwrap img{height:min(30vw,53.3vh)!important}
"""

# ---------- language button ----------
SW_CSS = {
 "index": ".lang-sw{position:absolute;top:22px;right:24px;z-index:6}",
 "day":   ".topbar{display:flex;align-items:center;justify-content:space-between}",
 "deck":  ".deck-nav .lang-sw{background:none;border:none;padding:0 13px;line-height:38px;font-size:14px}",
 "lab":   "#mtop .lang-sw,#mtop .back{white-space:nowrap}@media(max-width:600px){#mtop .crumb{font-size:0}}",
}
SW_BASE = (".lang-sw{display:inline-block;font:700 14px/1.2 'IBM Plex Sans Arabic','Manrope',system-ui,sans-serif;color:#fff;text-decoration:none;"
           "background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.22);border-radius:30px;padding:9px 16px;transition:background .15s}"
           ".lang-sw:hover{background:rgba(200,50,74,.45)}")
def kind(p): return "index" if p == "index" else "deck" if p.endswith("-deck") else "lab" if p.endswith("-lab") else "day"

def switch(page, name, to_arabic):
    """Put the language button on a page. It keeps the slide or task the reader is on."""
    k = kind(name)
    page = re.sub(r"<style id=\"lang-sw\">.*?</style>\n|<!--lang--><a class=\"lang-sw\".*?</a>", "", page, flags=re.S)
    href = f"{name}{'-ar' if to_arabic else ''}.html"
    go = "this.hash='s'+(idx+1)" if k == "deck" else "this.hash=location.hash"
    a = (f'<!--lang--><a class="lang-sw" href="{href}" hreflang="{"ar" if to_arabic else "en"}" lang="{"ar" if to_arabic else "en"}" '
         f'onclick="{go}">{"العربية" if to_arabic else "English"}</a>')
    css = SW_BASE + SW_CSS[k]
    if not to_arabic: css = css.replace("right:24px", "left:24px")
    page = page.replace("</head>", f'<style id="lang-sw">{css}</style>\n</head>', 1)
    def put(before, text):
        nonlocal page
        assert page.count(before) == 1, (name, before, page.count(before))
        page = page.replace(before, text)
    if k == "index": put('<header class="hero">', '<header class="hero">' + a)
    if k == "day":
        m = re.search(r'<div class="topbar">.*?</a>', page, re.S); page = page[:m.end()] + a + page[m.end():]
    if k == "deck":
        m = re.search(r'<button class="nav-btn brkbtn".*?</button>', page, re.S)
        page = page[:m.end()] + a + page[m.end():]
    if k == "lab": put('<div class="mnav">', a + '<div class="mnav">')
    return page

# ---------- scripts ----------
def swap_js(js, pairs, name):
    for a, b in pairs:
        if a not in js: missing.append(f"{name} script changed, not found: {a}"); continue
        js = js.replace(a, b)
    return js

def deck_js(js, name):
    m = re.search(r"TITLES=(\[.*?\]),SECS", js)
    t = json.loads(m.group(1))
    missing.extend("slide title: " + x for x in t if x not in ui.TITLES)
    js = js[:m.start(1)] + json.dumps([ui.TITLES.get(x, x) for x in t], ensure_ascii=False) + js[m.end(1):]
    return swap_js(js, ui.DECK_JS, name)

def fnv(s):
    h = 0x811c9dc5
    for b in ("alshaya:" + s).encode(): h = ((h ^ b) * 0x01000193) & 0xffffffff
    return format(h, "x")
EXTRA_HASH = {fnv(en): [fnv(re.sub(r"[^\u0621-\u063a\u0641-\u064a]", "", a)) for a in ars] for en, ars in ui.TEXT_ANSWERS.items()}

def lab_tasks(o, key=None):
    """Arabic for every string a trainee sees. Ids (choice keys, option names) stay in English."""
    if key == "choose":
        for x in o["opts"]:
            if x not in ui.OPTIONS and not re.match(ui.SAME_OPTIONS, x): missing.append("lab option: " + x)
        out = {k: (v if k in ("key", "opts", "multi") else [ui.SLOTS[x] for x in v] if k == "slots" else lab_tasks(v, k)) for k, v in o.items()}
        return out
    if key == "h":
        f = lambda l: l + [x for h in l for x in EXTRA_HASH.get(h, [])]
        return {k: f(v) for k, v in o.items()} if isinstance(o, dict) else f(o)
    if key in ("by", "when", "norm", "key", "href"): return o
    if isinstance(o, dict): return {k: lab_tasks(v, k) for k, v in o.items()}
    if isinstance(o, list): return [lab_tasks(v) for v in o]
    return tr(o) if isinstance(o, str) and segments.needs(o) else o

def lab_js(js, name):
    m = re.search(r"const TASKS = (.*);\n", js)
    js = js[:m.start(1)] + json.dumps(lab_tasks(json.loads(m.group(1))), ensure_ascii=False) + js[m.end(1):]
    m = re.search(r"const BUILDER = (.*);\n", js)
    b = swap_js(json.loads(m.group(1)), ui.BUILDER, name + " builder")
    js = js[:m.start(1)] + json.dumps(b, ensure_ascii=False) + ";\n  const LBL = " + json.dumps(ui.OPTIONS, ensure_ascii=False) + js[m.end(1):]
    js = swap_js(js, ui.LAB_JS, name)
    return re.sub(r'style="([^"$]*)"', lambda x: f'style="{flip_css(x.group(1))}"', js)

# ---------- pages ----------
def arabic_page(name):
    p = switch((SITE / f"{name}.html").read_text(), name, True)
    (SITE / f"{name}.html").write_text(p)                       # the English page, now with its button
    p = re.sub(r"<style id=\"lang-sw\">.*?</style>\n|<!--lang--><a class=\"lang-sw\".*?</a>", "", p, flags=re.S)
    p = segments.convert(p, tr)
    p = re.sub(r">DAY (\d)<", r">اليوم \1<", p)
    p = re.sub(r"1:00 – ([45]):00 PM", r"من 1:00 إلى \1:00 مساءً", p)
    p = p.replace('<html lang="en">', '<html lang="ar" dir="rtl">', 1)
    p = re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^>]*>', GOOGLE, p)
    p = re.sub(r"<style>(.*?)</style>", lambda m: "<style>" + arabic_css(m.group(1)) + "</style>", p, flags=re.S)
    head, tail = p.split("</head>", 1)
    p = head + f"<style>{AR_CSS}</style>\n</head>" + tail
    parts = re.split(r"(<script>.*?</script>|<svg.*?</svg>)", p, flags=re.S)
    for i, t in enumerate(parts):
        if t.startswith("<script>"):
            parts[i] = deck_js(t, name) if kind(name) == "deck" else lab_js(t, name) if kind(name) == "lab" else t
        elif not t.startswith("<svg"):
            t = re.sub(r'style="([^"]*)"', lambda m: f'style="{flip_css(m.group(1))}"', t)
            t = re.sub(r'(<span class="arr?">)([→←])', lambda m: m.group(1) + {"→": "←", "←": "→"}[m.group(2)], t)
            parts[i] = t
    p = localise_links("".join(parts))
    if name == "coded-alshaya-day-1-deck":                      # the framework image is embedded in the slide
        data = base64.b64encode((SITE / "microsoft-prompt-framework-ar.png").read_bytes()).decode()
        en = base64.b64encode((SITE / "microsoft-prompt-framework.png").read_bytes()).decode()
        assert en in p, "framework image not found in " + name
        p = p.replace(en, data)
    p = re.sub(r"(?<![\w-])\.(docx|pptx|xlsx)\b", "\u200e.\\1", p)       # keeps the dot in front of the extension in RTL text
    p = switch(p, name, False)
    (SITE / f"{name}-ar.html").write_text(p)
    for li in re.findall(r"<li>(.*?)</li>", "".join(re.findall(r'<div class="snotes">.*?</div>', p, re.S))):
        w = len(re.sub(r"<[^>]+>", "", li).split())
        if w > 7: long_notes.append((name, w, re.sub(r"<[^>]+>", "", li)))
    if "—" in re.sub(r"data:[^\"')]+|/\*.*?\*/", "", p, flags=re.S): missing.append("em dash in " + name)

# ---------- workbooks, skills, media ----------
IDISH = re.compile(r"^([A-Z]{1,4}-?[\d-]*[A-Z]?\d*|[\d\s./:%-]+|—|[A-Z]{3,}|HVAC.*)$")
def workbooks():
    import openpyxl
    from openpyxl.styles import Alignment
    from copy import copy
    d = json.loads((AR / "workbooks.json").read_text())
    for src in sorted(SITE.glob("alshaya-*.xlsx")):
        if src.stem.endswith("-ar"): continue
        wb = openpyxl.load_workbook(src)
        for ws in wb:
            if ws.title not in d["sheets"]: missing.append("sheet name: " + ws.title); continue
            for row in ws.iter_rows():
                for c in row:
                    if not isinstance(c.value, str): continue
                    if c.value in d["cells"]: c.value = d["cells"][c.value]
                    elif re.search(r"[A-Za-z]{3,}", c.value) and not re.fullmatch(r"(MT|CMP|ENQ|SN|SV|ER|EX|C|R|U)-?[\w-]*|IOSH|NEBOSH|RICS", c.value):
                        missing.append(f"{src.name} {ws.title}!{c.coordinate}: {c.value}")
                    al = copy(c.alignment)
                    if al.horizontal in ("left", None, "general"): al = Alignment(horizontal="right", vertical=al.vertical, wrap_text=al.wrap_text, readingOrder=2)
                    elif al.horizontal == "right": al = Alignment(horizontal="left", vertical=al.vertical, wrap_text=al.wrap_text, readingOrder=2)
                    c.alignment = al
            ws.title = d["sheets"][ws.title]
            ws.sheet_view.rightToLeft = True
        wb.save(SITE / f"{src.stem}-ar.xlsx")

def skills():
    for name, s in json.loads((AR / "skills.json").read_text()).items():
        assert len(s["description"]) <= 200, name
        with zipfile.ZipFile(SITE / f"alshaya-skill-{name}-ar.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(zipfile.ZipInfo(f"{name}/SKILL.md", date_time=(2026, 12, 1, 0, 0, 0)),
                       f"---\nname: {name}\ndescription: {s['description']}\n---\n{s['body']}")

def media():
    base = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--virtual-time-budget=15000"]
    def run(*a): subprocess.run(base + list(a), check=True, capture_output=True)
    run("--no-pdf-header-footer", f"--print-to-pdf={SITE / 'alshaya-quarterly-operations-report-ar.pdf'}", (AR / "report.html").as_uri())
    run("--window-size=948,568", f"--screenshot={SITE / 'alshaya-payment-certificate-ar.png'}", (AR / "certificate.html").as_uri())
    run("--window-size=1040,604", f"--screenshot={SITE / 'microsoft-prompt-framework-ar.png'}", (AR / "framework.html").as_uri())

long_notes = []
if __name__ == "__main__":
    if "--media" in sys.argv: media()
    workbooks(); skills()
    for n in PAGES: arabic_page(n)
    for x in long_notes: print("note over 7 words:", *x)
    if missing or long_notes:
        print("\n".join(dict.fromkeys(missing))); sys.exit(f"{len(missing)} missing, {len(long_notes)} long notes")
    print("wrote", len(PAGES), "Arabic pages, workbooks and skills")
