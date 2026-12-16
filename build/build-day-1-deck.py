# -*- coding: utf-8 -*-
"""Day 1 deck · Chat. Cohort 4 (22 Dec 2026), 1:00 to 4:00 PM, then Ahmad's implementation hour.

Sequence: welcome + roadmap -> MAP pre-test -> trained knowledge vs web search -> robot-cat
describe-and-draw -> Goal / Context / Source / Expectations -> break -> uploads (PDF, Excel,
screenshot) -> Artifacts and files (calculator, dashboard, deck, Word) -> implementation hour.
Every concept has one short exercise; slide Lx.y = lab task #y in coded-alshaya-day-1-lab.html.
"""
from deck_kit import *

LAB  = "coded-alshaya-day-1-lab.html"
PRE  = "https://portal.joincoded.com/sv/alshaya-map-test-ai-in-workflow-pre-map"
IMG  = SITE / "microsoft-prompt-framework.png"
MSFT = ("https://support.microsoft.com/topic/"
        "f6c3b467-f07c-4db1-ae54-ffac96184dd5")

S = []
def add(sid, label, html, attrs="", notes=""):
    S.append((sid, label, html, attrs, notes))

# ------------------------------------------------------------------ opening
add("cover", "Title", cover(1, "Claude Takes the", "Manual Work",
    "Day 1 · Chat. Ask well, give Claude your files, and get finished work back.",
    "Tuesday 22 December 2026"),
    notes="Doors open at 12:50. Have Claude open on the projector before anyone sits down.\n\n"
          "Ask everyone to log in to their own Claude account now, on their laptop. Check the room: "
          "every trainee should see the Claude chat box before 1:05.")

add("s1", "Welcome", pad(
 '<div class="topic-tab b">Welcome</div>\n'
 '<h2 class="demo-h b">Claude can take over the <span class="hl">manual parts</span> of your job.</h2>\n'
 '<p class="lead b">Three days. One tool. Your own files.</p>'),
 notes="This is the message of the whole course. Say it plainly and come back to it every day.\n\n"
       "Introduce yourself (Ali Taqi, 1:00 to 4:00 PM) and Ahmad Maher, who leads the hands-on "
       "implementation hour from 4:00 to 5:00 PM every day.\n\n"
       "Point out: you have Claude accounts, no email or Office connectors, and file creation is on. "
       "So everything today comes from what you paste or upload.")

add("s2", "Your manual tasks", question(
 "Open Claude now",
 'Type this into Claude: <span class="hl">“I work in [your department]. Which parts of my week could you take over?”</span>',
 extra='''  <div class="taskcap b">
    <div class="taskrow">
      <input id="taskInput" type="text" autocomplete="off" spellcheck="false"
             placeholder="Type a task someone reads out, then press Enter…">
      <button id="taskAdd" type="button">Add</button>
    </div>
    <div class="taskchips" id="taskList"></div>
    <div class="taskempty" id="taskEmpty">answers appear here</div>
    <button class="taskclear" id="taskClear" type="button">Clear all</button>
  </div>'''),
 notes="First minute with Claude. Everyone types the prompt on the slide with their own department.\n\n"
       "Take 4 or 5 answers from the room (one per department if you can: HR, Finance, BD, engineering, "
       "admin) and type them into the box. These come back at 4:00 PM, when Ahmad asks each trainee for "
       "three manual tasks.")

add("roadmap", "Three-day roadmap", roadmap("Three days, <span class=\"hl\">one direction</span>", [
  ("Day 1 · Tue 22 Dec", "Chat", ["Ask well: web search and Goal, Context, Source, Expectations",
                                  "Upload PDFs, spreadsheets and screenshots",
                                  "Get back calculators, dashboards, decks and Word files"]),
  ("Day 2 · Wed 23 Dec", "Beyond chat", ["Voice, memory and instructions",
                                         "Projects for your department",
                                         "Skills and scheduled tasks"]),
  ("Day 3 · Thu 24 Dec", "Capstone", ["Build a full work package in pairs",
                                      "Present it in 8 minutes",
                                      "Leave with a 30-day plan"]),
 ], now=1),
 notes="Every day runs 1:00 to 4:00 PM with Ali, then 4:00 to 5:00 PM implementation with Ahmad.\n\n"
       "Day 1 is everything inside a chat. Day 2 makes Claude remember and repeat your work. Day 3 you "
       "use all of it on a real workflow from your own department.")

add("map", "MAP pre-test", task("MAP", "Pre-course check", 30, None, 0, [
  ("Open the link Ali shares", "A short knowledge check. It is not graded."),
  ("Work alone, no Claude", "We want to see where you start."),
  ("Keep moving", "30 minutes is enough. Do not stay on one question."),
 ], lead="30 minutes · before we teach anything", pill="Assessment",
 note="Link on the Day 1 page · portal survey"), ' data-exmin="30"',
 notes=f"Share the MAP pre-test link: {PRE} (also on the Day 1 page under 'Before we start').\n\n"
       "Do not review answers today. The same paper comes back on Day 3, and the difference between the "
       "two scores is what the client report uses.")

# ------------------------------------------------------------------ 01 asking questions
add("sec1", "01 · Asking", section("01", "Asking Claude Questions"))

add("know", "Two ways Claude answers", comparison("Two ways Claude <span class=\"hl\">answers</span>",
 "Trained knowledge", "What Claude learned before its training ended. Fast and broad, but it can be "
 "out of date and it shows no sources.",
 "Web search", "Claude searches the web first, then answers with links. Use it for anything recent, "
 "local or that changes often.",
 "Recent or specific? <b>Turn on web search, then open the links.</b>"),
 notes="Show where web search is switched on: the + button under the chat box, then Web search. In the "
       "newer Claude layout there is no switch and Claude searches by itself; then say 'search the web' or "
       "'answer only from what you already know, do not search'.\n\n"
       "Simple rule for the room: general know-how comes from trained knowledge; prices, regulations, news, "
       "and anything from this year need web search and a quick look at the sources.")

add("l11", "L1.1 · Web search", task("L1.1", "With and without web search", 7, LAB, 1, [
  ("Turn web search off", "Ask about something from this week in your field."),
  ("Turn web search on", "Ask the same question in a new chat."),
  ("Compare the two answers", "Which one is current? Which one shows sources?"),
 ]), ' data-exmin="7"',
 notes="Role ideas are in the lab: Kuwait construction material prices this month (engineering), a new "
       "labor or residency rule (HR), this week's KWD exchange rates (Finance), new retail openings in "
       "Kuwait (BD), public holidays for the coming year (admin).\n\n"
       "Debrief: the answer without web search often sounds confident and is out of date. That is the "
       "first 'always check' moment of the day.")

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
 '</div>'), ' data-exmin="2"',
 notes="This is the lead-in to the prompt framework, so keep it to 15 minutes in total.\n\n"
       "Round 1: no questions. Round 2: the drawer may ask questions. Point out after round 2 that the "
       "questions the drawer asked are exactly the parts of a good prompt.")

add("drawshape", "The shape",
 '<div class="bg-grid"></div><div class="blob b1"></div>'
 '<div class="shapestage">\n'
 '  <div class="ph-eyebrow b">Describer only · drawer, eyes on the board</div>\n'
 '  <div class="shapebox b">\n'
 '    <button class="shapebtn" id="shapeBtn" type="button">Show the shape</button>\n'
 f'    <div class="shapewrap" id="shapeWrap">{SHAPE_SVG}</div>\n'
 '  </div>\n</div>', ' data-exmin="2"',
 notes="Click 'Show the shape' only when the drawer is facing the board. The shape hides again when you "
       "leave the slide.")

add("drawpoint", "The segue", pad(
 '<div class="bridge-tag tech b">What just happened</div>\n'
 '<h2 class="demo-h b">Vague words in.<br><span class="hl">Vague drawing out.</span></h2>\n'
 '<div class="exs">\n'
 '  <div class="exline bad b"><span class="xm">✗</span><div>“Draw a cat on a wheel with a balloon.”</div></div>\n'
 '  <div class="exline good b"><span class="xm">✓</span><div>“A square robot cat head, two triangle ears, '
 'an antenna, one X eye, one round eye, riding one large wheel, balloon in its raised right arm.”</div></div>\n'
 '</div>\n'
 '<div class="keyline b">The drawer is the AI. It can only draw what you actually described. '
 '<b>It cannot see what is in your head.</b></div>'),
 notes="Land the line on the slide, then move straight to the framework: 'So how do we describe what is "
       "in our head, every time? Microsoft uses four parts.'")

# ------------------------------------------------------------------ 02 Goal / Context / Source / Expectations
add("sec2", "02 · The framework", section("02", "Goal · Context · Source · Expectations"))

add("gcse", "The framework image", image_slide("Microsoft's prompt framework",
 "Four parts of a <span class=\"hl\">good prompt</span>", IMG,
 "Microsoft prompt framework: Goal, Context, Source, Expectations",
 f'Image: Microsoft, “Get started writing prompts in Microsoft Copilot”. <a href="{MSFT}" target="_blank" rel="noopener">support.microsoft.com</a>',
 footer="Microsoft wrote it for Copilot. <b>The same four parts work in Claude.</b>"),
 notes="Read the example sentence on the image out loud and point to each color.\n\n"
       "Goal: what response you want. Context: why you need it and who is involved. Source: which "
       "information or samples to use. Expectations: how the response should be delivered.")

add("gcse4", "The four parts", gridcards("The four parts, <span class=\"hl\">in plain words</span>",
 [("🎯", "Goal", "What do you want back? A summary, a table, a letter, a file."),
  ("🧭", "Context", "Why do you need it, and who is involved or reading it?"),
  ("📎", "Source", "Which file, text or sample should Claude use?"),
  ("📐", "Expectations", "Length, format, tone, language, and file type.")],
 note="Miss a part and Claude guesses it. <b>The guess is rarely what you wanted.</b>"),
 notes="Keep this slide short. The next slide is the important one for this group.")

add("source", "Source = your files", reveal("📎", "No connectors? <span class=\"hl\">Source</span> is what you give it.",
 '<span class="al">Your accounts today</span>Claude cannot open your email, calendar or Office files. '
 'Source means the <b>files you upload</b> and the <b>text you paste</b>.',
 'If it is not in the chat, <b>Claude does not have it.</b>'),
 notes="This is the practical heart of the course for these accounts. Connectors exist (Day 2 demo) but "
       "these accounts do not have them.\n\n"
       "So every good prompt this week ends with something attached or pasted: a PDF, a spreadsheet, a "
       "screenshot, an email you copied, a sample of last month's report.")

add("gcsex", "Weak vs strong", comparison("One request, <span class=\"hl\">two prompts</span>",
 "Weak", "“Write a reminder about the late rent payments.”",
 "Goal · Context · Source · Expectations",
 "<b>Goal:</b> a reminder letter to tenants with overdue rent. "
 "<b>Context:</b> I am in the finance team; this is the second reminder. "
 "<b>Source:</b> use the attached list of overdue units. "
 "<b>Expectations:</b> polite but firm, under 150 words, English and Arabic."),
 notes="Ask the room which part changed the result the most. Usually it is Source: with the list attached, "
       "Claude can name the right units and amounts.")

add("l12", "L1.2 · Rewrite a weak prompt", task("L1.2", "Fix a weak prompt", 10, LAB, 2, [
  ("Pick the weak prompt for your role", "HR, Finance, BD, engineering or admin. It is in the lab."),
  ("Rewrite it with all four parts", "Goal, Context, Source, Expectations."),
  ("Run both in Claude", "Compare the two answers side by side."),
 ]), ' data-exmin="10"',
 notes="Cohort 3 asked for more framework practice with their own job roles, so every role has its own "
       "weak prompt in the lab and a builder that assembles the four parts.\n\n"
       "Walk the room. The most common gap is Source: people describe the data instead of pasting it.")

add("break1", "Break", brk("Ten-minute break", 10), ' data-min="10"',
 notes="2:30 to 2:40 PM. Restart on time: the upload section has three exercises.")

# ------------------------------------------------------------------ 03 uploads
add("sec3", "03 · Your files", section("03", "Give Claude Your Files"))

add("uploads", "What you can upload", gridcards("What you can <span class=\"hl\">give Claude</span>",
 [("📄", "PDFs", "Reports, contracts, policies. Ask for a summary, a table or a check."),
  ("📊", "Excel and CSV", "Ask questions of the data. Claude can calculate and chart."),
  ("🖼️", "Screenshots", "Forms, tables, error messages. Claude reads the picture."),
  ("✍️", "Pasted text", "Emails, notes, minutes. Copy, paste, ask.")],
 note="Use the paperclip or drag the file into the chat. <b>Sample files only today.</b>"),
 notes="All files today are fictional samples, safe to upload. Back at work, follow your company's rules on "
       "what may go into an outside AI tool. When unsure, ask your manager or IT first.")

add("check", "Always check", reveal("🔍", "Always <span class=\"hl\">check Claude's work</span>",
 'Claude reads fast and writes with confidence. It can still <b>misread a number</b>, miss a line, '
 'or repeat a mistake that is already in your file.',
 'You sign the work. <b>Check every number that matters against the source.</b>', caution=True),
 notes="The next exercise proves it: the quarterly report has five mistakes planted in it. Claude will "
       "summarize them as if they were true unless you ask it to check.")

add("l13", "L1.3 · PDF", task("L1.3", "Summarize the report, then find the faults", 10, LAB, 3, [
  ("Download the quarterly report", "Five pages, fictional data. Upload it to Claude."),
  ("Ask for a one-page summary", "Use Goal, Context, Source, Expectations."),
  ("Now ask Claude to check it", "There are five planted mistakes. Find as many as you can."),
 ]), ' data-exmin="10"',
 notes="Answer key: instructor/coded-alshaya-day-1-answer-key.html (not on the site).\n\n"
       "Debrief question: did the summary repeat any of the mistakes? Most will. That is the lesson: a "
       "summary is not a check. Ask for both.")

add("l14", "L1.4 · Excel", task("L1.4", "Ask questions of a spreadsheet", 8, LAB, 4, [
  ("Download the Day 2 dataset", "One workbook, six sheets, fictional data."),
  ("Upload it and ask three questions", "Use the questions for your role in the lab."),
  ("Check one answer yourself", "Open the sheet and confirm one number."),
 ]), ' data-exmin="8"',
 notes="Good questions to show if the room is slow: Which property had the lowest occupancy in June? "
       "How many high-priority maintenance tickets are still open? Which budget line is furthest over?\n\n"
       "Ask Claude to 'show the rows you used' when a number looks wrong.")

add("l15", "L1.5 · Screenshot", task("L1.5", "Read a screenshot", 7, LAB, 5, [
  ("Download the payment certificate image", "A screenshot of a contractor's table."),
  ("Upload it to Claude", "Ask it to turn the table into rows you can use."),
  ("Ask Claude to check the totals", "Does every line add up?"),
 ]), ' data-exmin="7"',
 notes="The image is site/alshaya-payment-certificate.png (fictional). One line amount does not equal "
       "quantity times rate (line 4: 1,240 m at KWD 3.250 should be KWD 4,030.000; the image shows 4,300.000), "
       "so the gross total is KWD 270 too high.\n\n"
       "Point: Claude can read a picture of a table, which saves retyping. It still needs to be asked to check.")

# ------------------------------------------------------------------ 04 artifacts and files
add("sec4", "04 · Get work back", section("04", "Artifacts and Files"))

add("artifacts", "Artifacts vs files", comparison("Two kinds of <span class=\"hl\">finished work</span>",
 "Artifact", "An interactive page inside the chat: a calculator, a dashboard, a chart. Use it, change it, share it.",
 "File", "A real Word, Excel or PowerPoint file you download, edit and send like any other file.",
 "Say which one you want in <b>Expectations</b>: “as an interactive calculator” or “as a .docx file”."),
 notes="Artifacts appear in a panel next to the chat. Files appear as a download card in the chat. Both "
       "come from the same kind of prompt; the difference is what you ask for in Expectations.")

add("l16", "L1.6 · Calculator", task("L1.6", "Build a pricing calculator", 8, LAB, 6, [
  ("Choose lease pricing or bid pricing", "Property or contracting. Prompts are in the lab."),
  ("Ask for an interactive calculator", "Say which inputs you want to change."),
  ("Test it with one real-looking case", "Check one result with your own calculator."),
 ]), ' data-exmin="8"',
 notes="Lease pricing: area in m², rent per m², service charge, rent-free months, yearly increase -> "
       "yearly and total lease value. Bid pricing: materials, labor, equipment, overhead %, margin % -> "
       "bid price.\n\n"
       "Ask one trainee to change an input live on the projector.")

add("l17", "L1.7 · Dashboard", task("L1.7", "Dashboard, chart and summary", 10, LAB, 7, [
  ("Upload the Day 2 dataset again", "Use the sheet for your role."),
  ("Ask for a dashboard with one chart", "Add a short written summary under it."),
  ("Check the chart against the sheet", "Does the biggest bar match the data?"),
 ]), ' data-exmin="10"',
 notes="Same spreadsheet as L1.4, so trainees see one file turned into a visual and a written summary.\n\n"
       "If the dashboard is busy, ask for 'three numbers at the top, one chart, three bullet points'.")

add("l18", "L1.8 · Slide deck", movable(task("L1.8", "Make a slide deck", 10, LAB, 8, [
  ("Use your L1.3 summary chat", "Claude already has the report."),
  ("Ask for a 5-slide PowerPoint file", "Say the audience and what each slide covers."),
  ("Download and open it", "Fix one slide by hand."),
 ])), ' data-exmin="10"',
 notes="If Day 1 runs long, skip this slide and the next one and start Day 2 with them (the Day 2 deck has "
       "them as its first exercise).\n\n"
       "Ask for '.pptx' by name. Claude creates the file in the chat; the trainee downloads it.")

add("l19", "L1.9 · Word file", movable(task("L1.9", "Make a Word document", 10, LAB, 9, [
  ("Pick a document for your role", "Memo, notice, report or letter."),
  ("Ask for a .docx file, not text", "Name headings, length and tone."),
  ("Download and open it in Word", "Check the facts before you would send it."),
 ])), ' data-exmin="10"',
 notes="The point is a real downloadable .docx, not a reply you copy out of the chat. If Claude answers "
       "in the chat instead, reply: 'Create this as a downloadable Word (.docx) file.'")

# ------------------------------------------------------------------ close + implementation hour
add("close", "Wrap", bullets("Today you made", "Real work, <span class=\"hl\">from your own files.</span>", [
  "A <b>Goal, Context, Source, Expectations</b> prompt for your role",
  "A <b>checked summary</b> of a report",
  "Answers from a <b>spreadsheet</b> and a <b>screenshot</b>",
  "A <b>calculator</b>, a <b>dashboard</b>, a <b>deck</b> and a <b>Word file</b>",
 ], footer="Tomorrow: make Claude remember you, and repeat your work."),
 notes="Quick round: each trainee names the one thing they will try at work this week.")

add("impl", "Implementation hour", bullets("4:00 to 5:00 PM · with Ahmad Maher", "Implementation hour", [
  "List <b>3 manual tasks</b> from your own week",
  "Pick one. Write a <b>Goal, Context, Source, Expectations</b> prompt",
  "Run it on a sample or made-up version of your file",
  "Produce a <b>file or Artifact</b> you could really use",
 ], footer="Use the 'Implementation hour' task at the end of the Day 1 lab."),
 notes="Hand over to Ahmad at 4:00. The capture from slide 3 is a good starting list.\n\n"
       "Reminder for the room: use sample or made-up data, never real tenant, salary or contract records.")

add("end", "End", endslide("End of Day 1", "See you", "tomorrow.",
    "Day 2 · Beyond chat: voice, memory, Projects, skills and scheduled tasks",
    "Wednesday 23 December 2026 · 1:00 – 5:00 PM"))

if __name__ == "__main__":
    build(S, "coded-alshaya-day-1-deck.html",
          "Day 1 · Chat · CODED × Alshaya", "coded-alshaya-day-1.html", "Day 1")
