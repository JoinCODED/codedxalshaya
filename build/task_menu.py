# -*- coding: utf-8 -*-
"""The task menu for the implementation hours (Ahmad Maher, 4:00 to 5:00 PM).

Beginners cannot be expected to invent a task, a sample file or a prompt. So every implementation
hour starts from this menu: 10 common manual tasks, 2 per department, each with ready fictional
source material, a Goal/Context/Source/Expectations prompt, Project instructions and a skill prompt.
Day 1 uses source + prompt, Day 2 uses instructions + skill, Day 3 uses it for 'own workflow' and
the 30-day plan. All names, numbers and units are fictional.
"""

MENU = [
{
 "id": "HR-1", "src": "interview notes", "dept": "HR", "task": "Interview notes to a candidate summary", "time": "about 40 minutes per candidate",
 "source": """INTERVIEW NOTES (fictional) · Role: Leasing Executive · Candidate C-05 · Interviewer: [HR OFFICER]
- 6 years retail leasing, last 3 at a mall in Salmiya. Handled 30+ unit renewals.
- Strong on negotiation: gave example of keeping an anchor tenant with a 2-month rent-free offer.
- CRM: uses one daily, could not name reporting features.
- Arabic and English fluent. Notice period 6 weeks.
- Asked about career path twice. Salary expectation above our band by about 10%.
- Weak answer on handling a tenant complaint: blamed facilities team.
- Overall: positive, needs a second interview with the leasing manager.""",
 "prompt": "Goal: a one-page candidate evaluation summary. Context: I am in HR and the leasing manager decides "
           "on a second interview this week. Source: my interview notes below. Expectations: a table scoring "
           "experience, negotiation, systems, communication and fit from 1 to 5 with one line of evidence each, then "
           "strengths, concerns, and a recommendation; neutral tone; no personal data beyond the candidate ID; as a "
           "downloadable .docx file.",
 "instructions": "You help the HR team turn interview notes into fair, consistent candidate summaries for a property "
                 "group in Kuwait. Use only the notes provided; never guess facts about a candidate. Score each area "
                 "1 to 5 with one line of evidence. Keep a neutral tone. Use candidate IDs, never names. Always end "
                 "with 'Points to confirm in the next interview'. The hiring decision stays with the manager.",
 "skill": "Help me create a skill called \"candidate-summary\". When I paste interview notes, it scores experience, "
          "skills, systems, communication and fit from 1 to 5 with one line of evidence each, lists strengths, concerns "
          "and points to confirm, and creates a one-page .docx. Use candidate IDs only. Do not ask me questions: use "
          "sensible defaults and list them at the end. Then write the SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "HR-2", "src": "a list of facts for the month", "dept": "HR", "task": "Monthly staff announcement", "time": "about 1 hour a month",
 "source": """FACTS FOR THE JANUARY ANNOUNCEMENT (fictional)
- New joiners: Leasing Executive (starts 4 Jan), Facilities Technician x2 (start 11 Jan).
- Reminder: annual leave requests for Q1 by 15 January.
- Training: fire safety refresher, 20 January, 10:00 AM, Training Room 2. Mandatory for site teams.
- Health insurance cards for 2027 are ready at HR reception from 6 January.
- Office closed for the public holiday on 1 January.""",
 "prompt": "Goal: a monthly staff announcement email. Context: HR sends it to all staff on the first working day of "
           "the month. Source: the facts below. Expectations: subject line, a warm two-line opening, short sections "
           "with headings, deadlines in bold, under 200 words, English then Arabic, as a downloadable .docx file.",
 "instructions": "You help HR write monthly announcements for all staff of a property and contracting group in Kuwait. "
                 "Use only the facts provided. Warm, clear, plain English, then an Arabic version. Deadlines in bold. "
                 "Under 200 words per language. Never include salaries, medical or personal data.",
 "skill": "Help me create a skill called \"staff-announcement\". When I paste a list of facts, it writes a monthly staff "
          "announcement with a subject line, short sections with headings, deadlines in bold, under 200 words, in English "
          "then Arabic, as a .docx file. Do not ask me questions: use sensible defaults and list them at the end. Then "
          "write the SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "FIN-1", "src": "a budget against actual table", "dept": "Finance", "task": "Monthly budget variance note", "time": "about 2 hours a month",
 "source": """BUDGET VS ACTUAL · November 2026 · [PROPERTY A] (fictional, KWD)
Line                    Budget      Actual
Property maintenance    15,000.000  17,450.000
Utilities                7,300.000   8,020.000
Marketing and leasing    6,000.000   4,100.000
Security                 5,200.000   5,180.000
Cleaning                 4,800.000   5,310.000
General admin            3,000.000   3,240.000""",
 "prompt": "Goal: a one-page budget variance note. Context: I am in finance; the finance manager reviews it before the "
           "monthly meeting. Source: the budget against actual table below. Expectations: a table with variance in KWD "
           "and %, lines ranked by overspend, three bullet points explaining the biggest variances in plain English, "
           "causes not in the data marked 'to confirm', KWD with 3 decimals, as a downloadable .docx file.",
 "instructions": "You help the finance team explain budget variances for a property group in Kuwait. Recalculate every "
                 "variance yourself and show the working. KWD with 3 decimals. Rank lines by overspend. Never invent a "
                 "cause: mark unknown causes 'to confirm'. End with 'Numbers to check before sending'.",
 "skill": "Help me create a skill called \"budget-variance-note\". When I paste a budget against actual table, it "
          "calculates variance in KWD and %, ranks the lines, explains the top three in plain English, marks causes "
          "that need confirming, and creates a one-page .docx note. Do not ask me questions: use sensible defaults and "
          "list them at the end. Then write the SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "FIN-2", "src": "an overdue rent table", "dept": "Finance", "task": "Overdue rent reminder letters", "time": "about 15 minutes per letter",
 "source": """OVERDUE RENT · as of 15 December 2026 (fictional)
Unit   Tenant            Amount due (KWD)  Due date      Reminder no.
G-04   [TENANT A]        4,250.000         1 Nov 2026    2nd
G-11   [TENANT B]        2,980.000         1 Dec 2026    1st
F1-07  [TENANT C]        6,100.000         1 Oct 2026    3rd (final)
F1-12  [TENANT D]        1,875.000         1 Dec 2026    1st""",
 "prompt": "Goal: one reminder letter per tenant in the table. Context: finance sends them this week; the tone gets "
           "firmer with each reminder, and the 3rd is a final notice before legal action. Source: the overdue rent "
           "table below. Expectations: formal, under 180 words each, amount and due date in bold, a payment deadline "
           "of 7 days, all four letters in one downloadable .docx file, one letter per page.",
 "instructions": "You help the finance team write rent reminder letters for a property group in Kuwait. Use only the "
                 "figures provided. 1st reminder polite, 2nd firm, 3rd final notice. KWD with 3 decimals. Never threaten "
                 "anything the company has not approved. One letter per page.",
 "skill": "Help me create a skill called \"rent-reminders\". When I paste a table of overdue rent, it writes one letter "
          "per tenant, polite for a 1st reminder, firm for a 2nd, final notice for a 3rd, with amount and due date in "
          "bold and a 7-day deadline, all in one .docx with one letter per page. Do not ask me questions: use sensible "
          "defaults and list them at the end. Then write the SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "BD-1", "src": "an inquiry email and unit facts", "dept": "BD", "task": "Reply to a leasing inquiry", "time": "about 20 minutes per inquiry",
 "source": """INQUIRY EMAIL (fictional)
From: [BRAND MANAGER], [COFFEE BRAND]
"Hello, we are looking for a ground-floor unit of 100 to 140 m2 for a specialty coffee shop, ideally near an
entrance with outdoor seating. We would like to open by April. What do you have and what are the terms?"

UNIT FACTS
Unit G-09 · 120 m2 · ground floor, next to the east entrance · terrace of 30 m2 allowed
Rent KWD 18.000 per m2 per month · service charge KWD 2.500 per m2 per month
Available 1 February 2027 · 3-month rent-free fit-out period on a 5-year lease
Viewing slots: Sunday 10:00 AM or Tuesday 2:00 PM""",
 "prompt": "Goal: a reply email to this leasing inquiry. Context: I work in business development; this is our first "
           "reply and we want a site visit. Source: the inquiry and unit facts below. Expectations: under 150 words, "
           "warm and professional, the key terms in a short list, offer the two viewing slots, end with a clear next step.",
 "instructions": "You help the business development team answer leasing inquiries for retail property in Kuwait. Use "
                 "only the unit facts provided; never promise terms that are not listed. Under 150 words, warm and "
                 "professional. Always offer viewing times and end with one clear next step. List any missing "
                 "information I should ask the brand for.",
 "skill": "Help me create a skill called \"leasing-inquiry-reply\". When I paste an inquiry and unit facts, it writes a "
          "reply under 150 words with the key terms in a short list, offers viewing times, ends with one next step, "
          "and lists missing information to ask for. Do not ask me questions: use sensible defaults and list them at "
          "the end. Then write the SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "BD-2", "src": "a pipeline table", "dept": "BD", "task": "Weekly leasing pipeline update", "time": "about 1 hour a week",
 "source": """LEASING PIPELINE · week of 13 December 2026 (fictional)
Prospect          Unit    m2   Stage              Next step                  Owner
[COFFEE BRAND]    G-09    120  Viewing booked     Viewing Sun 10:00          [BD 1]
[FASHION BRAND]   F1-03   260  Terms sent         Follow up on counter-offer [BD 2]
[PHARMACY]        G-02    90   Negotiation        Legal review of draft      [BD 1]
[GYM OPERATOR]    F2-01   900  First contact      Send floor plan            [BD 2]
[BANK BRANCH]     G-14    150  Lost (chose another mall)  None              [BD 1]""",
 "prompt": "Goal: a weekly leasing pipeline update. Context: the leasing director reads it on Sunday morning in 2 "
           "minutes. Source: the pipeline table below. Expectations: a 3-line headline, the table sorted by stage, "
           "total m2 in negotiation or later, one line on the lost deal, and the top three actions for this week.",
 "instructions": "You help the business development team report the leasing pipeline for a retail property group in "
                 "Kuwait. Use only the table provided. Lead with a 3-line headline. Sort by stage. Total the m2 at each "
                 "stage. Name the owner for every action. Flag any deal with no next step.",
 "skill": "Help me create a skill called \"pipeline-update\". When I paste a pipeline table, it writes a weekly update "
          "with a 3-line headline, the table sorted by stage, m2 totals per stage, lost deals in one line, and the top "
          "three actions with owners. Do not ask me questions: use sensible defaults and list them at the end. Then "
          "write the SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "ENG-1", "src": "rough site notes", "dept": "Engineering", "task": "Daily site report from rough notes", "time": "about 30 minutes a day",
 "source": """SITE NOTES · [PROPERTY C] fit-out · 16 Dec 2026 (fictional)
- Blockwork level 3 done 80%. Plastering started east side.
- Joinery delivery for units 4 to 6 late again, supplier says Sunday.
- 2 workers without harness on scaffold at 10:30, stopped work, toolbox talk done.
- MEP inspection passed level 2.
- Need decision: client wants to change tile in lobby, affects order lead time 3 weeks.
- 46 workers on site. Weather OK.""",
 "prompt": "Goal: a daily site report. Context: I am the site engineer; the project manager reads it every evening and "
           "forwards it to the client. Source: my site notes below. Expectations: headings for Safety (first), Progress, "
           "Delays, Decisions needed and Next steps; bullet points; one page; plain English; as a downloadable .docx file.",
 "instructions": "You help site engineers write daily reports for fit-out and construction projects in Kuwait. Use "
                 "only the notes provided. Safety always comes first. Headings: Safety, Progress, Delays, Decisions "
                 "needed, Next steps. One page. Flag every item that needs a decision and who must make it.",
 "skill": "Help me create a skill called \"daily-site-report\". When I paste site notes, it writes a one-page report "
          "with Safety first, then Progress, Delays, Decisions needed and Next steps, flags items needing a decision, "
          "and creates a .docx. Do not ask me questions: use sensible defaults and list them at the end. Then write "
          "the SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "ENG-2", "src": "planned-works facts", "dept": "Engineering", "task": "Planned-works notice to tenants", "time": "about 30 minutes per notice",
 "source": """PLANNED WORKS (fictional)
- Work: replace the north lift motor, [PROPERTY B]
- When: 3 nights, 6 to 8 January 2027, 11:00 PM to 6:00 AM
- Impact: north lift closed at night; south lift and stairs open; some noise near units G-01 to G-06
- Contractor: [CONTRACTOR B] · Site contact: facilities desk, ext. 2040""",
 "prompt": "Goal: a planned-works notice for tenants. Context: facilities sends it one week before; tenants complained "
           "last time that notices were vague. Source: the facts below. Expectations: a clear title, what, when, "
           "impact, who to call, under 120 words, calm and specific, English then Arabic, as a downloadable .docx file.",
 "instructions": "You help the facilities team write planned-works notices for tenants of a property group in Kuwait. "
                 "Use only the facts provided. Always state what, when, impact and who to call. Under 120 words per "
                 "language, English then Arabic. Never promise an end time that is not in the facts.",
 "skill": "Help me create a skill called \"works-notice\". When I paste planned-works facts, it writes a tenant notice "
          "with what, when, impact and who to call, under 120 words, English then Arabic, as a .docx. Do not ask me "
          "questions: use sensible defaults and list them at the end. Then write the SKILL.md and package the skill "
          "as a ZIP I can upload.",
},
{
 "id": "ADM-1", "src": "meeting notes", "dept": "Admin", "task": "Meeting notes to an action list", "time": "about 30 minutes per meeting",
 "source": """MEETING NOTES · Operations weekly · 15 Dec 2026 (fictional)
Present: ops manager, facilities lead, leasing lead, finance officer
- Lift complaints up again. Facilities to get contractor report by Thursday.
- Leasing: coffee brand viewing Sunday. Need unit G-09 cleaned before. Facilities?
- Finance: utilities over budget 10%. Ops manager wants meter readings by end of month.
- Agreed: monthly tenant newsletter starts January. Leasing lead to draft.
- Parking B1 painting 5 to 12 Jan. Notice needed. Who? Not decided.""",
 "prompt": "Goal: an action list and a follow-up email from these meeting notes. Context: I send the minutes to "
           "everyone who attended, the same day. Source: my notes below. Expectations: a table of decisions, then a "
           "table of actions with owner and due date (write 'not agreed' where the notes do not say), then open "
           "questions, then a follow-up email under 120 words.",
 "instructions": "You help the admin team turn meeting notes into minutes for a property group in Kuwait. Use only the "
                 "notes provided. Separate decisions, actions and open questions. Every action needs an owner and a "
                 "due date; write 'not agreed' when the notes do not say. Never invent an owner or a date.",
 "skill": "Help me create a skill called \"minutes-to-actions\". When I paste meeting notes, it lists decisions, actions "
          "with owner and due date ('not agreed' if missing) and open questions as tables, then drafts a short "
          "follow-up email. Do not ask me questions: use sensible defaults and list them at the end. Then write the "
          "SKILL.md and package the skill as a ZIP I can upload.",
},
{
 "id": "ADM-2", "src": "notice facts", "dept": "Admin", "task": "Visitor and parking notice", "time": "about 20 minutes per notice",
 "source": """NOTICE FACTS (fictional)
- Basement level B1 closed for painting, 5 to 12 January 2027
- Visitors use level B2; entrance from the south ramp
- Disabled parking moves to B2, next to lift 3
- Questions: reception, ext. 1000""",
 "prompt": "Goal: a printed notice for the entrance. Context: reception posts it at the car park entrance and at "
           "reception. Source: the facts below. Expectations: a large clear title, under 80 words, short lines, "
           "English then Arabic, A4 portrait, as a downloadable .docx file.",
 "instructions": "You help the admin team write notices for visitors and staff of a property group in Kuwait. Use only "
                 "the facts provided. Large clear title, short lines, under 80 words per language, English then "
                 "Arabic. Always say where to go instead and who to ask.",
 "skill": "Help me create a skill called \"visitor-notice\". When I paste notice facts, it writes a printable A4 notice "
          "with a large title, short lines, under 80 words, English then Arabic, saying where to go instead and who to "
          "ask, as a .docx. Do not ask me questions: use sensible defaults and list them at the end. Then write the "
          "SKILL.md and package the skill as a ZIP I can upload.",
},
]

def menu_html():
    """A read-only checklist of the menu, shown at the top of each implementation-hour task."""
    rows = "".join(f"<li><b>{m['id']}</b> · {m['task']} <span style=\"color:var(--ink-faint)\">({m['dept']} · by hand: {m['time']} · source: {m['src']})</span></li>"
                   for m in MENU)
    return ('<div class="step-card"><div class="sc-k">The task menu · 10 manual tasks people in your departments do every week</div>'
            f'<ol style="margin:6px 0 0 18px;line-height:1.75;font-size:14px">{rows}</ol></div>')

def roles(*fields, labels=None, reveal=None):
    """Role tabs, one per menu item: the chosen fields as visible copy blocks, `reveal` behind 'Stuck? Reveal'."""
    labels = labels or {}
    out = []
    for m in MENU:
        r = {"role": m["id"], "text": f"<b>{m['task']}</b> · {m['dept']} · usually takes {m['time']}",
             "blocks": [{"label": labels.get(f, f), "text": m[f]} for f in fields]}
        if reveal:
            r["prompt"] = m[reveal]
        out.append(r)
    return out
