# -*- coding: utf-8 -*-
"""Day 1 deck · Chat. Cohort 4 (22 Dec 2026), 1:00 to 4:00 PM, then Ahmad's implementation hour.

Sequence: welcome + roadmap -> MAP pre-test -> training vs web search (Claude decides) -> robot-cat
describe-and-draw -> Goal / Context / Source / Expectations -> break -> uploads (PDF, Excel,
screenshot) -> Artifacts and files (calculator, dashboard, deck, Word) -> implementation hour.
Every concept has one short exercise; slide Lx.y = lab task #y in coded-alshaya-day-1-lab.html.
"""
from deck_kit import *

LAB  = "coded-alshaya-day-1-lab.html"
PRE  = "https://platform.joincoded.com/sv/alshaya-map-test-ai-in-workflow-pre-cohort-4"
IMG  = SITE / "microsoft-prompt-framework.png"
MSFT = ("https://support.microsoft.com/topic/"
        "f6c3b467-f07c-4db1-ae54-ffac96184dd5")

S = []
def add(sid, label, html, attrs="", notes=""):
    S.append((sid, label, html, attrs, notes))

# ------------------------------------------------------------------ opening
add("cover", "Title", cover(1, "AI Takes the", "Manual Work",
    "Day 1 · Chat. Ask well, give the AI your files, and get finished work back. Practiced in Claude.",
    "Tuesday 22 December 2026"))

add("s1", "Welcome", pad(
 '<div class="topic-tab b">Welcome</div>\n'
 '<h2 class="demo-h b">AI can take over the <span class="hl">manual parts</span> of your job.</h2>\n'
 '<p class="lead b">We practice in Claude. The same skills work in ChatGPT, Copilot and Gemini.</p>'))

add("s2", "Your manual tasks", question(
 "Open Claude now",
 'Ask Claude: <span class="hl">“I work in [department]. What could you take off my week?”</span>',
 extra='''  <div class="taskcap b">
    <div class="taskrow">
      <input id="taskInput" type="text" autocomplete="off" spellcheck="false"
             placeholder="Type a task someone reads out, then press Enter…">
      <button id="taskAdd" type="button">Add</button>
    </div>
    <div class="taskchips" id="taskList"></div>
    <div class="taskempty" id="taskEmpty">answers appear here</div>
    <button class="taskclear" id="taskClear" type="button">Clear all</button>
  </div>'''))

add("roadmap", "Three-day roadmap", roadmap("Three days, <span class=\"hl\">one direction</span>", [
  ("Day 1 · Tue 22 Dec", "Chat", ["Ask well, upload files", "Get finished work back"]),
  ("Day 2 · Wed 23 Dec", "Beyond chat", ["Voice and memory", "Projects, skills, schedules"]),
  ("Day 3 · Thu 24 Dec", "Capstone", ["Build a work package in pairs", "Present, then plan 30 days"]),
 ], now=1))

add("map", "MAP pre-test", task("MAP", "Pre-course check", 30, None, 0, [
  ("Open the link Ali shares", "A short knowledge check. It is not graded."),
  ("Work alone, no Claude", "We want to see where you start."),
  ("Keep moving", "30 minutes is enough. Do not stay on one question."),
 ], lead="30 minutes · before we teach anything", pill="Assessment",
 note="Link on the Day 1 page · portal survey"), ' data-exmin="30"')

# ------------------------------------------------------------------ 01 asking questions
add("sec1", "01 · Asking", section("01", "Asking Claude Questions"))

add("know", "Two ways Claude answers", comparison("Two ways Claude <span class=\"hl\">answers</span>",
 "From training", "What it already learned. No links. Can be out of date.",
 "From a web search", "It searches first. You see the sources and links.",
 "No switch: <b>Claude decides. Look for the sources.</b>"))

add("l11", "L1.1 · Did it search?", task("L1.1", "Did Claude search?", 7, LAB, 1, [
  ("Ask the general question", "It is in your role tab."),
  ("Ask the this-week question", "Also in your role tab."),
  ("Compare", "Which one searched? Look for sources."),
 ]), ' data-exmin="7"')

# ------------------------------------------------------------------ robot cat (lead-in to the framework)
add("draw", "Describe &amp; draw", pad(
 '<div class="topic-tab b">Two volunteers</div>\n'
 '<h2 class="demo-h sm b">Describe It, Draw It</h2>\n'
 '<p class="lead b">One person sees the shape. One person draws it, '
 '<b>back to the screen</b>.</p>\n'
 '<div class="road b">\n'
 '    <div class="ritem b"><div class="rn">1</div><div><div class="rt">Pick two volunteers</div>'
 '<div class="rd">One at the whiteboard. One facing the screen.</div></div></div>\n'
 '    <div class="ritem b"><div class="rn">2</div><div><div class="rt">Words only</div>'
 '<div class="rd">No gestures. The drawer may not ask questions, yet.</div></div></div>\n'
 '    <div class="ritem b"><div class="rn">3</div><div><div class="rt">Two minutes</div>'
 '<div class="rd">Press T for the timer, then compare.</div></div></div>\n'
 '    <div class="ritem b"><div class="rn">4</div><div><div class="rt">Run it again, questions allowed</div>'
 '<div class="rd">Same shape, new pair.</div></div></div>\n'
 '</div>'), ' data-exmin="2"')

add("drawshape", "The shape",
 '<div class="bg-grid"></div><div class="blob b1"></div>'
 '<div class="shapestage">\n'
 '  <div class="ph-eyebrow b">Describer only · drawer, eyes on the board</div>\n'
 '  <div class="shapebox b">\n'
 '    <button class="shapebtn" id="shapeBtn" type="button">Show the shape</button>\n'
 f'    <div class="shapewrap" id="shapeWrap">{SHAPE_SVG}</div>\n'
 '  </div>\n</div>', ' data-exmin="2"')

add("drawpoint", "The segue", pad(
 '<div class="bridge-tag tech b">What just happened</div>\n'
 '<h2 class="demo-h b">Vague words in.<br><span class="hl">Vague drawing out.</span></h2>\n'
 '<div class="exs">\n'
 '  <div class="exline bad b"><span class="xm">✗</span><div>“Draw a cat on a wheel with a balloon.”</div></div>\n'
 '  <div class="exline good b"><span class="xm">✓</span><div>“A square robot cat head, two triangle ears, '
 'an antenna, one X eye, one round eye, riding one large wheel, balloon in its raised right arm.”</div></div>\n'
 '</div>\n'
 '<div class="keyline b">The drawer is the AI. It can only draw what you actually described. '
 '<b>It cannot see what is in your head.</b></div>'))

# ------------------------------------------------------------------ 02 Goal / Context / Source / Expectations
add("sec2", "02 · The framework", section("02", "Goal · Context · Source · Expectations"))

add("gcse", "The framework image", image_slide("Microsoft's prompt framework",
 "Four parts of a <span class=\"hl\">good prompt</span>", IMG,
 "Microsoft prompt framework: Goal, Context, Source, Expectations",
 f'Image: Microsoft, “Get started writing prompts in Microsoft Copilot”. <a href="{MSFT}" target="_blank" rel="noopener">support.microsoft.com</a>'))

add("gcse4", "The four parts", gridcards("The four parts, <span class=\"hl\">in plain words</span>",
 [("🎯", "Goal", "What do you want back?"),
  ("🧭", "Context", "Why, and who is involved?"),
  ("📎", "Source", "Which file or text to use?"),
  ("📐", "Expectations", "Format, length, tone, file type.")],
 note="Written for Copilot. <b>Works in Claude and any other AI tool.</b>"))

add("source", "Source = your files", reveal("📎", "No connectors? <span class=\"hl\">Source</span> is what you give it.",
 '<span class="al">Your accounts today</span>Claude cannot open your email, calendar or Office files. '
 'Source means the <b>files you upload</b> and the <b>text you paste</b>.',
 'If it is not in the chat, <b>Claude does not have it.</b>'))

add("gcsex", "Weak vs strong", comparison("One request, <span class=\"hl\">two prompts</span>",
 "Weak", "“Write a reminder about the late rent payments.”",
 "Goal · Context · Source · Expectations",
 "<b>Goal:</b> a reminder letter to tenants with overdue rent. "
 "<b>Context:</b> I am in the finance team; this is the second reminder. "
 "<b>Source:</b> use the attached list of overdue units. "
 "<b>Expectations:</b> polite but firm, under 150 words, English and Arabic."))

add("l12", "L1.2 · Rewrite a weak prompt", task("L1.2", "Fix a weak prompt", 10, LAB, 2, [
  ("Pick the weak prompt for your role", "HR, Finance, BD, engineering or admin. It is in the lab."),
  ("Rewrite it with all four parts", "Goal, Context, Source, Expectations."),
  ("Run both in Claude", "Compare the two answers side by side."),
 ]), ' data-exmin="10"')

add("break1", "Break", brk("Ten-minute break", 10), ' data-min="10"')

# ------------------------------------------------------------------ 03 uploads
add("sec3", "03 · Your files", section("03", "Give Claude Your Files"))

add("uploads", "What you can upload", gridcards("What you can <span class=\"hl\">give Claude</span>",
 [("📄", "PDFs", "Reports, contracts, policies."),
  ("📊", "Excel and CSV", "Ask questions. Calculate. Chart."),
  ("🖼️", "Screenshots", "Forms and tables in a picture."),
  ("✍️", "Pasted text", "Emails, notes, minutes.")],
 note="Use the paperclip or drag the file into the chat. <b>Sample files only today.</b>"))

add("check", "Always check", reveal("🔍", "Always <span class=\"hl\">check Claude's work</span>",
 'Claude reads fast and writes with confidence. It can still <b>misread a number</b>, miss a line, '
 'or repeat a mistake that is already in your file.',
 'You sign the work. <b>Check every number that matters against the source.</b>', caution=True))

add("l13", "L1.3 · PDF", task("L1.3", "Summarize the report, then find the faults", 10, LAB, 3, [
  ("Download the quarterly report", "Five pages, fictional data. Upload it to Claude."),
  ("Ask for a one-page summary", "Use Goal, Context, Source, Expectations."),
  ("Now ask Claude to check it", "There are five planted mistakes. Find as many as you can."),
 ]), ' data-exmin="10"')

add("l14", "L1.4 · Excel", task("L1.4", "Ask questions of a spreadsheet", 8, LAB, 4, [
  ("Download the Day 2 dataset", "One workbook, six sheets, fictional data."),
  ("Upload it and ask three questions", "Use the questions for your role in the lab."),
  ("Check one answer yourself", "Open the sheet and confirm one number."),
 ]), ' data-exmin="8"')

add("l15", "L1.5 · Screenshot", task("L1.5", "Read a screenshot", 7, LAB, 5, [
  ("Download the payment certificate image", "A screenshot of a contractor's table."),
  ("Upload it to Claude", "Ask it to turn the table into rows you can use."),
  ("Ask Claude to check the totals", "Does every line add up?"),
 ]), ' data-exmin="7"')

# ------------------------------------------------------------------ 04 artifacts and files
add("sec4", "04 · Get work back", section("04", "Artifacts and Files"))

add("artifacts", "Artifacts vs files", comparison("Two kinds of <span class=\"hl\">finished work</span>",
 "Artifact", "An interactive page in the chat: a calculator, a dashboard.",
 "File", "A real Word, Excel or PowerPoint file to download.",
 "Name it in <b>Expectations</b>: “interactive calculator” or “.docx file”."))

add("l16", "L1.6 · Calculator", task("L1.6", "Build a pricing calculator", 8, LAB, 6, [
  ("Pick lease or bid pricing", "Copy the prompt from your tab."),
  ("Send it", "The calculator opens next to the chat."),
  ("Type in the lab's test case", "Compare with the expected result."),
 ]), ' data-exmin="8"')

add("l17", "L1.7 · Dashboard", task("L1.7", "Dashboard, chart and summary", 10, LAB, 7, [
  ("Upload the Day 2 dataset again", "It is in the task."),
  ("Send the prompt from your tab", "Dashboard, chart and written summary."),
  ("Check the chart against the sheet", "Does the biggest bar match the data?"),
 ]), ' data-exmin="10"')

add("l18", "L1.8 · Slide deck", movable(task("L1.8", "Make a slide deck", 10, LAB, 8, [
  ("Use your L1.3 summary chat", "Claude already has the report."),
  ("Send the prompt from the lab", "It asks for a 5-slide .pptx file."),
  ("Download, check two numbers", "Then fix one slide by hand."),
 ])), ' data-exmin="10"')

add("l19", "L1.9 · Word file", movable(task("L1.9", "Make a Word document", 10, LAB, 9, [
  ("Pick your role tab", "Memo, letter, proposal, method statement or notice."),
  ("Send the prompt", "It asks for a .docx file, not text."),
  ("Download and open it in Word", "Check the facts before you would send it."),
 ])), ' data-exmin="10"')

# ------------------------------------------------------------------ close + implementation hour
add("close", "Wrap", bullets("Today you made", "Real work, <span class=\"hl\">from your own files.</span>", [
  "A <b>Goal, Context, Source, Expectations</b> prompt for your role",
  "A <b>checked summary</b> of a report",
  "Answers from a <b>spreadsheet</b> and a <b>screenshot</b>",
  "A <b>calculator</b>, a <b>dashboard</b>, a <b>deck</b> and a <b>Word file</b>",
 ], footer="Tomorrow: make the AI remember you, and repeat your work."))

add("impl", "Implementation hour", bullets("4:00 to 5:00 PM · with Ahmad Maher", "Implementation hour", [
  "Pick <b>3 manual tasks</b> from the lab's menu of 10",
  "Write a <b>Goal, Context, Source, Expectations</b> prompt for one",
  "Run it on the <b>sample material</b> in its tab",
  "Produce a <b>file or Artifact</b> you could really use",
 ], footer="Use the 'Implementation hour' task at the end of the Day 1 lab."))

add("end", "End", endslide("End of Day 1", "See you", "tomorrow.",
    "Day 2 · Beyond chat: voice, memory, Projects, skills and scheduled tasks",
    "Wednesday 23 December 2026 · 1:00 – 5:00 PM"))

# ------------------------------------------------------------------ notes: checklists (press N)
from task_menu import MENU as _MENU
_M = {m["id"]: m for m in _MENU}
NOTES = {
 "cover": """- Trainees logged in to Claude
- Claude open on the projector
- Artifacts and file creation switched on
- This-week question returns sources""",
 "s1": """- AI takes over manual work
- Claude is the practice tool
- Skills work in any AI tool
- Introduce Ali: 1:00 to 4:00
- Introduce Ahmad: 4:00 to 5:00
- No connectors; file creation is on
- Work comes from paste or upload""",
 "s2": """- Everyone sends the prompt now
- Collect four or five answers
- One per department if possible
- Type answers into the box
- Ahmad reuses these at 4:00""",
 "roadmap": """- Day 1: chat, files, finished work
- Day 2: memory, Projects, skills, schedules
- Day 3: capstone in pairs
- Every day: Ahmad, 4:00 to 5:00""",
 "map": f"""- [Open the pre-test link]({PRE})
- Link is on the Day 1 page
- Alone, no Claude, 30 minutes
- Not graded
- Do not review answers today""",
 "know": """- No search switch: Claude decides
- General question: answers from training
- Recent question: usually searches
- Sources mean it searched
- No sources? Ask for them""",
 "l11": """- Role questions are in the lab
- Did each answer search?
- Out-of-date answers sound confident
- First always-check moment""",
 "draw": """- Two volunteers; drawer faces board
- Round 1: no questions
- Round 2: questions allowed
- Press T: two minutes
- Fifteen minutes in total""",
 "drawshape": """- Reveal only when drawer faces away
- Shape hides when you leave""",
 "drawpoint": """- Read the closing line aloud
- Drawer's questions are prompt parts
- Bridge: Microsoft's four parts""",
 "gcse": """- Read the example sentence aloud
- Point to each color
- Goal: the response you want
- Context: why, and who is involved
- Source: which information or samples
- Expectations: how to deliver it""",
 "gcse4": """- Missing part: Claude guesses
- Works in any AI tool""",
 "source": """- No email, calendar or Office access
- Source: files and pasted text
- Not in chat: Claude lacks it
- Connectors shown on Day 2""",
 "gcsex": """- Weak: no names, amounts, dates
- Strong: all four parts
- Ask: which part mattered most?
- Usually Source""",
 "l12": """- Each role has its prompt
- Builder assembles the four parts
- Common gap: Source missing
- Walk the room""",
 "break1": """- Break 2:30 to 2:40
- Restart on time""",
 "uploads": """- PDF, Excel, screenshots, pasted text
- Use + or drag and drop
- Sample files only today
- At work: follow data rules""",
 "check": """- Claude can misread numbers
- Claude repeats mistakes in files
- You sign the work
- Next task proves it""",
 "l13": """- Five planted mistakes in report
- Summaries usually repeat them
- A summary is not a check
- Key: Day 1 answer key file""",
 "l14": """- Three questions per role
- Ask for the rows used
- Check one number yourself""",
 "l15": """- Claude reads the picture
- Line 4 does not add up
- Correct net: KWD 11,264.000
- Reading is not checking""",
 "artifacts": """- Artifact: interactive, inside the chat
- File: Word, Excel or PowerPoint
- Choose it in Expectations""",
 "l16": """- Lease or bid pricing
- Test case is in the lab
- One trainee changes an input live""",
 "l17": """- Same workbook as L1.4
- Three numbers, one chart, summary
- Check the biggest bar""",
 "l18": """- Can move to Day 2
- Ask for .pptx by name
- Check two numbers""",
 "l19": """- Can move to Day 2
- Real .docx, not chat text
- Text only? Ask for the file""",
 "close": """- Round: one thing to try
- Tomorrow: memory and repeat work""",
 "impl": """- Hand over to Ahmad at 4:00
- Menu: 10 tasks, 2 per department
- Sample material, no real records
- Not on menu? Ahmad picks nearest""",
}
REP = "[Quarterly report](alshaya-quarterly-operations-report.pdf)"
DEMOS = {
 "s2": """- Open Claude on the projector
- Send this:
```
I work in business development at a property developer in Kuwait. What could you take off my week?
```
- Read two items aloud
- Ask: who does these weekly?""",
 "know": """- New chat; send the general question
```
What is retention in a construction contract?
```
- Point: no search, no links
- New chat; send this-week question
```
What are the current prices of steel rebar and ready-mix concrete in Kuwait this month?
```
- Point to search step and links
- Open one link; read one line""",
 "gcse": """- Send the room's version:
```
Goal: generate 3 to 5 bullet points to prepare me for a meeting with [TENANT A] about their lease renewal. Context: they asked for a lower rent last week. Source: the notes I paste below. Expectations: simple language, so I can get up to speed quickly.

Notes: lease ends 31 March 2027; current rent KWD 4,250.000 a month; paid late twice this year; their sales are up 8% (their own figure); they want a 10% reduction.
```
- Point at each part""",
 "source": """- Show the + button; no upload
- Paste this email and send:
```
From: [FACILITIES]
Subject: North lift
The north lift at [PROPERTY B] failed again on Tuesday. The contractor says the motor needs replacing, cost KWD 6,800, 3 nights of work. We need approval by Thursday to book January. Tenants on floors 10 to 14 complained twice this month.

Summarize this in 3 bullet points.
```
- Say: this email is the Source""",
 "gcsex": """- New chat; send the weak prompt
```
Write a reminder about the late rent payments.
```
- Point: Claude guessed everything
- New chat; send the full prompt
```
Goal: a reminder letter to each tenant with overdue rent. Context: I am in the finance team; the tone gets firmer with each reminder. Source: the list below. Expectations: polite but firm, under 150 words each, amount and due date in bold.

""" + _M["FIN-2"]["source"] + """
```
- Ask: which part mattered most?""",
 "uploads": f"""- Download {REP}
- Download [Day 2 dataset](alshaya-day-2-dataset.xlsx)
- Download [Payment certificate](alshaya-payment-certificate.png)
- PDF: ask what it covers
```
In two lines: what is this document and what period does it cover?
```
- Workbook: ask for the sheets
```
List the sheets in this workbook, one line each.
```
- Image: ask for the total
```
Read this table and tell me the total it shows.
```
- Do not check yet""",
 "check": f"""- Upload the {REP}
- Ask for the rent roll total
```
What is the portfolio's total annualised rent roll?
```
- Expect KWD 4.72 million: wrong
- Ask Claude to add the parts
```
Add up the rent roll for each property in section 3 yourself. Does it match the total?
```
- Parts total KWD 4,550,000
- Summary repeated the mistake""",
 "artifacts": """- Send the calculator prompt
```
Build an interactive Artifact: a service charge calculator. Inputs: unit area in m2 and rate per m2 per month in KWD. Show the monthly and yearly service charge, KWD with 3 decimals.
```
- Change one input live
- Send the Word file request
```
Now write a one-paragraph notice to tenants explaining the new service charge rate of KWD 2.500 per m2 from 1 January 2027, as a downloadable .docx file.
```
- Compare: Artifact versus file card""",
}
LAB_LINKS = {sid: f"- [Open lab task L1.{int(sid[2:])}]({LAB}#t{int(sid[2:])})"
             for sid in ["l11", "l12", "l13", "l14", "l15", "l16", "l17", "l18", "l19"]}
LAB_LINKS["impl"] = f"- [Open the implementation-hour task]({LAB}#t10)"
for _i, _s in enumerate(S):
    _n = "\n".join(x for x in (NOTES.get(_s[0], ""), LAB_LINKS.get(_s[0], "")) if x)
    S[_i] = _s[:4] + (_n,)

if __name__ == "__main__":
    build(S, "coded-alshaya-day-1-deck.html",
          "Day 1 · Chat · CODED × Alshaya", "coded-alshaya-day-1.html", "Day 1", demos=DEMOS)
