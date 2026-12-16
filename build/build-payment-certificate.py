# -*- coding: utf-8 -*-
"""Day 1 lab L1.5 sample: a screenshot of a fictional interim payment certificate.

Renders an HTML table with headless Chrome to site/alshaya-payment-certificate.png.
ONE planted fault (documented in instructor/coded-alshaya-day-1-answer-key.html):
line 4 shows 4,300.000 but 1,240 x 3.250 = 4,030.000, so the gross total is KWD 270 too high.
Needs google-chrome (or set CHROME=/path/to/chrome).
"""
import os, pathlib, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT  = ROOT / "site" / "alshaya-payment-certificate.png"
CHROME = os.environ.get("CHROME", "google-chrome")

LINES = [  # item, unit, qty, rate, amount shown
    ("Excavation and disposal", "m³", "850", "2.400", "2,040.000"),
    ("Blockwork, 200 mm walls", "m²", "2,100", "4.750", "9,975.000"),
    ("Internal plastering", "m²", "3,600", "1.850", "6,660.000"),
    ("Ceramic floor tiling", "m²", "1,240", "3.250", "4,300.000"),   # planted: should be 4,030.000
    ("Electrical first fix", "lump sum", "1", "7,500.000", "7,500.000"),
    ("Painting, two coats", "m²", "2,900", "0.950", "2,755.000"),
]
GROSS, RET, PREV, NET = "33,230.000", "3,323.000", "18,400.000", "11,507.000"

rows = "".join(f"<tr><td>{i+1}</td><td>{a}</td><td>{u}</td><td class=n>{q}</td><td class=n>{r}</td><td class=n>{m}</td></tr>"
               for i, (a, u, q, r, m) in enumerate(LINES))
html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#e9ecef;font-family:Arial,Helvetica,sans-serif;color:#1b1f24}}
.doc{{width:900px;margin:24px auto;background:#fff;border:1px solid #c9ced4;padding:28px 34px;box-shadow:0 2px 8px rgba(0,0,0,.12)}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:3px solid #23415e;padding-bottom:12px}}
h1{{font-size:20px;margin:0 0 4px;color:#23415e}} .sub{{font-size:12px;color:#5b6570}}
.stamp{{font-size:11px;color:#a33;border:2px solid #a33;padding:4px 8px;transform:rotate(-4deg);font-weight:bold}}
.meta{{display:grid;grid-template-columns:1fr 1fr;gap:4px 24px;font-size:12.5px;margin:14px 0}}
.meta b{{display:inline-block;width:150px;color:#5b6570;font-weight:normal}}
table{{width:100%;border-collapse:collapse;font-size:13px}}
th{{background:#23415e;color:#fff;text-align:left;padding:7px 8px;font-weight:bold}}
td{{border-bottom:1px solid #dde1e5;padding:7px 8px}} td.n,th.n{{text-align:right}}
.tot td{{border:none;padding:5px 8px}} .tot td.l{{text-align:right;color:#5b6570}} .tot .big td{{font-weight:bold;border-top:2px solid #23415e}}
.foot{{margin-top:16px;font-size:11px;color:#7a838c;display:flex;justify-content:space-between}}
</style></head><body><div class="doc">
<div class="top"><div><h1>Interim Payment Certificate No. 7</h1>
<div class="sub">[CONTRACTOR A] W.L.L. · FICTIONAL TRAINING DOCUMENT · sample data only</div></div>
<div class="stamp">FOR REVIEW</div></div>
<div class="meta"><div><b>Project</b>[PROPERTY C] fit-out, Phase 2</div><div><b>Period</b>1 to 30 November 2026</div>
<div><b>Contract value</b>KWD 96,500.000</div><div><b>Retention</b>10%</div></div>
<table><thead><tr><th>#</th><th>Work item</th><th>Unit</th><th class=n>Qty this period</th><th class=n>Rate (KWD)</th><th class=n>Amount (KWD)</th></tr></thead>
<tbody>{rows}</tbody></table>
<table class="tot" style="margin-top:8px;width:420px;margin-left:auto">
<tr><td class=l>Gross value this period</td><td class=n>{GROSS}</td></tr>
<tr><td class=l>Less retention (10%)</td><td class=n>({RET})</td></tr>
<tr><td class=l>Less previously certified</td><td class=n>({PREV})</td></tr>
<tr class=big><td class=l>Net amount due</td><td class=n>KWD {NET}</td></tr></table>
<div class="foot"><span>Prepared by: Site QS · Checked by: ________</span><span>Page 1 of 1</span></div>
</div></body></html>"""

with tempfile.TemporaryDirectory() as d:
    src = pathlib.Path(d) / "cert.html"
    src.write_text(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=948,568",
                    f"--screenshot={OUT}", src.as_uri()], check=True, capture_output=True)
print("wrote", OUT, OUT.stat().st_size, "bytes")
