# -*- coding: utf-8 -*-
"""Shared deck kit for the Alshaya day decks.

Splices the CODED workshop-builder reference deck (CSS + presenter chrome),
adds the Alshaya slide helpers, and writes one self-contained HTML file per day.
Each build-day-N-deck.py only holds that day's slides.

The reference deck and logo come from the coded-workshop-builder plugin.
Set CODED_WB_TEMPLATES to its `references/workshop-builder-templates` folder
if the plugin lives somewhere other than the default below.
"""
import os, re, json, base64, pathlib, html as _html

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
_DEFAULT_WB = (pathlib.Path.home() / ".claude/plugins/cache/coded-local/coded-workshop-builder/0.4.0"
               "/skills/coded-workshop-builder/references/workshop-builder-templates")
WB    = pathlib.Path(os.environ.get("CODED_WB_TEMPLATES", _DEFAULT_WB))
EX    = WB / "references/examples/deck.html"
LOGOF = WB / "assets/coded-logo.txt"
for _p in (EX, LOGOF):
    if not _p.exists():
        raise SystemExit(f"missing {_p}\nSet CODED_WB_TEMPLATES to the plugin's workshop-builder-templates folder.")

src = EX.read_text()
_blocks = re.findall(r"<style>(.*?)</style>", src, re.S)
assert len(_blocks) == 2, f"expected 2 style blocks, got {len(_blocks)}"
CSS, CSS_BREAK = _blocks[0], _blocks[1]
LOGO = LOGOF.read_text().strip()

CSS_ADD = """
/* ===== Alshaya additions: theme tokens only, no new colours ===== */
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px;max-width:1120px;}
@media(max-width:820px){.cmp{grid-template-columns:1fr;}}
.cmp-col{background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));
  border:1px solid var(--w1);border-radius:14px;padding:20px 22px;}
.cmp-col.good{border-color:rgba(200,50,74,.34);background:linear-gradient(180deg,rgba(200,50,74,.10),rgba(200,50,74,.02));}
.cmp-col .cl{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:var(--w5);margin-bottom:11px;}
.cmp-col.good .cl{color:var(--rose);}
.cmp-col .cr{font-size:clamp(15px,1.35vw,19px);line-height:1.5;color:var(--w8);}
.cmp-col .cr b{color:var(--w);font-weight:700;}
.cmp-foot{margin-top:16px;font-size:clamp(14px,1.2vw,17px);color:var(--w6);max-width:1060px;line-height:1.5;}
.cmp-foot b{color:var(--rose);}

.gcards{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:24px;max-width:1140px;}
@media(max-width:900px){.gcards{grid-template-columns:repeat(2,1fr);}}
@media(max-width:560px){.gcards{grid-template-columns:1fr;}}
.gcard{background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));
  border:1px solid var(--w1);border-radius:14px;padding:22px 18px;}
.gcard .ge{font-size:30px;line-height:1;margin-bottom:12px;}
.gcard .gh{font-size:17px;font-weight:800;letter-spacing:-.3px;color:#fff;margin-bottom:7px;}
.gcard .gt{font-size:13.5px;line-height:1.45;color:var(--w6);}

/* model cards */
.models{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:24px;max-width:1180px;}
@media(max-width:900px){.models{grid-template-columns:repeat(2,1fr);}}
@media(max-width:560px){.models{grid-template-columns:1fr;}}
.mcard{position:relative;background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));
  border:1px solid var(--w1);border-radius:14px;padding:20px 18px;}
.mcard.pick{border-color:var(--rose);background:linear-gradient(180deg,rgba(200,50,74,.15),rgba(200,50,74,.03));
  box-shadow:0 0 0 1px rgba(200,50,74,.2);}
.mcard .mname{font-size:19px;font-weight:800;letter-spacing:-.3px;color:#fff;}
.mcard .mmaker{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--w4);margin-top:5px;}
.mcard .mdesc{font-size:13.5px;line-height:1.5;color:var(--w6);margin-top:12px;}
.mcard .mtag{display:inline-block;margin-top:14px;font-family:var(--mono);font-size:9.5px;font-weight:700;
  letter-spacing:.16em;text-transform:uppercase;color:#fff;background:var(--crimson);border-radius:20px;padding:5px 11px;}

/* bad / good example pairs */
.exs{margin-top:20px;display:flex;flex-direction:column;gap:10px;max-width:1080px;}
.exline{display:flex;gap:14px;align-items:flex-start;border-radius:12px;padding:14px 18px;
  font-size:clamp(14px,1.25vw,17.5px);line-height:1.48;}
.exline .xm{font-family:var(--mono);font-weight:700;font-size:15px;flex:none;line-height:1.4;}
.exline.bad{background:var(--w06);border:1px solid var(--w1);color:var(--w5);}
.exline.bad .xm{color:var(--w4);}
.exline.good{background:rgba(200,50,74,.10);border:1px solid rgba(200,50,74,.32);color:var(--w9);}
.exline.good .xm{color:var(--rose);}
.exline b{color:#fff;font-weight:700;}

/* live task capture */
.taskcap{position:relative;margin-top:30px;width:min(780px,92%);}
.taskrow{display:flex;gap:10px;}
.taskrow input{flex:1;min-width:0;background:var(--base);border:1.5px solid var(--w1);color:#fff;
  border-radius:12px;padding:15px 17px;font:600 16px/1.2 var(--mf);}
.taskrow input::placeholder{color:var(--w3);}
.taskrow input:focus{outline:none;border-color:var(--crimson);}
.taskrow button{flex:none;background:linear-gradient(180deg,var(--crimson),var(--mid));color:#fff;border:none;
  border-radius:12px;padding:0 24px;font:800 14px/1 var(--mf);cursor:pointer;transition:transform .14s;}
.taskrow button:hover{transform:translateY(-2px);}
.taskchips{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:22px;}
.taskchip{background:rgba(200,50,74,.13);border:1px solid rgba(200,50,74,.36);color:#fff;border-radius:999px;
  padding:11px 19px;font-size:clamp(15px,1.3vw,18px);font-weight:600;
  animation:taskPop .42s cubic-bezier(.2,.9,.3,1.4) both;}
@keyframes taskPop{from{opacity:0;transform:scale(.7) translateY(12px)}to{opacity:1;transform:none}}
.taskempty{margin-top:20px;font-family:var(--mono);font-size:11.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--w3);}
.taskclear{margin-top:18px;background:none;border:none;color:var(--w4);font:700 10.5px/1 var(--mono);
  letter-spacing:.18em;text-transform:uppercase;cursor:pointer;}
.taskclear:hover{color:var(--w7);}

/* describe-and-draw shape */
.shapestage{position:relative;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 5vw;z-index:2;}
.shapebox{position:relative;margin-top:22px;display:flex;flex-direction:column;align-items:center;}
.shapebtn{background:linear-gradient(180deg,var(--crimson),var(--mid));color:#fff;border:none;border-radius:12px;
  padding:14px 26px;font:800 14px/1 var(--mf);cursor:pointer;transition:transform .14s;}
.shapebtn:hover{transform:translateY(-2px);}
.shapewrap{max-height:0;overflow:hidden;opacity:0;transition:max-height .5s ease,opacity .4s ease;}
.shapewrap.on{max-height:72vh;opacity:1;margin-top:22px;}
.shapewrap svg{height:min(560px,58vh);width:auto;max-width:88vw;stroke:var(--w7);fill:none;
  stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;}
.shapewrap .acc{stroke:var(--rose);}
.shapenote{margin-top:14px;font-family:var(--mono);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--w4);text-align:center;}

.secwrap{position:relative;height:100%;display:flex;flex-direction:column;align-items:center;
  justify-content:center;text-align:center;padding:0 6vw;z-index:2;}
.secnum{font-family:var(--mono);font-size:clamp(64px,11vw,150px);font-weight:700;line-height:1;
  color:transparent;-webkit-text-stroke:1.5px rgba(200,50,74,.42);margin-bottom:6px;}
.sech{font-size:clamp(32px,5vw,68px);font-weight:900;letter-spacing:-2px;line-height:1.04;color:#fff;}
.secrule{width:70px;height:2px;background:var(--crimson);margin:24px auto 0;}

.rv-emoji{font-size:clamp(38px,5vw,62px);line-height:1;margin-bottom:16px;}

.brkslide{position:relative;height:100%;display:flex;flex-direction:column;align-items:center;
  justify-content:center;text-align:center;z-index:2;}
.brkslide .bs-eye{font-family:var(--mono);font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:var(--rose-lt);margin-bottom:16px;}
.brkslide .bs-h{font-size:clamp(30px,4.4vw,56px);font-weight:900;letter-spacing:-1.6px;color:#fff;}
.brkslide .brk-clock{font-family:var(--mono);font-size:clamp(48px,8vw,104px);font-weight:700;
  color:var(--rose);margin-top:22px;letter-spacing:-2px;font-variant-numeric:tabular-nums;}
.brkslide .bs-sub{margin-top:14px;font-size:15px;color:var(--w5);font-family:var(--mono);letter-spacing:.06em;}

.tsnote{margin-top:20px;display:inline-flex;align-items:center;gap:9px;font-family:var(--mono);
  font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--w5);
  background:var(--w06);border:1px solid var(--w1);border-radius:20px;padding:7px 15px;}
.caution{border-color:rgba(233,196,106,.42)!important;background:linear-gradient(135deg,rgba(233,196,106,.10),rgba(233,196,106,.02))!important;border-left:3px solid #E9C46A!important;}
.caution .al{color:#E9C46A!important;}
/* Decorative blur glows sit outside the slide box (b2 is bottom:-180px), which makes every
   slide 180px scrollable — a stray trackpad nudge shifts the slide mid-presentation.
   They are purely decorative and viewport-scale, so anchor them to the viewport instead:
   identical rendering, zero contribution to slide scroll height. */
.slide > .blob{position:fixed;}
.gcards.three{grid-template-columns:repeat(3,1fr);max-width:1080px;}
@media(max-width:900px){.gcards.three{grid-template-columns:1fr;}}

/* lab-linked task slides: timer button + deep link into the day lab */
.exrow{margin-top:20px;display:flex;align-items:center;gap:12px;flex-wrap:wrap;}
.exrow .tsnote{margin-top:0;}
.ex-go{display:inline-flex;align-items:center;gap:9px;background:linear-gradient(180deg,var(--crimson),var(--mid));
  color:#fff;border:none;border-radius:20px;padding:11px 20px;cursor:pointer;
  font-family:var(--mono);font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
  transition:transform .14s,box-shadow .14s;}
.ex-go:hover{transform:translateY(-2px);box-shadow:0 10px 26px rgba(200,50,74,.4);}
a.ex-open{color:var(--w5);text-decoration:none;cursor:pointer;transition:color .14s,border-color .14s,transform .14s;}
a.ex-open:hover{color:#fff;border-color:rgba(200,50,74,.55);transform:translateY(-1px);}

/* "can move to Day 2" marker for the instructor */
.movetag{position:absolute;top:22px;right:26px;z-index:5;font-family:var(--mono);font-size:10.5px;font-weight:700;
  letter-spacing:.14em;text-transform:uppercase;color:#E9C46A;border:1px dashed rgba(233,196,106,.6);
  background:rgba(233,196,106,.08);border-radius:20px;padding:6px 13px;}

/* full image slide (framework image + credit) */
.imgwrap{margin-top:18px;display:flex;flex-direction:column;align-items:flex-start;gap:10px;}
.imgwrap img{width:min(620px,74vw);max-height:50vh;object-fit:contain;border-radius:14px;background:#fff;
  padding:10px;box-shadow:0 18px 50px rgba(0,0,0,.45);}
.imgcredit{font-family:var(--mono);font-size:11px;letter-spacing:.06em;color:var(--w5);}
.imgcredit a{color:var(--w6);}

/* three-day roadmap */
.rmap{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px;max-width:1160px;}
@media(max-width:900px){.rmap{grid-template-columns:1fr;}}
.rday{background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));border:1px solid var(--w1);
  border-radius:14px;padding:20px 20px 18px;}
.rday.now{border-color:rgba(200,50,74,.45);background:linear-gradient(180deg,rgba(200,50,74,.13),rgba(200,50,74,.02));}
.rday .rk{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:var(--rose-lt);}
.rday .rh{font-size:22px;font-weight:900;color:#fff;margin:6px 0 10px;letter-spacing:-.4px;}
.rday ul{margin:0;padding-left:18px;color:var(--w7);font-size:14.5px;line-height:1.6;}


/* ===== room scale: readable from 10 to 15 m (sizes follow the projector, not the laptop) ===== */
.demo-h{font-size:min(4.6vw,8.18vh)!important;line-height:1.3}
.demo-h.sm{font-size:min(4.0vw,7.11vh)!important;line-height:1.3}
.lead{font-size:min(2.2vw,3.91vh)!important;line-height:1.3}
.ritem .rt, .rt{font-size:min(2.3vw,4.09vh)!important;line-height:1.3}
.ritem .rd, .rd{font-size:min(1.8vw,3.20vh)!important;line-height:1.3}
.rn{font-size:min(1.8vw,3.20vh)!important;line-height:1.3}
.anchor{font-size:min(2.15vw,3.82vh)!important;line-height:1.3}
.anchor .al{font-size:min(1.2vw,2.13vh)!important;line-height:1.3}
.keyline{font-size:min(2.1vw,3.73vh)!important;line-height:1.3}
.oc-txt{font-size:min(2.3vw,4.09vh)!important;line-height:1.3}
.topic-tab, .bridge-tag, .topic-eyebrow, .ph-eyebrow, .cmp-col .cl, .rday .rk, .movetag{font-size:min(1.2vw,2.13vh)!important;line-height:1.3}
.gcard .gh{font-size:min(2.3vw,4.09vh)!important;line-height:1.3}
.gcard .gt{font-size:min(1.8vw,3.20vh)!important;line-height:1.3}
.gcard .ge{font-size:min(2.6vw,4.62vh)!important;line-height:1.3}
.cmp-col .cr{font-size:min(2.2vw,3.91vh)!important;line-height:1.3}
.cmp-foot{font-size:min(1.9vw,3.38vh)!important;line-height:1.3}
.exline{font-size:min(2.0vw,3.56vh)!important;line-height:1.3}
.exline .xm{font-size:min(2.0vw,3.56vh)!important;line-height:1.3}
.tsnote{font-size:min(1.15vw,2.04vh)!important;line-height:1.3}
.ex-go{font-size:min(1.2vw,2.13vh)!important;line-height:1.3}
.rday .rh{font-size:min(2.4vw,4.27vh)!important;line-height:1.3}
.rday ul{font-size:min(1.9vw,3.38vh)!important;line-height:1.3}
.ph-q{font-size:min(3.4vw,6.04vh)!important;line-height:1.3}
.sech{font-size:min(5.4vw,9.60vh)!important;line-height:1.3}
.cv2-sub{font-size:min(1.55vw,2.76vh)!important;line-height:1.3}
.cv2-mi, .cv2-standby{font-size:min(1.1vw,1.96vh)!important;line-height:1.3}
.imgcredit{font-size:min(1.0vw,1.78vh)!important;line-height:1.3}
.taskrow input, .taskchip{font-size:min(1.7vw,3.02vh)!important;line-height:1.3}
.rv-emoji{font-size:min(3.6vw,6.40vh)!important;line-height:1.3}
.slide-pad{padding:min(4.2vw,7.47vh) min(4.6vw,8.18vh) min(8.4vw,14.93vh)!important;max-width:none!important}
.road,.gcards,.oc-list,.cmp,.exs,.rmap,.anchor,.keyline,.lead,.cmp-foot{max-width:none!important}
.road{gap:min(1.1vw,1.96vh)!important} .ritem{padding:min(1.15vw,2.04vh) min(1.4vw,2.49vh)!important;gap:min(1.2vw,2.13vh)!important}
.oc-list{gap:min(0.8vw,1.42vh)!important} .oc-item{padding:min(0.95vw,1.69vh) min(1.4vw,2.49vh)!important}
.oc-check{width:min(2.2vw,3.91vh)!important;height:min(2.2vw,3.91vh)!important;flex:none}
.gcards{gap:min(1.1vw,1.96vh)!important} .gcard{padding:min(1.6vw,2.84vh) min(1.4vw,2.49vh)!important}
.cmp{gap:min(1.1vw,1.96vh)!important} .cmp-col{padding:min(1.5vw,2.67vh) min(1.7vw,3.02vh)!important}
.keyline,.anchor{padding:min(1.2vw,2.13vh) min(1.6vw,2.84vh)!important;margin-top:min(1.4vw,2.49vh)!important}
.exline{padding:min(1.0vw,1.78vh) min(1.3vw,2.31vh)!important}
.demo-h{margin-bottom:min(1.0vw,1.78vh)!important;line-height:1.08!important}
.ex-go{padding:min(0.9vw,1.60vh) min(1.6vw,2.84vh)!important} .tsnote{padding:min(0.5vw,0.89vh) min(1.1vw,1.96vh)!important}
.imgwrap img{width:auto!important;height:min(34vw,60.44vh)!important;max-height:none!important;max-width:90vw!important}
.rday{padding:min(1.6vw,2.84vh)!important}
/* speaker notes panel (press N) */
.snotes{display:none;}
.notes-ov{position:fixed;top:0;right:0;bottom:0;z-index:400;width:min(460px,40vw);overflow-y:auto;
  background:rgba(12,7,9,.97);border-left:1px solid rgba(200,50,74,.35);box-shadow:-24px 0 60px rgba(0,0,0,.55);
  padding:22px 24px 40px;color:var(--w8);font-size:15px;line-height:1.55;transform:translateX(102%);transition:transform .22s ease;}
.notes-ov.on{transform:none;}
.notes-ov .nk{display:flex;align-items:center;justify-content:space-between;font-family:var(--mono);font-size:10.5px;
  letter-spacing:.16em;text-transform:uppercase;color:var(--rose-lt);margin-bottom:14px;}
.notes-ov .nk button{background:none;border:1px solid var(--w1);color:var(--w6);border-radius:8px;padding:4px 9px;cursor:pointer;font:700 11px var(--mono);}
.notes-ov p{margin:0 0 10px;}
.notes-ov h4{font-size:13px;font-family:var(--mono);letter-spacing:.12em;text-transform:uppercase;color:#E9C46A;margin:18px 0 8px;}
.notes-ov ol,.notes-ov ul{margin:0 0 10px;padding-left:20px;}
.notes-ov li{margin-bottom:6px;}
.notes-ov ul{list-style:none;padding-left:0;}
.notes-ov ul li{position:relative;padding:5px 8px 5px 30px;border-radius:7px;cursor:pointer;user-select:none;}
.notes-ov ul li:hover{background:var(--w06);}
.notes-ov ul li::before{content:'';position:absolute;left:8px;top:8px;width:13px;height:13px;border:1.5px solid var(--w4);border-radius:4px;}
.notes-ov ul li.done{color:var(--w4);text-decoration:line-through;}
.notes-ov ul li.done::before{background:#3dc873;border-color:#3dc873;}
.notes-ov b{color:#fff;}
.notes-ov code{font-family:var(--mono);font-size:12.5px;background:var(--w06);padding:1px 5px;border-radius:4px;}
.notes-ov a{color:var(--rose-lt);}
.nb-copy{position:relative;margin:4px 0 12px;background:rgba(0,0,0,.4);border:1px solid rgba(200,50,74,.35);border-radius:10px;
  padding:26px 13px 11px;font-family:var(--mono);font-size:12px;line-height:1.55;color:var(--w8);white-space:pre-wrap;cursor:pointer;}
.nb-copy::before{content:'\\2398  Tap to copy';position:absolute;top:7px;left:12px;font-size:9.5px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--rose-lt);font-weight:700;}
.nb-copy.copied{border-color:rgba(61,200,115,.6);}
.nb-copy.copied::before{content:'\\2713  Copied';color:#6fd69a;}
.nb-dl{display:inline-flex;align-items:center;gap:8px;margin:2px 6px 8px 0;padding:8px 12px;border-radius:9px;
  border:1px solid rgba(61,200,115,.35);background:rgba(61,200,115,.08);color:var(--w8)!important;text-decoration:none;font-size:13px;font-weight:700;}
.nb-ico{position:absolute;top:20px;right:22px;z-index:6;width:30px;height:30px;border-radius:8px;display:flex;align-items:center;
  justify-content:center;background:transparent;border:1px solid transparent;color:var(--w3);cursor:pointer;opacity:.55;transition:opacity .15s,border-color .15s;}
.nb-ico:hover{opacity:1;border-color:var(--w1);color:var(--w7);}
.nb-ico svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;}
.movetag{right:64px!important;}

/* pills are inline elements inside a flex column — stop them stretching full width */
.slide-pad > .bridge-tag,
.slide-pad > .topic-tab,
.slide-pad > .topic-eyebrow,
.slide-pad > .rv-emoji{align-self:flex-start;}
"""

# ------------------------------------------------------------------ helpers
def pad(inner, cls=""):
    return ('<div class="bg-grid"></div><div class="blob b1"></div><div class="blob b2"></div>'
            f'<div class="slide-pad {cls}">\n{inner}\n</div>')

def reveal(emoji, heading, body, footer, caution=False, extra=""):
    e  = f'<div class="rv-emoji b">{emoji}</div>' if emoji else ''
    cz = ' caution' if caution else ''
    f  = f'<div class="keyline b">{footer}</div>' if footer else ''
    return pad(f'{e}<h2 class="demo-h b">{heading}</h2>\n'
               f'<div class="anchor b{cz}">{body}</div>\n{extra}{f}')

def comparison(header, llab, lres, rlab, rres, footer=""):
    f = f'<div class="cmp-foot b">{footer}</div>' if footer else ''
    return pad(f'<div class="bridge-tag tech b">Compare</div>\n'
               f'<h2 class="demo-h sm b">{header}</h2>\n<div class="cmp">\n'
               f'  <div class="cmp-col b"><div class="cl">{llab}</div><div class="cr">{lres}</div></div>\n'
               f'  <div class="cmp-col good b"><div class="cl">{rlab}</div><div class="cr">{rres}</div></div>\n'
               f'</div>\n{f}')

def section(num, heading):
    return ('<div class="bg-grid"></div><div class="blob b1"></div><div class="blob b2"></div>'
            f'<div class="secwrap">\n  <div class="secnum b">{num}</div>\n'
            f'  <div class="sech b">{heading}</div>\n  <div class="secrule b"></div>\n</div>')

def question(eyebrow, text, extra=""):
    return ('<div class="bg-grid"></div><div class="ph-stage"><div class="ph-glow"></div>\n'
            f'  <div class="ph-eyebrow b">{eyebrow}</div>\n'
            f'  <div class="ph-q b">{text}</div>\n{extra}</div>')

def steps(pill, heading, sub, items, sheet=None):
    rows = "\n".join(
        f'    <div class="ritem b"><div class="rn">{i+1}</div><div>'
        f'<div class="rt">{t}</div><div class="rd">{d}</div></div></div>'
        for i, (t, d) in enumerate(items))
    s = f'<div><span class="tsnote b">{sheet}</span></div>' if sheet else ''
    return pad(f'<div class="topic-tab b">{pill}</div>\n<h2 class="demo-h sm b">{heading}</h2>\n'
               f'<p class="lead b">{sub}</p>\n<div class="road b">\n{rows}\n</div>\n{s}')

def framework(pill, heading, items):
    p = f'<div class="topic-eyebrow b">{pill}</div>\n' if pill else ''
    rows = "\n".join('    <div class="oc-item b"><div class="oc-check">'
                     '<svg viewBox="0 0 24 24"><path d="M5 12l5 5L20 7"></path></svg></div>'
                     f'<div class="oc-txt">{t}</div></div>' for t in items)
    return pad(f'{p}<h2 class="demo-h sm b">{heading}</h2>\n<div class="oc-list">\n{rows}\n</div>')

def gridcards(heading, items, note="", lead=""):
    cards = "\n".join(f'  <div class="gcard b"><div class="ge">{e}</div>'
                      f'<div class="gh">{h}</div><div class="gt">{t}</div></div>'
                      for e, h, t in items)
    l = f'<p class="lead b">{lead}</p>\n' if lead else ''
    n = f'<div class="cmp-foot b">{note}</div>' if note else ''
    cls = "gcards three" if len(items) == 3 else "gcards"
    return pad(f'<h2 class="demo-h sm b">{heading}</h2>\n{l}<div class="{cls}">\n{cards}\n</div>\n{n}')

def badgood(heading, why, pairs, footer):
    rows = "\n".join(
        f'  <div class="exline bad b"><span class="xm">✗</span><div>{b}</div></div>\n'
        f'  <div class="exline good b"><span class="xm">✓</span><div>{g}</div></div>'
        for b, g in pairs)
    return pad(f'<h2 class="demo-h b">{heading}</h2>\n<div class="anchor b">{why}</div>\n'
               f'<div class="exs">\n{rows}\n</div>\n<div class="keyline b">{footer}</div>')

def brk(heading, minutes):
    return ('<div class="bg-grid"></div><div class="blob b1"></div><div class="blob b2"></div>'
            '<div class="brkslide">\n  <div class="bs-eye">Break</div>\n'
            f'  <div class="bs-h">{heading}</div>\n  <div class="brk-clock">{minutes}:00</div>\n'
            f'  <div class="bs-sub">{minutes} minutes · back on time, please</div>\n</div>')

# the describe-and-draw shape: a robot cat on a unicycle holding a balloon
SHAPE_SVG = """<svg viewBox="0 0 560 470" xmlns="http://www.w3.org/2000/svg">
  <circle class="acc" cx="215" cy="20" r="8"/><line class="acc" x1="215" y1="28" x2="215" y2="58"/>
  <path d="M152 72 L196 72 L170 32 Z"/><path d="M234 72 L278 72 L260 32 Z"/>
  <rect x="148" y="70" width="134" height="104" rx="16"/>
  <line class="acc" x1="172" y1="100" x2="192" y2="120"/><line class="acc" x1="192" y1="100" x2="172" y2="120"/>
  <circle cx="248" cy="110" r="14"/><circle cx="248" cy="113" r="5" fill="currentColor" stroke="none"/>
  <path d="M186 146 L200 136 L214 146 L228 136 L242 146"/>
  <line x1="120" y1="120" x2="146" y2="126"/><line x1="118" y1="136" x2="146" y2="136"/>
  <line x1="310" y1="120" x2="284" y2="126"/><line x1="312" y1="136" x2="284" y2="136"/>
  <line x1="215" y1="174" x2="215" y2="196"/>
  <rect x="160" y="196" width="110" height="96" rx="18"/>
  <rect x="182" y="216" width="66" height="40" rx="6"/>
  <circle cx="196" cy="236" r="4"/><circle cx="215" cy="236" r="4"/><circle cx="234" cy="236" r="4"/>
  <path d="M160 220 L112 250 L98 284"/>
  <path d="M270 214 L330 172 L384 152"/>
  <ellipse class="acc" cx="432" cy="70" rx="38" ry="46"/>
  <path class="acc" d="M424 114 L440 114 L432 126 Z"/>
  <path class="acc" d="M432 126 Q412 146 386 150"/>
  <path d="M270 268 C 322 268 332 226 300 218 C 278 213 276 240 296 246"/>
  <line x1="215" y1="292" x2="215" y2="330"/>
  <circle cx="215" cy="386" r="56"/><circle cx="215" cy="386" r="8"/>
  <line x1="215" y1="330" x2="215" y2="378"/><line x1="215" y1="394" x2="215" y2="442"/>
  <line x1="167" y1="358" x2="263" y2="414"/><line x1="167" y1="414" x2="263" y2="358"/>
  <rect x="152" y="396" width="26" height="10" rx="3"/><rect x="252" y="358" width="26" height="10" rx="3"/>
  <path d="M196 292 L172 396"/><path d="M240 292 L258 360"/>
</svg>"""

def task(code, title, mins, lab, n, items, lead=None, pill="Exercise", note=None):
    """A hands-on slide: up to four steps, a Start timer, and a deep link to lab task #n."""
    rows = "\n".join(
        f'    <div class="ritem b"><div class="rn">{i+1}</div><div>'
        f'<div class="rt">{t}</div><div class="rd">{d}</div></div></div>'
        for i, (t, d) in enumerate(items))
    lead = lead or f"{mins} minutes · in Claude · details in the lab"
    link = (f'<a class="tsnote ex-open" href="{lab}#t{n}" target="_blank" rel="noopener">Open lab task {code} ↗</a>'
            if lab else (f'<span class="tsnote">{note}</span>' if note else ''))
    return pad(f'<div class="topic-tab b">{pill}</div>\n<h2 class="demo-h sm b">{code} · {title}</h2>\n'
               f'<p class="lead b">{lead}</p>\n<div class="road b">\n{rows}\n</div>\n'
               f'<div class="exrow b"><button class="ex-go" onclick="exStart({mins*60})">▶ Start {mins}:00</button>{link}</div>')

def bullets(pill, heading, items, footer="", lead=""):
    p = f'<div class="topic-eyebrow b">{pill}</div>\n' if pill else ''
    l = f'<p class="lead b">{lead}</p>\n' if lead else ''
    rows = "\n".join('    <div class="oc-item b"><div class="oc-check">'
                     '<svg viewBox="0 0 24 24"><path d="M5 12l5 5L20 7"></path></svg></div>'
                     f'<div class="oc-txt">{t}</div></div>' for t in items)
    f = f'<div class="keyline b">{footer}</div>' if footer else ''
    return pad(f'{p}<h2 class="demo-h sm b">{heading}</h2>\n{l}<div class="oc-list">\n{rows}\n</div>\n{f}')

def image_slide(pill, heading, path, alt, credit, footer=""):
    data = base64.b64encode(pathlib.Path(path).read_bytes()).decode()
    f = f'<div class="keyline b">{footer}</div>' if footer else ''
    return pad(f'<div class="bridge-tag tech b">{pill}</div>\n<h2 class="demo-h sm b">{heading}</h2>\n'
               f'<div class="imgwrap b"><img src="data:image/png;base64,{data}" alt="{alt}">'
               f'<div class="imgcredit">{credit}</div></div>\n{f}')

def roadmap(heading, days, now):
    cards = "\n".join(
        f'  <div class="rday b{" now" if i+1==now else ""}"><div class="rk">{k}</div><div class="rh">{t}</div>'
        f'<ul>{"".join("<li>"+x+"</li>" for x in xs)}</ul></div>'
        for i, (k, t, xs) in enumerate(days))
    return pad(f'<h2 class="demo-h sm b">{heading}</h2>\n<div class="rmap">\n{cards}\n</div>')

def movable(html, label="Can move to Day 2"):
    """Mark a slide the instructor may push to the start of Day 2 if Day 1 runs long."""
    return html.replace('<div class="slide-pad', f'<div class="movetag">{label}</div><div class="slide-pad', 1)

def demo(emoji, heading, sub, watch, pill="Live demo"):
    rows = "\n".join(f'  <div class="exline good b"><span class="xm">▸</span><div>{w}</div></div>' for w in watch)
    e = f'<div class="rv-emoji b">{emoji}</div>' if emoji else ''
    return pad(f'<div class="bridge-tag tech b">{pill}</div>\n{e}<h2 class="demo-h sm b">{heading}</h2>\n'
               f'<div class="anchor b">{sub}</div>\n<div class="exs">\n{rows}\n</div>')

def cover(day, t1, t2, sub, date, time="1:00 – 4:00 PM"):
    return ('<div class="cv2-bg"><div class="cv2-r1"></div><div class="cv2-r2"></div><div class="cv2-r3"></div>'
     '<div class="cv2-b1"></div><div class="cv2-wash"></div></div>\n'
     '<div class="bg-grid"></div><div class="cv2-vig"></div>\n<div class="cv2">\n'
     '  <div class="cv2-pill"><span class="dot"></span> CODED × Alshaya · Kuwait</div>\n'
     f'  <div class="cv2-logos"><img src="{LOGO}" alt="CODED"><span class="lx">×</span>'
     '<span style="font-size:19px;font-weight:800;letter-spacing:.15em;color:#fff">ALSHAYA</span></div>\n'
     f'  <h1 class="cv2-title"><span class="cv2-t1">{t1}</span><br><span class="cv2-t2">{t2}</span></h1>\n'
     f'  <p class="cv2-sub">{sub}</p>\n  <div class="cv2-meta">\n'
     f'    <span class="cv2-daybadge">DAY {day}</span>\n'
     '    <span class="cv2-mi"><svg viewBox="0 0 24 24"><rect x="3" y="4.5" width="18" height="17" rx="2.5"/>'
     f'<path d="M16 2.5v4M8 2.5v4M3 10h18"/></svg> {date}</span>\n'
     '    <span class="cv2-mi"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5l3 2"/>'
     f'</svg> {time}</span>\n'
     '    <span class="cv2-mi"><svg viewBox="0 0 24 24"><path d="M21 10.5c0 6.5-9 12.5-9 12.5s-9-6-9-12.5a9 9 0 0118 0z"/>'
     '<circle cx="12" cy="10.5" r="3"/></svg> CODED Campus</span>\n  </div>\n'
     '  <div class="cv2-standby"><span class="pdot"></span> Ali Taqi · Alshaya &amp; Al-Injaz</div>\n'
     '  <div class="cv2-cue">press <kbd>→</kbd> to begin · <kbd>?</kbd> for controls · <kbd>N</kbd> for notes</div>\n</div>')

def endslide(pill, t1, t2, sub, meta):
    return ('<div class="cv2-bg"><div class="cv2-r1"></div><div class="cv2-r3"></div><div class="cv2-wash"></div></div>\n'
     '<div class="bg-grid"></div><div class="cv2-vig"></div>\n<div class="cv2">\n'
     f'  <div class="cv2-pill"><span class="dot"></span> {pill}</div>\n'
     f'  <h1 class="cv2-title" style="margin-top:26px"><span class="cv2-t1">{t1}</span> '
     f'<span class="cv2-t2">{t2}</span></h1>\n'
     f'  <p class="cv2-sub">{sub}</p>\n'
     '  <div class="cv2-meta"><span class="cv2-mi"><svg viewBox="0 0 24 24">'
     '<rect x="3" y="4.5" width="18" height="17" rx="2.5"/><path d="M16 2.5v4M8 2.5v4M3 10h18"/></svg> '
     f'{meta}</span></div>\n</div>')


_CHROME = """
<div id="prail-wrap"><div id="prail"></div></div>
<a class="deck-back" href="__BACKHREF__">‹ __BACKLBL__</a>
<div id="extimer"><span class="ex-lbl">Exercise</span><span class="ex-time" id="ex-time">2:00</span></div>
<div class="nav-dots" id="nav-dots"></div>
<div class="deck-nav">
  <button class="nav-btn" onclick="prev()" aria-label="Previous">‹</button>
  <div class="nav-pos"><span class="cur" id="pos-cur">1</span><span class="tot"> / <span id="pos-tot">0</span></span></div>
  <button class="nav-btn" onclick="next()" aria-label="Next">›</button>
  <div class="nav-divider"></div>
  <button class="nav-btn fs" onclick="toggleFs()" aria-label="Fullscreen">⛶</button>
  <div class="nav-divider"></div>
  <button class="nav-btn brkbtn" onclick="openBreak()" aria-label="Break timer" title="Start a break timer">☕</button>
</div>
<div class="kbd-hint"><kbd>→</kbd> next <kbd>←</kbd> back <kbd>F</kbd> full <kbd>?</kbd> help</div>
<div class="laser" id="laser"></div>
<div class="blankscreen" id="blank"><div class="bk">screen blanked · press B to resume</div></div>
<div class="help-overlay" id="help"><div class="help-card">
  <h3>Presenter &amp; pointer controls</h3>
  <div class="help-row"><div class="keys"><kbd>→</kbd><kbd>Space</kbd><kbd>Pg Dn</kbd></div><div class="what">Next slide</div></div>
  <div class="help-row"><div class="keys"><kbd>←</kbd><kbd>Pg Up</kbd></div><div class="what">Back</div></div>
  <div class="help-row"><div class="keys"><kbd>L</kbd></div><div class="what">Laser pointer (follows the mouse)</div></div>
  <div class="help-row"><div class="keys"><kbd>B</kbd><kbd>.</kbd></div><div class="what">Blank the screen</div></div>
  <div class="help-row"><div class="keys"><kbd>F</kbd></div><div class="what">Fullscreen</div></div>
  <div class="help-row"><div class="keys"><kbd>S</kbd></div><div class="what">Sound on / off (starts off)</div></div>
  <div class="help-row"><div class="keys"><kbd>T</kbd></div><div class="what">Start the exercise timer (task length on an exercise slide, otherwise 2:00)</div></div>
  <div class="help-row"><div class="keys"><kbd>N</kbd></div><div class="what">Speaker notes on / off</div></div>
  <div class="help-row"><div class="keys"><kbd>?</kbd></div><div class="what">This panel</div></div>
  <div class="help-row"><div class="keys"><kbd>Esc</kbd></div><div class="what">Close / resume</div></div>
  <div class="hint">Most USB presenter remotes send Page&nbsp;Up / Page&nbsp;Down, and they already drive this deck.</div>
</div></div>
<div class="break-pick" id="breakPick"><div class="bp-card">
  <div class="bp-h">☕ Start a break</div>
  <div class="bp-sub">Pick a length. The timer counts down and shows everyone the return time.</div>
  <div class="bp-chips">
    <button class="bp-chip" data-min="5">5 min</button>
    <button class="bp-chip" data-min="10">10 min</button>
    <button class="bp-chip" data-min="15">15 min</button>
    <button class="bp-chip" data-min="20">20 min</button>
    <button class="bp-chip" data-min="30">30 min</button>
  </div>
  <div class="bp-custom"><input id="bpCustom" type="number" min="1" max="180" placeholder="custom minutes"><button class="bp-go" id="bpGo">Start →</button></div>
  <button class="bp-cancel" id="bpCancel">Cancel</button>
</div></div>
<div class="break-ov" id="breakOv"><div class="bg-grid"></div><div class="blob b1"></div><div class="blob b2"></div>
  <div class="brk">
    <div class="brk-eyebrow" id="boEye">Break</div>
    <div class="brk-title">Break</div>
    <div class="brk-clock" id="boClock">10:00</div>
    <div class="brk-back" id="boBack">Back at <b>:</b></div>
    <div class="bo-cta"><button class="bo-btn" id="boAdd">+5 min</button><button class="bo-btn end" id="boEnd">End break →</button></div>
  </div>
</div>
<div class="pres-tag" id="prestag"></div>
<div class="notes-ov" id="notesOv"><div class="nk"><span id="notesHead">Speaker notes</span><button id="notesClose" type="button">Close · N</button></div><div id="notesBody"></div></div>
"""

_SCRIPT = r"""
var slides=[].slice.call(document.querySelectorAll('.slide'));
var total=slides.length,idx=0;
document.getElementById('pos-tot').textContent=total;
var TITLES=__LABELS__,SECS={};
for(var _i=0;_i<slides.length;_i++){if(/^sec\d+$/.test(slides[_i].id))SECS[_i]=1;}
var dc=document.getElementById('nav-dots');
for(var i=0;i<total;i++){var d=document.createElement('button');
  d.className='nav-dot'+(i===0?' active':'')+(SECS[i]?' sec':'');
  (function(n){d.onclick=function(){show(n);};})(i);
  var tip=document.createElement('span');tip.className='nav-tip';tip.textContent=(i+1)+'. '+TITLES[i];
  d.appendChild(tip);dc.appendChild(d);}
var dots=[].slice.call(dc.querySelectorAll('.nav-dot'));
function items(s){return [].slice.call(s.querySelectorAll('.b'));}
function show(n){slides[idx].classList.remove('active');if(dots[idx])dots[idx].classList.remove('active');
  idx=(n+total)%total;var s=slides[idx];s.classList.add('active');if(dots[idx])dots[idx].classList.add('active');s.scrollTop=0;
  document.getElementById('pos-cur').textContent=idx+1;
  document.body.classList.toggle('hide-brand', s.id==='cover'||s.id==='end');
  if(brkTimer){clearInterval(brkTimer);brkTimer=null;}
  if(s.id.indexOf('break')===0)startBreakCountdown(s);
  if(s.id==='drawshape')shapeHide();
  /* content shows on arrival, no extra clicks */
  [].slice.call(s.querySelectorAll('.b')).forEach(function(el){el.classList.add('shown');el.classList.add(el.classList.contains('step')?'on':'in');el.classList.remove('next-up');});
  mcReset(s);taskRender();notesRender();
  var pr=document.getElementById('prail');if(pr)pr.style.width=(total>1?(idx/(total-1)*100):0)+'%';
}
function next(){if(idx<total-1)show(idx+1);}
function prev(){if(idx>0)show(idx-1);}
function toggleFs(){if(!document.fullscreenElement){document.documentElement.requestFullscreen().catch(function(){});}else{document.exitFullscreen();}}
var laserEl=document.getElementById('laser');
document.addEventListener('mousemove',function(e){if(document.body.classList.contains('laser-on')&&laserEl){laserEl.style.left=e.clientX+'px';laserEl.style.top=e.clientY+'px';}});
var tagT=null;function flashTag(t){var el=document.getElementById('prestag');if(!el)return;el.textContent=t;el.classList.add('show');if(tagT)clearTimeout(tagT);tagT=setTimeout(function(){el.classList.remove('show');},1700);}
function toggleLaser(){document.body.classList.toggle('laser-on');flashTag(document.body.classList.contains('laser-on')?'Laser ON':'Laser off');}
function toggleBlank(){var b=document.getElementById('blank');if(b)b.classList.toggle('on');}
function toggleHelp(){var h=document.getElementById('help');if(h)h.classList.toggle('on');}
function closeOverlays(){var h=document.getElementById('help');if(h)h.classList.remove('on');var b=document.getElementById('blank');if(b)b.classList.remove('on');document.body.classList.remove('laser-on');closeBreakPick();exHide();}
(function(){var h=document.getElementById('help');if(h)h.addEventListener('click',closeOverlays);var b=document.getElementById('blank');if(b)b.addEventListener('click',function(){toggleBlank();});})();
document.addEventListener('keydown',function(e){
  if(e.target.tagName==='INPUT')return;
  if(e.key==='s'||e.key==='S'){toggleSound();e.preventDefault();return;}
  if(e.key==='t'||e.key==='T'){var _em=slides[idx].dataset.exmin;exStart(_em?+_em*60:120);e.preventDefault();return;}
  if(e.key==='n'||e.key==='N'){toggleNotes();e.preventDefault();return;}
  if(e.key==='l'||e.key==='L'){toggleLaser();e.preventDefault();return;}
  if(e.key==='b'||e.key==='B'||e.key==='.'){toggleBlank();e.preventDefault();return;}
  if(e.key==='?'||(e.shiftKey&&e.key==='/')){toggleHelp();e.preventDefault();return;}
  if(e.key==='Escape'){closeOverlays();e.preventDefault();return;}
  if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown'){next();e.preventDefault();}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){prev();e.preventDefault();}
  else if(e.key==='Home'){show(0);e.preventDefault();}
  else if(e.key==='End'){show(total-1);e.preventDefault();}
  else if(e.key==='f'||e.key==='F'){toggleFs();e.preventDefault();}
});
slides.forEach(function(s){s.addEventListener('click',function(e){
  if(e.target.closest('button,input,a,.mc-opt,.taskcap,.shapebox'))return;next();});});
/* ===== MC test-yourself ===== */
function mcReset(s){[].slice.call(s.querySelectorAll('.mc-opts')).forEach(function(o){o.classList.remove('done');
  [].slice.call(o.querySelectorAll('.mc-opt')).forEach(function(b){b.classList.remove('correct','wrong');});});
  [].slice.call(s.querySelectorAll('.mc-fb')).forEach(function(f){f.classList.remove('show');f.innerHTML='';});}
document.addEventListener('click',function(e){var opt=e.target.closest('.mc-opt');if(!opt)return;
  var box=opt.closest('.mc-opts');if(!box||box.classList.contains('done'))return;e.stopPropagation();
  box.classList.add('done');
  var correctBtn=box.querySelector('.mc-opt[data-k="1"]');
  if(opt.dataset.k==='1')opt.classList.add('correct');else{opt.classList.add('wrong');if(correctBtn)correctBtn.classList.add('correct');}sfx(opt.dataset.k==='1'?'correct':'wrong');
  var fb=box.parentNode.querySelector('.mc-fb');
  if(fb){fb.innerHTML='<div class="fbh">'+(opt.dataset.k==='1'?'Correct':'Not quite')+'</div><div class="fbt">'+(opt.dataset.fb||'')+'</div>';fb.classList.add('show');}
});
/* ===== live task capture (slide 3 -> echoed on slide 14) ===== */
var TASKS=[];
function esc(t){return t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function taskRender(){
  var html=TASKS.map(function(t){return '<span class="taskchip">'+esc(t)+'</span>';}).join('');
  ['taskList','taskEcho'].forEach(function(id){var el=document.getElementById(id);if(el)el.innerHTML=html;});
  ['taskEmpty','taskEmpty2'].forEach(function(id){var el=document.getElementById(id);if(el)el.style.display=TASKS.length?'none':'block';});
  var c=document.getElementById('taskClear');if(c)c.style.display=TASKS.length?'inline-block':'none';
}
function taskAdd(){var i=document.getElementById('taskInput');if(!i)return;
  var v=(i.value||'').trim();if(!v)return;TASKS.push(v);i.value='';taskRender();i.focus();}
function taskClear(){TASKS=[];taskRender();}
(function(){
  var b=document.getElementById('taskAdd');if(b)b.addEventListener('click',function(e){e.stopPropagation();taskAdd();});
  var c=document.getElementById('taskClear');if(c)c.addEventListener('click',function(e){e.stopPropagation();taskClear();});
  var i=document.getElementById('taskInput');
  if(i){i.addEventListener('click',function(e){e.stopPropagation();});
        i.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();e.stopPropagation();taskAdd();}});}
})();
/* ===== describe-and-draw shape reveal ===== */
function shapeToggle(){var w=document.getElementById('shapeWrap');if(!w)return;
  w.classList.toggle('on');
  var b=document.getElementById('shapeBtn');
  if(b)b.textContent=w.classList.contains('on')?'Hide the shape':'Show the shape';}
function shapeHide(){var w=document.getElementById('shapeWrap');if(w)w.classList.remove('on');
  var b=document.getElementById('shapeBtn');if(b)b.textContent='Show the shape';}
(function(){var b=document.getElementById('shapeBtn');
  if(b)b.addEventListener('click',function(e){e.stopPropagation();shapeToggle();});})();
/* ===== sound (default off), exercise timer, break countdown ===== */
var SND={on:false,ctx:null};
function sndCtx(){if(!SND.ctx){try{SND.ctx=new (window.AudioContext||window.webkitAudioContext)();}catch(e){SND.ctx=null;}}return SND.ctx;}
function tone(freq,start,dur,type,vol){var c=sndCtx();if(!c)return;try{var o=c.createOscillator(),g=c.createGain();o.type=type||'sine';o.frequency.value=freq;o.connect(g);g.connect(c.destination);var t=c.currentTime+start;g.gain.setValueAtTime(0.0001,t);g.gain.linearRampToValueAtTime(vol||0.2,t+0.012);g.gain.exponentialRampToValueAtTime(0.0001,t+dur);o.start(t);o.stop(t+dur+0.03);}catch(e){}}
function sfx(name){if(!SND.on)return;var c=sndCtx();if(!c)return;if(c.state==='suspended'){try{c.resume();}catch(e){}}
  if(name==='correct'){tone(660,0,.12,'sine',.18);tone(990,.09,.16,'sine',.15);}
  else if(name==='wrong'){tone(170,0,.2,'sawtooth',.13);}
  else if(name==='times-up'){tone(880,0,.14,'square',.18);tone(880,.2,.14,'square',.18);tone(620,.4,.32,'square',.18);}}
function toggleSound(){SND.on=!SND.on;if(SND.on){var c=sndCtx();if(c&&c.state==='suspended'){try{c.resume();}catch(e){}}sfx('correct');}flashTag(SND.on?'Sound ON':'Sound OFF');}
var exTimer=null,exLeft=0;
function exRender(){var t=document.getElementById('ex-time');if(!t)return;var m=Math.floor(exLeft/60),s=exLeft%60;t.textContent=m+':'+(s<10?'0':'')+s;}
function exStart(sec){if(exTimer)clearInterval(exTimer);exLeft=sec;var box=document.getElementById('extimer');if(box){box.classList.add('show');box.classList.remove('warn');}var t=document.getElementById('ex-time');if(t)t.classList.remove('warn');exRender();
  exTimer=setInterval(function(){exLeft--;exRender();if(exLeft<=10){if(box)box.classList.add('warn');if(t)t.classList.add('warn');}if(exLeft<=0){clearInterval(exTimer);exTimer=null;sfx('times-up');setTimeout(function(){if(box)box.classList.remove('show','warn');},2600);}},1000);}
function exHide(){if(exTimer){clearInterval(exTimer);exTimer=null;}var box=document.getElementById('extimer');if(box)box.classList.remove('show','warn');}
var brkTimer=null;
function startBreakCountdown(s){if(brkTimer){clearInterval(brkTimer);brkTimer=null;}var clock=s.querySelector('.brk-clock');if(!clock)return;var total=(+(s.dataset.min||10))*60;
  function r(){var m=Math.floor(total/60),sec=total%60;clock.textContent=m+':'+(sec<10?'0':'')+sec;}r();
  brkTimer=setInterval(function(){total--;if(total<=0){total=0;r();clearInterval(brkTimer);brkTimer=null;}else r();},1000);}
/* ===== speaker notes ===== */
var NOTES_ON=false,TICKS={};
function notesRender(){var b=document.getElementById('notesBody');if(!b)return;var n=slides[idx].querySelector('.snotes');b.innerHTML=n?n.innerHTML:'<p>No notes for this slide.</p>';
  var h=document.getElementById('notesHead');if(h)h.textContent='Checklist \u00b7 slide '+(idx+1)+' of '+total;
  var done=TICKS[idx]=TICKS[idx]||{};[].slice.call(b.querySelectorAll('ul li')).forEach(function(li,k){if(done[k])li.classList.add('done');
    li.onclick=function(e){if(e.target.closest('a'))return;done[k]=!done[k];li.classList.toggle('done',!!done[k]);};});
  [].slice.call(b.querySelectorAll('.nb-copy')).forEach(function(el){el.onclick=function(){var t=el.textContent;var ok=function(){el.classList.add('copied');setTimeout(function(){el.classList.remove('copied');},1600);};
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(ok,function(){});}else{var ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok();}catch(e){}document.body.removeChild(ta);}};});}
(function(){var c=document.getElementById('notesClose');if(c)c.onclick=function(e){e.stopPropagation();toggleNotes();};
  var o=document.getElementById('notesOv');if(o)o.addEventListener('click',function(e){e.stopPropagation();});
  [].slice.call(document.querySelectorAll('.nb-ico')).forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();if(!NOTES_ON)toggleNotes();else notesRender();});});})();
function toggleNotes(){NOTES_ON=!NOTES_ON;var o=document.getElementById('notesOv');if(o)o.classList.toggle('on',NOTES_ON);notesRender();}
taskRender();(function(){var m=(location.hash||'').match(/^#s(\d+)$/);show(m?Math.min(total-1,Math.max(0,+m[1]-1)):0);})();
/* ===== on-demand BREAK timer ===== */
var boTimer=null,boLeft=0;
function _pad2(n){return (n<10?'0':'')+n;}
function _boFmt(s){return Math.floor(s/60)+':'+_pad2(s%60);}
function boRender(){var cl=document.getElementById('boClock');if(cl){cl.textContent=_boFmt(Math.max(0,boLeft));cl.classList.toggle('over',boLeft<=0);}var end=new Date(Date.now()+Math.max(0,boLeft)*1000);var bk=document.getElementById('boBack');if(bk)bk.innerHTML=(boLeft<=0?'Time is up · ':'Back at ')+'<b>'+_pad2(end.getHours())+':'+_pad2(end.getMinutes())+'</b>';}
function _boTick(){boLeft--;if(boLeft<=0){boLeft=0;boRender();var eye=document.getElementById('boEye');if(eye)eye.textContent='Break is over';if(boTimer){clearInterval(boTimer);boTimer=null;}return;}boRender();}
function _boRun(){if(boTimer)clearInterval(boTimer);boTimer=setInterval(_boTick,1000);}
function openBreak(){var p=document.getElementById('breakPick');if(p)p.classList.add('on');var c=document.getElementById('bpCustom');if(c)c.value='';}
function closeBreakPick(){var p=document.getElementById('breakPick');if(p)p.classList.remove('on');}
function startBreak(min){min=Math.round(min);if(!min||min<1)return;if(min>180)min=180;closeBreakPick();boLeft=min*60;var eye=document.getElementById('boEye');if(eye)eye.textContent=min+(min===1?' minute':' minutes');boRender();var o=document.getElementById('breakOv');if(o)o.classList.add('on');_boRun();}
function addBreak(){boLeft=Math.max(0,boLeft)+300;var eye=document.getElementById('boEye');if(eye)eye.textContent='Break extended';boRender();_boRun();}
function endBreak(){if(boTimer){clearInterval(boTimer);boTimer=null;}var o=document.getElementById('breakOv');if(o)o.classList.remove('on');}
(function(){
  [].slice.call(document.querySelectorAll('.bp-chip')).forEach(function(b){b.onclick=function(){startBreak(+b.dataset.min);};});
  var go=document.getElementById('bpGo');if(go)go.onclick=function(){startBreak(+(document.getElementById('bpCustom').value));};
  var cx=document.getElementById('bpCancel');if(cx)cx.onclick=closeBreakPick;
  var bc=document.getElementById('bpCustom');if(bc)bc.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();startBreak(+bc.value);}});
  var ad=document.getElementById('boAdd');if(ad)ad.onclick=addBreak;
  var en=document.getElementById('boEnd');if(en)en.onclick=endBreak;
  var pk=document.getElementById('breakPick');if(pk)pk.addEventListener('click',function(e){if(e.target===pk)closeBreakPick();});
})();
"""

FAVICON = ("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2032%2032%22"
           "%3E%3Crect%20width%3D%2232%22%20height%3D%2232%22%20rx%3D%227%22%20fill%3D%22%230A0507%22%2F%3E%3Ccircle%20cx%3D"
           "%2216%22%20cy%3D%2216%22%20r%3D%227%22%20fill%3D%22%23C8324A%22%2F%3E%3C%2Fsvg%3E")



NB_ICON = ('<button class="nb-ico" type="button" title="Speaker notes (N)" aria-label="Speaker notes">'
           '<svg viewBox="0 0 24 24"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v18M12 8h4M12 12h4"/></svg></button>')
_FILE = re.compile(r"\.(pdf|xlsx|png|zip|docx|pptx)(#.*)?$")

def _inline(t):
    t = _html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    def link(m):
        label, href = m.group(1), m.group(2)
        if _FILE.search(href):
            return f'<a class="nb-dl" href="{href}" download>⬇ {label}</a>'
        return f'<a href="{href}" target="_blank" rel="noopener">{label} ↗</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)

def check_notes(sid, text):
    """Notes are a checklist: every line is '## heading' or '- bullet' of at most 7 words (copy blocks excepted)."""
    fence = False
    for ln in text.split("\n"):
        st = ln.strip()
        if st.startswith("```"): fence = not fence; continue
        if fence or not st or st.startswith("## "): continue
        assert st.startswith("- "), f"{sid}: notes line is not a bullet: {st[:60]!r}"
        plain = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", st[2:]).replace("**", "").replace("`", "")
        n = len(plain.split())
        assert n <= 7, f"{sid}: bullet has {n} words (max 7): {plain!r}"

def md(text):
    """Small markdown for speaker notes: ## heading, 1. steps, - bullets, ``` copy blocks ```, **bold**, `code`, [links](url)."""
    out, para, lst, lines = [], [], None, text.split("\n")
    def flush():
        nonlocal para, lst
        if para: out.append("<p>" + " ".join(_inline(x) for x in para) + "</p>"); para = []
        if lst:
            start = f' start="{lst[2]}"' if lst[0] == "ol" and lst[2] != 1 else ""
            out.append(f"<{lst[0]}{start}>" + "".join(f"<li>{_inline(x)}</li>" for x in lst[1]) + f"</{lst[0]}>"); lst = None
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            flush(); j = i + 1; buf = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                buf.append(lines[j]); j += 1
            out.append('<div class="nb-copy">' + _html.escape("\n".join(buf), quote=False) + "</div>"); i = j + 1; continue
        if not ln.strip(): flush()
        elif ln.startswith("## "): flush(); out.append(f"<h4>{_inline(ln[3:])}</h4>")
        elif re.match(r"\d+\. ", ln):
            if para: flush()
            if not lst or lst[0] != "ol": flush(); lst = ("ol", [], int(ln.split(".")[0]))
            lst[1].append(re.sub(r"^\d+\. ", "", ln))
        elif ln.startswith("- "):
            if para: flush()
            if not lst or lst[0] != "ul": flush(); lst = ("ul", [], 1)
            lst[1].append(ln[2:])
        else:
            if lst: flush()
            para.append(ln)
        i += 1
    flush()
    return "".join(out)

def build(slides, out, title, back_href, back_label, demos=None):
    """slides: list of (sid, label, html, attrs[, notes]). Writes site/<out>."""
    global S
    S = slides
    norm = []
    for item in slides:
        sid, label, body, attrs = item[:4]
        notes = item[4] if len(item) > 4 else ""
        demo = (demos or {}).get(sid)
        if demo:
            notes = (notes + "\n\n" if notes else "") + "## Live demo\n" + demo.strip("\n")
        if notes:
            check_notes(sid, notes)
            body += '\n<div class="snotes">' + md(notes) + '</div>' + NB_ICON
        norm.append((sid, label, body, attrs))
    slides_html = [f'<div class="{"slide active" if i==0 else "slide"}" id="{sid}"{attrs}>\n{body}\n</div>'
                   for i, (sid, _, body, attrs) in enumerate(norm)]
    SLIDES = "\n\n".join(slides_html)
    LABELS = json.dumps([lbl for _, lbl, _, _ in norm])
    CHROME = _CHROME.replace("__BACKHREF__", back_href).replace("__BACKLBL__", back_label)
    SCRIPT = _SCRIPT.replace("__LABELS__", LABELS)
    TITLE = title
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800;900&family=Space+Mono:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}
{CSS_BREAK}
{CSS_ADD}</style>
</head>
<body>

{SLIDES}

{CHROME}
<script>{SCRIPT}</script>
</body>
</html>
"""
    page = (page.replace("/* ===== professional cover (CODED × KIBS, ref-matched) ===== */",
                         "/* ===== professional cover (CODED × Alshaya, ref-matched) ===== */")
                .replace("/* ===== cover BG v2: crimson-dominant (KIBS) + CODED blue accent ===== */",
                         "/* ===== cover BG v2: crimson-dominant + CODED blue accent ===== */"))
    (SITE / out).write_text(page)
    print("wrote", out, len(page), "bytes,", len(norm), "slides")
    return len(norm)
