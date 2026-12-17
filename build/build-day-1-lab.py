# -*- coding: utf-8 -*-
"""Day 1 trainee lab · Chat. Task N here = deck slide LN.y and deep link #tN.
L1.1 to L1.9 run in the 1:00 to 4:00 PM block; task 10 is Ahmad's 4:00 to 5:00 PM implementation hour.
L1.8 and L1.9 may move to the start of Day 2 if Day 1 runs long."""
from lab_kit import *
from task_menu import MENU, menu_html, roles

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
 "launches": OPEN, "visiblePrompts": True, "promptLabel": "This-week question · tap to copy",
 "roles": [
   {"role": "Engineering", "text": "General question: “What is retention in a construction contract?”",
    "prompt": "What are the current prices of steel rebar and ready-mix concrete in Kuwait this month?"},
   {"role": "HR", "text": "General question: “What should a probation review form include?”",
    "prompt": "What changes to Kuwait labor or residency rules for private-sector employees were announced in the last three months?"},
   {"role": "Finance", "text": "General question: “What is the difference between a budget variance and a forecast variance?”",
    "prompt": "What is the KWD to USD exchange rate this week, and has the Central Bank of Kuwait changed its discount rate recently?"},
   {"role": "BD", "text": "General question: “What makes a good tenant mix for a mall?”",
    "prompt": "What new retail or mixed-use projects in Kuwait were announced or opened in the last three months?"},
   {"role": "Admin", "text": "General question: “How do I write clear meeting minutes?”",
    "prompt": "What are the official public holidays in Kuwait for 2027?"},
 ],
 "steps": [
   "Ask the general question for your role. Watch: does Claude search, or answer straight away?",
   "Ask the this-week question for your role (in your tab).",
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
    "text": "<b>The situation.</b> You are in HR. The company is hiring a Leasing Executive for a busy retail mall. "
            "The ad goes on LinkedIn this week, and the leasing manager wants to see it first. Everything Claude needs "
            "is below: copy the Source block into Claude with your prompt.",
    "blocks": [{"label": "Source · role requirements (fictional)", "text":
      "ROLE: Leasing Executive · retail mall, Kuwait City\n"
      "Duties: manage 40 retail units; find and sign new tenants; handle lease renewals; keep the CRM up to date; "
      "report vacancies weekly to the leasing manager\n"
      "Must have: 4+ years retail leasing; negotiation; English and Arabic\n"
      "Nice to have: CRM experience; a property qualification\n"
      "Offer: competitive salary, annual ticket, medical insurance. Apply by 15 January 2027."}],
    "prompt": "Goal: a job advertisement for a Leasing Executive. Context: we are a property developer in Kuwait hiring "
              "for a busy retail mall; the ad goes on LinkedIn and the leasing manager approves it first. Source: the role "
              "requirements I paste below. Expectations: under 200 words, a two-line intro, bullet points for duties and "
              "requirements, professional and friendly tone."},
   {"role": "Finance", "weak": "Explain the budget variance.",
    "text": "<b>The situation.</b> You are in finance. The finance manager meets you tomorrow and will ask why "
            "[PROPERTY A] is over budget for November. The figures are below: copy the Source block into Claude with "
            "your prompt.",
    "blocks": [{"label": "Source · budget vs actual, November 2026 (fictional, KWD)", "text":
      "Line                    Budget      Actual\n"
      "Property maintenance    15,000.000  17,450.000\n"
      "Utilities                7,300.000   8,020.000\n"
      "Marketing and leasing    6,000.000   4,100.000\n"
      "Cleaning                 4,800.000   5,310.000"}],
    "prompt": "Goal: a short explanation of the largest budget variances. Context: I report to the finance manager, who "
              "will ask tomorrow why we are over budget. Source: the budget against actual table I paste below. "
              "Expectations: a table with line, budget, actual, variance in KWD and %, then three bullet points in plain "
              "English; mark any cause that is not in the data as 'to confirm'."},
   {"role": "BD", "weak": "Write an email to a potential tenant.",
    "text": "<b>The situation.</b> You work in business development. A coffee brand emailed asking about a ground-floor "
            "unit. You want them to book a viewing. Their email and the unit facts are below: copy the Source block "
            "into Claude with your prompt.",
    "blocks": [{"label": "Source · inquiry and unit facts (fictional)", "text":
      "INQUIRY: \"We are looking for a ground-floor unit of 100 to 140 m2 for a specialty coffee shop, near an entrance "
      "with outdoor seating. We would like to open by April. What do you have and what are the terms?\"\n\n"
      "UNIT G-09: 120 m2, ground floor, next to the east entrance, 30 m2 terrace allowed. Rent KWD 18.000 per m2 per "
      "month; service charge KWD 2.500 per m2 per month. Available 1 February 2027. 3 months rent-free for fit-out on "
      "a 5-year lease. Viewing slots: Sunday 10:00 AM or Tuesday 2:00 PM."}],
    "prompt": "Goal: a reply email to this leasing inquiry. Context: I work in business development; this is our first "
              "reply and we want a site visit. Source: the inquiry and unit facts I paste below. Expectations: under 150 "
              "words, warm and professional, key terms in a short list, offer the two viewing slots."},
   {"role": "Engineering", "weak": "Write a site report.",
    "text": "<b>The situation.</b> You are the site engineer. These are your rough notes from today. The project "
            "manager reads your report every evening and forwards it to the client. Copy the Source block into Claude "
            "with your prompt.",
    "blocks": [{"label": "Source · today's site notes (fictional)", "text":
      "- Blockwork level 3 done 80%. Plastering started east side.\n"
      "- Joinery delivery for units 4 to 6 late again, supplier says Sunday.\n"
      "- 2 workers without harness on scaffold at 10:30, work stopped, toolbox talk done.\n"
      "- MEP inspection passed level 2.\n"
      "- Client wants to change the lobby tile: adds 3 weeks to the order. Decision needed.\n"
      "- 46 workers on site."}],
    "prompt": "Goal: a daily site report. Context: I am the site engineer; the project manager reads it every evening and "
              "forwards it to the client. Source: my site notes pasted below. Expectations: headings for Safety (first), "
              "Progress, Delays, Decisions needed, Next steps; bullet points; one page; flag anything that needs a decision."},
   {"role": "Admin", "weak": "Write a meeting invite.",
    "text": "<b>The situation.</b> You organize the quarterly operations review. Department heads attend, and some must "
            "send figures before the meeting. The details are below: copy the Source block into Claude with your prompt.",
    "blocks": [{"label": "Source · meeting details (fictional)", "text":
      "Meeting: Q4 operations review\n"
      "Date and time: Wednesday 7 January 2027, 10:00 AM to 11:30 AM\n"
      "Room: Board Room, 5th floor\n"
      "Attendees: operations, facilities, leasing and finance heads\n"
      "Agenda: occupancy; maintenance backlog; budget against actual; 2027 priorities\n"
      "Figures due: finance and leasing send their figures by Sunday 4 January"}],
    "prompt": "Goal: a meeting invitation for the Q4 operations review. Context: department heads attend; finance and "
              "leasing must send figures first. Source: the meeting details I paste below. Expectations: a subject line "
              "and a message under 120 words, the agenda as a numbered list, the figures deadline in bold."},
 ],
 "builder": True,
 "steps": [
   "Pick your role tab. Read the situation and the weak prompt.",
   "Run the weak prompt in Claude exactly as it is. Keep that answer.",
   "Fill the four builder fields from the situation, press Assemble, then Copy. In the Source field you can simply "
   "write “the text I paste below”.",
   "In a new chat, paste your prompt, then copy the Source block and paste it under the prompt. Send.",
   "Compare the two answers."
 ],
 "expect": "Two answers to the same request, and one line on which part of the framework changed the result most.",
 "stretch": "Remove one part (try Source first) and run it again. What did Claude invent to fill the gap?",
 "challenge": "Send Claude your framework prompt and ask: “What is missing from this prompt? Ask me up to three "
              "questions.” Answer them using the situation text in your tab; if the answer is not there, reply \u201cnot known\u201d."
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
   {"role": "Finance", "text": "Uses the Budget vs Actual sheet. Ask the three questions in order.",
    "blocks": [{"label": "Question 1", "text": "Using the Budget vs Actual sheet: which lines are over budget, by how much in KWD and by what percentage? Show the rows you used."},
               {"label": "Question 2", "text": "Which lines are under budget, and by how much?"},
               {"label": "Question 3", "text": "What is the total overspend across all lines, net of the underspend?"}]},
   {"role": "Engineering", "text": "Uses the Maintenance Log sheet. Ask the three questions in order.",
    "blocks": [{"label": "Question 1", "text": "Using the Maintenance Log sheet: how many high-priority tickets are still open, and which property has the most? Show the rows you used."},
               {"label": "Question 2", "text": "Which open ticket has been open the longest, and what is it about?"},
               {"label": "Question 3", "text": "Which category has the most open tickets?"}]},
   {"role": "BD", "text": "Uses the Occupancy & Income sheet. Ask the three questions in order.",
    "blocks": [{"label": "Question 1", "text": "Using the Occupancy & Income sheet: which property lost the most occupancy between January and June? Show your working."},
               {"label": "Question 2", "text": "How much monthly rent did that property lose between January and June, in KWD?"},
               {"label": "Question 3", "text": "Which property has the best collection rate in June?"}]},
   {"role": "HR", "text": "Uses the Employee Survey sheet. Ask the three questions in order.",
    "blocks": [{"label": "Question 1", "text": "Using the Employee Survey sheet: which department has the lowest average overall satisfaction?"},
               {"label": "Question 2", "text": "Which survey question has the lowest average score across all departments?"},
               {"label": "Question 3", "text": "How many responses came from each department?"}]},
   {"role": "Admin", "text": "Uses the whole workbook. Ask the three questions in order.",
    "blocks": [{"label": "Question 1", "text": "Describe each sheet in this workbook in one line: what it holds, how many rows, and the date range."},
               {"label": "Question 2", "text": "Which sheet would I use to see how many maintenance tickets are still open?"},
               {"label": "Question 3", "text": "Using that sheet, how many tickets are still open?"}]},
 ],
 "steps": [
   "Download the workbook and upload it to a new chat.",
   "Pick your role tab and ask the three questions, one at a time.",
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
 "app": "Claude · Artifact", "title": "L1.6 · Build a pricing calculator", "rolesLabel": "Pick a calculator",
 "scenario": "Ask Claude for an interactive calculator you can use again. It appears as an Artifact next to the chat. "
             "Pick property or contracting. (~8 min)",
 "launches": OPEN,
 "visiblePrompts": True,
 "roles": [
   {"role": "Lease pricing", "text": "For leasing, BD and finance.",
    "blocks": [{"label": "Test case", "text": "Area 120 m2 · rent KWD 18.000 per m2 per month · service charge KWD 2.500 per m2 · 3 rent-free months · 5% yearly increase · 5-year lease\nExpected monthly rent in year 1: 120 x 18 = KWD 2,160.000 (plus KWD 300.000 service charge)"}],
    "prompt": "Goal: an interactive lease pricing calculator. Context: our leasing team prices retail units for new "
              "tenants. Source: use these inputs: unit area (m²), rent per m² per month (KWD), service charge per m² "
              "(KWD), rent-free months, yearly rent increase (%), lease length (years). Expectations: build it as an "
              "interactive Artifact. Show monthly rent, first-year cost after rent-free months, and total lease value, "
              "with a small year-by-year table. KWD with 3 decimals."},
   {"role": "Bid pricing", "text": "For engineering, contracting and procurement.",
    "blocks": [{"label": "Test case", "text": "Materials KWD 12,000 · labor KWD 8,500 · equipment KWD 2,000 · subcontractors KWD 5,500 · overhead 10% · contingency 5% · margin 12%\nExpected direct cost: 12,000 + 8,500 + 2,000 + 5,500 = KWD 28,000.000. Check the calculator shows this before overhead."}],
    "prompt": "Goal: an interactive bid pricing calculator. Context: our estimators price small fit-out works. Source: "
              "inputs for materials, labor, equipment and subcontractors (KWD), overhead %, contingency % and profit "
              "margin %. Expectations: build it as an interactive Artifact. Show each step and the final bid price, and "
              "a warning if the margin is under 8%. KWD with 3 decimals."},
 ],
 "steps": [
   "Pick a tab and copy the prompt.",
   "Run it. The calculator opens next to the chat.",
   "Type in the test case from your tab and compare with the expected result.",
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
 "visiblePrompts": True,
 "roles": [
   {"role": "Finance", "text": "Budget vs Actual.",
    "prompt": "Build a dashboard Artifact from the Budget vs Actual sheet: total budget, total actual and total variance at the top; a bar chart of variance by line; then 3 bullet points summarizing what a finance manager should look at first."},
   {"role": "Engineering", "text": "Maintenance Log.",
    "prompt": "Build a dashboard Artifact from the Maintenance Log sheet: open tickets, high-priority open tickets and average days open at the top; a bar chart of open tickets by category; then 3 bullet points on where to act first."},
   {"role": "BD", "text": "Occupancy & Income.",
    "prompt": "Build a dashboard Artifact from the Occupancy & Income sheet: current occupancy, monthly rent and collection rate at the top; a line chart of occupancy by month for each property; then 3 bullet points for a leasing meeting."},
   {"role": "HR", "text": "Employee Survey.",
    "prompt": "Build a dashboard Artifact from the Employee Survey sheet: response count, average score and lowest-scoring department at the top; a bar chart of average score by department; then 3 bullet points for the HR manager."},
   {"role": "Admin", "text": "Maintenance Log, by property.",
    "prompt": "Build a dashboard Artifact from the Maintenance Log sheet: total tickets, open tickets and closed tickets at the top; a bar chart of open tickets by property; then 3 bullet points in plain English for the office manager."},
 ],
 "steps": [
   "Upload the workbook to a new chat (or continue your L1.4 chat).",
   "Ask for the dashboard for your role.",
   "Check the chart: does the biggest bar or the highest point match the sheet?",
   "Ask for one change: \u201cUse a different chart type and put the biggest value first.\u201d"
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
   "Send the prompt below (tap to copy). It asks for a 5-slide PowerPoint (.pptx) file.",
   "Download the file and open it.",
   "Check two numbers against the report, and fix one slide by hand."
 ],
 "starters": ["Goal: a 5-slide PowerPoint presentation from the attached quarterly report. Context: I present to the "
           "operations director for 10 minutes on Sunday. Source: the report only; check every number against the report and flag anything that does "
           "not add up. Expectations: slides for position, occupancy and income, costs, risks, and next steps; a title and "
           "no more than 4 bullet points per slide; create it as a downloadable .pptx file."],
 "expect": "A .pptx file on your laptop, with numbers you checked and one slide you edited.",
 "stretch": "Ask for speaker notes on every slide in the same file."
},
{
 "app": "Claude · Word file", "title": "L1.9 · Make a Word document",
 "scenario": "A real Word file you can download, edit and send, not a reply you copy out of the chat. If Day 1 runs "
             "long, this task moves to the start of Day 2. (~10 min)",
 "launches": OPEN, "gcse": True,
 "visiblePrompts": True,
 "roles": [
   {"role": "HR", "text": "A staff memo.",
    "prompt": "Goal: a staff memo about the new working hours during Ramadan. Context: HR sends it to all office staff two weeks before. Source: hours 9:00 AM to 2:00 PM, Sunday to Thursday; site teams follow their project schedule. Expectations: one page, headings, plain English, create it as a downloadable .docx file."},
   {"role": "Finance", "text": "A payment reminder.",
    "prompt": "Goal: a second payment reminder letter. Context: the tenant is 45 days late; finance sends it. Source: [TENANT A], unit G-04, amount KWD 4,250.000, due 1 November 2026. Expectations: formal, firm, under 200 words, with space for a signature, as a downloadable .docx file."},
   {"role": "BD", "text": "A one-page proposal.",
    "prompt": "Goal: a one-page leasing proposal. Context: a coffee brand wants a 120 m² ground-floor unit. Source: rent KWD 18 per m² per month, 3-month rent-free period, 5-year lease. Expectations: headings for the offer, terms and next steps, as a downloadable .docx file."},
   {"role": "Engineering", "text": "A method statement outline.",
    "prompt": "Goal: a method statement outline for replacing a lift motor. Context: facilities shares it with the contractor and the mall manager. Source: work at night, 3 nights, the north lift only. Expectations: headings for scope, sequence, safety, tenant notice and sign-off, as a downloadable .docx file."},
   {"role": "Admin", "text": "A visitor notice.",
    "prompt": "Goal: a notice for visitors about parking changes. Context: reception prints it and posts it at the entrance. Source: level B1 closed from 5 to 12 January for painting; use level B2. Expectations: large clear headings, under 120 words, English and Arabic, as a downloadable .docx file."},
 ],
 "steps": [
   "Pick your role tab and copy the prompt.",
   "Run it. If Claude answers in the chat instead, reply: “Create this as a downloadable Word (.docx) file.”",
   "Download and open the file in Word.",
   "Check every fact before you would send it."
 ],
 "expect": "A .docx file you could send after your own check.",
 "stretch": "Ask Claude: \u201cAdd these headings: Purpose, Details, Action required, Contact. Add a table of the key dates.\u201d Download the new version."
},
{
 "app": "Implementation hour · with Ahmad", "title": "Implementation hour · A manual task, handed to Claude", "rolesLabel": "Pick a task from the menu",
 "scenario": "4:00 to 5:00 PM, led by Ahmad Maher. Below is a menu of 10 manual tasks people in your departments do "
             "every week. Pick the three closest to your own week, then hand one of them to Claude from start to finish. "
             "Every task comes with fictional sample material, so you never use real tenant, salary or contract records.",
 "widget": menu_html(),
 "launches": OPEN, "builder": True,
 "roles": roles("source", labels={"source": "Source · sample material (fictional)"}, reveal="prompt"),
 "steps": [
   "Read the menu. Write the three task codes closest to your week in the boxes below.",
   "Pick one of the three and open its tab. Read the sample material.",
   "Write a Goal, Context, Source, Expectations prompt for it in the builder (Source: \u201cthe text I paste below\u201d).",
   "In Claude, paste your prompt, then the sample material. Ask for a finished file or Artifact.",
   "Download the result. Ahmad checks each prompt. Keep your chat: tomorrow this task becomes a Project and a skill."
 ],
 "findings": [{"label": "Your three task codes", "hint": "for example FIN-1, ADM-1, HR-2"},
              {"label": "The task you handed to Claude", "hint": "code"},
              {"label": "What you got back", "hint": ".docx / .xlsx / Artifact"}],
 "expect": "Three tasks chosen, one framework prompt written, and one file or Artifact produced. If none of the 10 is "
           "close to your week, tell Ahmad: he will pick the nearest one with you.",
}
]

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-1-lab.html", 1, "Day 1 Lab · Chat · CODED × Alshaya",
          "Day 1 · Chat Lab", "alshaya_c4_day1",
          "Finish the steps, then try the stretch. Every task has a prompt you can reveal if you get stuck.")
