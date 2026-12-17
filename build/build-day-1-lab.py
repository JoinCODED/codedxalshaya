# -*- coding: utf-8 -*-
"""Day 1 trainee lab · Chat. Task N = deck slide L1.N and deep link #tN.
Every task is a guided flow: one action per step, every input inside the step (see lab_kit.py).
L1.1 to L1.9 run 1:00 to 4:00 PM; task 10 is Ahmad Maher's implementation hour.
L1.8 and L1.9 are copied into the Day 2 lab in case they carry over."""
from lab_kit import *
from task_menu import MENU

REPORT = [{"label": "alshaya-quarterly-operations-report.pdf", "href": "alshaya-quarterly-operations-report.pdf"}]
DATA   = [{"label": "alshaya-day-2-dataset.xlsx", "href": "alshaya-day-2-dataset.xlsx"}]
CERT   = [{"label": "alshaya-payment-certificate.png", "href": "alshaya-payment-certificate.png"}]
ROLE   = CHOOSE("Choose your role.", "role", ROLES)
UPLOAD = ("Upload the file to the chat: click the <b>+</b> button in the message box and choose the file, or drag the "
          "file into the chat window.")
NEWCHAT = "Start a new chat: click <b>New chat</b> at the top of Claude's left sidebar."
DOWNLOAD_FILE = ("Claude's answer shows a file card. Click it to download the file, then open it from your Downloads folder.")
TASK_IDS = [m["id"] for m in MENU]
MENU_BY = {m["id"]: m for m in MENU}

TASKS = [
# ------------------------------------------------------------------ L1.1
{"app": "Claude · web search", "title": "L1.1 · Did Claude search?",
 "intro": "Claude decides by itself whether to answer from what it already knows or to search the web first. You will "
          "ask two questions and see when it searches. About 7 minutes.",
 "flow": [
  OPEN(),
  ROLE,
  {"t": "Copy this general question. Paste it into the Claude chat and send it.",
   "copy": {"HR": "What should a probation review form include?",
            "Finance": "What is the difference between a budget variance and a forecast variance?",
            "BD": "What makes a good tenant mix for a shopping mall?",
            "Engineering": "What is retention in a construction contract?",
            "Admin": "How do I write clear meeting minutes?"}},
  CHECK("Look under Claude's answer for source links, or a short searching step while it worked.",
        [("Yes, it searched", "That can happen: Claude decided to check the web. Either way, you can now see the difference.", True),
         ("No, it answered straight away", "As expected. This is general knowledge, so Claude answered from what it learned in training.", True)],
        q="Did Claude search the web for this answer?"),
  {"t": NEWCHAT + " Then copy this question about this week, paste it and send it.",
   "copy": {"HR": "What changes to Kuwait labor or residency rules for private-sector employees were announced in the last three months?",
            "Finance": "What is the KWD to USD exchange rate this week, and has the Central Bank of Kuwait changed its discount rate recently?",
            "BD": "What new retail or mixed-use projects in Kuwait were announced or opened in the last three months?",
            "Engineering": "What are the current prices of steel rebar and ready-mix concrete in Kuwait this month?",
            "Admin": "What are the official public holidays in Kuwait for 2027?"}},
  CHECK("Look for source links under the answer.",
        [("Yes, with sources", "Right. Recent facts need a search, and Claude did it. Skip step 7 and go to step 8.", True),
         ("No sources", "Then the answer may be out of date while sounding sure. Do step 7.", False)],
        q="Did Claude search the web this time?"),
  {"t": "Only if there were no sources: copy this follow-up and send it in the same chat.",
   "copy": "Search the web for this and give me your sources."},
  CHECK("Click one source link and read the page for 30 seconds.",
        [("Yes", "Good. That is the habit: open one source before you use a recent fact.", True),
         ("Partly", "Common. Use only the part the source supports, or ask Claude to check again.", True),
         ("No", "Good catch. Tell Claude what the page says and ask it to correct the answer.", True)],
        q="Does the page say what Claude said?"),
 ],
 "expect": "You saw one answer from training and one from a web search, and you checked one source.",
 "stretch": "Ask Claude: “Which parts of your last answer could be out of date?”"},

# ------------------------------------------------------------------ L1.2
{"app": "Claude · prompt framework", "title": "L1.2 · Fix a weak prompt",
 "intro": "You will send a weak prompt, then rewrite it with Microsoft's four parts: Goal, Context, Source, Expectations. "
          "About 10 minutes.",
 "flow": [
  OPEN(),
  ROLE,
  {"t": "Read your situation. You will use it in step 6.", "show": {
    "HR": "You are in HR. The company is hiring a Leasing Executive for a busy retail mall. The ad goes on LinkedIn this "
          "week, and the leasing manager wants to see it first.",
    "Finance": "You are in finance. The finance manager meets you tomorrow and will ask why [PROPERTY A] is over budget "
               "for November.",
    "BD": "You work in business development. A coffee brand emailed asking about a ground-floor unit. You want them to "
          "book a viewing.",
    "Engineering": "You are the site engineer. You have rough notes from today. The project manager reads your report "
                   "every evening and sends it to the client.",
    "Admin": "You organize the Q4 operations review. Department heads attend, and finance and leasing must send figures "
             "before the meeting."}},
  {"t": "Copy this weak prompt. Paste it into Claude exactly as it is and send it. Read the answer.",
   "copy": {"HR": "Write a job ad.", "Finance": "Explain the budget variance.", "BD": "Write an email to a potential tenant.",
            "Engineering": "Write a site report.", "Admin": "Write a meeting invite."}},
  CHECK("Read Claude's answer.",
        [("Yes", "Look again: does it use any real detail from your situation? Without the four parts, Claude can only guess.", False),
         ("No", "Right. It is generic because Claude had to guess everything. Now give it the four parts.", True)],
        q="Could you send that answer as it is?"),
  {"t": "Build a better prompt. Fill each box from your situation in step 3, then press <b>Assemble</b>, then <b>Copy</b>. "
        "In the Source box, write: the text I paste below.",
   "builder": True,
   "reveal": {
    "HR": "Goal: a job advertisement for a Leasing Executive. Context: we are a property developer in Kuwait hiring for a busy retail mall; the ad goes on LinkedIn and the leasing manager approves it first. Source: the role requirements I paste below. Expectations: under 200 words, a two-line intro, bullet points for duties and requirements, professional and friendly tone.",
    "Finance": "Goal: a short explanation of the largest budget variances. Context: the finance manager will ask me tomorrow why [PROPERTY A] is over budget for November. Source: the budget against actual table I paste below. Expectations: a table with line, budget, actual, variance in KWD and %, then three bullet points in plain English; mark any cause that is not in the data as 'to confirm'.",
    "BD": "Goal: a reply email to this leasing inquiry. Context: I work in business development; this is our first reply and we want a site visit. Source: the inquiry and unit facts I paste below. Expectations: under 150 words, warm and professional, key terms in a short list, offer the two viewing slots.",
    "Engineering": "Goal: a daily site report. Context: I am the site engineer; the project manager reads it every evening and sends it to the client. Source: my site notes pasted below. Expectations: headings for Safety (first), Progress, Delays, Decisions needed, Next steps; bullet points; one page.",
    "Admin": "Goal: a meeting invitation for the Q4 operations review. Context: department heads attend; finance and leasing must send figures first. Source: the meeting details I paste below. Expectations: a subject line and a message under 120 words, the agenda as a numbered list, the figures deadline in bold."}},
  {"t": NEWCHAT + " Paste your prompt. Then copy this Source material, paste it under your prompt, and send.",
   "copyLabel": "Source material (fictional)",
   "copy": {
    "HR": "ROLE: Leasing Executive · retail mall, Kuwait City\nDuties: manage 40 retail units; find and sign new tenants; handle lease renewals; keep the CRM up to date; report vacancies weekly to the leasing manager\nMust have: 4+ years retail leasing; negotiation; English and Arabic\nNice to have: CRM experience; a property qualification\nOffer: competitive salary, annual ticket, medical insurance. Apply by 15 January 2027.",
    "Finance": "BUDGET VS ACTUAL · November 2026 · [PROPERTY A] (KWD)\nLine                    Budget      Actual\nProperty maintenance    15,000.000  17,450.000\nUtilities                7,300.000   8,020.000\nMarketing and leasing    6,000.000   4,100.000\nCleaning                 4,800.000   5,310.000",
    "BD": "INQUIRY: \"We are looking for a ground-floor unit of 100 to 140 m2 for a specialty coffee shop, near an entrance with outdoor seating. We would like to open by April. What do you have and what are the terms?\"\n\nUNIT G-09: 120 m2, ground floor, next to the east entrance, 30 m2 terrace allowed. Rent KWD 18.000 per m2 per month; service charge KWD 2.500 per m2 per month. Available 1 February 2027. 3 months rent-free for fit-out on a 5-year lease. Viewing slots: Sunday 10:00 AM or Tuesday 2:00 PM.",
    "Engineering": "SITE NOTES · [PROPERTY C] fit-out\n- Blockwork level 3 done 80%. Plastering started east side.\n- Joinery delivery for units 4 to 6 late again, supplier says Sunday.\n- 2 workers without harness on scaffold at 10:30, work stopped, toolbox talk done.\n- MEP inspection passed level 2.\n- Client wants to change the lobby tile: adds 3 weeks to the order. Decision needed.\n- 46 workers on site.",
    "Admin": "Meeting: Q4 operations review\nDate and time: Wednesday 7 January 2027, 10:00 AM to 11:30 AM\nRoom: Board Room, 5th floor\nAttendees: operations, facilities, leasing and finance heads\nAgenda: occupancy; maintenance backlog; budget against actual; 2027 priorities\nFigures due: finance and leasing send their figures by Sunday 4 January"}},
  CHECK("Compare the two answers.",
        [("Goal", "A clear Goal tells Claude exactly what to produce, so it stops guessing the type of document.", True),
         ("Context", "Context tells Claude who reads it and why, which sets the level of detail and the tone.", True),
         ("Source", "Most people pick this one. With the real facts in front of it, Claude stops inventing them.", True),
         ("Expectations", "Expectations set the shape: length, format and tone. That is what makes it ready to send.", True)],
        q="Which part made the biggest difference?"),
 ],
 "expect": "Two answers to the same request, and you can say which part of the framework changed the result most.",
 "stretch": "Send your framework prompt again in a new chat, but without the Source material. What did Claude invent to fill the gap?"},

# ------------------------------------------------------------------ L1.3
{"app": "Claude · PDF upload", "title": "L1.3 · Summarize the report, then find the faults",
 "intro": "A five-page quarterly report with five planted mistakes. First a summary, then a check. This is the "
          "“always check Claude's work” task. About 10 minutes.",
 "flow": [
  {"t": "Download the report.", "download": REPORT},
  OPEN(),
  {"t": UPLOAD},
  {"t": "Copy this prompt, paste it under the file and send it.",
   "copy": "Goal: a one-page summary of the attached quarterly report. Context: I brief the operations director on Sunday. "
           "Source: the attached PDF only. Expectations: five short sections (overall position, occupancy and income, "
           "costs, construction, risks), plain English, every number exactly as in the report."},
  CHECK("Read the summary.",
        [("Yes", "Good, but that is unusual. Most of the time a summary repeats the report's mistakes unless you ask for a check.", True),
         ("No", "That is the lesson: a summary repeats what the report says, mistakes included. Now ask for a check.", True)],
        q="Did the summary point out any mistakes in the report?"),
  {"t": "Copy this check prompt and send it in the same chat.",
   "copy": "Check the report for errors. Recalculate every total and percentage, and compare each figure that appears in "
           "more than one place. List every mismatch with the page, what the report says, and what it should say. Do not "
           "fix anything you cannot prove from the report itself."},
  ANSWER("One mistake is in the rent roll: the total does not equal its parts. Use Claude's check, then confirm it in "
         "section 3 of the PDF.", "What should the portfolio rent roll total be, in KWD?", 4550000,
         ok="Correct: KWD 4,550,000. The report says KWD 4,720,000, which overstates income by KWD 170,000.",
         no="Not quite. Add the two property rent rolls in section 3 yourself.", ph="for example 1,234,000"),
  ANSWER("Another mistake is a date that cannot work. In section 5, take the joinery delivery date and add the "
         "contractor's six weeks.", "What is the earliest possible handover date?", "14 July", kind="date",
         ok="Correct: 14 July 2026. The report says 10 July, four days before the work can finish.",
         no="Not quite. Count six weeks from the joinery delivery date in section 5.", ph="for example 3 May"),
  CHECK("Count the mistakes from Claude's list that you could confirm in the PDF.",
        [("0 or 1", "Claude reads each line but rarely checks across sections unless pushed. Send: “Compare section 1 with sections 3 and 5.”", False),
         ("2 or 3", "Good. Ali shows all five in the debrief, including the one most people miss.", True),
         ("4 or 5", "Excellent. Ali confirms all five in the debrief.", True)],
        q="How many mistakes did you confirm?"),
 ],
 "expect": "A summary, plus at least two mistakes you confirmed yourself in the PDF.",
 "stretch": "Ask Claude: “Which statement in your summary would be most dangerous if it were wrong?”"},

# ------------------------------------------------------------------ L1.4
{"app": "Claude · Excel upload", "title": "L1.4 · Ask questions of a spreadsheet",
 "intro": "Upload a workbook and ask it questions, the way you would ask a colleague who knows the file. About 8 minutes.",
 "flow": [
  {"t": "Download the workbook. It has six sheets of fictional data.", "download": DATA},
  OPEN(),
  {"t": UPLOAD},
  ROLE,
  {"t": "Copy question 1, paste it and send it.", "copy": {
    "HR": "Using the Employee Survey sheet: which departments have the lowest average overall satisfaction? There may be a tie.",
    "Finance": "Using the Budget vs Actual sheet: which lines are over budget, by how much in KWD and by what percentage? Show the rows you used.",
    "BD": "Using the Occupancy & Income sheet: which property lost the most occupancy between January and June 2026? Show your working.",
    "Engineering": "Using the Maintenance Log sheet: how many high-priority tickets are still open, and which property has the most? Show the rows you used.",
    "Admin": "Describe each sheet in this workbook in one line: what it holds, how many rows, and the date range."}},
  {"t": "Copy question 2 and send it in the same chat.", "copy": {
    "HR": "Which survey question has the lowest average score across all departments?",
    "Finance": "Which lines are under budget, and by how much?",
    "BD": "How much monthly rent did that property lose between January and June 2026, in KWD?",
    "Engineering": "Which open ticket has been open the longest, and what is it about?",
    "Admin": "Which sheet shows how many maintenance tickets are still open?"}},
  {"t": "Copy question 3 and send it in the same chat.", "copy": {
    "HR": "How many responses came from each department?",
    "Finance": "What is the total overspend across all lines, after taking off the underspend?",
    "BD": "Which property had the better collection rate in June 2026?",
    "Engineering": "Which category has the most open tickets?",
    "Admin": "Using that sheet, how many tickets are still open?"}},
  ANSWER({"HR": "Check Claude's answer to question 2. Type the name of the lowest-scoring survey question.",
          "Finance": "Check Claude's answer to question 3. Type the total net overspend in KWD.",
          "BD": "Check Claude's answer to question 2. Type the monthly rent lost in KWD.",
          "Engineering": "Check Claude's answer to question 1. Type how many high-priority tickets are still open.",
          "Admin": "Check Claude's answer to question 3. Type how many tickets are still open."},
         "Claude's answer", {"HR": "Growth Opportunities", "Finance": 6250, "BD": 17964, "Engineering": 7, "Admin": 40},
         kind={"HR": "text", "Finance": "num", "BD": "num", "Engineering": "num", "Admin": "num"},
         ok="Correct. Claude read the sheet right. Still open the sheet once yourself before you use a number at work.",
         no="That does not match the sheet. Ask Claude: “Show me the rows you used.” Then try again.",
         ph="type the answer"),
 ],
 "expect": "Three answers from the data, and one you checked.",
 "stretch": "Ask Claude: “What in this workbook would worry a manager? Give three points with the numbers.”"},

# ------------------------------------------------------------------ L1.5
{"app": "Claude · image upload", "title": "L1.5 · Read a screenshot",
 "intro": "Someone sends you a screenshot of a table instead of the file. Claude can read the picture, so you do not retype "
          "it. Then you check the arithmetic. About 7 minutes.",
 "flow": [
  {"t": "Download the screenshot of a contractor's payment certificate (fictional).", "download": CERT},
  OPEN(),
  {"t": UPLOAD},
  {"t": "Copy this prompt, paste it under the image and send it.",
   "copy": "Read the attached payment certificate. Put the work items in a table with item, unit, quantity, rate and "
           "amount. Then recalculate each amount (quantity x rate), the gross total, the 10% retention and the net amount "
           "due. List any line or total that does not match."},
  ANSWER("Read Claude's check.", "Which line number does not add up?", 4,
         ok="Correct: line 4, ceramic floor tiling. 1,240 x 3.250 = 4,030.000, not 4,300.000.",
         no="Not quite. Multiply quantity by rate for each line yourself.", ph="a number from 1 to 6"),
  ANSWER("Now the effect on the total.", "What is the correct net amount due, in KWD?", 11264,
         ok="Correct: KWD 11,264.000. The certificate asks for KWD 243.000 too much.",
         no="Not quite. Fix line 4, then redo the gross, the 10% retention and the previous payment.", ph="for example 10,500"),
 ],
 "expect": "The table as text, the line that does not add up, and the correct amount due.",
 "stretch": "Ask Claude: “Create the corrected table as a downloadable Excel file.”"},

# ------------------------------------------------------------------ L1.6
{"app": "Claude · Artifact", "title": "L1.6 · Build a pricing calculator",
 "intro": "Ask Claude for an interactive calculator you can use again. It opens as an Artifact next to the chat. About 8 minutes.",
 "flow": [
  OPEN(),
  CHOOSE("Choose a calculator.", "calc", ["Lease pricing", "Bid pricing"]),
  {"t": "Copy this prompt, paste it and send it.", "by": "calc", "copy": {
    "Lease pricing": "Goal: an interactive lease pricing calculator. Context: our leasing team prices retail units for new tenants. Source: use these inputs: unit area (m2), rent per m2 per month (KWD), service charge per m2 per month (KWD), rent-free months, yearly rent increase (%), lease length (years). Expectations: build it as an interactive Artifact. Show monthly rent, first-year cost after rent-free months, and total lease value, with a small year-by-year table. KWD with 3 decimals.",
    "Bid pricing": "Goal: an interactive bid pricing calculator. Context: our estimators price small fit-out works. Source: inputs for materials, labor, equipment and subcontractors (KWD), overhead %, contingency % and profit margin %. Expectations: build it as an interactive Artifact. Show each step and the final bid price, and a warning if the margin is under 8%. KWD with 3 decimals."}},
  {"t": "The calculator opens next to the chat. Type these test values into it.", "by": "calc", "show": {
    "Lease pricing": "Area 120 m2\nRent KWD 18.000 per m2 per month\nService charge KWD 2.500 per m2 per month\nRent-free months 3\nYearly increase 5%\nLease length 5 years",
    "Bid pricing": "Materials KWD 12,000\nLabor KWD 8,500\nEquipment KWD 2,000\nSubcontractors KWD 5,500\nOverhead 10%\nContingency 5%\nMargin 12%"}},
  ANSWER("Read the result in the calculator.",
         "Lease: the monthly rent in year 1, without service charge. Bid: the direct cost before overhead. In KWD.",
         {"Lease pricing": 2160, "Bid pricing": 28000}, by="calc",
         ok="Correct. The calculator does the basic sum right. That is the check you do before you trust any tool.",
         no="That is not the expected figure. Tell Claude: “With these inputs the result should be ... Please fix the formula.”",
         ph="KWD"),
  {"t": "Ask for one change: copy this, send it, and watch the calculator update.", "by": "calc", "copy": {
    "Lease pricing": "Add a field for a one-off fit-out contribution from the landlord, and subtract it from the total lease value.",
    "Bid pricing": "Add a line that shows the bid price per m2, with a field for the area in m2."}},
 ],
 "expect": "A working calculator, one result you checked, and one change you asked for.",
 "stretch": "Ask Claude to explain each formula in the calculator in one line, so a colleague can trust it."},

# ------------------------------------------------------------------ L1.7
{"app": "Claude · Artifact", "title": "L1.7 · Dashboard, chart and summary",
 "intro": "Same workbook as L1.4. This time you ask for a small dashboard: three key numbers, one chart, and a short written "
          "summary underneath. About 10 minutes.",
 "flow": [
  {"t": "Download the workbook (skip if you still have it from L1.4).", "download": DATA},
  OPEN(),
  {"t": UPLOAD},
  ROLE,
  {"t": "Copy this prompt, paste it and send it.", "copy": {
    "HR": "Build a dashboard Artifact from the Employee Survey sheet: response count, average score and the lowest-scoring departments at the top; a bar chart of average score by department; then 3 bullet points for the HR manager.",
    "Finance": "Build a dashboard Artifact from the Budget vs Actual sheet: total budget, total actual and total variance at the top; a bar chart of variance by line; then 3 bullet points on what a finance manager should look at first.",
    "BD": "Build a dashboard Artifact from the Occupancy & Income sheet: current occupancy, monthly rent and collection rate at the top; a line chart of occupancy by month for each property; then 3 bullet points for a leasing meeting.",
    "Engineering": "Build a dashboard Artifact from the Maintenance Log sheet: open tickets, high-priority open tickets and the oldest open ticket at the top; a bar chart of open tickets by category; then 3 bullet points on where to act first.",
    "Admin": "Build a dashboard Artifact from the Maintenance Log sheet: total tickets, open tickets and closed tickets at the top; a bar chart of open tickets by property; then 3 bullet points in plain English for the office manager."}},
  CHECK("Find the biggest bar (or the highest point) in the chart. Open the workbook and find the same number in the sheet.",
        [("Yes", "Good. One checked number is what makes a chart safe to share.", True),
         ("No", "Ask Claude: “Show me the rows behind the biggest bar.” Then compare again.", False)],
        q="Does the chart's biggest value match the sheet?"),
  {"t": "Ask for one change: copy this, send it, and watch the dashboard update.",
   "copy": "Use a different chart type and put the biggest value first."},
 ],
 "expect": "A dashboard with a chart and a written summary, and one number on it you checked against the sheet.",
 "stretch": "Ask Claude to put the summary and the chart data in a downloadable Excel file."},

# ------------------------------------------------------------------ L1.8
{"app": "Claude · PowerPoint file", "title": "L1.8 · Make a slide deck",
 "intro": "Turn the quarterly report into a short PowerPoint you can download and edit. If Day 1 runs long, this task moves "
          "to the start of Day 2. About 10 minutes.",
 "flow": [
  {"t": "Download the report (skip if you still have it from L1.3).", "download": REPORT},
  OPEN(),
  {"t": UPLOAD},
  {"t": "Copy this prompt, paste it and send it.",
   "copy": "Goal: a 5-slide PowerPoint presentation from the attached quarterly report. Context: I present to the operations "
           "director for 10 minutes on Sunday. Source: the report only; check every number against the report and flag "
           "anything that does not add up. Expectations: slides for position, occupancy and income, costs, risks, and next "
           "steps; a title and no more than 4 bullet points per slide; create it as a downloadable .pptx file."},
  {"t": DOWNLOAD_FILE},
  CHECK("Open the downloaded file.",
        [("Yes", "Good. You now have a real PowerPoint file to edit and send.", True),
         ("No, I only got text", "Send this in the same chat: “Create it as a downloadable .pptx file.” Then try again.", False)],
        q="Did the .pptx file open in PowerPoint?"),
  CHECK("Pick two numbers on the slides and find them in the report.",
        [("Yes, both", "Good. That is the check before any deck reaches a director.", True),
         ("One or none", "Correct the slide in PowerPoint, and tell Claude which number was wrong.", False)],
        q="Did both numbers match the report?"),
  {"t": "Change one slide yourself in PowerPoint, for example a title or the order of the bullet points. Then save the file."},
 ],
 "expect": "A .pptx file on your laptop, with two numbers you checked and one slide you edited.",
 "stretch": "Ask Claude: “Add speaker notes to every slide in the same file.”"},

# ------------------------------------------------------------------ L1.9
{"app": "Claude · Word file", "title": "L1.9 · Make a Word document",
 "intro": "A real Word file you can download, edit and send, not text you copy out of the chat. If Day 1 runs long, this task "
          "moves to the start of Day 2. About 10 minutes.",
 "flow": [
  OPEN(),
  ROLE,
  {"t": "Copy this prompt, paste it and send it.", "copy": {
    "HR": "Goal: a staff memo about working hours during Ramadan. Context: HR sends it to all office staff two weeks before. Source: hours 9:00 AM to 2:00 PM, Sunday to Thursday; site teams follow their project schedule. Expectations: one page, headings, plain English, create it as a downloadable .docx file.",
    "Finance": "Goal: a second payment reminder letter. Context: the tenant is 45 days late; finance sends it. Source: [TENANT A], unit G-04, amount KWD 4,250.000, due 1 November 2026. Expectations: formal, firm, under 200 words, with space for a signature, as a downloadable .docx file.",
    "BD": "Goal: a one-page leasing proposal. Context: a coffee brand wants a 120 m2 ground-floor unit. Source: rent KWD 18.000 per m2 per month, 3-month rent-free period, 5-year lease. Expectations: headings for the offer, terms and next steps, as a downloadable .docx file.",
    "Engineering": "Goal: a method statement outline for replacing a lift motor. Context: facilities shares it with the contractor and the mall manager. Source: work at night, 3 nights, the north lift only. Expectations: headings for scope, sequence, safety, tenant notice and sign-off, as a downloadable .docx file.",
    "Admin": "Goal: a notice for visitors about parking changes. Context: reception prints it and posts it at the entrance. Source: level B1 closed from 5 to 12 January for painting; use level B2. Expectations: large clear headings, under 120 words, English and Arabic, as a downloadable .docx file."}},
  CHECK("Look at Claude's answer.",
        [("Yes, a file card", "Good. Click it to download.", True),
         ("No, only text", "Copy the line in the next step and send it.", False)],
        q="Did you get a downloadable file?"),
  {"t": "Only if you got text instead of a file: copy this and send it in the same chat.",
   "copy": "Create this as a downloadable Word (.docx) file."},
  {"t": DOWNLOAD_FILE},
  CHECK("Compare the document with the facts in the prompt from step 3.",
        [("Yes", "Good. That check is what makes it safe to send.", True),
         ("No", "Fix it in Word, or tell Claude exactly what is wrong and ask for a new file.", False)],
        q="Are all the facts in the document correct?"),
 ],
 "expect": "A .docx file you could send after your own check.",
 "stretch": "Ask Claude: “Add these headings: Purpose, Details, Action required, Contact. Add a table of the key dates.” Download the new version."},

# ------------------------------------------------------------------ implementation hour
{"app": "Implementation hour · with Ahmad", "title": "Implementation hour · A manual task, handed to Claude",
 "intro": "4:00 to 5:00 PM, led by Ahmad Maher. Here are 10 manual tasks people in your departments do every week. You pick "
          "the ones closest to your work and hand one of them to Claude from start to finish. Every task comes with "
          "fictional sample material, so you never use real tenant, salary or contract records.",
 "flow": [
  {"t": "Read the 10 tasks. Each one has fictional sample material ready for you.",
   "show": "\n".join(f"{m['id']} · {m['task']} ({m['dept']}, by hand: {m['time']})" for m in MENU)},
  CHOOSE("Pick the three tasks closest to your week.", "three", TASK_IDS, multi=3,
         details={m["id"]: f"{m['id']} {m['task']}" for m in MENU}),
  CHOOSE("Now pick the one you will hand to Claude today.", "task", TASK_IDS),
  {"t": "Read the sample material for this task. It is fictional.", "by": "task",
   "show": {m["id"]: m["source"] for m in MENU}},
  OPEN(),
  {"t": "Write your prompt with the four parts. Fill the boxes, press <b>Assemble</b>, then <b>Copy</b>. In the Source box, "
        "write: the text I paste below.", "builder": True, "by": "task",
   "reveal": {m["id"]: m["prompt"] for m in MENU}},
  {"t": "Paste your prompt into Claude. Then copy the sample material, paste it under the prompt, and send.", "by": "task",
   "copyLabel": "Sample material", "copy": {m["id"]: m["source"] for m in MENU}},
  CHECK("Look at Claude's answer.",
        [("A file", "Click the file card to download it and open it.", True),
         ("An Artifact", "Good. You can use it next to the chat, or ask for it as a file.", True),
         ("Only text", "Send: “Create this as a downloadable Word (.docx) file.”", False)],
        q="What did you get back?"),
  {"t": "Write down how long this task takes you by hand, and how long it took with Claude.",
   "inputs": [{"label": "By hand", "ph": "for example 40 minutes"}, {"label": "With Claude", "ph": "for example 5 minutes"}]},
 ],
 "expect": "One task from your week, handed to Claude, with a file or Artifact back. Tomorrow this task becomes a Project "
           "and a skill. If none of the 10 is close to your week, tell Ahmad: he picks the nearest one with you."},
]

if __name__ == "__main__":
    build(TASKS, "coded-alshaya-day-1-lab.html", 1, "Day 1 Lab · Chat · CODED × Alshaya",
          "Day 1 · Chat Lab", "alshaya_c4_day1",
          "Follow the steps in order. Every step tells you exactly what to do.")
