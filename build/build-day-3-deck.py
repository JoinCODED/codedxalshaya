# -*- coding: utf-8 -*-
"""Day 3 deck · Capstone. Cohort 4 (24 Dec 2026), 1:00 to 4:00 PM, then Ahmad's implementation hour.

1:00 MAP post-test -> 1:30 planning (6 pairs, S1 to S7 or their menu task) -> 1:45 build five deliverables ->
3:00 break -> 3:10 presentations (about 8 min per pair) -> 4:00 implementation hour: 30-day plan, survey, close.
Slide C3.y = lab task #y in coded-alshaya-day-3-lab.html.
"""
from deck_kit import *

LAB  = "coded-alshaya-day-3-lab.html"
POST = "https://platform.joincoded.com/sv/alshaya-map-test-ai-in-workflow-post-cohort-4"
FEEDBACK = "https://platform.joincoded.com/sv/alshaya-ai-in-workflow-final-survey-cohort-4"

S = []
def add(sid, label, html, attrs="", notes=""):
    S.append((sid, label, html, attrs, notes))

add("cover", "Title", cover(3, "Two Days of Skills.", "One Real Package.",
    "Day 3 · Capstone. Build a full work package with Claude, in pairs, and present it.",
    "Thursday 24 December 2026"))

add("sched", "The day at a glance", steps("Today", "The day at a glance", "Every block runs on a visible timer", [
  ("1:00 · MAP post-test", "30 minutes, alone, no Claude."),
  ("1:30 · Plan in pairs", "Pick a scenario workbook or your menu task."),
  ("1:45 · Build", "Five deliverables, builder and checker."),
  ("3:10 · Present", "About 8 minutes per pair."),
 ]))

add("map", "MAP post-test", task("MAP", "Post-course check", 30, None, 0, [
  ("Open the link Ali shares", "The same check as Day 1."),
  ("Work alone, no Claude", "We measure what stayed with you."),
  ("Keep moving", "30 minutes is enough."),
 ], lead="30 minutes · the same check as Day 1", pill="Assessment",
 note="Link on the Day 3 page · portal survey"), ' data-exmin="30"')

# ------------------------------------------------------------------ the brief
add("sec1", "01 · The brief", section("01", "The Capstone Brief"))

add("goal", "One package", bullets("The capstone", "One recommendation. <span class=\"hl\">Five deliverables.</span>", [
  "An <b>executive brief</b> as a Word file",
  "A <b>dashboard or chart</b> Artifact with insights",
  "A <b>slide deck</b> as a PowerPoint file",
  "A <b>communication pack</b>: internal email and FAQ",
  "One reusable <b>skill or Project</b>",
 ], footer="Everything from Day 1 and Day 2, used on one real piece of work."))

add("pairs", "Pairs and scenarios", pad(
 '<h2 class="demo-h sm b">Six pairs, <span class="hl">seven scenarios</span></h2>\n'
 '<div class="anchor b">Pick one scenario workbook, or the menu task you set up in the implementation hours.</div>\n'
 '<div class="gcards">\n'
 '  <div class="gcard b"><div class="ge">🛠️</div><div class="gh">S1 · S7</div><div class="gt">Contractor turnaround · launch readiness</div></div>\n'
 '  <div class="gcard b"><div class="ge">💰</div><div class="gh">S2 · S3</div><div class="gt">Cost control · upper-floor leasing</div></div>\n'
 '  <div class="gcard b"><div class="ge">👥</div><div class="gh">S4 · S5</div><div class="gt">Hiring sprint · engagement</div></div>\n'
 '  <div class="gcard b"><div class="ge">📣</div><div class="gh">S6 · Own</div><div class="gt">Tenant confidence · your menu task</div></div>\n'
 '</div>\n'
 '<div class="keyline b">Each workbook has <b>one planted inconsistency</b>. Find it before it reaches your brief.</div>'))

add("roles", "Builder and checker", comparison("Builder and <span class=\"hl\">checker</span>",
 "Builder", "Writes the prompt, runs it in the capstone Project, asks for changes.",
 "Checker", "Checks every number against the workbook before it goes into any deliverable.",
 "Swap roles for each deliverable. <b>Both of you present.</b>"))

add("rubric", "What good looks like", bullets("", "What good looks like", [
  "Every number <b>traces to the data</b>, and the checker checked it",
  "The <b>recommendation leads</b>; detail follows",
  "Brief, deck and comms tell <b>one story</b>",
  "The <b>skill or Project</b> would really save time next month",
 ], footer="Not on the list: polish. <b>Checked beats beautiful.</b>"))

add("c31", "C3.1 · Plan", task("C3.1", "Pick, read, split the work", 10, LAB, 1, [
  ("Pick your scenario or workflow", "Tell Ali. No two pairs the same."),
  ("Create a capstone Project", "Add the workbook and short instructions."),
  ("Write who builds and who checks", "For all five deliverables."),
 ], pill="Plan"), ' data-exmin="10"')

# ------------------------------------------------------------------ build
add("sec2", "02 · Build", section("02", "Build It With Claude"))

add("c32", "C3.2 · Brief", task("C3.2", "Executive brief as a Word file", 20, LAB, 2, [
  ("Send your scenario's prompt", "It is in your scenario tab."),
  ("Ask for a .docx file", "Recommendation near the top."),
  ("Checker verifies every number", "And finds the planted inconsistency."),
 ], pill="Build"), ' data-exmin="20"')

add("c33", "C3.3 · Dashboard", task("C3.3", "Dashboard or chart with insights", 15, LAB, 3, [
  ("Three charts, one per claim", "The prompt is in your scenario tab."),
  ("One insight under each chart", "A sentence, not a paragraph."),
  ("Checker recalculates one number", "Per chart, from the workbook."),
 ], pill="Build"), ' data-exmin="15"')

add("c34", "C3.4 · Deck", task("C3.4", "Slide deck as a PowerPoint file", 15, LAB, 4, [
  ("Six slides, same story", "Problem, evidence, recommendation, plan."),
  ("Ask for a .pptx with notes", "Either of you can present any slide."),
  ("Download, check, fix one slide", "By hand."),
 ], pill="Build"), ' data-exmin="15"')

add("c35", "C3.5 · Comms", task("C3.5", "Communication pack: email and FAQ", 12, LAB, 5, [
  ("Internal email to staff", "Under 200 words."),
  ("FAQ for the people affected", "6 to 8 real questions."),
  ("Cross-check against the brief", "Same facts. No new promises."),
 ], pill="Build"), ' data-exmin="12"')

add("c36", "C3.6 · Reusable", task("C3.6", "Make it reusable: a skill or Project", 10, LAB, 6, [
  ("Pick skill or Project", "What would you keep for next month?"),
  ("Ask Claude to draft it from today's chat", "Then upload or save it."),
  ("Test it once", "With the test request in the lab."),
 ], pill="Build"), ' data-exmin="10"')

add("break1", "Break", brk("Ten-minute break", 10), ' data-min="10"')

# ------------------------------------------------------------------ present
add("sec3", "03 · Present", section("03", "Present Your Package"))

add("c37", "C3.7 · Present", task("C3.7", "About eight minutes per pair", 7, LAB, 7, [
  ("Problem and evidence", "What the data says, and the number you checked."),
  ("Recommendation and plan", "What, who, when, cost."),
  ("How Claude did it", "Project, files, skill. What took minutes?"),
  ("One question, then the next pair", "7 minutes talk + 1 question."),
 ], pill="Present"), ' data-exmin="7"')


# ------------------------------------------------------------------ close
add("close", "Wrap", bullets("Three days", "What goes back to work <span class=\"hl\">with you</span>", [
  "Prompts with <b>Goal, Context, Source, Expectations</b>",
  "<b>Files in, finished files out</b>: Word, Excel, PowerPoint, Artifacts",
  "<b>Projects, skills and scheduled tasks</b> that remember your work",
  "The habit: <b>always check the numbers</b>",
 ], footer="AI can take over the manual parts of your job. <b>You keep the judgment.</b>"))

add("impl", "Implementation hour", bullets("4:00 to 5:00 PM · with Ahmad Maher", "Your 30-day plan", [
  "<b>3 tasks</b> you will hand to Claude in the next 30 days",
  "For each: the <b>Source</b> file and the tool (chat, Project, skill, scheduled)",
  "A one-page <b>30-day plan</b> as a Word file",
  "Then the <b>feedback survey</b>, and we close",
 ], footer="Use the last task in the Day 3 lab."))

add("end", "End", endslide("End of the workshop", "Go build", "on Sunday.",
    "AI in Workflow for Professionals · CODED × Alshaya &amp; Al-Injaz",
    "Thank you · cohort 4 · December 2026"))

# ------------------------------------------------------------------ notes: checklists (press N)
from capstone_data import SCENARIOS as _SC, SCN as _SCN, CAPSTONE_INSTRUCTIONS as _CI
NOTES = {
 "cover": """- Pair list ready: 6 pairs
- Scenario list S1 to S7 ready""",
 "sched": """- 1:00 post-test
- 1:30 plan, 1:45 build
- 3:10 presentations
- 4:00 Ahmad: plan, survey, close""",
 "map": f"""- [Open the post-test link]({POST})
- Same check as Day 1
- Alone, no Claude, 30 minutes
- Early finishers read C3.1 only""",
 "goal": """- Day 1: prompts, files, Artifacts
- Day 2: Projects and skills
- Today: all of it, one task""",
 "pairs": """- No two pairs, same scenario
- Own: menu task from Ahmad's hours
- One planted inconsistency per workbook
- Key: capstone data key file""",
 "roles": """- Builder prompts and iterates
- Checker verifies every number
- Swap for each deliverable
- Both present""",
 "rubric": """- Every number traces to data
- Recommendation leads
- One story across documents
- Checked beats beautiful""",
 "c31": """- Write pairs and scenarios on board
- Every prompt is in the lab""",
 "c32": """- Ask: which number gets challenged?
- Ask: where does it come from?""",
 "c33": """- Three numbers, one chart per claim
- Busy dashboard? Cut a chart""",
 "c34": """- Ask for .pptx by name
- Text only? Ask for the file""",
 "c35": """- No promises beyond the brief
- Most common slip: new dates""",
 "c36": """- Skill or Project: their choice
- Cannot upload? Use instructions""",
 "break1": """- Break 3:00 to 3:10
- Load every deck on one laptop""",
 "c37": """- Six pairs, about 8 minutes each
- Seven minutes, one question
- Press T for each pair
- Finish by 4:00""",
 "close": """- Thank the room and client
- Hand over to Ahmad""",
 "impl": """- 30-day plan from the menu
- Feedback survey before 5:00
- Ten minutes for the survey""" + f"""
- [Open the feedback survey]({FEEDBACK})""",
}
DEMOS = {
 "pairs": "\n".join(f"- [Download {k} workbook]({v[6]})" for k, v in _SC.items()),
 "c31": """- [Download S2 workbook](alshaya-capstone-s2.xlsx)
- New project: Capstone
- Paste the instructions:
```
""" + _CI + """
```
- Upload the workbook
- Send the check question:
```
From the README sheet, what is this workbook about, in three lines?
```
- Say: now your pair does this""",
 "c32": """- In Capstone, send the S2 prompt
```
Goal: a one-page executive brief recommending """ + _SCN["S2"][0] + """. Context: the operations director decides next week and reads it in 90 seconds. Source: the workbook in this Project only. Expectations: sections for situation, three key findings with numbers, recommendation, implementation, next steps; name the sheet for every number; list anything that does not add up; create it as a downloadable .docx file.
```
- Stop when the file appears
- Point: 'does not add up' list""",
}
LAB_LINKS = {f"c3{n}": f"- [Open lab task C3.{n}]({LAB}#t{n})" for n in range(1, 8)}
LAB_LINKS["impl"] = f"- [Open the implementation-hour task]({LAB}#t8)"
for _i, _s in enumerate(S):
    _n = "\n".join(x for x in (NOTES.get(_s[0], ""), LAB_LINKS.get(_s[0], "")) if x)
    S[_i] = _s[:4] + (_n,)

if __name__ == "__main__":
    build(S, "coded-alshaya-day-3-deck.html",
          "Day 3 · Capstone · CODED × Alshaya", "coded-alshaya-day-3.html", "Day 3", demos=DEMOS)
