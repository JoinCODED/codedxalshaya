# -*- coding: utf-8 -*-
"""Day 2 trainee lab · Beyond chat. Task N here = deck slide L2.N and deep link #tN.
Task 8 is Ahmad's 4:00 to 5:00 PM implementation hour."""
from lab_kit import *

REPORT = {"label": "alshaya-quarterly-operations-report.pdf", "href": "alshaya-quarterly-operations-report.pdf",
          "note": "The quarterly report from Day 1. Fictional data."}
DATA   = {"label": "alshaya-day-2-dataset.xlsx", "href": "alshaya-day-2-dataset.xlsx",
          "note": "The six-sheet workbook from Day 1. Fictional data."}
OPEN   = [{"label": "Open Claude", "href": CLAUDE, "note": "Use your own account."}]

PROJECT_INSTRUCTIONS = (
 "You are the [DEPARTMENT] assistant for a property development and contracting group in Kuwait.\n"
 "Who you help: the [DEPARTMENT] team. We prepare [main outputs, e.g. monthly reports, letters, budget notes].\n"
 "Files to trust: the quarterly operations report and the Day 2 dataset in this Project. If a number is not in "
 "these files, say so. Never guess a figure.\n"
 "How to answer: plain English, short paragraphs or bullet points, tables for numbers, KWD with 3 decimals, "
 "dates as 22 Dec 2026. Name the file and sheet or page for every number.\n"
 "Always: list anything I should check before I send the result.\n"
 "Never: invent sources, names or numbers, or include personal data in an output.")

SKILL_PROMPT = (
 "Help me create a skill called \"monthly-property-summary\". When I ask for a monthly property performance "
 "summary, the skill should: 1) read the occupancy and income, maintenance and budget data I provide; "
 "2) calculate occupancy, rent collected, open high-priority tickets and budget variance for each property; "
 "3) write a one-page summary with a 3-line headline, a table per property, three risks and three actions; "
 "4) list every number with its sheet so I can check it; 5) create it as a downloadable .docx file. "
 "Ask me up to three questions first, then write the SKILL.md and package the skill as a ZIP I can upload.")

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
   "Voice chat: A contractor on my project is three weeks late. I meet them tomorrow at 9. Ask me questions "
   "one at a time, then help me plan what to say and what to ask for.",
 ],
 "expect": "One dictated prompt you sent, and one short voice conversation with a plan you could use.",
 "stretch": "In voice chat, ask Claude to play the contractor so you can practice the meeting."
},
{
 "app": "Claude · preferences and memory", "title": "L2.2 · Set your preferences, then compare",
 "scenario": "Tell Claude once who you are and how you like answers. Then see how its answers change. (~10 min)",
 "launches": OPEN,
 "steps": [
   "In a new chat, ask the test question below. Copy the answer into your notes.",
   "Open Settings › Profile. In the personal preferences box, write your role and how you like answers (use "
   "the example for your role).",
   "Open Settings › Memory (or Settings › Your Claude). Read what is switched on. Do not change company settings.",
   "Open a new chat and ask the same test question. Compare."
 ],
 "prompt": "Draft a short update on our maintenance backlog for my manager.",
 "roles": [
   {"role": "Finance", "text": "I am a finance officer at a property developer in Kuwait. Use KWD with 3 decimals. "
    "Put numbers in tables. Keep answers short. Mark anything that is an estimate. Ask before you assume."},
   {"role": "HR", "text": "I work in HR at a property and contracting group in Kuwait. Use plain, kind, formal "
    "English. Offer an Arabic version for staff notices. Never include personal data in examples."},
   {"role": "BD", "text": "I work in business development for retail and mixed-use property in Kuwait. Write in a "
    "warm, professional tone. Keep emails under 150 words. Always end with a clear next step."},
   {"role": "Engineering", "text": "I am a site engineer on fit-out and construction projects in Kuwait. Use "
    "metric units. Use headings and bullet points. Flag safety points first. Keep reports to one page."},
   {"role": "Admin", "text": "I work in office administration. Use plain English. Use checklists and tables. "
    "Dates as 22 Dec 2026, times as 1:00 PM. Keep messages short."},
 ],
 "findings": [{"label": "Before preferences", "hint": "what was generic?"},
              {"label": "After preferences", "hint": "what changed?"}],
 "expect": "Your preferences saved, and one clear difference between the two answers.",
 "stretch": "Ask Claude: “What do you know about how I like to work?” Then correct anything wrong."
},
{
 "app": "Claude · Projects", "title": "L2.3 · Build a department assistant",
 "scenario": "A Project keeps instructions and files together, so every chat starts ready. Build one for your "
             "department, with the report and the dataset inside. You will use it for the rest of the day. (~10 min)",
 "files": [REPORT, DATA], "launches": OPEN,
 "steps": [
   "In the left sidebar, open Projects › New project. Name it, for example “Finance Assistant”.",
   "Paste the instructions below into the Project instructions. Replace the [brackets] for your department.",
   "Add both files to the Project knowledge.",
   "Start a chat in the Project and ask two questions from your role. Does it cite the file and sheet?"
 ],
 "promptSteps": [
   {"label": "Project instructions (edit the brackets)", "prompt": PROJECT_INSTRUCTIONS},
   {"label": "Test it",
    "goal": "Two questions about your own area. Check that the answers follow your rules: KWD, sources named, "
            "a list of things to check.",
    "findings": [{"label": "Question 1 + did it follow the rules?", "hint": ""},
                 {"label": "Question 2 + did it follow the rules?", "hint": ""}]},
 ],
 "expect": "A Project with your instructions and two files, and two answers that follow your rules.",
 "stretch": "Add one more rule you wish your colleagues followed, then ask a question that tests it."
},
{
 "app": "Claude · skills", "title": "L2.4 · Write a skill for a recurring task",
 "scenario": "A skill teaches Claude how to do one recurring task your way. You do not write it alone: Claude "
             "drafts it with you. Default task: a monthly property performance summary. (~10 min)",
 "launches": OPEN,
 "roles": [
   {"role": "Default", "text": "Monthly property performance summary (works for any department).",
    "prompt": SKILL_PROMPT},
   {"role": "Finance", "text": "Monthly budget variance note.",
    "prompt": "Help me create a skill called \"budget-variance-note\". When I give it a budget against actual sheet, it calculates the variance in KWD and %, ranks the lines, explains the top three in plain English, marks causes that need confirming, and creates a one-page .docx note. Ask me up to three questions first, then write the SKILL.md and package it as a ZIP I can upload."},
   {"role": "Engineering", "text": "Weekly site progress report.",
    "prompt": "Help me create a skill called \"weekly-site-report\". When I paste my site notes, it writes a one-page report with Progress, Delays, Safety, Decisions needed and Next week, flags any safety item first, and creates a .docx file. Ask me up to three questions first, then write the SKILL.md and package it as a ZIP I can upload."},
   {"role": "HR", "text": "New-joiner welcome pack.",
    "prompt": "Help me create a skill called \"welcome-pack\". When I give it a role, department, start date and manager, it writes a welcome email and a first-week checklist in English and Arabic, with no personal data beyond what I give, as a .docx file. Ask me up to three questions first, then write the SKILL.md and package it as a ZIP I can upload."},
   {"role": "BD", "text": "Tenant inquiry reply.",
    "prompt": "Help me create a skill called \"tenant-inquiry-reply\". When I paste an inquiry and the unit details, it writes a reply under 150 words, suggests two viewing times, and lists any missing information I should ask for. Ask me up to three questions first, then write the SKILL.md and package it as a ZIP I can upload."},
   {"role": "Admin", "text": "Meeting minutes to action list.",
    "prompt": "Help me create a skill called \"minutes-to-actions\". When I paste meeting notes, it lists decisions, actions with owner and due date, and open questions, as a table, then drafts a short follow-up email. Ask me up to three questions first, then write the SKILL.md and package it as a ZIP I can upload."},
 ],
 "steps": [
   "Pick your tab and copy the prompt into a new chat. Answer Claude's questions.",
   "Read the SKILL.md Claude writes. Is every step right for your team? Ask for changes.",
   "Download the ZIP. Open Customize › Skills and add (upload) it.",
   "Go to your Project and ask for the task, for example “Create this month's property performance summary.”"
 ],
 "findings": [{"label": "Skill name", "hint": ""}, {"label": "Did Claude use it in your Project?", "hint": "yes / no"}],
 "expect": "A skill uploaded to your account, and one result from it inside your Project.",
 "stretch": "If upload is not available on your account, paste the SKILL.md text into your Project instructions "
            "under the heading “How to do the monthly summary”, and test it there. Tell Ahmad, so the admin can check."
},
{
 "app": "Claude · skills", "title": "L2.5 · Find a skill and try it",
 "scenario": "You do not have to write every skill yourself. Find one, read it, and try it on a real-shaped task. "
             "Only use skills from sources you trust. (~8 min)",
 "launches": [{"label": "Anthropic example skills", "href": "https://github.com/anthropics/skills",
               "note": "Public examples from Anthropic. Read the SKILL.md before you use one."}],
 "steps": [
   "Open Customize › Skills in Claude and look at what is already there.",
   "Pick one skill: from the list in Claude, from Anthropic's examples, or the ZIP your neighbor made in L2.4.",
   "Read its SKILL.md: what does it do, and when should Claude use it?",
   "Turn it on (or upload it) and try it on one task from your work."
 ],
 "findings": [{"label": "Skill you tried", "hint": ""}, {"label": "Useful for your job?", "hint": "yes / no + why"}],
 "expect": "One skill you did not write, tried on one task, with a clear yes or no on whether you would keep it.",
 "stretch": "Ask Claude to adapt the skill for your department, then compare the two versions."
},
{
 "app": "Claude · scheduled tasks", "title": "L2.6 · Set up one repeating task",
 "scenario": "A scheduled task runs on its own, every week. With no connectors, the best ones ask Claude to search the web: "
             "a weekly brief on what changed in your field. (~10 min)",
 "launches": OPEN,
 "roles": [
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
 ],
 "steps": [
   "Open Scheduled in the left sidebar, then New task › Create with Claude (or Set up manually).",
   "Paste the prompt for your role. Check the day, time and time zone (Kuwait, UTC+3).",
   "Save it, then run it once now to see the result.",
   "If you do not see Scheduled in the sidebar, your account does not have it yet. Write down the prompt and tell Ahmad."
 ],
 "expect": "One scheduled task saved, with one test result you have read and checked.",
 "stretch": "Add one line to the task: “If a source is older than 7 days, leave it out.” Run it again."
},
{
 "app": "Claude · Project + skill", "title": "L2.7 · One task, start to finish, in your Project",
 "scenario": "Everything together: your Project's instructions and files, your skill, and a finished file at the "
             "end. This is the shape of tomorrow's capstone. (~10 min)",
 "launches": OPEN,
 "steps": [
   "Open your department Project from L2.3.",
   "Ask for the task your skill does, for example “Create this month's property performance summary as a Word file.”",
   "Read the result and the list of things to check.",
   "Check one number against the dataset and one fact against the report.",
   "Ask for one change, then download the final file."
 ],
 "findings": [{"label": "The file you produced", "hint": ".docx / .xlsx / .pptx"},
              {"label": "What you checked", "hint": "one number + one fact"}],
 "expect": "A finished file from your Project, with two things you checked yourself.",
 "stretch": "Time yourself. How long would this have taken by hand?"
},
{
 "app": "Implementation hour · with Ahmad", "title": "Implementation hour · Your department Project",
 "scenario": "4:00 to 5:00 PM, led by Ahmad Maher. Build a Project for your real job, with one skill inside it for "
             "a real task. Use sample or made-up data, never real tenant, salary or contract records.",
 "launches": OPEN,
 "steps": [
   "Take the task you chose in yesterday's implementation hour (or pick a new one).",
   "Create a Project for it and write instructions using the L2.3 template.",
   "Add sample files that look like your real ones (made-up names and numbers).",
   "Ask Claude to draft one skill for the task, then upload it.",
   "Run it once and download the result. If you want to use this workflow for the Day 3 capstone, tell Ahmad."
 ],
 "findings": [{"label": "Project name", "hint": ""}, {"label": "Skill name", "hint": ""},
              {"label": "Task it takes over", "hint": "and how long it took by hand"}],
 "expect": "Your own department Project with one working skill, tested once.",
}
]

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-2-lab.html", 2, "Day 2 Lab · Beyond Chat · CODED × Alshaya",
          "Day 2 · Beyond Chat Lab", "alshaya_c4_day2",
          "Keep your Project open all day. Tasks 3 to 7 build on it.")
