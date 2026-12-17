# -*- coding: utf-8 -*-
"""Day 3 capstone lab. Task N = deck slide C3.N and deep link #tN.
6 pairs; each picks one of the 7 scenario workbooks (S1 to S7) or the Own option (their menu task from the
implementation hours). Guided flows (see lab_kit.py); the scenario choice made in C3.1 carries through C3.6.
Task 8 is Ahmad Maher's implementation hour: the 30-day plan, the feedback survey and the close."""
from lab_kit import *
from task_menu import MENU
from capstone_data import SCENARIOS, SCN, CAPSTONE_INSTRUCTIONS, FEEDBACK

SC_OPTS = list(SCENARIOS) + ["Own"]
NOT_OWN = {"key": "sc", "not": ["Own"]}
OWN     = {"key": "sc", "is": ["Own"]}
TASK_IDS = [m["id"] for m in MENU]
SC      = CHOOSE("Your scenario (already chosen in C3.1; change it only if you switched).", "sc", SC_OPTS)
SAME    = {"t": "Go back to the chat in your Capstone Project where you wrote the brief."}

def per_sc(make_s, own):
    """{S1..S7: text from SCN, Own: own text}."""
    d = {s: make_s(*SCN[s]) for s in SCENARIOS}
    d["Own"] = own
    return d

def scenario_html(s):
    title, dept, situation, initiative, data, watch, _ = SCENARIOS[s]
    return (f"<b>{title}</b> · {dept}\n\n<b>The situation.</b> {situation}\n\n<b>Your initiative.</b> {initiative}\n\n"
            f"<b>Your data.</b> {data}\n\n<b>Watch out.</b> {watch}\n\nEvery workbook has exactly one planted "
            "inconsistency. The checker's first job is to find it.")

def facts(m):
    return (f"TIME FACTS (for the capstone)\nTask: {m['task']}\nBy hand: {m['time']}\n"
            "With Claude: about 5 minutes to run, plus 5 minutes to check\n"
            "Steps Claude now does: reads the source, drafts the output, formats the file\n"
            "Checks I still do: every number and name against the source; tone; anything marked to confirm")

TASKS = [
# ------------------------------------------------------------------ C3.1
{"app": "Pair · planning", "title": "C3.1 · Plan: pick your scenario and set up the Project",
 "intro": "Ten minutes. Choose a scenario workbook, or Own to use the menu task you set up in the implementation hours. "
          "Then set up a Capstone Project and split the work.",
 "flow": [
  CHOOSE("Choose your scenario. Tell Ali, so no two pairs take the same one. Choose <b>Own</b> only if you built a "
         "Project and skill for a menu task in the implementation hours.", "sc", SC_OPTS),
  {"t": "Read your scenario together.", "by": "sc", "when": NOT_OWN,
   "show": {s: scenario_html(s) for s in SCENARIOS}},
  {"t": "Download your workbook.", "by": "sc", "when": NOT_OWN,
   "download": {s: [{"label": SCENARIOS[s][6], "href": SCENARIOS[s][6]}] for s in SCENARIOS}},
  CHOOSE("Choose your menu task.", "task", TASK_IDS, when=OWN),
  OPEN(),
  {"t": "Click <b>Projects</b>, then <b>New project</b>. Name it <b>Capstone</b>."},
  {"t": "Edit the Project instructions. Copy these, paste them and save.", "when": NOT_OWN, "copy": CAPSTONE_INSTRUCTIONS},
  {"t": "Edit the Project instructions. Copy these, paste them and save.", "when": OWN, "by": "task",
   "copy": {m["id"]: m["instructions"] for m in MENU}},
  {"t": "In the Project's knowledge area, click <b>+</b> (Add content) and upload the workbook from step 3.", "when": NOT_OWN},
  {"t": "In the Project's knowledge area, click <b>+</b>, then <b>Add text content</b>. Copy this sample material, paste it "
        "and save.", "when": OWN, "by": "task", "copy": {m["id"]: m["source"] for m in MENU}},
  {"t": "Add the time facts the same way: <b>+</b>, then <b>Add text content</b>. Copy, paste, save.", "when": OWN,
   "by": "task", "copy": {m["id"]: facts(m) for m in MENU}},
  {"t": "Start a chat inside the Project. Copy this and send it, to check Claude can read your files.", "by": "sc",
   "copy": per_sc(lambda i, a, cl: "From the README sheet, what is this workbook about, in three lines?",
                  "Summarize the task this Project is set up for, and the time facts, in three lines.")},
  {"t": "Decide who builds and who checks each of the five deliverables. Write your initials.",
   "inputs": [{"label": "Brief (Word)", "ph": "builder / checker"}, {"label": "Dashboard", "ph": "builder / checker"},
              {"label": "Slide deck", "ph": "builder / checker"}, {"label": "Email and FAQ", "ph": "builder / checker"},
              {"label": "Skill or Project", "ph": "builder / checker"}]},
 ],
 "expect": "A scenario you both understand, a Capstone Project that can read your files, and a builder and a checker for "
           "every deliverable."},

# ------------------------------------------------------------------ C3.2
{"app": "Claude · Word file", "title": "C3.2 · Executive brief (.docx)",
 "intro": "One page a director reads in 90 seconds: situation, findings, recommendation, plan, next steps. Delivered as a "
          "Word file. About 20 minutes.",
 "flow": [
  OPEN("Open Claude, open your <b>Capstone</b> Project and start a new chat inside it."),
  SC,
  {"t": "Copy this prompt and send it.", "by": "sc", "copy": per_sc(
    lambda i, a, cl: (f"Goal: a one-page executive brief recommending {i}. Context: the operations director decides next "
                      "week and reads it in 90 seconds. Source: the workbook in this Project only. Expectations: sections "
                      "for situation, three key findings with numbers, recommendation, implementation, next steps; name the "
                      "sheet for every number; list anything that does not add up; create it as a downloadable .docx file."),
    "Goal: a one-page executive brief recommending that our team hands the task this Project is set up for to an AI tool "
    "every time it comes up. Context: my manager decides next week and reads it in 90 seconds. Source: the instructions, "
    "sample material and time facts in this Project. Expectations: sections for the task today, what Claude does, time "
    "saved, risks and the checks we keep, next steps; plain English; as a downloadable .docx file.")},
  CHECK("Look at Claude's answer.",
        [("Yes", "Click the file card to download it and open it in Word.", True),
         ("No, only text", "Send: “Create this as a downloadable Word (.docx) file.”", False)],
        q="Did you get a Word file?"),
  CHECK("Checker: pick three numbers in the brief. Find each one in the workbook (the brief names the sheet) or in the "
        "Project's time facts.",
        [("All three", "Good. Those are the numbers you can defend in the Q&A.", True),
         ("One or two", "Tell Claude which number is wrong and where the right one is. Ask for a corrected file.", False)],
        q="How many matched?"),
  CHECK("Read the list of things that do not add up at the end of the brief, and look at the workbook.",
        [("Yes, Claude found it", "Good. Confirm it in the workbook yourself, and mention it in your presentation.", True),
         ("We found it ourselves", "Excellent. That is the checker's job. Mention it in your presentation.", True),
         ("Not yet", "Send: “Check every total and every figure that appears on more than one sheet. List what does not match.”", False)],
        q="Did you find the planted inconsistency?", when=NOT_OWN),
  {"t": "Write down where the inconsistency is.", "when": NOT_OWN,
   "inputs": [{"label": "Sheet and figure", "ph": "for example: Summary sheet total vs detail sheet"}]},
  {"t": "Copy this, send it, and download the final version.",
   "copy": "Cut this to one page. Keep the recommendation near the top. Create it again as a downloadable .docx file."},
 ],
 "expect": "A one-page .docx brief where every number traces to your data."},

# ------------------------------------------------------------------ C3.3
{"app": "Claude · Artifact", "title": "C3.3 · Dashboard or chart with insights",
 "intro": "Three charts that prove your recommendation, each with one written insight. Built as an Artifact. About 15 minutes.",
 "flow": [
  SAME,
  SC,
  {"t": "Copy this prompt and send it.", "by": "sc", "copy": per_sc(
    lambda i, a, cl: ("Build a dashboard Artifact from the workbook in this Project: three key numbers at the top, then one "
                      f"chart for each of these: {cl[0]}; {cl[1]}; {cl[2]}. Under each chart, one sentence of insight. Show "
                      "the rows behind each chart in a small table I can check."),
    "Build a dashboard Artifact from the time facts in this Project: time by hand against time with Claude for one run and "
    "for 12 runs; a chart comparing the two; the steps Claude now does and the checks I still do, side by side. Under the "
    "chart, one sentence of insight.")},
  CHECK("Checker: for each chart, take one number from the small table under it and find it in the workbook (or the time facts).",
        [("Yes, all", "Good. Every chart now has a number you can defend.", True),
         ("Not all", "Send: “Show me the exact rows behind this chart.” Fix or remove that chart.", False)],
        q="Did the numbers match?"),
  {"t": "Copy this and send it to tidy the dashboard.",
   "copy": "Remove any chart that does not support the recommendation in the brief, and make the three key numbers larger."},
 ],
 "expect": "A dashboard with checked numbers and one insight under each chart."},

# ------------------------------------------------------------------ C3.4
{"app": "Claude · PowerPoint file", "title": "C3.4 · Slide deck (.pptx)",
 "intro": "Six slides for your 8-minute presentation, as a PowerPoint file. Same story as the brief. About 15 minutes.",
 "flow": [
  SAME,
  {"t": "Copy this request and send it.",
   "copy": "Using the brief and dashboard in this chat, create a 6-slide PowerPoint (.pptx) for an 8-minute presentation: "
           "title, problem, evidence (with the key chart numbers), recommendation, plan and cost, next steps. Add speaker "
           "notes to every slide so either of us can present it."},
  CHECK("Download the file and open it in PowerPoint.",
        [("Yes", "Good.", True), ("No, only text", "Send: “Create it as a downloadable .pptx file.”", False)],
        q="Did the .pptx open?"),
  CHECK("Checker: compare the numbers on the evidence slide with the dashboard.",
        [("Yes", "Good. The deck and the brief now tell the same story.", True),
         ("No", "Fix them in PowerPoint before you present.", False)],
        q="Do they match?"),
  {"t": "Decide who presents which slides.",
   "inputs": [{"label": "Slides 1 to 3", "ph": "name"}, {"label": "Slides 4 to 6", "ph": "name"}]},
 ],
 "expect": "A 6-slide .pptx that matches the brief, with the numbers checked and the speakers agreed."},

# ------------------------------------------------------------------ C3.5
{"app": "Claude · communication pack", "title": "C3.5 · Communication pack: internal email + FAQ",
 "intro": "The decision is made; now people need to hear it. An internal email and an FAQ for the people affected. Same "
          "facts as the brief, no new promises. About 12 minutes.",
 "flow": [
  SAME,
  SC,
  {"t": "Copy this prompt and send it.", "by": "sc", "copy": per_sc(
    lambda i, a, cl: (f"Using the brief in this chat: 1) an internal email to staff announcing {i}, under 200 words, clear "
                      f"and calm; 2) an FAQ with 6 to 8 questions that {a} will ask, with short answers and no promise or "
                      "date that is not in the brief. Put both in one downloadable .docx file."),
    "Using the brief in this chat: 1) an internal email to my team announcing that we will hand this task to an AI tool, "
    "under 200 words, clear and calm; 2) an FAQ with 6 to 8 questions my colleagues will ask (about accuracy, data safety "
    "and who checks the work), with short answers and no promise that is not in the brief. Put both in one downloadable "
    ".docx file.")},
  CHECK("Checker: read the email and the FAQ next to the brief.",
        [("Yes", "Good. One story across all your documents.", True),
         ("No", "Send: “Remove anything in the email or FAQ that is not in the brief.”", False)],
        q="Do they use only facts and dates from the brief?"),
  {"t": "Download the .docx file."},
 ],
 "expect": "An email and an FAQ that tell exactly the same story as the brief."},

# ------------------------------------------------------------------ C3.6
{"app": "Claude · skill or Project", "title": "C3.6 · Make it reusable: one skill or Project",
 "intro": "If this work came back next month, what would you keep? Turn it into a skill or a tidy Project, so next time takes "
          "minutes. About 10 minutes.",
 "flow": [
  SAME,
  CHOOSE("Choose what to make.", "reuse", ["A skill", "A Project"]),
  {"t": "Copy this request and send it.", "by": "reuse", "copy": {
    "A skill": "Turn what we did in this chat into a skill for next month: the steps, the checks and the output formats. Do "
               "not ask me questions: use sensible defaults and list them. Write the SKILL.md and package it as a ZIP I can upload.",
    "A Project": "Rewrite this Project's instructions so that next month a colleague can produce the same brief, dashboard, "
                 "deck and communication pack from a new file, with the same checks."}},
  {"t": "Download the ZIP. Open <b>Customize</b> › <b>Skills</b>, click <b>+</b> and add it.",
   "when": {"key": "reuse", "is": ["A skill"]}},
  {"t": "Copy Claude's new instructions into the Capstone Project's instructions and save.",
   "when": {"key": "reuse", "is": ["A Project"]}},
  {"t": "Test it: start a new chat in the Project, copy this and send it.",
   "copy": "Using the skill or instructions we just made, create next month's version of the executive brief, and list what "
           "you would need from me that is not in this Project."},
  CHECK("Read the result.",
        [("Yes", "That is the capstone's real value: next month this takes minutes.", True),
         ("Partly", "Ask Claude to add the missing step to the skill or the instructions.", False)],
        q="Did it follow the same steps and checks?"),
 ],
 "expect": "One reusable skill or Project that repeats today's work, tested once."},

# ------------------------------------------------------------------ C3.7
{"app": "Pair · present", "title": "C3.7 · Present: about 8 minutes per pair",
 "intro": "7 minutes to present, then one question from the room. Show the work, not the tool.",
 "flow": [
  {"t": "Use this running order.",
   "show": "1 min · Problem: what the data says is wrong\n2 min · Evidence: your dashboard and the numbers you checked, "
           "including the inconsistency\n2 min · Recommendation and plan: what, who, when, cost\n1 min · How Claude did it: "
           "your Project, files and skill. What took minutes instead of hours?\n1 min · Next steps: the first three moves"},
  {"t": "Write who says what.", "inputs": [{"label": "Problem and evidence", "ph": "name"}, {"label": "Recommendation, plan, how, next steps", "ph": "name"}]},
  CHECK("Practice the answer to the most common question: “How do you know that number is right?”",
        [("Yes, for both", "Ready.", True), ("Not yet", "Look at the checker's notes from C3.2 and C3.3.", False)],
        q="Can you answer it for your two biggest numbers?"),
 ],
 "expect": "A clear presentation where both of you speak and every number can be traced."},

# ------------------------------------------------------------------ implementation hour
{"app": "Implementation hour · with Ahmad", "title": "Implementation hour · Your 30-day plan",
 "intro": "4:00 to 5:00 PM, led by Ahmad Maher. Pick three menu tasks you will hand to Claude in the next 30 days. Claude "
          "turns them into a one-page plan. Then the feedback survey, and we close.",
 "flow": [
  {"t": "Read the 10 menu tasks.",
   "show": "\n".join(f"{m['id']} · {m['task']} ({m['dept']}, by hand: {m['time']}, source: {m['src']})" for m in MENU)},
  CHOOSE("Pick three tasks, in order: first the one for week 1, then weeks 2 to 3, then week 4.", "plan", TASK_IDS, multi=3,
         slots=["week 1", "weeks 2 to 3", "week 4"],
         details={m["id"]: f"{m['id']} {m['task']} (source: {m['src']}; by hand: {m['time']})" for m in MENU}),
  OPEN(),
  {"t": "Copy this request. It already lists your three tasks. Paste it and send it.",
   "copy": "Make me a one-page 30-day plan as a .docx file. These are the three tasks I will hand to an AI tool, from the "
           "workshop task menu: {{plan}}. For each task give: the start date (first working day of the week, starting "
           "Sunday 27 December 2026), the source, the tool to use (chat prompt, Project, skill or scheduled task), the time "
           "by hand, and one check I must always do myself."},
  CHECK("Look at Claude's answer.",
        [("Yes", "Download it. That is your plan for the next 30 days.", True),
         ("No, only text", "Send: “Create this as a downloadable Word (.docx) file.”", False)],
        q="Did you get the plan as a Word file?"),
  {"t": "Fill in the workshop feedback survey. It takes about 5 minutes.", "link": {"label": "Open the feedback survey", "href": FEEDBACK}},
  {"t": "Close: share your week 1 task with the room."},
 ],
 "expect": "A one-page 30-day plan with three tasks, and the feedback survey submitted."},
]

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-3-lab.html", 3, "Day 3 Capstone Lab · CODED × Alshaya",
          "Day 3 · Capstone Lab", "alshaya_c4_day3",
          "Builder and checker: for every deliverable, one of you builds and the other checks the numbers.")
