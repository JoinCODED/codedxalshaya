# -*- coding: utf-8 -*-
"""Day 1 trainee lab · Chat. Task N here = deck slide LN.y and deep link #tN.
L1.1 to L1.9 run in the 1:00 to 4:00 PM block; task 10 is Ahmad's 4:00 to 5:00 PM implementation hour.
L1.8 and L1.9 may move to the start of Day 2 if Day 1 runs long."""
from lab_kit import *

REPORT = {"label": "alshaya-quarterly-operations-report.pdf", "href": "alshaya-quarterly-operations-report.pdf",
          "note": "Quarterly Property Operations Report. Five pages, fictional data, safe to upload."}
DATA   = {"label": "alshaya-day-2-dataset.xlsx", "href": "alshaya-day-2-dataset.xlsx",
          "note": "One workbook, six sheets: occupancy and income, maintenance log, budget against actual, "
                  "employee survey, candidates. Every figure is invented, so it is safe to upload."}
CERT   = {"label": "alshaya-payment-certificate.png", "href": "alshaya-payment-certificate.png",
          "note": "A screenshot of a contractor's interim payment certificate. Fictional."}
OPEN   = [{"label": "Open Claude", "href": CLAUDE, "note": "Start a new chat for each task."}]

TASKS = [
{
 "app": "Claude · web search", "title": "L1.1 · Did Claude search?",
 "scenario": "There is no web search switch. Claude decides from your question whether to answer from what it "
             "learned in training or to search the web first. Ask two questions and see which one searched. (~7 min)",
 "launches": OPEN,
 "roles": [
   {"role": "Engineering", "text": "General question: “What is retention in a construction contract?” This-week question: reveal below.",
    "prompt": "What are the current prices of steel rebar and ready-mix concrete in Kuwait this month?"},
   {"role": "HR", "text": "General question: “What should a probation review form include?” This-week question: reveal below.",
    "prompt": "What changes to Kuwait labor or residency rules for private-sector employees were announced in the last three months?"},
   {"role": "Finance", "text": "General question: “What is the difference between a budget variance and a forecast variance?” This-week question: reveal below.",
    "prompt": "What is the KWD to USD exchange rate this week, and has the Central Bank of Kuwait changed its discount rate recently?"},
   {"role": "BD", "text": "General question: “What makes a good tenant mix for a mall?” This-week question: reveal below.",
    "prompt": "What new retail or mixed-use projects in Kuwait were announced or opened in the last three months?"},
   {"role": "Admin", "text": "General question: “How do I write clear meeting minutes?” This-week question: reveal below.",
    "prompt": "What are the official public holidays in Kuwait for 2027?"},
 ],
 "steps": [
   "Ask the general question for your role. Watch: does Claude search, or answer straight away?",
   "Ask the this-week question for your role (reveal it below, or use your own).",
   "Compare: which answer searched? Look for a searching step and source links.",
   "If an answer that matters has no sources, ask: “Search the web and give me your sources.”"
 ],
 "findings": [{"label": "General question: did it search?", "hint": "yes / no"},
              {"label": "This-week question: did it search?", "hint": "yes / no + one source"}],
 "expect": "Two answers, and one sentence on how you could tell which one searched.",
 "stretch": "Open one of the sources Claude gave. Does the page really say what Claude said it says?"
},
{
 "app": "Claude · prompt framework", "title": "L1.2 · Fix a weak prompt",
 "scenario": "Pick the weak prompt for your role. Rewrite it with all four parts of Microsoft's framework: "
             "Goal, Context, Source, Expectations. Then run both and compare. (~10 min)",
 "gcse": True,
 "roles": [
   {"role": "HR", "weak": "Write a job ad.",
    "text": "You are hiring a Leasing Executive for a retail property. Use the candidate profile in the Day 2 dataset or "
            "type three requirements yourself as the Source.",
    "prompt": "Goal: a job advertisement for a Leasing Executive. Context: we are a property developer in Kuwait hiring for "
              "a busy retail mall; the ad goes on LinkedIn. Source: the requirements below. [paste 3 to 5 requirements] "
              "Expectations: under 200 words, a short intro, 5 bullet points for duties, 4 for requirements, professional "
              "and friendly tone."},
   {"role": "Finance", "weak": "Explain the budget variance.",
    "text": "A department is over budget this quarter. Use the Budget vs Actual sheet in the Day 2 dataset, or paste three "
            "lines of numbers, as the Source.",
    "prompt": "Goal: a short explanation of the three largest budget variances. Context: I report to the finance manager, "
              "who will ask why we are over budget. Source: the budget against actual figures below. [paste lines] "
              "Expectations: a table with line, budget, actual, variance in KWD and %, then three bullet points in plain "
              "English. Do not guess causes that are not in the data; mark them 'to confirm'."},
   {"role": "BD", "weak": "Write an email to a potential tenant.",
    "text": "A retail brand asked about a vacant unit. Make up the unit details or use [PROPERTY A] from the report.",
    "prompt": "Goal: a reply email to a retail brand asking about a vacant ground-floor unit. Context: I work in business "
              "development; this is our first reply and we want a site visit. Source: unit facts below. [paste size, "
              "rent, location, availability date] Expectations: under 150 words, warm and professional, end with two "
              "proposed visit times."},
   {"role": "Engineering", "weak": "Write a site report.",
    "text": "You visited a site today. Type five rough notes as the Source (progress, one delay, one safety point).",
    "prompt": "Goal: a daily site report. Context: I am the site engineer; the project manager reads it every evening. "
              "Source: my notes below. [paste notes] Expectations: headings for Progress, Delays, Safety, Next steps; "
              "bullet points; no more than one page; flag anything that needs a decision."},
   {"role": "Admin", "weak": "Write a meeting invite.",
    "text": "You are organizing a quarterly review meeting. Make up the date, room and attendees.",
    "prompt": "Goal: a meeting invitation for the quarterly operations review. Context: department heads attend; some "
              "need to send figures before the meeting. Source: the details below. [paste date, time, room, agenda items] "
              "Expectations: subject line plus a short message under 120 words, a 4-item agenda, and a clear deadline "
              "for sending figures."},
 ],
 "builder": True,
 "steps": [
   "Pick your role tab and read the weak prompt.",
   "Run the weak prompt in Claude as it is. Keep that answer.",
   "Fill the four builder fields, press Assemble, then Copy. Paste your Source text into Claude with it.",
   "Run it in a new chat and compare the two answers."
 ],
 "expect": "Two answers to the same request, and one line on which part of the framework changed the result most.",
 "stretch": "Remove one part (try Source first) and run it again. What did Claude invent to fill the gap?",
 "challenge": "Write a framework prompt for a real task from your own week, then ask Claude: “What is missing "
              "from my prompt? Ask me up to three questions before you answer.”"
},
{
 "app": "Claude · PDF upload", "title": "L1.3 · Summarize the report, then find the faults",
 "scenario": "A five-page quarterly report. First get a one-page summary. Then ask Claude to check the report "
             "against itself: there are five planted mistakes. This is the 'always check Claude's work' task. (~10 min)",
 "files": [REPORT], "launches": OPEN, "gcse": True,
 "steps": [
   "Download the report and upload it to a new Claude chat (paperclip or drag and drop).",
   "Ask for a one-page summary with Goal, Context, Source and Expectations.",
   "Read the summary. Did Claude repeat anything that looks wrong?",
   "Now ask Claude to check the report for mistakes: totals that do not add up, numbers that disagree between pages."
 ],
 "promptSteps": [
   {"label": "Summarize",
    "goal": "A one-page summary for the operations director: position, occupancy and income, costs, risks.",
    "prompt": "Goal: a one-page summary of the attached quarterly report. Context: I brief the operations director "
              "on Sunday. Source: the attached PDF only. Expectations: five short sections (overall position, "
              "occupancy and income, costs, construction, risks), plain English, every number exactly as in the report."},
   {"label": "Check",
    "goal": "A list of every place where the report disagrees with itself.",
    "prompt": "Check the report for errors. Recalculate every total and percentage, and compare each figure that "
              "appears in more than one place. List every mismatch with the page, what the report says, and what it "
              "should say. Do not fix anything you cannot prove from the report itself.",
    "findings": [{"label": "Fault 1", "hint": "page + what is wrong"}, {"label": "Fault 2", "hint": ""},
                 {"label": "Fault 3", "hint": ""}, {"label": "Fault 4", "hint": ""}, {"label": "Fault 5", "hint": ""}]},
 ],
 "expect": "A summary, plus the faults you found and checked yourself against the PDF. Did the summary repeat any of them?",
 "stretch": "Ask Claude to cite the page for every number in its summary, then spot-check two.",
},
{
 "app": "Claude · Excel upload", "title": "L1.4 · Ask questions of a spreadsheet",
 "scenario": "Upload the workbook and ask it questions, like you would ask a colleague who knows the file. (~8 min)",
 "dataset": dict(DATA, head=["Month", "Property", "Units", "Units Let", "Occupancy %", "Monthly Rent (KWD)", "Collection %"],
                 rows=[["2026-01", "[PROPERTY A]", "48", "40", "83.3", "179,640", "98.1"],
                       ["2026-06", "[PROPERTY B]", "62", "56", "90.3", "217,504", "96.8"]],
                 more="Occupancy & Income sheet shown. Five more sheets in the workbook."),
 "launches": OPEN,
 "roles": [
   {"role": "Finance", "text": "Use the Budget vs Actual sheet.",
    "prompt": "Using the Budget vs Actual sheet: which three lines are furthest over budget in KWD, and by what percentage? Show the rows you used."},
   {"role": "Engineering", "text": "Use the Maintenance Log sheet.",
    "prompt": "Using the Maintenance Log sheet: how many high-priority tickets are still open, which property has the most, and which open ticket is oldest? Show the rows you used."},
   {"role": "BD", "text": "Use the Occupancy & Income sheet.",
    "prompt": "Using the Occupancy & Income sheet: which property lost the most occupancy between January and June, and how much monthly rent does that represent? Show your working."},
   {"role": "HR", "text": "Use the Employee Survey sheet.",
    "prompt": "Using the Employee Survey sheet: which department has the lowest average satisfaction score, and which survey question scores lowest across the company?"},
   {"role": "Admin", "text": "Use any sheet you like.",
    "prompt": "Describe each sheet in this workbook in one line: what it holds, how many rows, and the date range."},
 ],
 "steps": [
   "Download the workbook and upload it to a new chat.",
   "Ask the question for your role, then two follow-up questions of your own.",
   "Open the workbook yourself and check one of Claude's numbers."
 ],
 "findings": [{"label": "A number Claude gave", "hint": "the question + the answer"},
              {"label": "Did it match the sheet?", "hint": "yes / no + what you found"}],
 "expect": "Three answers from the data and one number you confirmed yourself.",
 "stretch": "Ask: “What in this data would worry a manager? List three things with the numbers.”"
},
{
 "app": "Claude · image upload", "title": "L1.5 · Read a screenshot",
 "scenario": "Someone sends you a screenshot of a table instead of the file. Claude can read the picture, so you do "
             "not have to retype it. Then check the arithmetic. (~7 min)",
 "files": [CERT], "launches": OPEN,
 "steps": [
   "Download the image and upload it to a new chat.",
   "Ask Claude to turn the table into rows: item, unit, quantity, rate, amount.",
   "Ask Claude to recalculate every line and the totals. Does everything add up?"
 ],
 "prompt": "Read the attached payment certificate. Put the work items in a table with item, unit, quantity, rate and "
           "amount. Then recalculate each amount (quantity x rate), the gross total, the 10% retention and the net "
           "amount due. List any line or total that does not match.",
 "findings": [{"label": "Anything that does not add up?", "hint": "line + correct figure"},
              {"label": "Correct net amount due", "hint": "KWD"}],
 "expect": "The table as text, and any arithmetic mistake found and checked by you.",
 "stretch": "Ask for the corrected table as a downloadable Excel file.",
},
{
 "app": "Claude · Artifact", "title": "L1.6 · Build a pricing calculator",
 "scenario": "Ask Claude for an interactive calculator you can use again. It appears as an Artifact next to the chat. "
             "Pick property or contracting. (~8 min)",
 "launches": OPEN,
 "roles": [
   {"role": "Lease pricing", "text": "For leasing, BD and finance.",
    "prompt": "Goal: an interactive lease pricing calculator. Context: our leasing team prices retail units for new "
              "tenants. Source: use these inputs: unit area (m²), rent per m² per month (KWD), service charge per m² "
              "(KWD), rent-free months, yearly rent increase (%), lease length (years). Expectations: build it as an "
              "interactive Artifact. Show monthly rent, first-year cost after rent-free months, and total lease value, "
              "with a small year-by-year table. KWD with 3 decimals."},
   {"role": "Bid pricing", "text": "For engineering, contracting and procurement.",
    "prompt": "Goal: an interactive bid pricing calculator. Context: our estimators price small fit-out works. Source: "
              "inputs for materials, labor, equipment and subcontractors (KWD), overhead %, contingency % and profit "
              "margin %. Expectations: build it as an interactive Artifact. Show each step and the final bid price, and "
              "a warning if the margin is under 8%. KWD with 3 decimals."},
 ],
 "steps": [
   "Pick a tab and copy the prompt (or write your own with the four parts).",
   "Run it. The calculator opens next to the chat.",
   "Change two inputs and check one result with your phone's calculator.",
   "Ask for one change, for example “Add a field for a one-off fit-out contribution.”"
 ],
 "expect": "A working calculator, one result you checked by hand, and one change you asked for.",
 "stretch": "Ask Claude to explain each formula in the calculator in one line, so a colleague can trust it."
},
{
 "app": "Claude · Artifact", "title": "L1.7 · Dashboard, chart and summary",
 "scenario": "Same workbook as L1.4. This time ask for a small dashboard: three key numbers, one chart, and a short "
             "written summary underneath. (~10 min)",
 "files": [DATA], "launches": OPEN,
 "roles": [
   {"role": "Finance", "text": "Budget vs Actual.",
    "prompt": "Build a dashboard Artifact from the Budget vs Actual sheet: total budget, total actual and total variance at the top; a bar chart of variance by line; then 3 bullet points summarizing what a finance manager should look at first."},
   {"role": "Engineering", "text": "Maintenance Log.",
    "prompt": "Build a dashboard Artifact from the Maintenance Log sheet: open tickets, high-priority open tickets and average days open at the top; a bar chart of open tickets by category; then 3 bullet points on where to act first."},
   {"role": "BD", "text": "Occupancy & Income.",
    "prompt": "Build a dashboard Artifact from the Occupancy & Income sheet: current occupancy, monthly rent and collection rate at the top; a line chart of occupancy by month for each property; then 3 bullet points for a leasing meeting."},
   {"role": "HR", "text": "Employee Survey.",
    "prompt": "Build a dashboard Artifact from the Employee Survey sheet: response count, average score and lowest-scoring department at the top; a bar chart of average score by department; then 3 bullet points for the HR manager."},
   {"role": "Admin", "text": "Pick any sheet.",
    "prompt": "Build a dashboard Artifact from the sheet I choose: three key numbers at the top, one clear chart, then 3 bullet points in plain English."},
 ],
 "steps": [
   "Upload the workbook to a new chat (or continue your L1.4 chat).",
   "Ask for the dashboard for your role.",
   "Check the chart: does the biggest bar or the highest point match the sheet?",
   "Ask for one change, for example a different chart type or a filter by property."
 ],
 "expect": "A dashboard with a chart and a written summary, and one figure on it you checked against the sheet.",
 "stretch": "Ask Claude to export the summary and the chart data as an Excel file you can send."
},
{
 "app": "Claude · PowerPoint file", "title": "L1.8 · Make a slide deck",
 "scenario": "Turn the quarterly report into a short PowerPoint you can download and edit. If Day 1 runs long, "
             "this task moves to the start of Day 2. (~10 min)",
 "files": [REPORT], "launches": OPEN, "gcse": True,
 "steps": [
   "Go back to your L1.3 chat (Claude already has the report), or upload it again.",
   "Ask for a 5-slide PowerPoint (.pptx) file. Say who will watch it and what each slide covers.",
   "Download the file and open it.",
   "Check two numbers against the report, and fix one slide by hand."
 ],
 "prompt": "Goal: a 5-slide PowerPoint presentation from the attached quarterly report. Context: I present to the "
           "operations director for 10 minutes on Sunday. Source: the report only, and leave out the five faults we "
           "found. Expectations: slides for position, occupancy and income, costs, risks, and next steps; a title and "
           "no more than 4 bullet points per slide; create it as a downloadable .pptx file.",
 "expect": "A .pptx file on your laptop, with numbers you checked and one slide you edited.",
 "stretch": "Ask for speaker notes on every slide in the same file."
},
{
 "app": "Claude · Word file", "title": "L1.9 · Make a Word document",
 "scenario": "A real Word file you can download, edit and send, not a reply you copy out of the chat. If Day 1 runs "
             "long, this task moves to the start of Day 2. (~10 min)",
 "launches": OPEN, "gcse": True,
 "roles": [
   {"role": "HR", "text": "A staff memo.",
    "prompt": "Goal: a staff memo about the new working hours during Ramadan. Context: HR sends it to all office staff two weeks before. Source: hours 9:00 AM to 2:00 PM, Sunday to Thursday; site teams follow their project schedule. Expectations: one page, headings, plain English, create it as a downloadable .docx file."},
   {"role": "Finance", "text": "A payment reminder.",
    "prompt": "Goal: a second payment reminder letter. Context: the tenant is 45 days late; finance sends it. Source: tenant [UNIT 12], amount KWD 4,250.000, due 1 November 2026. Expectations: formal, firm, under 200 words, with space for a signature, as a downloadable .docx file."},
   {"role": "BD", "text": "A one-page proposal.",
    "prompt": "Goal: a one-page leasing proposal. Context: a coffee brand wants a 120 m² ground-floor unit. Source: rent KWD 18 per m² per month, 3-month rent-free period, 5-year lease. Expectations: headings for the offer, terms and next steps, as a downloadable .docx file."},
   {"role": "Engineering", "text": "A method statement outline.",
    "prompt": "Goal: a method statement outline for replacing a lift motor. Context: facilities shares it with the contractor and the mall manager. Source: work at night, 3 nights, the north lift only. Expectations: headings for scope, sequence, safety, tenant notice and sign-off, as a downloadable .docx file."},
   {"role": "Admin", "text": "A visitor notice.",
    "prompt": "Goal: a notice for visitors about parking changes. Context: reception prints it and posts it at the entrance. Source: level B1 closed from 5 to 12 January for painting; use level B2. Expectations: large clear headings, under 120 words, English and Arabic, as a downloadable .docx file."},
 ],
 "steps": [
   "Pick your role and copy the prompt (or use a real document from your week, with sample details).",
   "Run it. If Claude answers in the chat instead, reply: “Create this as a downloadable Word (.docx) file.”",
   "Download and open the file in Word.",
   "Check every fact before you would send it."
 ],
 "expect": "A .docx file you could send after your own check.",
 "stretch": "Ask Claude to add your department's standard headings and a table, then download the new version."
},
{
 "app": "Implementation hour · with Ahmad", "title": "Implementation hour · Your own task",
 "scenario": "4:00 to 5:00 PM, led by Ahmad Maher. Take one manual task from your own week and hand it to Claude, "
             "start to finish. Use sample or made-up data, never real tenant, salary or contract records.",
 "launches": OPEN, "builder": True,
 "steps": [
   "List three manual tasks you did this week that took more than 30 minutes each.",
   "Pick the one that repeats most often.",
   "Write a Goal, Context, Source, Expectations prompt for it in the builder below.",
   "Make a sample version of the file or text it needs, and run the prompt.",
   "Ask for a finished file or Artifact (a .docx, .xlsx, .pptx, a calculator or a dashboard). Keep the prompt for Day 2."
 ],
 "findings": [{"label": "Manual task 1", "hint": "what + how long"}, {"label": "Manual task 2", "hint": ""},
              {"label": "Manual task 3", "hint": ""}, {"label": "The file or Artifact you made", "hint": ""}],
 "expect": "Three tasks listed, one prompt written, and one file or Artifact produced. Tomorrow you turn this prompt "
           "into a Project and a skill.",
}
]

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-1-lab.html", 1, "Day 1 Lab · Chat · CODED × Alshaya",
          "Day 1 · Chat Lab", "alshaya_c4_day1",
          "Finish the steps, then try the stretch. Every task has a prompt you can reveal if you get stuck.")
