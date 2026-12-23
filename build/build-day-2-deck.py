# -*- coding: utf-8 -*-
"""Day 2 deck · Beyond chat. Cohort 4 (23 Dec 2026), 1:00 to 4:00 PM, then Ahmad's implementation hour.

Sequence: recap (+ Day 1 carry-over) -> dictation vs voice -> connectors (demo only) -> memory and
instructions -> Projects -> break -> skills -> finding skills -> scheduled tasks -> pull it together.
Slide L2.y = lab task #y in coded-alshaya-day-2-lab.html. Feature paths checked against
support.claude.com in Dec 2026; voice, memory, skills and scheduled tasks depend on plan and admin settings.
"""
from deck_kit import *

LAB = "coded-alshaya-day-2-lab.html"
LAB1 = "coded-alshaya-day-1-lab.html"

S = []
def add(sid, label, html, attrs="", notes=""):
    S.append((sid, label, html, attrs, notes))

add("cover", "Title", cover(2, "Make AI", "Remember Your Work",
    "Day 2 · Beyond chat. Voice, memory, Projects, skills and scheduled tasks.",
    "Wednesday 23 December 2026"))

add("recap", "Recap", bullets("Yesterday", "You already know how to <span class=\"hl\">ask</span>.", [
  "<b>Goal, Context, Source, Expectations</b> in every prompt",
  "<b>Source</b> = the files you upload and the text you paste",
  "<b>Always check</b> the numbers that matter",
  "Ask for an <b>Artifact</b> or a <b>file</b> in Expectations",
 ], footer="Today: stop repeating yourself. <b>Set the AI up to keep your context.</b>"))

add("carry", "Carried over from Day 1", movable(steps("Only if needed", "Carried over from Day 1",
 "Missed one? Download the finished file and carry on", [
  ("L1.8 · Slide deck", "The finished 5-slide file is in lab task 9."),
  ("L1.9 · Word document", "The finished file for your role is in lab task 10."),
 ]), "Day 1 carry-over"))

# ------------------------------------------------------------------ 01 voice
add("sec1", "01 · Voice", section("01", "Talk Instead of Type"))

add("voice", "Dictation vs voice", comparison("Dictation vs <span class=\"hl\">voice chat</span>",
 "Dictation", "You speak, it types. You check, then send.",
 "Voice chat", "A spoken conversation. Good for thinking aloud.",
 "Dictation: the Claude phone app. On a laptop: Windows <b>Win + H</b>."))

add("l21", "L2.1 · Voice", task("L2.1", "Dictate a prompt, then talk it through", 8, LAB, 1, [
  ("Dictate a full prompt", "Goal, Context, Source, Expectations, spoken. Edit, then send."),
  ("Start a voice chat", "Ask Claude to help you prepare for a hard meeting."),
  ("Two minutes, then stop", "Read the transcript. What did it get right?"),
 ]), ' data-exmin="8"')

# ------------------------------------------------------------------ 02 connectors (demo only)
add("sec2", "02 · Connectors", section("02", "Connectors and Apps"))

add("conn", "What connectors do", demo("🔌", "What <span class=\"hl\">connectors</span> do",
 "A connector lets Claude open your work tools directly. No copy and paste.",
 ["<b>Email</b>: find a thread, summarize it, draft the reply",
  "<b>Calendar</b>: check free time, prepare for tomorrow's meetings",
  "<b>Office files</b>: read a SharePoint or OneDrive document in place"], pill="Demo only"))

add("noconn", "Your accounts", reveal("🔒", "Your accounts <span class=\"hl\">do not have connectors</span>",
 '<span class="al">This week</span>No email, calendar or Office connectors. That is an admin decision, '
 'and it is a sensible one for now.',
 'Everything today works <b>without</b> them: you bring the files, Claude does the work.'))

# ------------------------------------------------------------------ 03 memory and instructions
add("sec3", "03 · Memory", section("03", "Memory and Instructions"))

add("mem", "Three ways Claude remembers", gridcards("Three ways Claude <span class=\"hl\">remembers you</span>",
 [("👤", "Profile preferences", "Who you are. Every chat."),
  ("🧠", "Memory", "What Claude learns from past chats."),
  ("📁", "Project instructions", "Rules for one area of work.")],
 note="Settings › Profile · Settings › Memory"))

add("memgood", "Good preferences", badgood("What to put in your <span class=\"hl\">preferences</span>",
 "Write it once. Every chat knows it.",
 [("“Be helpful.”",
   "“Finance officer, Kuwait property developer. KWD, 3 decimals. Tables for numbers. Mark anything uncertain.”")],
 "Role, units, format, and how careful to be. <b>Never passwords or personal data.</b>"))

add("l22", "L2.2 · Memory", task("L2.2", "Set your preferences, then compare", 10, LAB, 2, [
  ("Ask a test question first", "Save Claude's answer."),
  ("Paste your preferences", "From your role tab into Settings › Profile."),
  ("Check Memory settings", "Settings › Memory. See what is on."),
  ("Ask the same question again", "New chat. What changed?"),
 ]), ' data-exmin="10"')

# ------------------------------------------------------------------ 04 Projects
add("sec4", "04 · Projects", section("04", "Projects"))

add("proj", "What a Project is", reveal("📁", "A Project is a <span class=\"hl\">workspace</span> for one job.",
 '<span class="al">Inside a Project</span><b>Instructions</b> Claude follows in every chat, and '
 '<b>files</b> it can read every time. Upload once, use all month.',
 'Your department assistant: <b>the same rules and files, every chat.</b>'))

add("projins", "Good instructions", bullets("Project instructions", "What good instructions <span class=\"hl\">say</span>", [
  "<b>Who it helps</b>: your team and what they do",
  "<b>Which files to trust</b>, and what to do if data is missing",
  "<b>How to answer</b>: format, length, units, language",
  "<b>What never to do</b>: guess numbers, invent sources",
 ], footer="It is Goal, Context, Source, Expectations, <b>saved for every chat.</b>"))

add("l23", "L2.3 · Project", task("L2.3", "Build a department assistant", 10, LAB, 3, [
  ("Create a Project", "Name it as your tab says."),
  ("Paste the instructions", "Copy them from your role tab."),
  ("Add the two files", "The quarterly report and the Day 2 dataset."),
  ("Ask it two questions", "Check that it follows your rules."),
 ]), ' data-exmin="10"')

add("break1", "Break", brk("Ten-minute break", 10), ' data-min="10"')

# ------------------------------------------------------------------ 05 skills
add("sec5", "05 · Skills", section("05", "Skills"))

add("skill", "What a skill is", comparison("Prompt, Project or <span class=\"hl\">skill</span>?",
 "Project", "Where the work lives: instructions and files for one area.",
 "Skill", "How to do one recurring task, step by step. Claude uses it when the task comes up.",
 "A skill replaces the prompt you keep copying from an old chat. <b>Write the method once.</b>"))

add("skillparts", "Inside a skill", bullets("A skill file", "What a skill <span class=\"hl\">holds</span>", [
  "A <b>name</b> and a one-line <b>description</b> of when to use it",
  "The <b>steps</b>, in order",
  "The <b>format</b> of the result, with an example",
  "The <b>checks</b> to run before it answers",
 ], footer="You do not write it alone: <b>ask Claude to draft the skill with you.</b>"))

add("l24", "L2.4 · Write a skill", task("L2.4", "Write a skill for a recurring task", 10, LAB, 4, [
  ("Pick your role tab", "Default: property performance summary."),
  ("Send the skill prompt", "It is in your role tab."),
  ("Upload it", "Customize › Skills › add the ZIP."),
  ("Test it in your Project", "Send the test request from your tab."),
 ]), ' data-exmin="10"')

add("find", "Finding skills", gridcards("Where to <span class=\"hl\">find skills</span>",
 [("🧩", "Customize › Skills", "Skills already added to your account or shared by your organization."),
  ("🏢", "Your organization", "Admins can publish approved skills to everyone."),
  ("📚", "This course", "Three ready skills in the lab, with a sample to try each.")],
 note="Read a skill before you use it. <b>Only add skills from sources you trust.</b>"))

add("l25", "L2.5 · Find a skill", task("L2.5", "Find a skill and try it", 8, LAB, 5, [
  ("Open Customize › Skills", "See what is already there."),
  ("Download one of three skills", "Each comes with a sample to try."),
  ("Read its SKILL.md, then try it", "Does it fit your work?"),
 ]), ' data-exmin="8"')

# ------------------------------------------------------------------ 06 scheduled tasks
add("sec6", "06 · Scheduled", section("06", "Scheduled Tasks"))

add("sched", "Scheduled tasks", reveal("⏰", "Claude can do it <span class=\"hl\">every week</span>, without being asked.",
 '<span class="al">Scheduled tasks</span>Write the task once, pick a time, and Claude runs it and '
 'leaves the result for you.',
 'Good for a weekly summary. <b>Bad for anything that sends, pays or deletes.</b>'))

add("l26", "L2.6 · Schedule it", task("L2.6", "Set up one repeating task", 10, LAB, 6, [
  ("Open Scheduled in the sidebar", "New task › Create with Claude."),
  ("Paste the task prompt", "From your role tab."),
  ("Pick a day and time", "Then run it once now to test."),
 ]), ' data-exmin="10"')

# ------------------------------------------------------------------ 07 pull it together
add("sec7", "07 · Together", section("07", "Pull It Together"))

add("l27", "L2.7 · Start to finish", task("L2.7", "One task, start to finish, in your Project", 10, LAB, 7, [
  ("Open your department Project", "Instructions and files are already there."),
  ("Run your skill", "On a real-shaped task."),
  ("Send the request from your tab", "It asks for a Word file."),
  ("Check one number or fact", "Against the dataset or the source."),
 ]), ' data-exmin="10"')

add("close", "Wrap", bullets("Today you set up", "Your AI now <span class=\"hl\">knows your work.</span>", [
  "<b>Preferences and memory</b> that follow you into every chat",
  "A <b>department Project</b> with instructions and files",
  "A <b>skill</b> for a task you repeat",
  "A <b>scheduled task</b> that runs every week",
 ], footer="Tomorrow: you build a full work package in pairs, and present it."))

add("impl", "Implementation hour", bullets("4:00 to 5:00 PM · with Ahmad Maher", "Implementation hour", [
  "Take your <b>menu task</b> from Day 1",
  "Build a <b>Project</b> for it, with one <b>skill</b> inside",
  "Test it on the <b>sample material</b> in its tab",
  "Bring it tomorrow: it can be your <b>capstone</b>",
 ], footer="Use the 'Implementation hour' task at the end of the Day 2 lab."))

add("end", "End", endslide("End of Day 2", "See you", "tomorrow.",
    "Day 3 · Capstone: MAP post-test, build in pairs, present",
    "Thursday 24 December 2026 · 1:00 – 5:00 PM"))

# ------------------------------------------------------------------ notes: checklists (press N)
import runpy as _rp, pathlib as _pl
from task_menu import MENU as _MENU
_M = {m["id"]: m for m in _MENU}
_L2 = _rp.run_path(str(_pl.Path(__file__).with_name("build-day-2-lab.py")))
NOTES = {
 "cover": """- Send phone app link day before
- Check trainee account settings
- Profile preferences visible?
- Memory visible?
- Customize, Skills visible?
- Scheduled in the sidebar?""",
 "recap": """- Two trainees show yesterday's result
- Five minutes maximum
- Today: stop repeating yourself""",
 "carry": """- Nothing today needs these files
- Missed them? Download the finished files
- Making your own is optional""",
 "voice": """- Dictation: speak, check, send
- Voice chat: think out loud
- Dictation: phone app
- Laptop: Win + H""",
 "l21": """- Use phones; headphones help
- Facts for voice chat in lab
- Read the transcript afterwards""",
 "conn": """- Demo only, your own account
- Email, calendar, Office files
- Admins enable connectors
- Microsoft 365 needs admin consent""",
 "noconn": """- Say it plainly: no connectors
- Admin decision, a sensible one
- Today works without them
- At work: ask IT first""",
 "mem": """- Preferences: every chat
- Memory: learns from past chats
- Project instructions: one work area
- Settings, Profile and Memory""",
 "memgood": """- Role and department
- Units, format, language
- Mark estimates and assumptions
- Never passwords or personal data""",
 "l22": """- Test question before and after
- Preferences text is in the lab
- Do not change company settings""",
 "proj": """- Projects in the left sidebar
- Instructions plus files
- Files up to 30 MB each
- Upload once, use all month""",
 "projins": """- It is the framework, saved
- Which files to trust
- What never to do""",
 "l23": """- Ten minutes with the template
- Keep this Project all day
- Slow? Finish in Ahmad's hour""",
 "break1": """- Break 2:30 to 2:40""",
 "skill": """- Skills replace prompt libraries
- Project: where the work lives
- Skill: how one task is done
- Upload as ZIP in Customize, Skills
- Needs code execution switched on
- Team plans: owner controls skills""",
 "skillparts": """- Name and description
- Steps, format, checks
- Claude drafts it with you""",
 "l24": """- Six skill options in the lab
- Questions? Use sensible defaults
- Cannot upload? Paste into instructions
- Note who could not upload""",
 "find": """- Only skills from trusted sources
- Read SKILL.md before adding
- Three ready skills in the lab
- More examples: Anthropic on GitHub""",
 "l25": """- ZIPs are inside the lab
- Cannot upload? Paste SKILL.md text""",
 "sched": """- Sidebar: Scheduled, New task
- Pro, Max, or admin-enabled
- Good: weekly brief with sources
- Never: send, pay or delete""",
 "l26": """- Web-search briefs need no connectors
- Check Kuwait time zone
- No Scheduled? Watch Ahmad's screen""",
 "l27": """- Project, skill, files, finished file
- This is tomorrow's capstone shape
- One check per file""",
 "close": """- Ask: which task goes first?
- Ideas work in any AI tool""",
 "impl": """- Hand over to Ahmad at 4:00
- Menu task becomes Project plus skill
- Everything is in the task tab
- Own capstone? Tell Ahmad""",
}
DL = "- Download [Quarterly report](alshaya-quarterly-operations-report.pdf)\n- Download [Day 2 dataset](alshaya-day-2-dataset.xlsx)"
DEMOS = {
 "voice": """- Mirror your phone if possible
- Tap microphone; read aloud:
```
Goal: a short reply to a tenant who asked when the car park lights will be fixed. Context: the contractor starts on Sunday. Source: the work takes three nights. Expectations: polite, under 80 words.
```
- Show the text before sending
- Start voice mode; say:
```
A contractor is three weeks late and I meet them tomorrow. Ask me two questions, then give me a plan.
```
- Answer one question aloud
- No mirroring? Show Win + H""",
 "conn": """- Own account, nothing confidential
- Show Settings, Connectors
- Send the email question:
```
Find my last three emails about the quarterly review and list what is still open, with who owes what.
```
- Send the calendar question:
```
What is on my calendar tomorrow? Flag anything that clashes.
```
- Repeat: trainees have no connectors""",
 "mem": """- Initials, Settings, Profile
- Point to the preferences box
- Open Memory or Your Claude
- Explain each switch
- Change no company settings""",
 "memgood": """- New chat; send the test question
```
""" + _L2["TEST_Q"] + """
```
- Paste preferences into Profile; save
```
I am a finance officer at a property developer in Kuwait. Use KWD with 3 decimals. Put numbers in tables. Keep answers short. Mark anything that is an estimate or an assumption.
```
- New chat; same question again
- Point: table, KWD, assumptions marked
- Remove demo preferences afterwards""",
 "proj": DL + """
- New project: Finance Assistant
- Paste the instructions:
```
""" + _L2["PROJ"]["Finance"][1] + """
```
- Upload both files
- Ask the test question:
```
""" + _L2["PROJ"]["Finance"][2] + """
```
- Point: names sheet, ends with checks""",
 "skillparts": """- New chat; send the skill prompt
```
""" + _M["ADM-1"]["skill"] + """
```
- Scroll through the SKILL.md
- Download ZIP; upload in Skills
- New chat; send the notes
```
Turn these notes into minutes:

""" + _M["ADM-1"]["source"] + """
```
- Point: owners, dates, 'not agreed'""",
 "find": """- [Download tenant-notice skill](alshaya-skill-tenant-notice.zip)
- Customize, Skills, +, upload
- New chat; send this:
```
Use the tenant-notice skill with these facts:

""" + _M["ENG-2"]["source"] + """
```
- Say: read before you trust""",
 "sched": """- Scheduled, New task, Create with Claude
- Send the weekly brief:
```
""" + _L2["WEEKLY"]["BD"] + """
```
- Check Kuwait time zone; save
- Run now; open one source
- No Scheduled? Show help page""",
}
LAB_LINKS = {sid: f"- [Open lab task L2.{int(sid[2:])}]({LAB}#t{int(sid[2:])})"
             for sid in ["l21", "l22", "l23", "l24", "l25", "l26", "l27"]}
LAB_LINKS["impl"] = f"- [Open the implementation-hour task]({LAB}#t8)"
LAB_LINKS["carry"] = f"- [Open L1.8 in this lab]({LAB}#t9)\n- [Open L1.9 in this lab]({LAB}#t10)"
for _i, _s in enumerate(S):
    _n = "\n".join(x for x in (NOTES.get(_s[0], ""), LAB_LINKS.get(_s[0], "")) if x)
    S[_i] = _s[:4] + (_n,)

if __name__ == "__main__":
    build(S, "coded-alshaya-day-2-deck.html",
          "Day 2 · Beyond Chat · CODED × Alshaya", "coded-alshaya-day-2.html", "Day 2", demos=DEMOS)
