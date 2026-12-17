# -*- coding: utf-8 -*-
"""Day 2 trainee lab · Beyond chat. Task N here = deck slide L2.N and deep link #tN.
Task 8 is Ahmad's 4:00 to 5:00 PM implementation hour."""
from lab_kit import *
from task_menu import MENU, menu_html, roles as menu_roles
from skills_data import skill_md

REPORT = {"label": "alshaya-quarterly-operations-report.pdf", "href": "alshaya-quarterly-operations-report.pdf",
          "note": "The quarterly report from Day 1. Fictional data."}
DATA   = {"label": "alshaya-day-2-dataset.xlsx", "href": "alshaya-day-2-dataset.xlsx",
          "note": "The six-sheet workbook from Day 1. Fictional data."}
OPEN   = [{"label": "Open Claude", "href": CLAUDE, "note": "Use your own account."}]

SKILL_PROMPT = (
 "Help me create a skill called \"monthly-property-summary\". When I ask for a monthly property performance "
 "summary, the skill should: 1) read the occupancy and income, maintenance and budget data I provide; "
 "2) for the month I name, calculate occupancy, monthly rent and collection rate for each property, and count "
 "open high-priority maintenance tickets per property; 3) add the portfolio budget variance from the Budget vs Actual "
 "sheet (one Q3 table, not split by property); 4) write a one-page summary with a 3-line headline, a table per "
 "property, three risks and three actions; "
 "5) list every number with its sheet so I can check it; 6) create it as a downloadable .docx file. "
 "Do not ask me questions: use sensible defaults and list them at the end. Then write the SKILL.md and "
 "package the skill as a ZIP I can upload.")

M = {m["id"]: m for m in MENU}

ROLES_26 = [
   {"role": "BD", "text": "Weekly market brief.",
    "prompt": "Every Sunday at 8:00 AM: search the web for Kuwait real estate and retail news from the past 7 days. Give me 5 bullet points, each with one line on why it matters to a property developer, and a source link for each."},
   {"role": "Engineering", "text": "Weekly construction brief.",
    "prompt": "Every Sunday at 8:00 AM: search the web for Kuwait construction news from the past 7 days, including material prices and new regulations. Give me 5 bullet points with a source link each."},
   {"role": "HR", "text": "Weekly people brief.",
    "prompt": "Every Sunday at 8:00 AM: search the web for changes to Kuwait labor, residency and private-sector employment rules in the past 7 days. List each change, who it affects, and the source. Say clearly if nothing changed."},
   {"role": "Finance", "text": "Weekly rates brief.",
    "prompt": "Every Sunday at 8:00 AM: search the web for this week's KWD exchange rates against USD and EUR and any Central Bank of Kuwait announcements. Give a short table and 3 bullet points, with sources."},
   {"role": "Admin", "text": "Weekly calendar brief.",
    "prompt": "Every Thursday at 2:00 PM: search the web for Kuwait public holidays, official closures and major events in the next 14 days. Give me a short table with dates and sources."},
]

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


TASKS = [
{
 "app": "Claude · voice", "title": "L2.1 · Dictate a prompt, then talk it through",
 "scenario": "Two ways to use your voice. Dictation types your prompt for you. Voice chat is a spoken "
             "conversation. Use your phone (Claude app) for both. (~8 min)",
 "steps": [
   "Dictation: in the Claude phone app, tap the microphone in the prompt box. On a Windows laptop you can "
   "press Win + H instead; on a Mac, press the Fn (globe) key twice.",
   "Speak a full prompt with Goal, Context, Source and Expectations. Read it, fix any wrong words, then send.",
   "Voice chat: start voice mode (the voice or sound-wave button) and use the scenario below.",
   "After two minutes, stop and read the transcript."
 ],
 "starters": [
   "Dictate: Goal, a short reply to a tenant who asked when the car park lights will be fixed. Context, the "
   "contractor starts Sunday. Source, the work takes three nights. Expectations, polite, under 80 words.",
   "Voice chat: A contractor on my project is three weeks late. I meet them tomorrow at 9. Facts: [CONTRACTOR B], "
   "fit-out at [PROPERTY C]; joinery delivery slipped; the contract allows a penalty of KWD 250 per day after 14 days; "
   "the tenant is paying storage; I need a firm date and a recovery plan. Ask me questions one at a time; if a fact is "
   "not here I will say not known. Then help me plan what to say and what to ask for.",
 ],
 "expect": "One dictated prompt you sent, and one short voice conversation with a plan you could use.",
 "stretch": "In voice chat, say: \u201cNow play the contractor, using the same facts. Push back on the penalty.\u201d Practice the meeting."
},
{
 "app": "Claude · preferences and memory", "title": "L2.2 · Set your preferences, then compare",
 "scenario": "Tell Claude once who you are and how you like answers. Then see how its answers change. (~10 min)",
 "launches": OPEN,
 "starters": ["Draft a short update on our maintenance backlog for my manager. Facts (fictional): 40 open tickets across the portfolio, 11 of them older than 30 days, against a 5-day service standard; tenant complaints tripled this quarter; one contractor has stopped closing tickets."],
 "steps": [
   "In a new chat, send the test question below (tap to copy). Keep the answer.",
   "Open Settings › Profile. Copy the preferences from your role tab into the personal preferences box. Save.",
   "Open Settings › Memory (or Settings › Your Claude). Read what is switched on. Do not change company settings.",
   "Open a new chat and send the same test question. Compare the two answers."
 ],
 "roles": [
   {"role": "Finance", "text": "Paste this into Settings › Profile.", "blocks": [{"label": "Your preferences · tap to copy", "text":
    "I am a finance officer at a property developer in Kuwait. Use KWD with 3 decimals. Put numbers in tables. Keep "
    "answers short. Mark anything that is an estimate or an assumption."}]},
   {"role": "HR", "text": "Paste this into Settings › Profile.", "blocks": [{"label": "Your preferences · tap to copy", "text":
    "I work in HR at a property and contracting group in Kuwait. Use plain, kind, formal English. Offer an Arabic "
    "version for staff notices. Never include personal data in examples."}]},
   {"role": "BD", "text": "Paste this into Settings › Profile.", "blocks": [{"label": "Your preferences · tap to copy", "text":
    "I work in business development for retail and mixed-use property in Kuwait. Write in a warm, professional tone. "
    "Keep emails under 150 words. Always end with a clear next step."}]},
   {"role": "Engineering", "text": "Paste this into Settings › Profile.", "blocks": [{"label": "Your preferences · tap to copy", "text":
    "I am a site engineer on fit-out and construction projects in Kuwait. Use metric units. Use headings and bullet "
    "points. Flag safety points first. Keep reports to one page."}]},
   {"role": "Admin", "text": "Paste this into Settings › Profile.", "blocks": [{"label": "Your preferences · tap to copy", "text":
    "I work in office administration at a property group in Kuwait. Use plain English. Use checklists and tables. "
    "Dates as 22 Dec 2026, times as 1:00 PM. Keep messages short."}]},
 ],
 "findings": [{"label": "Before preferences", "hint": "what was generic?"},
              {"label": "After preferences", "hint": "what changed?"}],
 "expect": "Your preferences saved, and one clear difference between the two answers.",
 "stretch": "Ask Claude: “What do you know about how I like to work?” Then correct anything wrong."
},
{
 "app": "Claude · Projects", "title": "L2.3 · Build a department assistant",
 "scenario": "A Project keeps instructions and files together, so every chat starts ready. Build one for your "
             "department with the report and the dataset inside. You use it for the rest of the day. (~10 min)",
 "files": [REPORT, DATA], "launches": OPEN,
 "steps": [
   "Download both files above.",
   "In Claude's left sidebar: Projects › New project. Use the Project name from your role tab.",
   "Copy the instructions from your tab into the Project instructions. Add both files to the Project knowledge.",
   "Start a chat inside the Project and send the two test questions from your tab. Does it name the file and "
   "sheet, and end with what to check?"
 ],
 "roles": [
   {"role": "Finance", "text": "Project name: <b>Finance Assistant</b>",
    "blocks": [{"label": "Project instructions · tap to copy", "text": PI("finance", "budget notes, variance explanations and summaries for managers")},
               {"label": "Test question 1", "text": "Which budget lines are over budget in the Budget vs Actual sheet, and by how much?"},
               {"label": "Test question 2", "text": "What does the quarterly report say about income, and does the dataset agree?"}]},
   {"role": "HR", "text": "Project name: <b>HR Assistant</b>",
    "blocks": [{"label": "Project instructions · tap to copy", "text": PI("HR", "staff survey summaries, candidate summaries and staff notices")},
               {"label": "Test question 1", "text": "Which department has the lowest overall satisfaction in the Employee Survey sheet?"},
               {"label": "Test question 2", "text": "Summarize the candidates for the Property Manager role from the Candidates sheet."}]},
   {"role": "BD", "text": "Project name: <b>Leasing Assistant</b>",
    "blocks": [{"label": "Project instructions · tap to copy", "text": PI("business development", "leasing updates, occupancy summaries and tenant replies")},
               {"label": "Test question 1", "text": "Which property has the most vacant units in June 2026?"},
               {"label": "Test question 2", "text": "Give me three talking points on occupancy for Sunday's leasing meeting."}]},
   {"role": "Engineering", "text": "Project name: <b>Facilities Assistant</b>",
    "blocks": [{"label": "Project instructions · tap to copy", "text": PI("facilities and engineering", "maintenance summaries, site reports and works notices")},
               {"label": "Test question 1", "text": "List the open high-priority maintenance tickets by property."},
               {"label": "Test question 2", "text": "What does the quarterly report say about construction and the handover date?"}]},
   {"role": "Admin", "text": "Project name: <b>Operations Admin Assistant</b>",
    "blocks": [{"label": "Project instructions · tap to copy", "text": PI("operations admin", "meeting minutes, notices and short summaries")},
               {"label": "Test question 1", "text": "How many maintenance tickets were raised each month in the Maintenance Log?"},
               {"label": "Test question 2", "text": "Write a one-paragraph summary of the quarterly report for the staff newsletter."}]},
 ],
 "findings": [{"label": "Did it name the file and sheet?", "hint": "yes / no"},
              {"label": "Did it end with what to check?", "hint": "yes / no"}],
 "expect": "A Project with your instructions and two files, and two answers that follow your rules.",
 "stretch": "Add this line to the instructions: “Always answer in English, then give a two-line Arabic summary.” Ask question 1 again."
},
{
 "app": "Claude · skills", "title": "L2.4 · Write a skill for a recurring task",
 "scenario": "A skill teaches Claude how to do one recurring task your way. You do not write it alone: Claude drafts "
             "it from the prompt in your tab. Default task: a monthly property performance summary. (~10 min)",
 "files": [DATA], "launches": OPEN, "visiblePrompts": True, "promptLabel": "Prompt to create the skill · tap to copy",
 "roles": [
   {"role": "Default", "text": "Monthly property performance summary. Test it with the dataset already in your Project.",
    "blocks": [{"label": "Test request (send inside your Project)", "text": "Create the property performance summary for June 2026 from the Day 2 dataset in this Project."}],
    "prompt": SKILL_PROMPT},
   {"role": "Finance", "text": "Monthly budget variance note. Test it with the dataset already in your Project.",
    "blocks": [{"label": "Test request (send inside your Project)", "text": "Create the budget variance note from the Budget vs Actual sheet in this Project."}],
    "prompt": M["FIN-1"]["skill"]},
   {"role": "Engineering", "text": "Daily site report.",
    "blocks": [{"label": "Test request (send inside your Project, with the notes)", "text": "Write today's site report from these notes:\n\n" + M["ENG-1"]["source"]}],
    "prompt": M["ENG-1"]["skill"]},
   {"role": "HR", "text": "Monthly staff announcement.",
    "blocks": [{"label": "Test request (send inside your Project, with the facts)", "text": "Write the January staff announcement from these facts:\n\n" + M["HR-2"]["source"]}],
    "prompt": M["HR-2"]["skill"]},
   {"role": "BD", "text": "Leasing inquiry reply.",
    "blocks": [{"label": "Test request (send inside your Project, with the inquiry)", "text": "Reply to this inquiry:\n\n" + M["BD-1"]["source"]}],
    "prompt": M["BD-1"]["skill"]},
   {"role": "Admin", "text": "Meeting notes to an action list.",
    "blocks": [{"label": "Test request (send inside your Project, with the notes)", "text": "Turn these notes into minutes:\n\n" + M["ADM-1"]["source"]}],
    "prompt": M["ADM-1"]["skill"]},
 ],
 "steps": [
   "Pick your tab. Copy the prompt to create the skill into a new chat and send it.",
   "Read the SKILL.md Claude writes. If Claude asks you a question, reply: “Use sensible defaults and list them.”",
   "Download the ZIP. Open Customize › Skills and add (upload) it.",
   "Open your Project from L2.3 and send the test request from your tab."
 ],
 "findings": [{"label": "Skill name", "hint": ""}, {"label": "Did Claude use it in your Project?", "hint": "yes / no"}],
 "expect": "A skill uploaded to your account, and one result from it inside your Project.",
 "stretch": "If upload is not available on your account, paste the SKILL.md text into your Project instructions "
            "under the heading “How to do this task”, and send the test request again. Tell Ahmad, so the admin can check."
},
{
 "app": "Claude · skills", "title": "L2.5 · Find a skill and try it", "rolesLabel": "Pick a skill",
 "scenario": "You do not have to write every skill yourself. Here are three ready-made skills. Pick one, read it, add "
             "it, and try it on the sample in its tab. Only ever add skills from sources you trust. (~8 min)",
 "roles": [
   {"role": "Minutes to actions", "text": "Turns meeting notes into decisions, actions and a follow-up email.",
    "files": [{"label": "alshaya-skill-minutes-to-actions.zip", "href": "alshaya-skill-minutes-to-actions.zip"}],
    "blocks": [{"label": "The skill (SKILL.md), to read", "text": skill_md("minutes-to-actions")},
               {"label": "Try it · tap to copy", "text": "Use the minutes-to-actions skill on these notes:\n\n" + M["ADM-1"]["source"]}]},
   {"role": "Tenant notice", "text": "Writes a planned-works notice in English and Arabic.",
    "files": [{"label": "alshaya-skill-tenant-notice.zip", "href": "alshaya-skill-tenant-notice.zip"}],
    "blocks": [{"label": "The skill (SKILL.md), to read", "text": skill_md("tenant-notice")},
               {"label": "Try it · tap to copy", "text": "Use the tenant-notice skill with these facts:\n\n" + M["ENG-2"]["source"]}]},
   {"role": "Variance explainer", "text": "Explains a budget against actual table.",
    "files": [{"label": "alshaya-skill-variance-explainer.zip", "href": "alshaya-skill-variance-explainer.zip"}],
    "blocks": [{"label": "The skill (SKILL.md), to read", "text": skill_md("variance-explainer")},
               {"label": "Try it · tap to copy", "text": "Use the variance-explainer skill on this table:\n\n" + M["FIN-1"]["source"]}]},
 ],
 "steps": [
   "Pick a tab and read the skill: what it does, and the steps it follows.",
   "Download its ZIP. In Claude, open Customize › Skills and add (upload) the ZIP.",
   "Start a new chat and send the “Try it” text from the tab.",
   "Check: did Claude follow the skill's steps and rules?"
 ],
 "findings": [{"label": "Skill you tried", "hint": ""}, {"label": "Did it follow its steps?", "hint": "yes / no + one example"}],
 "expect": "One skill you did not write, added and tried, with a clear yes or no on whether you would keep it.",
 "stretch": "Open Customize › Skills and look at any skills your organization has shared with you. Try a second skill from the tabs above."
},
{
 "app": "Claude · scheduled tasks", "title": "L2.6 · Set up one repeating task",
 "scenario": "A scheduled task runs on its own, every week. With no connectors, the best ones ask Claude to search the "
             "web: a weekly brief on what changed in your field. (~10 min)",
 "launches": OPEN, "visiblePrompts": True, "promptLabel": "Task prompt · tap to copy",
 "roles": ROLES_26,
 "steps": [
   "Open Scheduled in Claude's left sidebar, then New task › Create with Claude (or Set up manually).",
   "Paste the task prompt from your tab. Check the day, time and time zone (Kuwait, UTC+3).",
   "Save it, then run it once now to see the result.",
   "If you do not see Scheduled in the sidebar, your account does not have it yet. Tell Ahmad and watch his screen."
 ],
 "expect": "One scheduled task saved, with one test result you have read and checked.",
 "stretch": "Add this line to the task: “If a source is older than 7 days, leave it out.” Run it again."
},
{
 "app": "Claude · Project + skill", "title": "L2.7 · One task, start to finish, in your Project",
 "scenario": "Everything together: your Project's instructions and files, your skill, and a finished file at the "
             "end. This is the shape of tomorrow's capstone. (~10 min)",
 "launches": OPEN, "visiblePrompts": True, "promptLabel": "Request · tap to copy",
 "roles": [
   {"role": "Default", "text": "Uses your property performance skill and the dataset in your Project.",
    "prompt": "Create the property performance summary for May 2026 from the dataset in this Project, as a Word file. End with the numbers I should check."},
   {"role": "Finance", "text": "Uses your variance skill and the dataset in your Project.",
    "prompt": "Create the budget variance note from the Budget vs Actual sheet in this Project, as a Word file. End with the numbers I should check."},
   {"role": "Engineering", "text": "Uses your site report skill.",
    "prompt": "Write the site report from these notes as a Word file, and add one line on how many high-priority maintenance tickets are still open in the dataset:\n\n" + M["ENG-1"]["source"]},
   {"role": "HR", "text": "Uses your staff announcement skill.",
    "prompt": "Write the January staff announcement from these facts as a Word file, and add one line on the department with the lowest survey score in the dataset:\n\n" + M["HR-2"]["source"]},
   {"role": "BD", "text": "Uses your inquiry reply skill.",
    "prompt": "Reply to this inquiry, and add a short note for me on occupancy at [PROPERTY A] in June 2026 from the dataset. Give the reply as a Word file:\n\n" + M["BD-1"]["source"]},
   {"role": "Admin", "text": "Uses your minutes skill.",
    "prompt": "Turn these notes into minutes as a Word file:\n\n" + M["ADM-1"]["source"]},
 ],
 "steps": [
   "Open your Project from L2.3 and start a new chat inside it.",
   "Send the request from your tab.",
   "Read the result and its list of things to check. Check one number against the dataset or one fact against the source.",
   "Ask for one change: \u201cMake it half as long and put a short table at the top.\u201d Then download the final file."
 ],
 "findings": [{"label": "The file you produced", "hint": ".docx / .xlsx / .pptx"},
              {"label": "What you checked", "hint": "one number or fact"}],
 "expect": "A finished file from your Project, with one thing you checked yourself.",
 "stretch": "Time yourself. How long would this have taken by hand?"
},
{
 "app": "Implementation hour · with Ahmad", "title": "Implementation hour · Your task as a Project with a skill", "rolesLabel": "Pick your menu task",
 "scenario": "4:00 to 5:00 PM, led by Ahmad Maher. Take the menu task you handed to Claude yesterday and set it up so it "
             "repeats: a Project for it, with one skill inside. Everything you need is in the task's tab.",
 "widget": menu_html(),
 "launches": OPEN,
 "roles": menu_roles("instructions", "skill", "source",
                     labels={"instructions": "1 · Project instructions · tap to copy",
                             "skill": "2 · Prompt to create the skill · tap to copy",
                             "source": "3 · Sample material to test it · tap to copy"}),
 "steps": [
   "Open the tab for the task you used yesterday (or pick one from the menu now).",
   "Create a Project named after the task. Paste block 1 into its instructions.",
   "In a new chat, send block 2. Download the skill ZIP and add it in Customize › Skills.",
   "Inside the Project, paste block 3 and ask for the task. Download the result.",
   "If you want this task as your Day 3 capstone, tell Ahmad."
 ],
 "findings": [{"label": "Task code", "hint": ""}, {"label": "Skill name", "hint": ""},
              {"label": "Time by hand vs with Claude", "hint": "for example 40 min vs 5 min"}],
 "expect": "A Project for your task with one working skill, tested once on the sample material.",
}
]

# Day 1 carry-over: L1.8 and L1.9 copied here so nobody has to open the Day 1 lab
import runpy, copy
_d1 = runpy.run_path(__file__.replace("build-day-2-lab.py", "build-day-1-lab.py"))["TASKS"]
for _t in _d1:
    if _t["title"].startswith(("L1.8", "L1.9")):
        _c = copy.deepcopy(_t)
        _c["app"] = "Carried over from Day 1 · only if needed"
        _c["scenario"] = _c["scenario"].split(" If Day 1 runs long")[0] + " Run this only if Ali says it was not reached on Day 1."
        TASKS.append(_c)

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-2-lab.html", 2, "Day 2 Lab · Beyond Chat · CODED × Alshaya",
          "Day 2 · Beyond Chat Lab", "alshaya_c4_day2",
          "Keep your Project open all day. Tasks 3 to 7 build on it.")
