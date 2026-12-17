# -*- coding: utf-8 -*-
"""Day 3 capstone data: the seven scenarios, what each pair needs per scenario, and the capstone Project instructions."""

FEEDBACK = 'https://platform.joincoded.com/sv/alshaya-ai-in-workflow-final-survey-cohort-4'

# id: (title, department, situation, initiative, data, watch out, workbook file)
SCENARIOS = {
 'S1': (
  'S1 · The Contractor Turnaround',
  'Facilities',
  'The portfolio has 40 open maintenance tickets, 11 of them older than 30 days, against a 5-day service standard. Complaints have tripled in a quarter, and one contractor has quietly stopped closing tickets altogether.',
  'A contractor performance regime: response-time standards by priority, a weekly scorecard, and a clear escalation path, so the backlog cannot build up unseen again.',
  'Your workbook <b>alshaya-capstone-s1.xlsx</b>, the full 68-ticket maintenance log, per-ticket first-response times against SLA, the contracted service levels, and thirteen weeks of site attendance.',
  'Your briefing must name the stalled contractor from the log itself, worked out from the data, not from memory.',
  'alshaya-capstone-s1.xlsx'),
 'S2': (
  'S2 · The Cost Control Program',
  'Finance',
  'Q2 closed with maintenance KWD 7,300 over budget and utilities KWD 2,100 over, while marketing sat KWD 2,600 under. At the same time occupancy at [PROPERTY A] is sliding, income falling while costs rise.',
  'A Q3 cost-control program: three concrete measures, each tied to a budget line, plus a monthly variance review so overruns surface in weeks, not quarters.',
  'Your workbook <b>alshaya-capstone-s2.xlsx</b>, the Q2 budget against actuals, twelve months of monthly cost by category, and six months of occupancy and income.',
  'Every saving you promise must trace to a line in your workbook. A saving with no line behind it is a wish, not a measure.',
  'alshaya-capstone-s2.xlsx'),
 'S3': (
  'S3 · The Upper-Floor Push',
  'Leasing',
  'Retail occupancy at [PROPERTY A] has slid from 83.3% to 75% in six months. Twelve units sit vacant, five empty for nine months or more, concentrated on the upper floor. A new F&amp;B signing should lift footfall next quarter.',
  'An upper-floor leasing campaign: targeted incentives funded by the marketing underspend, an occupancy target, and a 90-day plan that rides the F&amp;B opening.',
  'Your workbook <b>alshaya-capstone-s3.xlsx</b>, six months of occupancy and income, the unit-by-unit schedule for all 48 units with use and lease expiry, and six months of leasing enquiries with outcomes.',
  'Occupancy numbers travel fast. Count the units yourself before any percentage reaches your briefing.',
  'alshaya-capstone-s3.xlsx'),
 'S4': (
  'S4 · The Hiring Sprint',
  'HR',
  '[PROPERTY C], a 14-unit tower, is approaching completion, and the facilities team that will run it does not exist yet. Forty candidates across four roles are sitting in a sheet, unscreened.',
  'A 60-day structured hiring sprint: clear criteria per role, an AI-assisted screening workflow, and an interview plan, staffed and ready before the building opens.',
  'Your workbook <b>alshaya-capstone-s4.xlsx</b>, the agreed role requirements, the 40-candidate register, the agency’s long-list of the same pool, and eight weeks of application volume by source.',
  'AI screens, humans decide. Your package must say, explicitly, where the human decision sits in the workflow.',
  'alshaya-capstone-s4.xlsx'),
 'S5': (
  'S5 · The Engagement Turnaround',
  'HR · People',
  'The staff survey is back: Maintenance and HR trail Leasing and Finance, and Growth Opportunities is the weakest score across every department. Twelve responses, small enough that every voice counts, small enough to overread.',
  'A 90-day engagement plan: two actions aimed at the weakest scores, an owner for each, and a follow-up pulse survey to prove movement.',
  'Your workbook <b>alshaya-capstone-s5.xlsx</b>, this year’s 12 scored responses with their free-text comments, last year’s survey for the trend, twelve months of exit interviews, and training hours by department.',
  'Twelve responses is a small sample. Your briefing should say what the data supports, and admit what it cannot.',
  'alshaya-capstone-s5.xlsx'),
 'S6': (
  'S6 · The Tenant Confidence Campaign',
  'Communications',
  'Tenant complaints tripled from 9 to 23 in a month. The north lift keeps failing, three tenants have escalated in writing, and one is asking about a rent concession. Today, tenants hear nothing until something breaks.',
  'A proactive tenant communication programme: a monthly operations note, planned-works notices, a published service standard, and a complaint-response SLA.',
  'Your workbook <b>alshaya-capstone-s6.xlsx</b>, six months of tenant complaints (60 in all, ticket-linked from April), plus the full maintenance log for verifying every linked ticket.',
  'Honest without being alarming. Never promise a date or a fix the data cannot support. That is how confidence was lost in the first place.',
  'alshaya-capstone-s6.xlsx'),
 'S7': (
  'S7 · The Launch Readiness Plan',
  'Operations',
  '[PROPERTY C] is a 14-unit tower in fit-out trouble: joinery arrived late, the contractor needs six weeks from delivery, the tenant is paying storage while they wait, and the Board wants a written position on the handover date.',
  'A launch-readiness plan: a realistic handover date you can defend, the top five risks with owners, and a week-by-week countdown to opening.',
  'Your workbook <b>alshaya-capstone-s7.xlsx</b>, the confirmed project facts, the contractor’s milestone schedule, the 28-item snag list, the fit-out cost tracker against contingency, and the portfolio occupancy context.',
  'Dates need the same checks as money. Run the arithmetic across every milestone yourself before you commit to a date.',
  'alshaya-capstone-s7.xlsx'),
}

# id: (initiative in one line, who the FAQ is for, the three charts)
SCN = {
 'S1': ('a contractor performance regime: response-time standards by priority, a weekly scorecard and an escalation path',
   'the facilities team and our maintenance contractors',
   ['open tickets by age and by contractor', 'first-response time against the service level, by priority', 'tenant complaints by month']),
 'S2': ('a Q3 cost-control program: three measures tied to budget lines, plus a monthly variance review',
   'department heads',
   ['overspend and underspend by budget category', 'monthly cost by category over twelve months', 'occupancy and income over six months']),
 'S3': ('an upper-floor leasing campaign: incentives funded by the marketing underspend, an occupancy target and a 90-day plan',
   'current tenants and leasing brokers',
   ['occupancy by month', 'vacant units by floor and months vacant', 'leasing inquiries by month and outcome']),
 'S4': ('a 60-day hiring sprint for the [PROPERTY C] facilities team: criteria per role, AI-assisted screening and an interview plan',
   'hiring managers and candidates',
   ['candidates per role against the number needed', 'applications by source over eight weeks', 'candidates who meet every requirement, by role']),
 'S5': ('a 90-day engagement plan: two actions on the weakest scores, an owner for each, and a follow-up pulse survey',
   'all staff',
   ['average score by department this year against last year', 'scores by survey question', 'exit interview reasons over twelve months']),
 'S6': ('a tenant communication programme: a monthly operations note, planned-works notices, a service standard and a complaint-response time',
   'tenants',
   ['complaints by month', 'complaints by category, with the linked maintenance tickets', 'lift-related tickets and how long they stayed open']),
 'S7': ('a launch-readiness plan for [PROPERTY C]: a handover date we can defend, the top five risks with owners and a weekly countdown',
   'the incoming tenant and our internal teams',
   ['milestones against the handover date', 'snag list items by status and trade', 'fit-out cost against the contingency']),
}

CAPSTONE_INSTRUCTIONS = 'You help a pair of employees prepare a capstone work package for a property and contracting group in Kuwait.\nFiles to trust: the scenario workbook in this Project (fictional). Read its README sheet first. If a number is not in the workbook, say so. Never guess a figure.\nEvery workbook contains one planted inconsistency between its sheets or against its own totals. Check totals and cross-sheet figures, and point out anything that does not reconcile.\nHow to answer: plain English, tables for numbers, KWD with 3 decimals, dates as 22 Dec 2026. Name the sheet for every number. Always end with: Check before sending, and list the numbers to verify.'
