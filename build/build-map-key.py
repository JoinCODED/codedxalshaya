#!/usr/bin/env python3
"""Build instructor/coded-alshaya-map-test-key.html from map_questions.py.

The key is instructor-only: it is written to instructor/, never to site/.
Styles are reused from the existing key file (everything before <body>).
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import map_questions as m

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "instructor", "coded-alshaya-map-test-key.html")
SV = "https://platform.joincoded.com/sv/"
LINKS = [("PRE · Day 1, 1:10 PM", "alshaya-map-test-ai-in-workflow-pre-cohort-4"),
         ("POST · Day 3, 1:00 PM", "alshaya-map-test-ai-in-workflow-post-cohort-4"),
         ("Final survey · Day 3, 4:00 PM hour", "alshaya-ai-in-workflow-final-survey-cohort-4")]
e = html.escape


def kind(i):
    return "True / False" if i < 10 else ("Multiple choice" if i < 21 else "Scenario")


def ans(q):
    return str(q["answer"]).upper()


def strip_num(s):
    return re.sub(r"^\d+\.\s*", "", s)


with open(OUT, encoding="utf-8") as f:
    head = f.read().split("<body>")[0]
head = re.sub(r"<title>.*?</title>", "<title>MAP Answer Key · CODED × Alshaya</title>", head)

rows, cards, changed = [], [], []
for i, q in enumerate(m.Q):
    n = i + 1
    rows.append(f'<tr><td>{n}</td><td>{kind(i)}</td><td class="ansc"><span>{ans(q)}</span></td>'
                f'<td>{e(q["concept"])}</td><td>{e(q["where"])}</td></tr>')
    if q["type"] == "boolean":
        opts = "".join(f'<div class="opt{" ok" if str(q["answer"]) == v else ""}"><span class="m">{v.upper()}</span>'
                       f'<span>{v}</span></div>' for v in ("True", "False"))
    else:
        opts = "".join(f'<div class="opt{" ok" if o["value"] == q["answer"] else ""}"><span class="m">'
                       f'{o["value"].upper()}</span><span>{e(o["label"]["en"])}</span></div>' for o in q["options"])
    tag = '<span class="pill">New for cohort 4</span>' if q.get("old") else ""
    cards.append(f'<div class="qcard"><div class="qtop"><span class="num">Q{n}</span><span class="cat">'
                 f'{e(q["concept"])}</span>{tag}<span class="where">{e(q["where"])}</span></div>'
                 f'<div class="qstem">{e(strip_num(q["en"]))}</div><div class="opts">{opts}</div></div>')
    if q.get("old"):
        changed.append(f'<tr><td>{n}</td><td>{e(strip_num(q["old"]))}</td><td>{e(strip_num(q["en"]))}</td></tr>')

links = "".join(f'<tr><td>{e(t)}</td><td><a href="{SV}{s}" target="_blank" rel="noopener">{SV.replace("https://", "")}{s}</a></td></tr>'
                for t, s in LINKS)

body = f"""<body>
<div class="bar"><div class="in">
  <a class="backlink" href="../site/coded-alshaya-day-3.html">&lsaquo; Day 3</a>
  <span class="brand"><span class="dot"></span>MAP Answer <b>Key</b></span>
</div></div>
<div class="wrap">
  <div class="eyebrow">Instructor only &middot; Cohort 4 &middot; {e(m.COHORT)}</div>
  <h1>MAP test: answer key</h1>
  <p class="lede">Thirty scored questions, thirty minutes, sat twice: Day&nbsp;1 at 1:10 PM before teaching,
  and Day&nbsp;3 at 1:00 PM before the capstone. The same paper both times. The gain between the two sittings
  is what the program added.</p>
  <div class="warn">
    <div class="k">Do not hand this out, and do not review answers on Day 1</div>
    <p>Trainees sit the identical paper twice. If they learn the answers on Day&nbsp;1, the Day&nbsp;3 score
    measures memory of the debrief, not learning. Say only that the paper returns on Day&nbsp;3.</p>
  </div>

  <h2>Portal links</h2>
  <div class="h2sub">Published in the CODED portal, folder "Alshaya Surveys". Shared with Ahmad Maher, Moudhi and Yousif.</div>
  <table class="tbl"><tr><th>Survey</th><th>Link</th></tr>{links}</table>

  <h2>Timing</h2>
  <div class="h2sub">Paced for careful reading by an ESL cohort.</div>
  <table class="tbl">
    <tr><th>Part</th><th>Questions</th><th>Pace</th><th>Budget</th></tr>
    <tr><td>Intake</td><td>Name, work email, department, confidence</td><td>&middot;</td><td>1m</td></tr>
    <tr><td>Part 1</td><td>10 true / false</td><td>~25s each</td><td>4m</td></tr>
    <tr><td>Part 2</td><td>11 multiple choice</td><td>~55s each</td><td>10m</td></tr>
    <tr><td>Part 3</td><td>9 work scenarios</td><td>~90s each</td><td>14m</td></tr>
    <tr><td>Total</td><td>30 scored questions</td><td>&middot;</td><td>29m</td></tr>
  </table>

  <h2>Answer key at a glance</h2>
  <div class="h2sub">One mark per question. No half marks, no penalty for a wrong answer.</div>
  <table class="tbl"><tr><th>Q</th><th>Type</th><th>Answer</th><th>Concept</th><th>Taught in</th></tr>
  {"".join(rows)}</table>
  <div class="point" style="margin-top:14px"><div class="k">Key line (same as the portal description)</div>{e(m.key_line())}</div>

  <h2>Scoring</h2>
  <div class="h2sub">Score each sitting out of 30, then report the gain.</div>
  <div class="grid2">
    <div class="mini"><div class="k">Expected Day 1</div><div class="big">9 to 15</div>
      <p>Guessing alone scores about 8. Above 21 on Day&nbsp;1 means an experienced trainee: give them a harder capstone scenario.</p></div>
    <div class="mini"><div class="k">Target Day 3</div><div class="big">24 to 28</div>
      <p>80% or better. Below 19 on Day&nbsp;3 needs a quiet check-in.</p></div>
    <div class="mini"><div class="k">Healthy gain</div><div class="big">+10 or more</div>
      <p>Report the cohort mean gain in the client report, not the mean score.</p></div>
    <div class="mini"><div class="k">Watch items</div><div class="big">3 &middot; 23 &middot; 24 &middot; 25</div>
      <p>Confidential data, connector approval, checking a number. Under 90% correct on Day&nbsp;3 is a reteach.</p></div>
  </div>
  <div class="point" style="margin-top:18px"><div class="k">Paired items</div>
  Pairs test one idea as a statement and as an application: <b>2 and 27</b> (refine, don't restart),
  <b>3 and 23</b> (confidential data), <b>5 and 7</b> (what AI can and cannot do with data),
  <b>11, 12 and 15</b> (Goal, Context, Source, Expectations), <b>13 and 25</b> (check the numbers yourself).</div>

  <h2>Every question</h2>
  <div class="h2sub">The correct option is highlighted.</div>
  {"".join(cards)}

  <h2>Changed from cohort 3</h2>
  <div class="h2sub">{len(changed)} questions replaced or reworded. All other questions are the cohort 3 wording with the same portal ids.</div>
  <table class="tbl"><tr><th>Q</th><th>Cohort 3</th><th>Cohort 4</th></tr>{"".join(changed)}</table>

  <div class="foot"><span>CODED &times; Alshaya &middot; AI in Workflow for Professionals</span><span>Generated from build/map_questions.py</span></div>
</div>
</body>
</html>
"""
with open(OUT, "w", encoding="utf-8") as f:
    f.write(head + body)
print("wrote", os.path.relpath(OUT, ROOT), "·", len(m.Q), "questions,", len(changed), "changed")
