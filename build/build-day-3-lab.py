# -*- coding: utf-8 -*-
"""Day 3 capstone lab. Task N here = deck slide C3.N and deep link #tN.
6 pairs; each picks one of the 7 scenario workbooks (S1 to S7) or a real workflow from their own department.
Task 8 is Ahmad's 4:00 to 5:00 PM implementation hour (30-day plan, feedback survey, close)."""
from lab_kit import *

FEEDBACK = "https://portal.joincoded.com/sv/alshayaa-ai-for-workplace-final"

# ---------- scenario widget ----------
def sc(title, dept, situation, initiative, data, watch, wbfile):
    return (
        f'<details class="reveal"><summary>{title} · <span style="color:var(--ink-dim)">{dept}</span></summary>'
        f'<div style="padding:4px 2px 8px">'
        f'<p style="font-size:14px;line-height:1.6;margin:10px 0"><b>The situation.</b> {situation}</p>'
        f'<p style="font-size:14px;line-height:1.6;margin:10px 0"><b>Your initiative.</b> {initiative}</p>'
        f'<p style="font-size:14px;line-height:1.6;margin:10px 0"><b>Your data.</b> {data}</p>'
        f'<p style="font-size:14px;line-height:1.6;margin:10px 0;color:var(--gold-lt)"><b>Watch out.</b> {watch}</p>'
        f'<a class="dl" href="{wbfile}" download style="margin:6px 0 4px"><span class="ic">\u2b07</span>'
        f'<span>Download your workbook<small>{wbfile}</small></span></a>'
        f'</div></details>'
    )

scenarios = [
 sc('S1 · The Contractor Turnaround', 'Facilities',
    'The portfolio has 40 open maintenance tickets, 11 of them older than 30 days, against a 5-day service standard. Complaints have tripled in a quarter, and one contractor has quietly stopped closing tickets altogether.',
    'A contractor performance regime: response-time standards by priority, a weekly scorecard, and a clear escalation path, so the backlog cannot build up unseen again.',
    'Your workbook <b>alshaya-capstone-s1.xlsx</b>, the full 68-ticket maintenance log, per-ticket first-response times against SLA, the contracted service levels, and thirteen weeks of site attendance.',
    'Your briefing must name the stalled contractor from the log itself, worked out from the data, not from memory.', 'alshaya-capstone-s1.xlsx'),
 sc('S2 · The Cost Control Program', 'Finance',
    'Q3 closed with maintenance KWD 7,300 over budget and utilities KWD 2,100 over, while marketing sat KWD 2,600 under. At the same time occupancy at [PROPERTY A] is sliding, income falling while costs rise.',
    'A Q4 cost-control programme: three concrete measures, each tied to a budget line, plus a monthly variance review so overruns surface in weeks, not quarters.',
    'Your workbook <b>alshaya-capstone-s2.xlsx</b>, the Q3 budget against actuals, twelve months of monthly cost by category, and six months of occupancy and income.',
    'Every saving you promise must trace to a line in your workbook. A saving with no line behind it is a wish, not a measure.', 'alshaya-capstone-s2.xlsx'),
 sc('S3 · The Upper-Floor Push', 'Leasing',
    'Retail occupancy at [PROPERTY A] has slid from 83.3% to 75% in six months. Twelve units sit vacant, five empty for nine months or more, concentrated on the upper floor. A new F&amp;B signing should lift footfall next quarter.',
    'An upper-floor leasing campaign: targeted incentives funded by the marketing underspend, an occupancy target, and a 90-day plan that rides the F&amp;B opening.',
    'Your workbook <b>alshaya-capstone-s3.xlsx</b>, six months of occupancy and income, the unit-by-unit schedule for all 48 units with use and lease expiry, and six months of leasing enquiries with outcomes.',
    'Occupancy numbers travel fast. Count the units yourself before any percentage reaches your briefing.', 'alshaya-capstone-s3.xlsx'),
 sc('S4 · The Hiring Sprint', 'HR',
    '[PROPERTY C], a 14-unit tower, is approaching completion, and the facilities team that will run it does not exist yet. Forty candidates across four roles are sitting in a sheet, unscreened.',
    'A 60-day structured hiring sprint: clear criteria per role, an AI-assisted screening workflow, and an interview plan, staffed and ready before the building opens.',
    'Your workbook <b>alshaya-capstone-s4.xlsx</b>, the agreed role requirements, the 40-candidate register, the agency’s long-list of the same pool, and eight weeks of application volume by source.',
    'AI screens, humans decide. Your package must say, explicitly, where the human decision sits in the workflow.', 'alshaya-capstone-s4.xlsx'),
 sc('S5 · The Engagement Turnaround', 'HR · People',
    'The staff survey is back: Maintenance and HR trail Leasing and Finance, and Growth Opportunities is the weakest score across every department. Twelve responses, small enough that every voice counts, small enough to overread.',
    'A 90-day engagement plan: two actions aimed at the weakest scores, an owner for each, and a follow-up pulse survey to prove movement.',
    'Your workbook <b>alshaya-capstone-s5.xlsx</b>, this year’s 12 scored responses with their free-text comments, last year’s survey for the trend, twelve months of exit interviews, and training hours by department.',
    'Twelve responses is a small sample. Your briefing should say what the data supports, and admit what it cannot.', 'alshaya-capstone-s5.xlsx'),
 sc('S6 · The Tenant Confidence Campaign', 'Communications',
    'Tenant complaints tripled from 9 to 23 in a month. The north lift keeps failing, three tenants have escalated in writing, and one is asking about a rent concession. Today, tenants hear nothing until something breaks.',
    'A proactive tenant communication programme: a monthly operations note, planned-works notices, a published service standard, and a complaint-response SLA.',
    'Your workbook <b>alshaya-capstone-s6.xlsx</b>, six months of tenant complaints (60 in all, ticket-linked from April), plus the full maintenance log for verifying every linked ticket.',
    'Honest without being alarming. Never promise a date or a fix the data cannot support. That is how confidence was lost in the first place.', 'alshaya-capstone-s6.xlsx'),
 sc('S7 · The Launch Readiness Plan', 'Operations',
    '[PROPERTY C] is a 14-unit tower in fit-out trouble: joinery arrived late, the contractor needs six weeks from delivery, the tenant is paying storage while they wait, and the Board wants a written position on the handover date.',
    'A launch-readiness plan: a realistic handover date you can defend, the top five risks with owners, and a week-by-week countdown to opening.',
    'Your workbook <b>alshaya-capstone-s7.xlsx</b>, the confirmed project facts, the contractor’s milestone schedule, the 28-item snag list, the fit-out cost tracker against contingency, and the portfolio occupancy context.',
    'Dates need the same checks as money. Run the arithmetic across every milestone yourself before you commit to a date.', 'alshaya-capstone-s7.xlsx'),
]
scenario_widget = ('<div class="step-card"><div class="sc-k">Seven scenarios · pick one, or bring your own workflow</div>'
                   + ''.join(scenarios)
                   + '<p style="font-size:13.5px;line-height:1.6;margin:14px 2px 2px;color:var(--gold-lt)">'
                     '<b>Every workbook contains exactly one planted inconsistency</b>, between its sheets, or '
                     'against its own totals. Your verifier\u2019s first job is to find it before it '
                     'reaches your briefing. Flag it in your pitch; do not silently pick a side.</p></div>')



OWN = ('<div class="step-card"><div class="sc-k">Or bring your own workflow</div>'
       '<p style="font-size:14px;line-height:1.6;margin:6px 0">Use a real workflow from your department, for example '
       'the task you built a Project for in yesterday’s implementation hour. Make sample files that look like the '
       'real ones, with <b>made-up names and numbers</b>. Never upload real tenant, salary or contract records.</p></div>')

TASKS = [
 {"app": "Pair · planning", "title": "C3.1 · Plan: pick your scenario and split the work",
  "scenario": "Fifteen minutes. Pick one of the seven scenario workbooks or a real workflow from your own "
              "department, read it together, and agree who builds and who checks each deliverable. (~10 min)",
  "widget": scenario_widget + OWN,
  "steps": [
    "Pick a scenario (tell Ali so no two pairs take the same one) or your own workflow.",
    "Download the workbook (or prepare your sample files) and skim every sheet.",
    "Create a Project for the capstone: add the workbook and short instructions (use the Day 2 template).",
    "For each of the five deliverables, write who builds and who checks."],
  "findings": [{"label": "Your scenario or workflow", "hint": "S1 to S7, or one line on your own"},
               {"label": "Who builds / who checks, per deliverable", "hint": "initials are enough"}],
  "expect": "A scenario you both understand, a capstone Project with the file inside, and a written role split.",
  "stretch": "Write your recommendation in one sentence now. At the end, check whether the data changed your mind."},

 {"app": "Claude · Word file", "title": "C3.2 · Executive brief (.docx)",
  "scenario": "One page a director reads in ninety seconds: situation, findings, recommendation, plan, next steps. "
              "Delivered as a Word file. (~20 min)",
  "steps": [
    "In your capstone Project, write a Goal, Context, Source, Expectations prompt for the brief.",
    "Ask for it as a downloadable .docx file.",
    "The checker verifies every number against the workbook. Find the planted inconsistency.",
    "Cut it to one page with the recommendation near the top, then download the final version."],
  "prompt": "Goal: a one-page executive brief recommending [your initiative]. Context: the operations director "
            "decides next week and reads it in 90 seconds. Source: the workbook in this Project only. Expectations: "
            "sections for situation, three key findings with numbers, recommendation, implementation, next steps; "
            "name the sheet for every number; list anything that does not add up; create it as a downloadable .docx file.",
  "findings": [{"label": "The number a director will challenge", "hint": "and its sheet"},
               {"label": "The planted inconsistency", "hint": "what and where"}],
  "expect": "A one-page .docx brief where every number traces to your data.",
  "stretch": "Ask Claude: “What would a skeptical finance manager push back on?” Fix the two best points."},

 {"app": "Claude · Artifact", "title": "C3.3 · Dashboard or chart with insights",
  "scenario": "Two or three charts that prove your argument, each with one written insight. Built as an Artifact. (~15 min)",
  "steps": [
    "Decide the two or three claims your recommendation stands on.",
    "Ask for a dashboard Artifact: key numbers at the top, one chart per claim, one insight under each.",
    "The checker recalculates one number per chart from the workbook.",
    "Remove any chart that does not support a claim."],
  "prompt": "Build a dashboard Artifact from the workbook in this Project: three key numbers at the top, then one "
            "chart for each of these claims: [claim 1], [claim 2], [claim 3]. Under each chart, one sentence of "
            "insight. Show the rows behind each chart in a small table I can check.",
  "findings": [{"label": "Your charts", "hint": "one line each"}, {"label": "Numbers you checked by hand", "hint": ""}],
  "expect": "A dashboard with checked numbers and one insight per chart.",
  "stretch": "Build the one chart that argues against your recommendation, and answer it in your presentation."},

 {"app": "Claude · PowerPoint file", "title": "C3.4 · Slide deck (.pptx)",
  "scenario": "Five or six slides for your 8-minute presentation, as a PowerPoint file. Same story as the brief. (~15 min)",
  "steps": [
    "In the same Project chat, ask for a 6-slide .pptx: title, problem, evidence, recommendation, plan and cost, next steps.",
    "Put your dashboard's key chart or numbers on the evidence slide.",
    "Download it, check every number, and fix one slide by hand.",
    "Add speaker notes so either of you can present any slide."],
  "findings": [{"label": "A number you checked on a slide", "hint": ""}],
  "expect": "A 6-slide .pptx that matches the brief, with every number checked.",
  "stretch": "Ask for a 1-slide version for a director who has only one minute."},

 {"app": "Claude · communication pack", "title": "C3.5 · Communication pack: internal email + FAQ",
  "scenario": "The decision is made; now people need to hear it. An internal email to staff and an FAQ for the people "
              "affected (tenants, staff or contractors). Same facts as the brief, no new promises. (~12 min)",
  "steps": [
    "Ask for an internal email (under 200 words) announcing the initiative to staff.",
    "Ask for an FAQ with 6 to 8 questions the affected people will really ask.",
    "Cross-check both against the brief: same dates, same numbers, nothing new.",
    "Ask for both in one downloadable .docx file."],
  "prompt": "Using the brief in this chat: 1) an internal email to staff announcing [initiative], under 200 words, "
            "clear and calm; 2) an FAQ with 6 to 8 questions [tenants / staff / contractors] will ask, short answers, "
            "no promise or date that is not in the brief. Put both in one downloadable .docx file.",
  "expect": "An email and an FAQ that tell exactly the same story as the brief.",
  "stretch": "Ask for an Arabic version of the FAQ, and have the Arabic speaker in your pair check it."},

 {"app": "Claude · skill or Project", "title": "C3.6 · Make it reusable: one skill or Project",
  "scenario": "If this work came back next month, what would you keep? Turn your capstone into a reusable skill or "
              "a tidy Project, so next time takes minutes. (~10 min)",
  "steps": [
    "Choose: a skill (the method, step by step) or a Project (instructions and files) for this work.",
    "Ask Claude to draft it from what you did today: “Turn what we did in this chat into a skill for next month.”",
    "Upload the skill (Customize › Skills) or update the Project instructions.",
    "Test it once with a short request."],
  "findings": [{"label": "Skill or Project name", "hint": ""}, {"label": "What it will save you next time", "hint": ""}],
  "expect": "One reusable skill or Project that repeats today's work, tested once.",
  "stretch": "Write the one-line description so a colleague in your department would know when to use it."},

 {"app": "Pair · present", "title": "C3.7 · Present: 8 minutes per pair",
  "scenario": "About 8 minutes per pair: 7 minutes to present, then one question from the room. Show the work, not the tool.",
  "steps": [
    "Problem (1 min): what the data says is wrong.",
    "Evidence (2 min): your dashboard and the numbers you checked, including the inconsistency you found.",
    "Recommendation and plan (2 min): what, who, when, cost.",
    "How Claude did it (1 min): your Project, the files and the skill. What took minutes instead of hours?",
    "Next steps (1 min): the first three moves."],
  "expect": "A clear 8-minute presentation where both of you speak and every number can be traced.",
  "stretch": "Prepare an answer to “How do you know that number is right?” for your two biggest numbers."},

 {"app": "Implementation hour · with Ahmad", "title": "Implementation hour · Your 30-day plan",
  "scenario": "4:00 to 5:00 PM, led by Ahmad Maher. Leave with three tasks you will hand to Claude in the next 30 days, "
              "then fill in the feedback survey before we close.",
  "launches": [{"label": "Workshop feedback survey", "href": FEEDBACK, "note": "About 5 minutes. Please fill it in before you leave."}],
  "steps": [
    "List three tasks from your job that Claude will take over in the next 30 days.",
    "For each: which file or text is the Source, and is it a chat prompt, a Project, a skill or a scheduled task?",
    "Ask Claude to turn your list into a one-page 30-day plan (.docx) with a start date for each task.",
    "Fill in the feedback survey.",
    "Close: share your first task with the room."],
  "builder": True,
  "findings": [{"label": "Task 1 (week 1)", "hint": "task + chat / Project / skill / scheduled"},
               {"label": "Task 2 (week 2 to 3)", "hint": ""}, {"label": "Task 3 (week 4)", "hint": ""}],
  "expect": "A one-page 30-day plan with three tasks, and the feedback survey submitted.",
 },
]

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-3-lab.html", 3, "Day 3 Capstone Lab · CODED × Alshaya",
          "Day 3 · Capstone Lab", "alshaya_c4_day3",
          "Builder and checker: for every deliverable, one of you builds and the other checks the numbers.")
