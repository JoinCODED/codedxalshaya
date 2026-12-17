# -*- coding: utf-8 -*-
"""Shared trainee-lab kit for the Alshaya day labs (rail + task runner + notes in localStorage).

One task runner for all three days. A task is a dict; every key is optional except
app / title / scenario / expect:
  files      [{label, href, note}]           downloadable sample files
  dataset    {label, href, note, head, rows, more}   preview of a workbook sheet
  launches   [{label, href, note}]           big buttons (Open Claude, etc.)
  roles      [{role, text, weak?, blocks?, files?, prompt?}]  one tab per job role or option;
                                            blocks = [{label, text}] visible tap-to-copy (source text, test cases)
  widget     str                             raw HTML block (e.g. the scenario picker)
  builder    True                            Goal / Context / Source / Expectations builder
  steps      [str]
  goal       str                             what the prompt must achieve
  prompt     str                             suggested prompt, hidden behind "Reveal"
  starters   [str]                           tap-to-copy prompt menu
  promptSteps[{label, goal?, prompt?, findings?}]
  findings   [{label, hint}]
  stretch, challenge  str
Deep link: page.html#t3 opens task 3.
"""
import json, pathlib, os

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
_DEFAULT_WB = (pathlib.Path.home() / ".claude/plugins/cache/coded-local/coded-workshop-builder/0.4.0"
               "/skills/coded-workshop-builder/references/workshop-builder-templates")
WB    = pathlib.Path(os.environ.get("CODED_WB_TEMPLATES", _DEFAULT_WB))
LOGOF = WB / "assets/coded-logo.txt"
if not LOGOF.exists():
    raise SystemExit(f"missing {LOGOF}\nSet CODED_WB_TEMPLATES to the plugin's workshop-builder-templates folder.")
LOGO  = LOGOF.read_text().strip()
CLAUDE = "https://claude.ai/new"

def gcse_builder():
    """Goal / Context / Source / Expectations builder: four fields -> one prompt to copy."""
    return """<div class="lw-fields">
<label for="lwG">Goal · what response do you want?</label><input id="lwG" placeholder="e.g. A one-page summary of the attached report">
<label for="lwC">Context · why, and who is involved?</label><input id="lwC" placeholder="e.g. I brief the operations director on Sunday">
<label for="lwS">Source · which file, text or sample?</label><input id="lwS" placeholder="e.g. Use the attached PDF only">
<label for="lwE">Expectations · format, length, tone, file type</label><input id="lwE" placeholder="e.g. 5 bullet points, plain English, under 150 words">
<div class="lw-row"><button class="lw-btn" id="lwBuild" type="button">Assemble</button><button class="lw-btn ghost" id="lwCopy" type="button">Copy</button>
<a class="lw-test" href="https://claude.ai/new" target="_blank" rel="noopener">Test in Claude ↗</a><span class="lw-hint" id="lwCopyHint"></span></div>
<textarea class="lw-out" id="lwOut" placeholder="Your assembled prompt appears here. Edit it freely."></textarea></div>"""

CSS = """
:root{
  --base:#0A0507; --base2:#070406; --surf:#150A0D; --surf2:#1C0E12;
  --card:#130A0C; --card-2:#190E11; --raise:#241019; --panel:#120A0C;
  --maroon:#5D181A; --mid:#8B1E2A; --crimson:#C8324A; --rose:#E0566E; --rose-lt:#EC8B9C;
  --gold:#E9C46A; --gold-lt:#F5DFA8;
  --ink:#F5F0F1; --ink-dim:#AEA2A5; --ink-faint:#76696C;
  --w:#fff; --w8:rgba(255,255,255,.82); --w7:rgba(255,255,255,.7); --w6:rgba(255,255,255,.58);
  --w5:rgba(255,255,255,.46); --w4:rgba(255,255,255,.34); --w3:rgba(255,255,255,.3);
  --w2:rgba(255,255,255,.16); --w1:rgba(255,255,255,.09); --w06:rgba(255,255,255,.06);
  --line:rgba(255,255,255,.08); --line-2:rgba(255,255,255,.14);
  --green:#3DC873; --green-lt:#8FE6AE; --green-bg:rgba(61,200,115,.12); --green-bd:rgba(61,200,115,.4);
  --amber:#E9C46A; --ac-cyan:#6FCFE4;
  --f:'Manrope',system-ui,sans-serif; --mf:'Manrope',system-ui,sans-serif;
  --mono:'Space Mono',ui-monospace,monospace;
}
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}
body{background:radial-gradient(1100px 640px at 85% -8%,rgba(200,50,74,.12),transparent 60%),var(--base);
  color:var(--ink);font-family:var(--f);-webkit-font-smoothing:antialiased;line-height:1.5;
  overflow-x:hidden;display:flex;min-height:100vh}
a{color:inherit;text-decoration:none}
a:focus-visible,button:focus-visible{outline:2px solid var(--rose);outline-offset:3px;border-radius:4px}

/* left rail */
#rail{width:290px;flex:none;border-right:1px solid var(--line);background:var(--base2);
  display:flex;flex-direction:column;height:100vh;position:sticky;top:0}
.rail-brand{padding:20px 22px;border-bottom:1px solid var(--line);display:flex;align-items:center;gap:11px}
.rail-brand .coded-logo{height:16px}
.rail-brand .x{color:var(--ink-faint);font-size:11px}
.rail-brand .partner{font-size:12px;font-weight:800;letter-spacing:.14em;color:var(--ink)}
.day-chip{margin:16px 22px 0;display:inline-flex;align-self:flex-start;font-family:var(--mono);font-size:11px;font-weight:700;
  letter-spacing:.12em;text-transform:uppercase;color:var(--rose-lt);background:rgba(200,50,74,.1);
  border:1px solid rgba(200,50,74,.3);border-radius:999px;padding:6px 12px}
.prog-wrap{margin:16px 22px 6px}
.prog-bar{height:6px;border-radius:3px;background:var(--w06);overflow:hidden}
.prog-fill{height:100%;width:0;background:linear-gradient(90deg,var(--rose),var(--crimson));transition:width .3s}
.prog-label{font-family:var(--mono);font-size:11px;color:var(--ink-faint);margin-top:7px}
#navList{flex:1;overflow-y:auto;padding:12px}
.nav-item{display:flex;align-items:center;gap:11px;padding:11px 12px;border-radius:10px;cursor:pointer;transition:background .15s;margin-bottom:3px}
.nav-item:hover{background:var(--w06)}
.nav-item.active{background:rgba(200,50,74,.12);border:1px solid rgba(200,50,74,.25)}
.nav-item .ni-n{flex:none;width:24px;height:24px;border-radius:7px;background:var(--w06);border:1px solid var(--w1);
  font-family:var(--mono);font-size:11px;font-weight:700;color:var(--rose-lt);display:flex;align-items:center;justify-content:center}
.nav-item.done .ni-n{background:var(--green-bg);border-color:var(--green-bd);color:var(--green-lt)}
.nav-item .ni-t{font-size:13px;font-weight:600;color:var(--ink);line-height:1.3}
.rail-foot{padding:14px 18px;border-top:1px solid var(--line);display:flex;gap:10px}
.rail-foot button{flex:1;font-family:var(--mono);font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;
  padding:9px;border-radius:8px;border:1px solid var(--w1);background:var(--w06);color:var(--ink-dim);cursor:pointer}
.rail-foot button:hover{color:var(--ink)}
@media(max-width:820px){#rail{position:fixed;left:-300px;z-index:50;transition:left .2s}#rail.open{left:0}}

/* main */
#main{flex:1;min-width:0;display:flex;flex-direction:column}
#mtop{position:sticky;top:0;z-index:20;background:rgba(10,5,7,.9);backdrop-filter:blur(16px);
  border-bottom:1px solid var(--line);padding:14px 28px;display:flex;align-items:center;gap:14px}
#mtop .back{display:inline-flex;align-items:center;gap:7px;font-size:13px;font-weight:700;color:var(--ink-dim);
  background:var(--w06);border:1px solid var(--w1);border-radius:8px;padding:7px 11px}
#mtop .back:hover{color:var(--ink)}
#mtop .ham{display:none}
@media(max-width:820px){#mtop .ham{display:inline-flex;background:var(--w06);border:1px solid var(--w1);border-radius:8px;padding:8px;cursor:pointer;color:var(--ink)}}
#mtop .crumb{font-family:var(--mono);font-size:12px;color:var(--ink-faint);flex:1}
#mtop .mnav{display:flex;gap:8px}
#mtop .mnav button{width:34px;height:34px;border-radius:8px;border:1px solid var(--w1);background:var(--w06);color:var(--ink-dim);cursor:pointer}
#mtop .mnav button:hover{color:var(--ink)}

#view{max-width:820px;margin:0 auto;padding:38px 28px 90px;width:100%}
.task-tag{display:inline-flex;align-items:center;gap:8px;font-family:var(--mono);font-size:11px;font-weight:700;
  letter-spacing:.1em;text-transform:uppercase;color:var(--rose-lt);margin-bottom:14px}
.task-tag .app{background:rgba(200,50,74,.14);border:1px solid rgba(200,50,74,.3);border-radius:6px;padding:3px 8px}
h1.task-h{font-size:26px;font-weight:800;letter-spacing:-.3px;margin-bottom:12px}
.scn{font-size:15px;line-height:1.65;color:var(--ink-dim);margin-bottom:24px}

.step-card{background:linear-gradient(180deg,var(--surf2),var(--surf));border:1px solid var(--w1);border-radius:14px;padding:22px 24px;margin-bottom:18px}
.step-card .sc-k{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--rose-lt);margin-bottom:12px}
.step-card ol{margin:0;padding-left:20px}
.step-card li{font-size:14.5px;color:var(--ink);line-height:1.55;margin-bottom:8px}
.prompt{font-family:var(--mono);font-size:13px;color:var(--ink);background:rgba(0,0,0,.28);border:1px solid var(--w1);
  border-radius:9px;padding:14px 16px;padding-right:74px;line-height:1.55;margin:14px 0;position:relative;cursor:pointer;transition:border-color .15s}
.prompt:hover{border-color:rgba(200,50,74,.4)}
.prompt .copy-tag{position:absolute;top:8px;right:10px;font-size:10px;color:var(--ink-faint);font-family:var(--mono)}
.prompt.copied{border-color:var(--green-bd)}
.prompt.copied .copy-tag{color:var(--green-lt)}

.expect{background:rgba(233,196,106,.06);border:1px solid rgba(233,196,106,.28);border-radius:12px;padding:18px 20px;margin-bottom:18px}
.expect .ex-k{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--amber);margin-bottom:8px}
.expect p{font-size:14px;color:var(--ink);line-height:1.55}

.capture{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px}
.capture label{display:block;font-size:13px;font-weight:700;color:var(--ink);margin-bottom:10px}
.capture textarea{width:100%;min-height:90px;background:var(--base);border:1px solid var(--w1);border-radius:9px;
  padding:12px 14px;color:var(--ink);font-family:var(--f);font-size:14px;line-height:1.5;resize:vertical}
.capture textarea:focus{outline:none;border-color:rgba(200,50,74,.5)}
.capture .cap-row{display:flex;align-items:center;gap:12px;margin-top:12px}
.cap-btn{padding:10px 18px;border-radius:9px;border:none;font-weight:700;font-size:13.5px;cursor:pointer;color:#fff;
  background:linear-gradient(135deg,var(--crimson),var(--maroon));box-shadow:0 6px 20px rgba(200,50,74,.3)}
.cap-btn:hover{transform:translateY(-1px)}
.cap-done{font-family:var(--mono);font-size:12px;color:var(--green-lt);display:none;align-items:center;gap:7px}
.cap-done.on{display:inline-flex}

.task-foot{display:flex;justify-content:space-between;margin-top:30px;gap:12px}
.tf-btn{padding:12px 20px;border-radius:10px;border:1px solid var(--w1);background:var(--w06);color:var(--ink);font-weight:700;font-size:14px;cursor:pointer}
.tf-btn.next{background:linear-gradient(135deg,var(--crimson),var(--maroon));border:none;color:#fff}
.tf-btn:disabled{opacity:.4;cursor:not-allowed}

/* widgets */
.lw-tabs{display:flex;gap:9px;flex-wrap:wrap;margin-bottom:14px}
.lw-tab{padding:8px 14px;border-radius:9px;font-size:12.5px;font-weight:700;cursor:pointer;
  border:1px solid var(--w1);background:var(--w06);color:var(--ink-dim);transition:.15s}
.lw-tab.on{border-color:rgba(200,50,74,.5);color:var(--ink);background:rgba(200,50,74,.13)}
.lw-job{font-size:13.5px;color:var(--ink);line-height:1.55;margin-bottom:14px}
.lw-job b{color:var(--rose-lt)}
.lw-doc{background:rgba(0,0,0,.3);border:1px solid var(--w1);border-radius:10px;padding:12px 15px;max-height:300px;overflow:auto;margin-bottom:16px}
.lw-pre{font-family:var(--mono);font-size:11px;line-height:1.55;color:var(--ink-dim);white-space:pre-wrap;margin:0}
.lw-fields{display:flex;flex-direction:column;gap:9px}
.lw-fields input{width:100%;background:var(--base);border:1px solid var(--w1);border-radius:9px;
  padding:11px 14px;color:var(--ink);font-family:var(--f);font-size:13.5px}
.lw-fields input:focus{outline:none;border-color:rgba(200,50,74,.5)}
.lw-row{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-top:4px}
.lw-btn{padding:9px 16px;border-radius:9px;border:none;font-weight:700;font-size:13px;cursor:pointer;color:#fff;
  background:linear-gradient(135deg,var(--crimson),var(--maroon))}
.lw-btn.ghost{background:var(--w06);border:1px solid var(--w1);color:var(--ink-dim)}
.lw-btn:hover{transform:translateY(-1px)}
.lw-hint{font-family:var(--mono);font-size:11px;color:var(--green-lt)}
.lw-out{width:100%;min-height:78px;margin-top:10px;background:rgba(0,0,0,.28);border:1px solid var(--w1);
  border-radius:9px;padding:12px 14px;color:var(--ink);font-family:var(--mono);font-size:12px;line-height:1.55;resize:vertical}
.lw-out:focus{outline:none;border-color:rgba(200,50,74,.5)}
.lw-test{display:inline-flex;align-items:center;gap:7px;font-size:13px;font-weight:700;color:var(--ink);
  background:var(--w06);border:1px solid var(--w1);border-radius:9px;padding:9px 15px}
.lw-test:hover{border-color:rgba(200,50,74,.45)}
.lw-starters{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.lw-starters .prompt{margin:0}
@media(max-width:640px){.lw-starters{grid-template-columns:1fr}}
.lw-briefs{margin-bottom:12px}
.lw-briefs .lw-pre{background:rgba(0,0,0,.3);border:1px solid var(--w1);border-radius:10px;padding:14px 16px;
  max-height:300px;overflow:auto;cursor:pointer;transition:border-color .15s;position:relative}
.lw-briefs .lw-pre:hover{border-color:rgba(200,50,74,.4)}
.lw-briefs .lw-pre.copied{border-color:var(--green-bd)}


/* ===== Day 2 additions: dataset, findings, goal, reveal, launch ===== */
.dataset{background:var(--card);border:1px solid var(--line-2);border-radius:14px;padding:18px 20px;margin-bottom:18px}
.dataset .ds-k{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--rose-lt);margin-bottom:6px}
.dataset .ds-note{font-size:13.5px;color:var(--ink-dim);line-height:1.55;margin-bottom:12px}
.dl{display:inline-flex;align-items:center;gap:10px;padding:11px 16px;border-radius:10px;
  border:1px solid rgba(61,200,115,.3);background:rgba(61,200,115,.07);color:var(--ink);font-size:13.5px;font-weight:700}
.dl:hover{border-color:rgba(61,200,115,.6)}
.dl .ic{width:26px;height:26px;border-radius:7px;background:rgba(61,200,115,.16);display:flex;align-items:center;justify-content:center;font-size:13px}
.dl small{display:block;font-weight:600;font-size:11px;color:var(--ink-faint);margin-top:1px}
.ds-table-wrap{margin-top:14px;overflow-x:auto;border:1px solid var(--w1);border-radius:10px}
table.ds-table{border-collapse:collapse;width:100%;font-family:var(--mono);font-size:11.5px}
table.ds-table th{background:var(--surf2);color:var(--ink);text-align:left;padding:8px 10px;border-bottom:1px solid var(--w1);white-space:nowrap;font-weight:700}
table.ds-table td{padding:7px 10px;border-bottom:1px solid rgba(255,255,255,.05);color:var(--ink-dim);white-space:nowrap}
table.ds-table tr:last-child td{border-bottom:none}
.ds-more{font-family:var(--mono);font-size:11px;color:var(--ink-faint);padding:8px 10px}
.recap-card{background:var(--card);border:1px solid var(--line-2);border-radius:14px;padding:18px 20px;margin-bottom:18px}
.recap-pre{margin-top:10px;background:var(--surf);border:1px solid var(--w1);border-radius:10px;padding:14px 16px;
  font-family:var(--mono);font-size:11.5px;line-height:1.6;color:var(--ink-dim);white-space:pre-wrap;margin-bottom:0}
.launch-btn{display:flex;align-items:center;justify-content:space-between;gap:14px;margin-bottom:18px;padding:18px 22px;
  border-radius:14px;color:#fff;background:linear-gradient(135deg,var(--crimson),var(--maroon));
  box-shadow:0 8px 26px rgba(200,50,74,.3);transition:transform .16s}
.launch-btn:hover{transform:translateY(-1px)}
.launch-btn b{font-size:15.5px;display:block}
.launch-btn span.sub{font-size:13px;color:rgba(255,255,255,.82);display:block;margin-top:3px}
.launch-btn .ar{font-size:22px;flex:none}
.pstep{background:linear-gradient(180deg,var(--surf2),var(--surf));border:1px solid var(--w1);border-radius:14px;padding:18px 20px;margin-bottom:14px}
.pstep-h{display:flex;align-items:center;gap:11px;font-size:14.5px;font-weight:800;color:var(--ink);margin-bottom:12px}
.pstep-n{flex:none;width:26px;height:26px;border-radius:8px;background:rgba(200,50,74,.14);border:1px solid rgba(200,50,74,.35);
  display:flex;align-items:center;justify-content:center;font-family:var(--mono);font-size:12px;font-weight:700;color:var(--rose-lt)}
.findings{margin-top:12px;display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media(max-width:620px){.findings{grid-template-columns:1fr}}
.find{display:flex;flex-direction:column;gap:5px}
.find span{font-size:12px;font-weight:700;color:var(--ink-dim)}
.find-in{background:var(--base);border:1px solid var(--w1);border-radius:8px;padding:9px 11px;color:var(--ink);font-family:var(--f);font-size:13.5px}
.find-in:focus{outline:none;border-color:rgba(200,50,74,.5)}
.find-in.filled{border-color:var(--green-bd)}
.findings-k{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--amber);margin:2px 0 8px}
.gcse-note{margin-bottom:16px;border-left:3px solid var(--rose);background:rgba(200,50,74,.07);border-radius:0 12px 12px 0;
  padding:13px 17px;font-size:13.5px;color:var(--ink-dim);line-height:1.55}
.gcse-note b{color:var(--ink)}
.goal{background:rgba(233,196,106,.06);border:1px solid rgba(233,196,106,.28);border-radius:10px;padding:13px 16px;font-size:14.5px;color:var(--ink);line-height:1.55}
.goal .gk{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--amber);margin-bottom:6px}
details.reveal{margin-top:12px}
details.reveal>summary{cursor:pointer;font-family:var(--mono);font-size:12px;font-weight:700;color:var(--rose-lt);list-style:none}
details.reveal>summary::-webkit-details-marker{display:none}
details.reveal[open]>summary{color:var(--ink-dim);margin-bottom:10px}
details.reveal .prompt{margin:0}

/* ===== cohort 4: role tabs, prompt builder, implementation-hour card ===== */
.roles{margin-bottom:18px}
.roles .rk{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--rose-lt);margin-bottom:10px}
.role-panel{background:var(--card);border:1px solid var(--line-2);border-radius:12px;padding:14px 16px;font-size:14px;line-height:1.55;color:var(--ink)}
.role-panel .prompt{margin:10px 0 0}
.role-panel .weak{font-family:var(--mono);font-size:12.5px;color:var(--ink-dim);background:rgba(0,0,0,.25);border:1px dashed var(--w1);border-radius:9px;padding:10px 12px;margin-top:8px}
.lw-fields label{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-dim);margin-top:4px}
.impl{border-left:3px solid var(--gold)}
.blk-k{font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-dim);margin:14px 0 6px}
.lw-pre.blk{background:rgba(0,0,0,.3);border:1px solid var(--w1);border-radius:10px;padding:26px 14px 12px;cursor:pointer;position:relative;font-size:12px}
.lw-pre.blk:hover{border-color:rgba(200,50,74,.4)}
.lw-pre.blk::after{content:'tap to copy';position:absolute;top:6px;right:10px;font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-faint)}
.lw-pre.blk.copied{border-color:var(--green-bd)}
.lw-pre.blk.copied::after{content:'copied \\2713';color:var(--green-lt)}
.role-panel .roles-note{font-size:13px;color:var(--ink-dim);margin-top:8px}
"""

SCRIPT = """
  const TASKS = __TASKS__;
  const KEY = '__KEY__';
  let state = {}; try { state = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
  let cur = 0;
  { const m = (location.hash || '').match(/#t(\\d+)/); if (m) { const n = +m[1] - 1; if (n >= 0 && n < TASKS.length) cur = n; } }

  function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
  const navList=document.getElementById('navList');
  function buildNav(){
    navList.innerHTML='';
    TASKS.forEach((t,i)=>{
      const el=document.createElement('div');
      el.className='nav-item'+(i===cur?' active':'')+((state[i]&&state[i].done)?' done':'');
      el.innerHTML='<span class="ni-n">'+((state[i]&&state[i].done)?'\\u2713':(i+1))+'</span><span class="ni-t">'+t.title+'</span>';
      el.onclick=()=>{cur=i;render();window.scrollTo(0,0)};
      navList.appendChild(el);
    });
  }
  function updateProg(){
    const done=Object.values(state).filter(x=>x&&x.done).length;
    document.getElementById('progFill').style.width=(done/TASKS.length*100)+'%';
    document.getElementById('progLabel').textContent=done+' of '+TASKS.length+' done';
  }
  function save(){try{localStorage.setItem(KEY,JSON.stringify(state))}catch(e){}}

  function datasetBlock(d){
    return `<div class="dataset"><div class="ds-k">Sample data</div>
      <div class="ds-note">${d.note}</div>
      <a class="dl" href="${d.href}" download><span class="ic">\\u2b07</span><span>Download<small>${esc(d.label)}</small></span></a>
      ${d.head?`<div class="ds-table-wrap"><table class="ds-table">
        <thead><tr>${d.head.map(h=>'<th>'+esc(h)+'</th>').join('')}</tr></thead>
        <tbody>${d.rows.map(r=>'<tr>'+r.map(c=>'<td>'+esc(c)+'</td>').join('')+'</tr>').join('')}</tbody>
      </table><div class="ds-more">${esc(d.more||'')}</div></div>`:''}</div>`;
  }
  function filesBlock(files){
    return `<div class="dataset"><div class="ds-k">Sample file${files.length>1?'s':''}</div>${files.map(f=>
      `<div class="ds-note">${f.note||''}</div><a class="dl" href="${f.href}" download><span class="ic">\\u2b07</span><span>Download<small>${esc(f.label)}</small></span></a>`).join('<div style="height:12px"></div>')}</div>`;
  }
  function rolesBlock(roles,label){
    return `<div class="roles"><div class="rk">${label||'Pick your role'}</div>
      <div class="lw-tabs">${roles.map((r,i)=>`<button class="lw-tab role-tab${i===0?' on':''}" data-ri="${i}">${esc(r.role)}</button>`).join('')}</div>
      ${roles.map((r,i)=>`<div class="role-panel" data-ri="${i}" ${i?'hidden':''}>${r.text}
        ${r.weak?`<div class="weak">Weak prompt: \\u201c${esc(r.weak)}\\u201d</div>`:''}
        ${(r.blocks||[]).map((b,bi)=>`<div class="blk-k">${esc(b.label)}</div><pre class="lw-pre copyable blk" data-ri="${i}" data-bi="${bi}">${esc(b.text)}</pre>`).join('')}
        ${(r.files||[]).map(f=>`<a class="dl" href="${f.href}" download style="margin-top:10px"><span class="ic">\\u2b07</span><span>Download<small>${esc(f.label)}</small></span></a>`).join(' ')}
        ${r.prompt?`<details class="reveal"><summary>\\ud83d\\udd13 Stuck? Reveal a suggested prompt</summary><div class="prompt rolebox" data-ri="${i}"><span class="copy-tag">tap to copy</span>${esc(r.prompt)}</div></details>`:''}
      </div>`).join('')}</div>`;
  }
  function findVal(k){return (state[cur]&&state[cur].findings&&state[cur].findings[k])||''}
  function findInput(k,f){
    const v=findVal(k);
    return `<label class="find"><span>${esc(f.label)}</span><input class="find-in${v?' filled':''}" data-fk="${k}" placeholder="${esc(f.hint||'')}" value="${String(v).replace(/"/g,'&quot;')}"></label>`;
  }
  function findingsBlock(findings,prefix){
    return `<div class="findings-k">\\u270e Record what you found</div><div class="findings">${findings.map((f,i)=>findInput(prefix+'_'+i,f)).join('')}</div>`;
  }
  function goalBlock(g){return `<div class="goal"><div class="gk">Your goal</div>${esc(g)}</div>`;}
  function promptStepsBlock(steps){
    return steps.map((ps,si)=>`<div class="pstep">
      <div class="pstep-h"><span class="pstep-n">${si+1}</span>${esc(ps.label)}</div>
      ${ps.goal?goalBlock(ps.goal):''}
      ${ps.prompt?`<details class="reveal"><summary>\\ud83d\\udd13 Stuck? Reveal a suggested prompt</summary><div class="prompt psbox" data-ps="${si}"><span class="copy-tag">tap to copy</span>${esc(ps.prompt)}</div></details>`:''}
      ${ps.findings?findingsBlock(ps.findings,'s'+si):''}
    </div>`).join('');
  }

  function render(){
    const t=TASKS[cur];const st=state[cur]||{};
    history.replaceState(null,'','#t'+(cur+1));
    document.getElementById('crumb').textContent='Task '+(cur+1)+' \\u00b7 '+t.app;
    const v=document.getElementById('view');
    v.innerHTML=`
      <div class="task-tag"><span class="app">${t.app}</span> Task ${cur+1} of ${TASKS.length}</div>
      <h1 class="task-h">${t.title}</h1>
      <p class="scn">${t.scenario}</p>
      ${t.widget?t.widget:''}
      ${t.dataset?datasetBlock(t.dataset):''}
      ${t.files?filesBlock(t.files):''}
      ${t.launches?t.launches.map(l=>`<a class="launch-btn" href="${l.href}" target="_blank" rel="noopener"><span><b>${esc(l.label)}</b><span class="sub">${esc(l.note||'')}</span></span><span class="ar">\\u2192</span></a>`).join(''):''}
      ${t.gcse?`<div class="gcse-note"><b>Write the prompt yourself</b> with <b>Goal \\u00b7 Context \\u00b7 Source \\u00b7 Expectations</b>. Source is the file you upload or the text you paste. Stuck? Reveal a suggested prompt.</div>`:''}
      ${t.roles?rolesBlock(t.roles,t.rolesLabel):''}
      ${t.steps?`<div class="step-card"><div class="sc-k">Steps</div><ol>${t.steps.map(s=>'<li>'+s+'</li>').join('')}</ol>
        ${t.goal?goalBlock(t.goal):''}
        ${t.prompt?`<details class="reveal"><summary>\\ud83d\\udd13 Stuck? Reveal a suggested prompt</summary><div class="prompt" id="promptBox"><span class="copy-tag">tap to copy</span>${esc(t.prompt)}</div></details>`:''}
        ${t.findings?findingsBlock(t.findings,'top'):''}
      </div>`:''}
      ${t.builder?`<div class="step-card"><div class="sc-k">Prompt builder</div>${BUILDER}</div>`:''}
      ${t.starters?`<div class="step-card"><div class="sc-k">Prompt menu \\u00b7 tap any to copy</div><div class="lw-starters">${t.starters.map(x=>'<div class="prompt st-prompt" data-p="'+x.replace(/"/g,'&quot;')+'"><span class="copy-tag">tap to copy</span>'+esc(x)+'</div>').join('')}</div></div>`:''}
      ${t.promptSteps?promptStepsBlock(t.promptSteps):''}
      <div class="expect"><div class="ex-k">Done looks like</div><p>${t.expect}</p></div>
      ${t.stretch?`<div class="step-card" style="border-left:3px solid var(--rose)"><div class="sc-k">Stretch \\u00b7 finished early?</div><p style="font-size:14px;color:var(--ink);line-height:1.55">${t.stretch}</p></div>`:''}
      ${t.challenge?`<div class="step-card" style="border-left:3px solid var(--gold)"><div class="sc-k" style="color:var(--gold-lt)">Challenge</div><p style="font-size:14px;color:var(--ink);line-height:1.55">${t.challenge}</p></div>`:''}
      <div class="capture">
        <label>Paste your Claude result (or a note on how it went)</label>
        <textarea id="note" placeholder="Optional. Saves to your browser so you can review it later.">${esc(st.note||'')}</textarea>
        <div class="cap-row">
          <button class="cap-btn" id="markDone">${st.done?'Saved \\u2713':'Mark done'}</button>
          <span class="cap-done ${st.done?'on':''}" id="capDone">\\u2713 Captured</span>
        </div>
      </div>
      <div class="task-foot">
        <button class="tf-btn" id="tfPrev" ${cur===0?'disabled':''}>\\u2039 Previous</button>
        <button class="tf-btn next" id="tfNext" ${cur===TASKS.length-1?'disabled':''}>Next task \\u203a</button>
      </div>`;

    function flash(el){const tag=el.querySelector('.copy-tag');el.classList.add('copied');
      if(tag){tag.textContent='copied \\u2713';setTimeout(()=>{el.classList.remove('copied');tag.textContent='tap to copy'},1500);}
      else setTimeout(()=>el.classList.remove('copied'),1200);}
    function fallback(text,done){const ta=document.createElement('textarea');ta.value=text;
      ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();
      try{document.execCommand('copy');done()}catch(e){}document.body.removeChild(ta);}
    function copy(text,el,done){done=done||(()=>flash(el));
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(text).then(done).catch(()=>fallback(text,done));
      else fallback(text,done);}

    const pb=document.getElementById('promptBox');
    if(pb)pb.onclick=()=>copy(t.prompt,pb);
    v.querySelectorAll('.psbox').forEach(box=>box.onclick=()=>copy(t.promptSteps[+box.dataset.ps].prompt,box));
    v.querySelectorAll('.rolebox').forEach(box=>box.onclick=()=>copy(t.roles[+box.dataset.ri].prompt,box));
    v.querySelectorAll('.st-prompt').forEach(sp=>sp.onclick=()=>copy(sp.dataset.p,sp));
    v.querySelectorAll('.lw-pre.copyable').forEach(pre=>pre.onclick=()=>copy(pre.dataset.bi!==undefined?t.roles[+pre.dataset.ri].blocks[+pre.dataset.bi].text:pre.innerText,pre));
    v.querySelectorAll('.role-tab').forEach(tb=>tb.onclick=()=>{
      v.querySelectorAll('.role-tab').forEach(x=>x.classList.toggle('on',x===tb));
      v.querySelectorAll('.role-panel').forEach(p=>p.hidden=p.dataset.ri!==tb.dataset.ri);
    });
    if(document.getElementById('lwBuild')){
      const gg=id=>{const el=document.getElementById(id);return el?el.value.trim():''};
      const parts=[['Goal','lwG'],['Context','lwC'],['Source','lwS'],['Expectations','lwE']];
      document.getElementById('lwBuild').onclick=()=>{document.getElementById('lwOut').value=parts.filter(p=>gg(p[1])).map(p=>p[0]+': '+gg(p[1])).join('\\n')};
      document.getElementById('lwCopy').onclick=()=>{const o=document.getElementById('lwOut').value.trim();if(!o)return;
        const h=document.getElementById('lwCopyHint');copy(o,h,()=>{h.textContent='copied \\u2713';setTimeout(()=>h.textContent='',1500)});};
    }
    v.querySelectorAll('.find-in').forEach(inp=>inp.oninput=e=>{
      state[cur]=state[cur]||{}; state[cur].findings=state[cur].findings||{};
      state[cur].findings[e.target.dataset.fk]=e.target.value; save();
      e.target.classList.toggle('filled', !!e.target.value);
    });
    document.getElementById('markDone').onclick=()=>{
      const note=document.getElementById('note').value;
      state[cur]=Object.assign(state[cur]||{},{done:true,note});save();
      document.getElementById('capDone').classList.add('on');
      document.getElementById('markDone').textContent='Saved \\u2713';buildNav();updateProg();
    };
    document.getElementById('note').oninput=e=>{state[cur]=state[cur]||{};state[cur].note=e.target.value;save()};
    const p=document.getElementById('tfPrev'),n=document.getElementById('tfNext');
    if(p)p.onclick=()=>{if(cur>0){cur--;render();window.scrollTo(0,0)}};
    if(n)n.onclick=()=>{if(cur<TASKS.length-1){cur++;render();window.scrollTo(0,0)}};
    buildNav();updateProg();
  }
  window.addEventListener('hashchange',()=>{const m=(location.hash||'').match(/#t(\\d+)/);if(m){const n=+m[1]-1;if(n>=0&&n<TASKS.length&&n!==cur){cur=n;render();window.scrollTo(0,0)}}});
  document.getElementById('mPrev').onclick=()=>{if(cur>0){cur--;render();window.scrollTo(0,0)}};
  document.getElementById('mNext').onclick=()=>{if(cur<TASKS.length-1){cur++;render();window.scrollTo(0,0)}};
  document.getElementById('ham').onclick=()=>document.getElementById('rail').classList.toggle('open');
  document.getElementById('resetBtn').onclick=()=>{if(confirm('Clear all your captured notes for this day?')){state={};save();cur=0;render()}};
  render();
"""

FAVICON = ("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2032%2032%22"
           "%3E%3Crect%20width%3D%2232%22%20height%3D%2232%22%20rx%3D%227%22%20fill%3D%22%230A0507%22%2F%3E%3Ccircle%20cx%3D"
           "%2216%22%20cy%3D%2216%22%20r%3D%227%22%20fill%3D%22%23C8324A%22%2F%3E%3C%2Fsvg%3E")

def build(tasks, out, day, title, chip, key, tip):
    for t in tasks:
        for k in ("app", "title", "scenario", "expect"):
            assert k in t, f"task {t.get('title')} missing {k}"
        if t.pop("visiblePrompts", None):          # the role prompt is the task itself: show it, do not hide it
            for r in t.get("roles", []):
                if "prompt" in r:
                    r["blocks"] = r.get("blocks", []) + [{"label": t.get("promptLabel", "Prompt · tap to copy"), "text": r.pop("prompt")}]
        t.pop("promptLabel", None)
    script = (SCRIPT.replace("__TASKS__", json.dumps(tasks, ensure_ascii=False))
                    .replace("__KEY__", key).replace("${BUILDER}", gcse_builder().replace("`", "\\\\`")))
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
  <aside id="rail">
    <div class="rail-brand"><img class="coded-logo" alt="CODED" src="{LOGO}"><span class="x">×</span><span class="partner">ALSHAYA</span></div>
    <span class="day-chip">{chip}</span>
    <div class="prog-wrap">
      <div class="prog-bar"><div class="prog-fill" id="progFill"></div></div>
      <div class="prog-label" id="progLabel">0 of {len(tasks)} done</div>
      <div class="prog-label" style="margin-top:9px;color:var(--gold-lt);line-height:1.5">{tip}</div>
    </div>
    <div id="navList"></div>
    <div class="rail-foot"><button id="resetBtn">↺ Reset</button></div>
  </aside>

  <div id="main">
    <div id="mtop">
      <button class="ham" id="ham" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
      <a class="back" href="coded-alshaya-day-{day}.html">‹ Day {day}</a>
      <span class="crumb" id="crumb">Task 1</span>
      <div class="mnav"><button id="mPrev">‹</button><button id="mNext">›</button></div>
    </div>
    <div id="view"></div>
  </div>

<script>{script}</script>
</body>
</html>
"""
    (SITE / out).write_text(page)
    print("wrote", out, len(page), "bytes,", len(tasks), "tasks")
    return len(tasks)
