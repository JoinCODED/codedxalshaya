# -*- coding: utf-8 -*-
"""The three day pages (coded-alshaya-day-N.html): brief, run of show, implementation hour, links.

Shell (CSS, footer, logo) lives in templates/day-page-shell.html. Run-of-show lab codes and slide
counts must match the deck and lab builders; check_counts() fails the build if they drift.
"""
import pathlib, re, html

ROOT  = pathlib.Path(__file__).resolve().parent.parent
SITE  = ROOT / "site"
SHELL = (pathlib.Path(__file__).resolve().parent / "templates/day-page-shell.html").read_text()

PRE  = "https://platform.joincoded.com/sv/alshaya-map-test-ai-in-workflow-pre-cohort-4"
POST = "https://platform.joincoded.com/sv/alshaya-map-test-ai-in-workflow-post-cohort-4"
FEED = "https://platform.joincoded.com/sv/alshaya-ai-in-workflow-final-survey-cohort-4"

I_CAL  = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="4.5" width="18" height="17" rx="2.5"/><path d="M16 2.5v4M8 2.5v4M3 10h18"/></svg>'
I_CLK  = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5l3 2"/></svg>'
I_PIN  = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10.5c0 6.5-9 12.5-9 12.5s-9-6-9-12.5a9 9 0 0118 0z"/><circle cx="12" cy="10.5" r="3"/></svg>'
I_BRK  = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h13v5a5 5 0 01-5 5H9a5 5 0 01-5-5z"/><path d="M17 9h2a2.5 2.5 0 010 5h-2"/></svg>'
I_TICK = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12l5 5L20 6"/></svg>'
I_LINK = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 007 0l2-2a5 5 0 00-7-7l-1 1"/><path d="M14 11a5 5 0 00-7 0l-2 2a5 5 0 007 7l1-1"/></svg>'
I_DECK = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></svg>'
I_LAB  = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M10 3v6.5L4.6 18A2 2 0 006.3 21h11.4a2 2 0 001.7-3L14 9.5V3"/><path d="M9 3h6M7.5 15h9"/></svg>'
I_TEST = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11l3 3 8-8"/><path d="M20 12v6a2 2 0 01-2 2H6a2 2 0 01-2-2V6a2 2 0 012-2h9"/></svg>'

DAYS = [
{
 "n": 1, "pill": "Day 1 · Chat", "title": "Chat: Ask Well, Give Claude Your Files",
 "lede": "AI from the first minute, practiced in Claude. Ask better questions, use Microsoft's four-part prompt framework, "
         "upload your files, and get finished work back: calculators, dashboards, decks and Word files.",
 "date": "Tuesday 22 December 2026",
 "brief": "AI can take over the manual parts of your job, and today you see how. We practice in Claude, and "
          "everything you learn works in other AI tools too. Every trainee has a Claude "
          "account with file creation switched on, but no email or Office connectors, so all the work comes from "
          "what you paste or upload. We start with the MAP pre-test, then see when Claude decides to search the web, "
          "describe a drawing to feel why detail matters, and practice Microsoft's prompt framework: Goal, Context, "
          "Source, Expectations. After the break you upload a PDF, a spreadsheet and a screenshot, and end by asking "
          "for an interactive calculator, a dashboard, a PowerPoint file and a Word file. Every exercise is short, "
          "done in Claude, and has a version for HR, Finance, BD, engineering and admin.",
 "ros": [
  ("1:00", "Welcome and the three-day roadmap", "Open Claude in the first minute: ask it which parts of your week it could take over."),
  ("1:10", "MAP pre-test", "30 minutes, alone, no Claude. Not graded. The same check returns on Day 3."),
  ("1:40", "Asking questions: training vs web search", "Claude decides when to search. Lab L1.1: ask a general question and a this-week question, and spot which one searched."),
  ("1:55", "Describe it, draw it", "Two volunteers, one robot cat. Why Claude cannot see what is in your head."),
  ("2:10", "Goal · Context · Source · Expectations", "Microsoft's prompt framework, and why Source means your files. Lab L1.2: fix a weak prompt for your role."),
  ("2:30", "BREAK", ""),
  ("2:40", "Uploading files", "Lab L1.3: summarize the quarterly report, then find its 5 planted faults. Lab L1.4: ask questions of a spreadsheet. Lab L1.5: read a screenshot of a payment certificate."),
  ("3:15", "Artifacts and files", "Lab L1.6: a pricing calculator. Lab L1.7: a dashboard and chart with a written summary. Lab L1.8: a PowerPoint deck. Lab L1.9: a Word document.", "L1.8 and L1.9 can move to Day 2"),
 ],
 "impl": [
  ("4:00", "Read the lab's menu of 10 common manual tasks and pick the three closest to your week. Share one with the room."),
  ("4:10", "Open the tab for one of them and write a Goal, Context, Source, Expectations prompt for it in the lab builder."),
  ("4:25", "Run the prompt in Claude with the fictional sample material from the tab."),
  ("4:35", "Ask for a finished file or Artifact: .docx, .xlsx, .pptx, a calculator or a dashboard. Ahmad checks each prompt."),
  ("4:50", "Three trainees show their result. Everyone keeps their prompt for Day 2."),
 ],
 "leave": ["Tell when Claude searched the web, and check its sources.",
           "Write prompts with Goal, Context, Source and Expectations.",
           "Upload a PDF, a spreadsheet or a screenshot, and check Claude's answer.",
           "Get back an Artifact or a real Word, Excel or PowerPoint file."],
 "chips": ["Web search", "Goal · Context · Source · Expectations", "PDF upload", "Excel and CSV", "Screenshots",
           "Always check", "Artifacts", "Calculators and dashboards", "Word and PowerPoint files"],
 "deck_note": "Every slide and exercise as run in the room.",
 "lab_note": "Nine short exercises with a version for your role, plus the implementation-hour task. Your notes save in your browser.",
 "extra": [("Before we start", I_TEST, "A 30-minute knowledge check, taken before the first session. It is not graded. You take the same check on Day 3, and the difference shows what the three days added.", PRE, "Start the MAP pre-test")],
 "res": [("Quarterly operations report", "alshaya-quarterly-operations-report.pdf", "PDF · L1.3", True),
         ("Day 2 dataset", "alshaya-day-2-dataset.xlsx", "Excel · L1.4, L1.7", True),
         ("Payment certificate screenshot", "alshaya-payment-certificate.png", "Image · L1.5", True),
         ("MAP pre-test", PRE, "30 min · Before class", False)],
},
{
 "n": 2, "pill": "Day 2 · Beyond chat", "title": "Beyond Chat: Make AI Remember Your Work",
 "lede": "Voice, memory and instructions, Projects for your department, skills for tasks you repeat, and "
         "scheduled tasks that run every week.",
 "date": "Wednesday 23 December 2026",
 "brief": "Yesterday you learned to ask. Today you stop repeating yourself. You dictate a prompt and hold a short "
          "voice conversation, see what connectors do (as a demo: these accounts do not have them), and set "
          "preferences so Claude knows your role. Then you build a department Project with the quarterly report and "
          "the dataset inside, write a skill for a task you repeat, find and try an existing skill, and set up one "
          "scheduled task. The day ends with one task run start to finish inside your Project. Some features depend "
          "on the plan and the admin settings; if one is missing on your account, the lab gives you a way around it.",
 "ros": [
  ("1:00", "Recap", "Day 1 in five minutes. If we did not reach them, Day 1 labs L1.8 (deck) and L1.9 (Word file) run first, and later times shift about 10 minutes."),
  ("1:10", "Microphone dictation vs voice chat", "Lab L2.1: dictate a prompt, then hold a short voice conversation."),
  ("1:25", "Connectors and apps (demo only)", "What email, calendar and Office connectors do, and why your accounts do not have them."),
  ("1:35", "Memory and instructions", "Lab L2.2: set your preferences and role, then see how Claude's answers change."),
  ("2:00", "Projects", "Lab L2.3: build a department assistant with instructions, the report and the dataset."),
  ("2:30", "BREAK", ""),
  ("2:40", "Skills", "Lab L2.4: write one skill for a recurring task, such as a monthly property performance summary."),
  ("3:10", "Finding existing skills", "Lab L2.5: find a skill, read it, and try it."),
  ("3:25", "Scheduled tasks", "Lab L2.6: set up one repeating task, such as a weekly brief."),
  ("3:45", "Pull it together", "Lab L2.7: one task, start to finish, inside your Project."),
 ],
 "impl": [
  ("4:00", "Open the tab for your menu task from yesterday (or pick one from the menu now). Everything you need is in it."),
  ("4:10", "Create a Project for the task and paste the ready instructions from the tab."),
  ("4:25", "Send the skill prompt from the tab, read the skill Claude writes, and upload it."),
  ("4:45", "Test it inside the Project with the sample material from the tab, and download the result."),
  ("4:55", "Decide your Day 3 capstone: one of the seven scenarios, or this menu task."),
 ],
 "leave": ["Dictate prompts and think a problem through in voice chat.",
           "Set preferences so every chat knows your role.",
           "Build a Project with instructions and files for your department.",
           "Write, find and use skills, and schedule a weekly task."],
 "chips": ["Dictation", "Voice chat", "Connectors (demo)", "Preferences", "Memory", "Projects",
           "Project instructions", "Skills", "Finding skills", "Scheduled tasks"],
 "deck_note": "Voice, memory, Projects, skills and scheduled tasks, with every exercise.",
 "lab_note": "Seven exercises that build on one department Project, the implementation-hour task, and the two Day 1 tasks in case they carry over. Every input is inside the task.",
 "extra": [],
 "res": [("Quarterly operations report", "alshaya-quarterly-operations-report.pdf", "PDF · L2.3", True),
         ("Day 2 dataset", "alshaya-day-2-dataset.xlsx", "Excel · L2.3", True),
         ("Carried-over tasks L1.8 and L1.9", "coded-alshaya-day-2-lab.html#t9", "Only if needed", False)],
},
{
 "n": 3, "pill": "Day 3 · Capstone", "title": "Capstone: Build It, Then Present It",
 "lede": "The MAP post-test, then six pairs build a full work package with Claude from a scenario workbook "
         "or the menu task they set up in the implementation hours, and present it.",
 "date": "Thursday 24 December 2026",
 "brief": "Today you use everything from Days 1 and 2 on one real piece of work. After the MAP post-test, you work "
          "in pairs: pick one of the seven scenario workbooks, or the menu task you set up in the implementation hours. "
          "Inside a capstone Project you build five deliverables: an executive brief as a Word file, a "
          "dashboard or chart Artifact with insights, a PowerPoint deck, a communication pack (internal email and "
          "FAQ), and one reusable skill or Project. One of you builds, the other checks every number. Each pair "
          "presents for about eight minutes. Each scenario workbook has one planted inconsistency: find it before it "
          "reaches your brief.",
 "ros": [
  ("1:00", "MAP post-test", "30 minutes, alone, no Claude. The same check as Day 1."),
  ("1:30", "Planning", "Lab C3.1: six pairs; each picks one of the 7 scenario workbooks or their menu task, and splits the work."),
  ("1:45", "Build with Claude", "Labs C3.2 to C3.6: executive brief (.docx), dashboard or chart Artifact, slide deck (.pptx), communication pack, and one reusable skill or Project."),
  ("3:00", "BREAK", ""),
  ("3:10", "Presentations", "Lab C3.7: about 8 minutes per pair (7 minutes to present, then one question from the room)."),
 ],
 "impl": [
  ("4:00", "Pick three tasks from the menu for your 30-day plan: one for week 1, one for weeks 2 to 3, one for week 4."),
  ("4:20", "Ask Claude to turn the plan into a one-page Word file with a start date for each task."),
  ("4:30", "Round the room: each trainee shares their first task."),
  ("4:40", "Workshop feedback survey (about 5 minutes)."),
  ("4:50", "Close."),
 ],
 "leave": ["Plan a piece of work and split it into builder and checker roles.",
           "Produce a brief, a dashboard, a deck and a communication pack with Claude.",
           "Turn a one-off piece of work into a reusable skill or Project.",
           "Leave with a 30-day plan of three tasks to hand to Claude."],
 "chips": ["MAP post-test", "Pairs", "Scenario workbooks", "Your menu task", "Executive brief", "Dashboard",
           "Slide deck", "Email and FAQ", "Skill or Project", "Presentations", "30-day plan"],
 "deck_note": "The capstone brief, the build blocks with timers, and the presentation running order.",
 "lab_note": "The seven scenarios, the five deliverables, the presentation outline and the 30-day plan.",
 "extra": [("MAP post-test", I_TEST, "The same 30-minute check as Day 1, at 1:00 PM before the capstone. Not graded.", POST, "Start the MAP post-test"),
           ("Workshop feedback", I_TEST, "About five minutes, in the implementation hour before we close. Your answers shape the next cohort.", FEED, "Open the feedback survey")],
 "res": [("MAP post-test", POST, "30 min · 1:00 PM", False),
         ("Workshop feedback survey", FEED, "Before you leave", False)]
        + [(f"Scenario workbook S{i}", f"alshaya-capstone-s{i}.xlsx", "Excel", True) for i in range(1, 8)],
},
]

def esc(s): return html.escape(s, quote=False)

def page(d):
    n = d["n"]
    ros = []
    k = 0
    for item in d["ros"]:
        t, name, desc = item[:3]
        move = f'<span class="move">{item[3]}</span>' if len(item) > 3 else ""
        if name == "BREAK":
            ros.append(f'<li class="is-brk"><span class="brk">{I_BRK}</span><div class="rc"><div class="rt"><b>Break</b>'
                       f'<span class="time">{t} PM</span></div></div></li>')
        else:
            k += 1
            ros.append(f'<li><span class="num">{k}</span><div class="rc"><div class="rt"><b>{esc(name)}</b>{move}'
                       f'<span class="time">{t} PM</span></div><div class="rd">{esc(desc)}</div></div></li>')
    impl = "".join(f'<li><span class="num">{t}</span><div class="rc"><div class="rd">{esc(x)}</div></div></li>' for t, x in d["impl"])
    leave = "".join(f"<li>{I_TICK}<span>{esc(x)}</span></li>" for x in d["leave"])
    chips = "".join(f'<span class="chip2">{esc(x)}</span>' for x in d["chips"])
    extra = "".join(
        f'<section class="panel cta-panel"><div class="cta-ico">{ic}</div><h3>{h}</h3><p>{esc(p)}</p>'
        f'<a class="slides-btn" href="{href}" target="_blank" rel="noopener"><span>{btn}</span> <span class="ar">→</span></a></section>'
        for h, ic, p, href, btn in d["extra"])
    others = [x for x in (1, 2, 3) if x != n]
    names = {1: "Day 1 · Chat", 2: "Day 2 · Beyond chat", 3: "Day 3 · Capstone"}
    links = [(names[o], f"coded-alshaya-day-{o}.html", "Day plan", False, "") for o in others]
    links += [(f"Day {n} slide deck", f"coded-alshaya-day-{n}-deck.html", "Slides", False, ' target="_blank"'),
              (f"Day {n} hands-on lab", f"coded-alshaya-day-{n}-lab.html", "Lab", False, "")]
    links += [(a, b, c, dl, "" if dl or not b.startswith("http") else ' target="_blank" rel="noopener"') for a, b, c, dl in d["res"]]
    links += [("Programme overview", "index.html", "Overview", False, "")]
    res = "\n".join(
        f'<a class="res" href="{href}"{" download" if dl else ""}{attr}><span class="res-ic">{I_LINK}</span>'
        f'<span class="res-nm">{esc(nm)}</span><span class="res-tag">{esc(tag)}</span></a>'
        for nm, href, tag, dl, attr in links)
    body = f'''  <div class="wrap">
    <div class="topbar"><a class="back" href="index.html"><span class="ar">←</span> Back to the programme</a></div>
  </div>

  <div class="wrap hero-wrap">
    <div class="d-hero h-d{n}">
      <div class="d-hero-top">
        <span class="cat-pill"><span class="dot"></span> {d["pill"]}</span>
        <div class="d-logos"><span class="partner-mark">CODED × ALSHAYA</span></div>
      </div>
      <h1>{esc(d["title"])}</h1>
      <p class="lede">{esc(d["lede"])}</p>
      <div class="d-meta">
        <span>{I_CAL} {d["date"]}</span>
        <span>{I_CLK} 1:00 – 5:00 PM (Kuwait)</span>
        <span>{I_PIN} CODED Campus, Kuwait</span>
      </div>
    </div>
  </div>

  <div class="wrap">
    <div class="d-grid">
      <div class="d-main">
        <section class="panel">
          <h2>Day brief</h2>
          <p class="brief">{esc(d["brief"])}</p>
        </section>
        <section class="panel">
          <h2>Run of show · 1:00 to 4:00 PM</h2>
          <p class="muted">Led by Ali Taqi. A guide, not a script: timings flex to the room.</p>
          <ol class="ros">
{chr(10).join(ros)}
          </ol>
        </section>
        <section class="panel impl-panel">
          <h2>Implementation hour · 4:00 to 5:00 PM</h2>
          <p class="lead-by">Led by Ahmad Maher · hands-on</p>
          <ol class="ros">
{impl}
          </ol>
          <p class="muted">Every task comes with fictional sample material, so nobody uploads real tenant, salary or contract records. The steps are the last task in the Day {n} lab.</p>
          <a class="slides-btn" href="coded-alshaya-day-{n}-lab.html#t{d["impl_task"]}"><span>Open the implementation-hour task</span> <span class="ar">→</span></a>
        </section>
      </div>

      <aside class="d-side">
        <section class="panel">
          <h3>What you'll leave able to do</h3>
          <ul class="leave">
{leave}
          </ul>
        </section>
        <section class="panel">
          <h3>What we'll cover</h3>
          <div class="chips">{chips}</div>
        </section>
        <section class="panel cta-panel">
          <div class="cta-ico">{I_DECK}</div>
          <h3>Day {n} slides</h3>
          <p>{esc(d["deck_note"])} {d["slides"]} slides.</p>
          <a class="slides-btn" href="coded-alshaya-day-{n}-deck.html"><span>Open the slides</span> <span class="ar">→</span></a>
        </section>
        <section class="panel cta-panel">
          <div class="cta-ico">{I_LAB}</div>
          <h3>Day {n} hands-on lab</h3>
          <p>{esc(d["lab_note"])}</p>
          <a class="slides-btn" href="coded-alshaya-day-{n}-lab.html"><span>Launch the lab</span> <span class="ar">→</span></a>
        </section>
        {extra}
        <section class="panel">
          <h3>Resources &amp; links</h3>
          <div class="res-list">
{res}
          </div>
        </section>
      </aside>
    </div>
  </div>
'''
    return SHELL.replace("{{TITLE}}", f"Day {n} · {esc(d['pill'].split(' · ')[1].capitalize())} · CODED × Alshaya").replace("{{BODY}}", body)

def counts(n):
    deck = (SITE / f"coded-alshaya-day-{n}-deck.html").read_text()
    lab  = (SITE / f"coded-alshaya-day-{n}-lab.html").read_text()
    slides = len(re.findall(r'<div class="slide(?: active)?" id=', deck))
    titles = re.findall(r'"title": ?"([^"]*)"', lab.split("const TASKS = ", 1)[1].split("\n", 1)[0])
    impl = next(i for i, t in enumerate(titles) if t.startswith("Implementation hour")) + 1
    return slides, impl

if __name__ == "__main__":
    for d in DAYS:
        d["slides"], d["impl_task"] = counts(d["n"])
        (SITE / f"coded-alshaya-day-{d['n']}.html").write_text(page(d))
        print(f"wrote coded-alshaya-day-{d['n']}.html · deck {d['slides']} slides · lab {d['impl_task']} tasks")
