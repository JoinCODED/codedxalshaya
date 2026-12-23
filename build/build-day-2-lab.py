# -*- coding: utf-8 -*-
"""Day 2 trainee lab · Beyond chat. Task N = deck slide L2.N and deep link #tN.
Guided flows (see lab_kit.py). Task 8 is Ahmad Maher's implementation hour; tasks 9 and 10 are Day 1's L1.8 and
L1.9, copied here with the finished files for anyone who missed them."""
import runpy, copy, pathlib
from lab_kit import *
from task_menu import MENU
from skills_data import skill_md

REPORT = [{"label": "alshaya-quarterly-operations-report.pdf", "href": "alshaya-quarterly-operations-report.pdf"}]
DATA   = [{"label": "alshaya-day-2-dataset.xlsx", "href": "alshaya-day-2-dataset.xlsx"}]
ROLE   = CHOOSE("Choose your role.", "role", ROLES)
M      = {m["id"]: m for m in MENU}
TASK_IDS = [m["id"] for m in MENU]
NEWCHAT = "Start a new chat: click <b>New chat</b> at the top of Claude's left sidebar."
TEST_Q = ("Draft a short update on our maintenance backlog for my manager. Facts (fictional): 40 open tickets across the "
          "portfolio, 11 of them older than 30 days, against a 5-day service standard; tenant complaints tripled this "
          "quarter; one contractor has stopped closing tickets.")

def PI(team, outputs):
    """Project instructions with nothing left to fill in."""
    return (f"You are the {team} assistant for a property development and contracting group in Kuwait. You help the "
            f"{team} team prepare {outputs}.\n"
            "Files to trust: the quarterly operations report and the Day 2 dataset in this Project (fictional). If a "
            "number is not in these files, say so. Never guess a figure.\n"
            "How to answer: plain English, short paragraphs or bullet points, tables for numbers, KWD with 3 decimals, "
            "dates as 22 Dec 2026. Name the file and the sheet or page for every number.\n"
            "Always end with: Check before sending, and list the numbers or facts I should verify.\n"
            "Never invent sources, names or numbers, or include personal data in an output.")

PROJ = {  # role: (project name, instructions, test question 1, test question 2)
 "HR": ("HR Assistant", PI("HR", "staff survey summaries, candidate summaries and staff notices"),
        "Which departments have the lowest overall satisfaction in the Employee Survey sheet?",
        "Summarize the candidates for the Property Manager role from the Candidates sheet."),
 "Finance": ("Finance Assistant", PI("finance", "budget notes, variance explanations and summaries for managers"),
        "Which budget lines are over budget in the Budget vs Actual sheet, and by how much?",
        "What does the quarterly report say about income, and does the dataset agree?"),
 "BD": ("Leasing Assistant", PI("business development", "leasing updates, occupancy summaries and tenant replies"),
        "Which property has the most vacant units in June 2026?",
        "Give me three talking points on occupancy for Sunday's leasing meeting."),
 "Engineering": ("Facilities Assistant", PI("facilities and engineering", "maintenance summaries, site reports and works notices"),
        "List the open high-priority maintenance tickets by property.",
        "What does the quarterly report say about construction and the handover date?"),
 "Admin": ("Operations Admin Assistant", PI("operations admin", "meeting minutes, notices and short summaries"),
        "How many maintenance tickets were raised each month in the Maintenance Log?",
        "Write a one-paragraph summary of the quarterly report for the staff newsletter."),
}

SKILL_DEFAULT = (
 "Help me create a skill called \"monthly-property-summary\". When I ask for a monthly property performance summary, "
 "the skill should: 1) read the occupancy and income, maintenance and budget data in my files; 2) for the month I name, "
 "calculate occupancy, monthly rent and collection rate for each property, and count open high-priority maintenance "
 "tickets per property; 3) add the portfolio budget variance from the Budget vs Actual sheet (one Q2 2026 table, not split by "
 "property); 4) write a one-page summary with a 3-line headline, a table per property, three risks and three actions; "
 "5) list every number with its sheet so I can check it; 6) create it as a downloadable .docx file. Do not ask me "
 "questions: use sensible defaults and list them at the end. Then write the SKILL.md and package the skill as a ZIP I "
 "can upload.")
SKILL_OPTS = ["Property summary", "HR", "Finance", "BD", "Engineering", "Admin"]
SKILL = {  # option: (what it is, skill prompt, test request to send inside the Project)
 "Property summary": ("Monthly property performance summary, using the dataset in your Project.", SKILL_DEFAULT,
     "Create the property performance summary for June 2026 from the Day 2 dataset in this Project."),
 "HR": ("Monthly staff announcement.", M["HR-2"]["skill"],
     "Write the January staff announcement from these facts:\n\n" + M["HR-2"]["source"]),
 "Finance": ("Monthly budget variance note.", M["FIN-1"]["skill"],
     "Create the budget variance note from this table:\n\n" + M["FIN-1"]["source"]),
 "BD": ("Reply to a leasing inquiry.", M["BD-1"]["skill"], "Reply to this inquiry:\n\n" + M["BD-1"]["source"]),
 "Engineering": ("Daily site report from rough notes.", M["ENG-1"]["skill"],
     "Write today's site report from these notes:\n\n" + M["ENG-1"]["source"]),
 "Admin": ("Meeting notes to an action list.", M["ADM-1"]["skill"], "Turn these notes into minutes:\n\n" + M["ADM-1"]["source"]),
}
WEEKLY = {
 "BD": "Every Sunday at 8:00 AM: search the web for Kuwait real estate and retail news from the past 7 days. Give me 5 bullet points, each with one line on why it matters to a property developer, and a source link for each.",
 "Engineering": "Every Sunday at 8:00 AM: search the web for Kuwait construction news from the past 7 days, including material prices and new regulations. Give me 5 bullet points with a source link each.",
 "HR": "Every Sunday at 8:00 AM: search the web for changes to Kuwait labor, residency and private-sector employment rules in the past 7 days. List each change, who it affects, and the source. Say clearly if nothing changed.",
 "Finance": "Every Sunday at 8:00 AM: search the web for this week's KWD exchange rates against USD and EUR and any Central Bank of Kuwait announcements. Give a short table and 3 bullet points, with sources.",
 "Admin": "Every Thursday at 2:00 PM: search the web for Kuwait public holidays, official closures and major events in the next 14 days. Give me a short table with dates and sources.",
}
SKILLS_TRY = {  # option: (skill name, what to send)
 "Minutes to actions": ("minutes-to-actions", "Use the minutes-to-actions skill on these notes:\n\n" + M["ADM-1"]["source"]),
 "Tenant notice": ("tenant-notice", "Use the tenant-notice skill with these facts:\n\n" + M["ENG-2"]["source"]),
 "Variance explainer": ("variance-explainer", "Use the variance-explainer skill on this table:\n\n" + M["FIN-1"]["source"]),
}

TASKS = [
# ------------------------------------------------------------------ L2.1
{"app": "Claude · voice", "title": "L2.1 · Dictate a prompt, then talk it through",
 "intro": "Two ways to use your voice. Dictation types your prompt for you. Voice chat is a spoken conversation. Use the "
          "Claude app on your phone. About 8 minutes.",
 "flow": [
  {"t": "Open the Claude app on your phone and sign in. No phone? Open Claude in the browser and use <b>Win + H</b> to "
        "dictate on Windows (on a Mac, press the <b>Fn</b> key twice)."},
  {"t": "Tap the <b>microphone</b> in the message box. Read this prompt aloud, slowly. Then stop the microphone.",
   "showLabel": "Read this aloud",
   "show": "Goal: a short reply to a tenant who asked when the car park lights will be fixed. Context: the contractor "
           "starts on Sunday. Source: the work takes three nights. Expectations: polite, under 80 words."},
  CHECK("Read the text that appeared in the message box.",
        [("Yes", "Good. Send it and read the reply.", True),
         ("A few words wrong", "Normal. Fix them by typing, then send. Dictation saves the typing, not the reading.", True)],
        q="Did the dictated text come out right?"),
  {"t": "Start voice mode: tap the <b>sound-wave</b> button next to the message box. Read this opening aloud.",
   "showLabel": "Say this to start",
   "show": "A contractor on my project is three weeks late. I meet them tomorrow at 9. Ask me questions one at a time, "
           "then help me plan what to say and what to ask for."},
  {"t": "Claude will ask you questions. Answer from these facts. If it asks something that is not here, say “not known”.",
   "showLabel": "Your facts (fictional)",
   "show": "Contractor: [CONTRACTOR B]\nProject: [PROPERTY C] fit-out\nWhy late: the joinery delivery slipped\n"
           "Contract: a penalty of KWD 250 per day after 14 days of delay\nThe tenant is paying for storage while they wait\n"
           "What I need: a firm new date and a recovery plan in writing"},
  CHECK("After about two minutes, stop voice mode and read the transcript in the chat.",
        [("Yes", "Good. You just prepared for a meeting by talking, in two minutes.", True),
         ("Not yet", "Say or type: “Summarize the plan in five bullet points.”", False)],
        q="Did Claude give you a plan for the meeting?"),
 ],
 "expect": "One dictated prompt sent, and one short voice conversation that ended in a plan.",
 "stretch": "In voice mode, say: “Now play the contractor, using the same facts. Push back on the penalty.” Practice the meeting."},

# ------------------------------------------------------------------ L2.2
{"app": "Claude · preferences and memory", "title": "L2.2 · Set your preferences, then compare",
 "intro": "Tell Claude once who you are and how you like answers. Then see how its answers change. About 10 minutes.",
 "flow": [
  OPEN(),
  {"t": "Copy this test question, paste it and send it. Keep the answer on screen.", "copy": TEST_Q},
  ROLE,
  {"t": "Open <b>Settings</b>: click your initials at the bottom of the left sidebar, then <b>Settings</b>. Open the "
        "<b>Profile</b> tab. Copy this text into the box about your personal preferences, and save.",
   "copy": {
    "HR": "I work in HR at a property and contracting group in Kuwait. Use plain, kind, formal English. Offer an Arabic version for staff notices. Never include personal data in examples.",
    "Finance": "I am a finance officer at a property developer in Kuwait. Use KWD with 3 decimals. Put numbers in tables. Keep answers short. Mark anything that is an estimate or an assumption.",
    "BD": "I work in business development for retail and mixed-use property in Kuwait. Write in a warm, professional tone. Keep emails under 150 words. Always end with a clear next step.",
    "Engineering": "I am a site engineer on fit-out and construction projects in Kuwait. Use metric units. Use headings and bullet points. Flag safety points first. Keep reports to one page.",
    "Admin": "I work in office administration at a property group in Kuwait. Use plain English. Use checklists and tables. Dates as 22 Dec 2026, times as 1:00 PM. Keep messages short."}},
  CHECK("Still in Settings, open <b>Memory</b> (on some accounts it is called <b>Your Claude</b>). Read what is switched "
        "on. Do not change anything.",
        [("Memory is on", "Claude can learn from your chats and look them up when you ask.", True),
         ("Memory is off", "Fine. Your profile preferences still apply to every chat.", True),
         ("I cannot find it", "Your account may not show it. Tell Ahmad and carry on: preferences still work.", True)],
        q="What do you see?"),
  {"t": NEWCHAT + " Copy the same test question again, paste it and send it.", "copy": TEST_Q},
  CHECK("Compare the two answers.",
        [("Yes, clearly", "That is your preferences at work, in every chat from now on.", True),
         ("A little", "Normal for a short question. The difference grows with longer tasks.", True),
         ("No change", "Check that you saved the preferences, then start one more new chat and try again.", False)],
        q="Did the second answer follow your preferences?"),
 ],
 "expect": "Your preferences saved, and you saw how they change Claude's answers.",
 "stretch": "Ask Claude: “What do you know about how I like to work?”"},

# ------------------------------------------------------------------ L2.3
{"app": "Claude · Projects", "title": "L2.3 · Build a department assistant",
 "intro": "A Project keeps instructions and files together, so every chat inside it starts ready. You will use this "
          "Project for the rest of the day. About 10 minutes.",
 "flow": [
  {"t": "Download both files.", "download": REPORT + DATA},
  OPEN(),
  ROLE,
  {"t": "In Claude's left sidebar, click <b>Projects</b>, then <b>New project</b>. Give it this name and create it.",
   "show": {k: f"<b>{v[0]}</b>" for k, v in PROJ.items()}},
  {"t": "On the Project page, find the <b>instructions</b> and click to edit them. Copy these instructions, paste them, and save.",
   "copy": {k: v[1] for k, v in PROJ.items()}},
  {"t": "In the Project's knowledge area, click <b>+</b> (Add content) and upload both files from step 1."},
  {"t": "Start a chat inside the Project (the message box on the Project page). Copy test question 1 and send it.",
   "copy": {k: v[2] for k, v in PROJ.items()}},
  CHECK("Read the answer.",
        [("Yes", "Your instructions are working: Claude uses the files and says where each number comes from.", True),
         ("No", "Check the instructions were saved and both files show in the Project. Then ask again.", False)],
        q="Did Claude name the file and sheet for its numbers?"),
  {"t": "Copy test question 2 and send it in the same chat.", "copy": {k: v[3] for k, v in PROJ.items()}},
  CHECK("Read the end of the answer.",
        [("Yes", "Good. Every answer in this Project now ends with what to check.", True),
         ("No", "Send: “Follow the Project instructions: end with what I should check.”", False)],
        q="Did it end with a list of things to check?"),
 ],
 "expect": "A Project with your instructions and two files, and two answers that follow your rules.",
 "stretch": "Add this line to the instructions: “Always answer in English, then give a two-line Arabic summary.” Ask question 1 again."},

# ------------------------------------------------------------------ L2.4
{"app": "Claude · skills", "title": "L2.4 · Write a skill for a recurring task",
 "intro": "A skill teaches Claude how to do one recurring task your way. Claude writes it for you from one prompt. About 10 minutes.",
 "flow": [
  OPEN(),
  CHOOSE("Choose the skill to build.", "skill", SKILL_OPTS),
  {"t": "This is what your skill will do:", "by": "skill", "show": {k: v[0] for k, v in SKILL.items()}},
  {"t": NEWCHAT + " Copy this prompt, paste it and send it.", "by": "skill", "copy": {k: v[1] for k, v in SKILL.items()}},
  {"t": "Only if Claude asks you a question: copy this reply and send it.", "copy": "Use sensible defaults and list them at the end."},
  CHECK("Look at the end of Claude's answer.",
        [("Yes", "Click it to download the ZIP. Do not open it.", True),
         ("No", "Send: “Package the skill as a ZIP file I can download.”", False)],
        q="Is there a ZIP file to download?"),
  {"t": "Add the skill: in Claude's left sidebar open <b>Customize</b>, then <b>Skills</b>. Click <b>+</b> (Add or Upload) "
        "and choose the ZIP you downloaded."},
  CHECK("Look at your skills list.",
        [("Yes", "Your skill is installed. Claude uses it when the task comes up.", True),
         ("No, I cannot add skills", "Your account may not allow skills yet. Tell Ahmad. Copy the SKILL.md text from the chat into your Project instructions instead.", False)],
        q="Does the new skill appear in the list?"),
  {"t": "Open your Project from L2.3 and start a chat inside it. Copy this test request and send it.", "by": "skill",
   "copy": {k: v[2] for k, v in SKILL.items()}},
  CHECK("Read the result.",
        [("Yes", "That is the point of a skill: the same steps and format every time, without a long prompt.", True),
         ("Not sure", "Ask: “Which skill did you use for this?”", True)],
        q="Did Claude follow the steps your skill describes?"),
 ],
 "expect": "A skill added to your account, and one result from it inside your Project.",
 "stretch": "Send the test request again with one fact changed. Does the format stay the same?"},

# ------------------------------------------------------------------ L2.5
{"app": "Claude · skills", "title": "L2.5 · Find a skill and try it",
 "intro": "You do not have to write every skill yourself. Here are three ready-made skills. You pick one, read it, add it, "
          "and try it. Only ever add skills from sources you trust. About 8 minutes.",
 "flow": [
  CHOOSE("Choose a skill.", "found", list(SKILLS_TRY)),
  {"t": "Read the skill. This is everything it tells Claude to do.", "by": "found",
   "show": {k: skill_md(v[0]).replace("<", "&lt;") for k, v in SKILLS_TRY.items()}},
  {"t": "Download the skill.", "by": "found",
   "download": {k: [{"label": f"alshaya-skill-{v[0]}.zip", "href": f"alshaya-skill-{v[0]}.zip"}] for k, v in SKILLS_TRY.items()}},
  OPEN("Open Claude. In the left sidebar open <b>Customize</b>, then <b>Skills</b>. Click <b>+</b> (Add or Upload) and "
       "choose the ZIP from step 3."),
  {"t": NEWCHAT + " Copy this and send it.", "by": "found", "copy": {k: v[1] for k, v in SKILLS_TRY.items()}},
  CHECK("Compare the answer with the skill you read in step 2.",
        [("Yes", "Good. A skill you trust saves you writing the same instructions again.", True),
         ("Partly", "Ask Claude: “Which step of the skill did you skip?”", False)],
        q="Did Claude follow the skill's steps and rules?"),
 ],
 "expect": "One skill you did not write, added and tried, with a clear yes or no on whether you would keep it.",
 "stretch": "Go back to step 1, choose a second skill, and try it too."},

# ------------------------------------------------------------------ L2.6
{"app": "Claude · scheduled tasks", "title": "L2.6 · Set up one repeating task",
 "intro": "A scheduled task runs on its own, every week. With no connectors, the best ones ask Claude to search the web: a "
          "weekly brief on what changed in your field. About 10 minutes.",
 "flow": [
  OPEN(),
  CHECK("Look at Claude's left sidebar.",
        [("Yes", "Click it, then go to step 3.", True),
         ("No", "Your account does not have scheduled tasks yet. Tell Ahmad and follow the steps on his screen.", False)],
        q="Do you see Scheduled?"),
  {"t": "Click <b>New task</b>, then <b>Create with Claude</b>."},
  ROLE,
  {"t": "Copy this task, paste it and send it.", "copy": WEEKLY},
  {"t": "Claude shows the schedule. Check the day, the time and the time zone (Kuwait, UTC+3). Then save the task."},
  CHECK("Click <b>Run now</b> (or run the task once) and read the result.",
        [("Yes", "Good. Every week you will get this brief, with sources to check.", True),
         ("No", "Edit the task and add: “Give a source link for every point.”", False)],
        q="Did the result include source links?"),
 ],
 "expect": "One scheduled task saved, and one test result you read.",
 "stretch": "Edit the task and add: “If a source is older than 7 days, leave it out.” Run it again."},

# ------------------------------------------------------------------ L2.7
{"app": "Claude · Project + skill", "title": "L2.7 · One task, start to finish, in your Project",
 "intro": "Everything together: your Project's instructions and files, your skill, and a finished file at the end. This is "
          "the shape of tomorrow's capstone. About 10 minutes.",
 "flow": [
  OPEN(),
  {"t": "Open your Project from L2.3 and start a new chat inside it."},
  CHOOSE("Choose the skill you built in L2.4.", "skill", SKILL_OPTS),
  {"t": "Copy this request and send it.", "by": "skill", "copy": {
    "Property summary": "Create the property performance summary for May 2026 from the dataset in this Project, as a Word file. End with the numbers I should check.",
    "HR": "Write the January staff announcement from these facts as a Word file, and add one line on the departments with the lowest survey score in the dataset:\n\n" + M["HR-2"]["source"],
    "Finance": "Create the budget variance note from this table as a Word file, and add one line comparing it with the Budget vs Actual sheet in the dataset:\n\n" + M["FIN-1"]["source"],
    "BD": "Reply to this inquiry, and add a short note for me on occupancy at [PROPERTY A] in June 2026 from the dataset. Give the reply as a Word file:\n\n" + M["BD-1"]["source"],
    "Engineering": "Write the site report from these notes as a Word file, and add one line on how many high-priority maintenance tickets are still open in the dataset:\n\n" + M["ENG-1"]["source"],
    "Admin": "Turn these notes into minutes as a Word file:\n\n" + M["ADM-1"]["source"]}},
  CHECK("Look at Claude's answer.",
        [("Yes", "Click the file card to download it.", True),
         ("No, only text", "Send: “Create this as a downloadable Word (.docx) file.”", False)],
        q="Did you get a Word file?"),
  CHECK("Pick one number or fact in the file and find it in the dataset or in the request you sent.",
        [("Yes", "Good. One check per file is the habit.", True),
         ("No", "Tell Claude what is wrong and ask for a corrected file.", False)],
        q="Did it match?"),
  {"t": "Ask for one change: copy this and send it. Then download the final file.",
   "copy": "Make it half as long and put a short table at the top."},
  {"t": "How long would this have taken you by hand?", "inputs": [{"label": "By hand", "ph": "for example 45 minutes"}]},
 ],
 "expect": "A finished file from your Project, with one thing you checked yourself.",
 "stretch": "Send the same request in a normal chat, outside the Project. What is missing?"},

# ------------------------------------------------------------------ implementation hour
{"app": "Implementation hour · with Ahmad", "title": "Implementation hour · Your task as a Project with a skill",
 "intro": "4:00 to 5:00 PM, led by Ahmad Maher. Take the menu task you handed to Claude yesterday and set it up so it "
          "repeats: a Project for it, with one skill inside.",
 "flow": [
  {"t": "These are the 10 menu tasks from yesterday.",
   "show": "\n".join(f"{m['id']} · {m['task']} ({m['dept']}, by hand: {m['time']})" for m in MENU)},
  CHOOSE("Choose the task you used yesterday (or pick one now).", "task", TASK_IDS),
  OPEN(),
  {"t": "Click <b>Projects</b>, then <b>New project</b>. Name it after the task:", "by": "task",
   "show": {m["id"]: f"<b>{m['task']}</b>" for m in MENU}},
  {"t": "Edit the Project instructions. Copy these, paste them and save.", "by": "task",
   "copy": {m["id"]: m["instructions"] for m in MENU}},
  {"t": NEWCHAT + " Use a normal chat, not the Project. Copy this skill prompt and send it.", "by": "task",
   "copy": {m["id"]: m["skill"] for m in MENU}},
  {"t": "Download the ZIP from Claude's answer. Open <b>Customize</b> › <b>Skills</b>, click <b>+</b> and add the ZIP."},
  {"t": "Go back to your new Project and start a chat inside it. Copy this, send it, and download the result.", "by": "task",
   "copy": {m["id"]: "Do this task with this material:\n\n" + m["source"] for m in MENU}},
  {"t": "Write down how long this task takes by hand, and how long it took now.",
   "inputs": [{"label": "By hand", "ph": "for example 40 minutes"}, {"label": "With the Project and skill", "ph": "for example 3 minutes"}]},
  CHECK("Think about tomorrow.",
        [("Yes, this task", "Tell Ahmad. Tomorrow you choose the Own option in C3.1 and build the capstone around this task.", True),
         ("No, a scenario", "Fine. Tomorrow you pick one of the seven scenario workbooks.", True)],
        q="Do you want this task as your Day 3 capstone?"),
 ],
 "expect": "A Project for your task with one working skill, tested once on the sample material."},
]

# Day 1 carry-over: L1.8 and L1.9 copied here so nobody has to open the Day 1 lab
_d1 = runpy.run_path(str(pathlib.Path(__file__).with_name("build-day-1-lab.py")))["TASKS"]
for _t in _d1:
    if _t["title"].startswith(("L1.8", "L1.9")):
        _c = copy.deepcopy(_t)
        _c["app"] = "From Day 1 · optional"
        _c["intro"] = _c["intro"].split(" If Day 1 runs long")[0] + (" Missed it on Day 1? The finished file is in this "
                      "task, so you can download it and carry on. The other steps are optional.")
        if _t["title"].startswith("L1.8"):                      # finished files: build-carryover-files.py
            _c["flow"].insert(0, {"t": "Missed this on Day 1? Download the finished deck and carry on with today's tasks.",
                "download": [{"label": "alshaya-quarterly-report-deck.pptx", "href": "alshaya-quarterly-report-deck.pptx"}]})
            _c["flow"][1]["t"] = "Want to make your own? Download the report."
        else:
            _role = next(s for s in _c["flow"] if "choose" in s); _c["flow"].remove(_role)
            _c["flow"][:0] = [_role, {"t": "Missed this on Day 1? Download the finished Word file for your role and carry on with today's tasks.",
                "download": {r: [{"label": f"alshaya-word-example-{r.lower()}.docx", "href": f"alshaya-word-example-{r.lower()}.docx"}] for r in ROLES}}]
            for s in _c["flow"]:
                if s.get("open"): s["t"] = "Want to make your own? " + s["t"]
                s["t"] = s["t"].replace("from step 3", "from step 4")
        TASKS.append(_c)

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-2-lab.html", 2, "Day 2 Lab · Beyond Chat · CODED × Alshaya",
          "Day 2 · Beyond Chat Lab", "alshaya_c4_day2",
          "Follow the steps in order. Keep your Project open: tasks 3 to 7 build on it.")
