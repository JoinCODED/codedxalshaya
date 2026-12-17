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
    "Wednesday 23 December 2026"),
    notes="The day before: send trainees the Claude phone app link and ask them to sign in (needed for dictation "
          "and voice in L2.1).\n\nBefore 1:00 PM: on a trainee account, open Settings and check which of these it "
          "show: Profile preferences, Memory, Projects, Customize > Skills, and Scheduled in the sidebar. "
          "Adjust the day if one is missing for this organization.")

add("recap", "Recap", bullets("Yesterday", "You already know how to <span class=\"hl\">ask</span>.", [
  "<b>Goal, Context, Source, Expectations</b> in every prompt",
  "<b>Source</b> = the files you upload and the text you paste",
  "<b>Always check</b> the numbers that matter",
  "Ask for an <b>Artifact</b> or a <b>file</b> in Expectations",
 ], footer="Today: stop repeating yourself. <b>Set the AI up to keep your context.</b>"),
 notes="Ask two trainees to show the file or Artifact they made in yesterday's implementation hour. "
       "Keep it to five minutes.")

add("carry", "Carried over from Day 1", movable(steps("Only if needed", "Carried over from Day 1",
 "Run these first if we did not reach them yesterday", [
  ("L1.8 · Slide deck", "Turn the quarterly report into a 5-slide .pptx file."),
  ("L1.9 · Word document", "A real .docx file for your role, not text in the chat."),
 ]), "Day 1 carry-over"),
 notes=f"Skip this slide if Day 1 finished both tasks. Otherwise give 15 minutes here; every later block shifts about "
       f"10 minutes, so trim the recap and pull-it-together. Both tasks are copied into the Day 2 lab as tasks 9 and 10: "
       f"{LAB}#t9 and {LAB}#t10.")

# ------------------------------------------------------------------ 01 voice
add("sec1", "01 · Voice", section("01", "Talk Instead of Type"))

add("voice", "Dictation vs voice", comparison("Dictation vs <span class=\"hl\">voice chat</span>",
 "Dictation", "You speak, it types. You check, then send.",
 "Voice chat", "A spoken conversation. Good for thinking aloud.",
 "Dictation: the Claude phone app. On a laptop: Windows <b>Win + H</b>."),
 notes="Facts checked in December 2026: dictation (the microphone in the prompt box) is a Claude mobile app "
       "feature. Voice mode (spoken conversation) is in beta on mobile, desktop and web, on all plans.\n\n"
       "On Windows laptops, Win + H types what you say into any box, including Claude. On a Mac, press the "
       "Fn (globe) key twice.")

add("l21", "L2.1 · Voice", task("L2.1", "Dictate a prompt, then talk it through", 8, LAB, 1, [
  ("Dictate a full prompt", "Goal, Context, Source, Expectations, spoken. Edit, then send."),
  ("Start a voice chat", "Ask Claude to help you prepare for a hard meeting."),
  ("Two minutes, then stop", "Read the transcript. What did it get right?"),
 ]), ' data-exmin="8"',
 notes="Use phones for this one. Headphones help in a room of 12.\n\n"
       "Voice chat scenario in the lab: a contractor is three weeks late and you meet them tomorrow. Claude "
       "asks questions and helps you plan what to say.")

# ------------------------------------------------------------------ 02 connectors (demo only)
add("sec2", "02 · Connectors", section("02", "Connectors and Apps"))

add("conn", "What connectors do", demo("🔌", "What <span class=\"hl\">connectors</span> do",
 "A connector lets Claude open your work tools directly. No copy and paste.",
 ["<b>Email</b>: find a thread, summarize it, draft the reply",
  "<b>Calendar</b>: check free time, prepare for tomorrow's meetings",
  "<b>Office files</b>: read a SharePoint or OneDrive document in place"], pill="Demo only"),
 notes="Run this as a demo from your own account (Gmail and Google Calendar, or Microsoft 365). Show one "
       "email summary and one calendar question. Five minutes.\n\n"
       "Microsoft 365 (Outlook, SharePoint, OneDrive, Teams) is one connector. On Team and Enterprise plans an "
       "owner must enable each connector, and Microsoft 365 also needs a Microsoft admin's consent.")

add("noconn", "Your accounts", reveal("🔒", "Your accounts <span class=\"hl\">do not have connectors</span>",
 '<span class="al">This week</span>No email, calendar or Office connectors. That is an admin decision, '
 'and it is a sensible one for now.',
 'Everything today works <b>without</b> them: you bring the files, Claude does the work.'),
 notes="Say this plainly, so nobody spends the afternoon looking for a missing button.\n\n"
       "If someone asks how to get connectors at work: that is a request to their IT team, and nothing should "
       "be connected until IT and their manager approve it.")

# ------------------------------------------------------------------ 03 memory and instructions
add("sec3", "03 · Memory", section("03", "Memory and Instructions"))

add("mem", "Three ways Claude remembers", gridcards("Three ways Claude <span class=\"hl\">remembers you</span>",
 [("👤", "Profile preferences", "Who you are. Every chat."),
  ("🧠", "Memory", "What Claude learns from past chats."),
  ("📁", "Project instructions", "Rules for one area of work.")],
 note="Settings › Profile · Settings › Memory"),
 notes="Paths checked in December 2026: Profile preferences are under Settings > Profile ('What personal "
       "preferences should Claude consider in responses?'). Memory settings ('Generate memory from chat history', "
       "'Search and reference chats') are under Settings > Memory (newer layout: Settings > Your Claude).\n\n"
       "Memory availability and defaults depend on the plan and the organization's settings. Check on a "
       "trainee account before class.")

add("memgood", "Good preferences", badgood("What to put in your <span class=\"hl\">preferences</span>",
 "Write it once. Every chat knows it.",
 [("“Be helpful.”",
   "“Finance officer, Kuwait property developer. KWD, 3 decimals. Tables for numbers. Mark anything uncertain.”")],
 "Role, units, format, and how careful to be. <b>Never passwords or personal data.</b>"),
 notes="Good items for this group: role and department, currency and date format, English or Arabic, "
       "preferred length, 'ask me before you assume', 'mark estimates clearly'.")

add("l22", "L2.2 · Memory", task("L2.2", "Set your preferences, then compare", 10, LAB, 2, [
  ("Ask a test question first", "Save Claude's answer."),
  ("Paste your preferences", "From your role tab into Settings › Profile."),
  ("Check Memory settings", "Settings › Memory. See what is on."),
  ("Ask the same question again", "New chat. What changed?"),
 ]), ' data-exmin="10"',
 notes="Test question in the lab: 'Draft a short update on our maintenance backlog for my manager.' "
       "Before preferences it is generic; after, it should use the role, units and format.")

# ------------------------------------------------------------------ 04 Projects
add("sec4", "04 · Projects", section("04", "Projects"))

add("proj", "What a Project is", reveal("📁", "A Project is a <span class=\"hl\">workspace</span> for one job.",
 '<span class="al">Inside a Project</span><b>Instructions</b> Claude follows in every chat, and '
 '<b>files</b> it can read every time. Upload once, use all month.',
 'Your department assistant: <b>the same rules and files, every chat.</b>'),
 notes="Projects are in the left sidebar. Create one, write instructions, add files to project knowledge. "
       "Each project file can be up to 30 MB.\n\n"
       "Example: a 'Property Operations Assistant' with the quarterly report and the Day 2 dataset, and "
       "instructions to always use KWD, cite the sheet, and flag anything that needs checking.")

add("projins", "Good instructions", bullets("Project instructions", "What good instructions <span class=\"hl\">say</span>", [
  "<b>Who it helps</b>: your team and what they do",
  "<b>Which files to trust</b>, and what to do if data is missing",
  "<b>How to answer</b>: format, length, units, language",
  "<b>What never to do</b>: guess numbers, invent sources",
 ], footer="It is Goal, Context, Source, Expectations, <b>saved for every chat.</b>"),
 notes="Point out the link to Day 1: project instructions are simply the framework written once.")

add("l23", "L2.3 · Project", task("L2.3", "Build a department assistant", 10, LAB, 3, [
  ("Create a Project", "Name it as your tab says."),
  ("Paste the instructions", "Copy them from your role tab."),
  ("Add the two files", "The quarterly report and the Day 2 dataset."),
  ("Ask it two questions", "Check that it follows your rules."),
 ]), ' data-exmin="10"',
 notes="Ten minutes is enough with the lab's instructions template; trainees who need longer finish in the implementation hour. Keep this Project. Skills, scheduled tasks and the pull-it-together run all use it, and Ahmad builds "
       "on it in the implementation hour.")

add("break1", "Break", brk("Ten-minute break", 10), ' data-min="10"',
 notes="2:30 to 2:40 PM.")

# ------------------------------------------------------------------ 05 skills
add("sec5", "05 · Skills", section("05", "Skills"))

add("skill", "What a skill is", comparison("Prompt, Project or <span class=\"hl\">skill</span>?",
 "Project", "Where the work lives: instructions and files for one area.",
 "Skill", "How to do one recurring task, step by step. Claude uses it when the task comes up.",
 "A skill replaces the prompt you keep copying from an old chat. <b>Write the method once.</b>"),
 notes="Skills replace the old 'prompt library' idea: instead of saving prompts in a document, you save the "
       "method as a skill and Claude picks it up when it is relevant.\n\n"
       "Facts checked in December 2026: a skill is a folder with a SKILL.md file, uploaded as a ZIP at "
       "Customize > Skills. It needs 'Code execution and file creation' to be on. On Team and Enterprise "
       "plans an owner controls skills under Organization settings > Plugins & skills.")

add("skillparts", "Inside a skill", bullets("A skill file", "What a skill <span class=\"hl\">holds</span>", [
  "A <b>name</b> and a one-line <b>description</b> of when to use it",
  "The <b>steps</b>, in order",
  "The <b>format</b> of the result, with an example",
  "The <b>checks</b> to run before it answers",
 ], footer="You do not write it alone: <b>ask Claude to draft the skill with you.</b>"),
 notes="Live demo (3 minutes): in a chat, say 'Help me create a skill for a monthly property performance "
       "summary. Ask me questions first.' Claude drafts the SKILL.md and packages it. Download the ZIP and "
       "upload it at Customize > Skills.")

add("l24", "L2.4 · Write a skill", task("L2.4", "Write a skill for a recurring task", 10, LAB, 4, [
  ("Pick your role tab", "Default: property performance summary."),
  ("Send the skill prompt", "It is in your role tab."),
  ("Upload it", "Customize › Skills › add the ZIP."),
  ("Test it in your Project", "Send the test request from your tab."),
 ]), ' data-exmin="10"',
 notes="Run the 3-minute live demo on the previous slide first, so trainees see the whole flow once. Role options in the lab: monthly property performance summary (default), monthly budget variance "
       "note (Finance), weekly site progress report (engineering), new-joiner welcome pack (HR), tenant "
       "enquiry reply (BD), meeting minutes to action list (admin).\n\n"
       "If an account cannot upload skills (setting off or plan limit), keep the SKILL.md text and paste it "
       "into the Project instructions instead. Note who could not, for the admin.")

add("find", "Finding skills", gridcards("Where to <span class=\"hl\">find skills</span>",
 [("🧩", "Customize › Skills", "Skills already added to your account or shared by your organization."),
  ("🏢", "Your organization", "Admins can publish approved skills to everyone."),
  ("📚", "This course", "Three ready skills in the lab, with a sample to try each.")],
 note="Read a skill before you use it. <b>Only add skills from sources you trust.</b>"),
 notes="A skill can include instructions and scripts, so treat it like software: only from trusted sources, "
       "and read the SKILL.md first.\n\n"
       "Anthropic also publishes example skills at github.com/anthropics/skills, for after the course. In class, "
       "trainees use the three ready skills in the lab (L2.5), so nobody has to download or zip anything.")

add("l25", "L2.5 · Find a skill", task("L2.5", "Find a skill and try it", 8, LAB, 5, [
  ("Open Customize › Skills", "See what is already there."),
  ("Download one of three skills", "Each comes with a sample to try."),
  ("Read its SKILL.md, then try it", "Does it fit your work?"),
 ]), ' data-exmin="8"',
 notes="The three skill ZIPs are on the site and linked inside the lab task, each with a sample to try. If a "
       "trainee cannot upload skills, they paste the SKILL.md text from the tab into a chat and ask Claude to follow it.")

# ------------------------------------------------------------------ 06 scheduled tasks
add("sec6", "06 · Scheduled", section("06", "Scheduled Tasks"))

add("sched", "Scheduled tasks", reveal("⏰", "Claude can do it <span class=\"hl\">every week</span>, without being asked.",
 '<span class="al">Scheduled tasks</span>Write the task once, pick a time, and Claude runs it and '
 'leaves the result for you.',
 'Good for a weekly summary. <b>Bad for anything that sends, pays or deletes.</b>'),
 notes="Facts checked in December 2026: 'Scheduled' in the left sidebar (claude.ai/scheduled-task), then New "
       "task: 'Create with Claude' or 'Set up manually'. Pro and Max individually; Team and Enterprise only if "
       "an admin has enabled it. Check on a trainee account before class.\n\n"
       "Without connectors, the best scheduled tasks ask Claude to search the web: a weekly market or regulation brief.")

add("l26", "L2.6 · Schedule it", task("L2.6", "Set up one repeating task", 10, LAB, 6, [
  ("Open Scheduled in the sidebar", "New task › Create with Claude."),
  ("Paste the task prompt", "From your role tab."),
  ("Pick a day and time", "Then run it once now to test."),
 ]), ' data-exmin="10"',
 notes="Weekly briefs that need no connectors: Kuwait real estate and construction news (BD, engineering), "
       "labor and residency rule changes (HR), exchange and interest rates (Finance), upcoming public holidays "
       "and events (admin).")

# ------------------------------------------------------------------ 07 pull it together
add("sec7", "07 · Together", section("07", "Pull It Together"))

add("l27", "L2.7 · Start to finish", task("L2.7", "One task, start to finish, in your Project", 10, LAB, 7, [
  ("Open your department Project", "Instructions and files are already there."),
  ("Run your skill", "On a real-shaped task."),
  ("Send the request from your tab", "It asks for a Word file."),
  ("Check one number or fact", "Against the dataset or the source."),
 ]), ' data-exmin="10"',
 notes="This is the shape of the capstone tomorrow: Project + skill + files + a finished file, checked.")

add("close", "Wrap", bullets("Today you set up", "Your AI now <span class=\"hl\">knows your work.</span>", [
  "<b>Preferences and memory</b> that follow you into every chat",
  "A <b>department Project</b> with instructions and files",
  "A <b>skill</b> for a task you repeat",
  "A <b>scheduled task</b> that runs every week",
 ], footer="Tomorrow: you build a full work package in pairs, and present it."),
 notes="Ask each trainee: which manual task will your Project take over first?\n\n"
       "Remind the room that these ideas are not Claude-only: most AI tools have saved instructions, workspaces "
       "for files and reusable task setups under their own names. Learn the idea, not the button.")

add("impl", "Implementation hour", bullets("4:00 to 5:00 PM · with Ahmad Maher", "Implementation hour", [
  "Take your <b>menu task</b> from Day 1",
  "Build a <b>Project</b> for it, with one <b>skill</b> inside",
  "Test it on the <b>sample material</b> in its tab",
  "Bring it tomorrow: it can be your <b>capstone</b>",
 ], footer="Use the 'Implementation hour' task at the end of the Day 2 lab."),
 notes="Hand over to Ahmad at 4:00. Every menu task tab holds the Project instructions, the skill prompt and test "
       "material. Trainees who want this task as their Day 3 capstone (the Own option) should "
       "start it here.")

add("end", "End", endslide("End of Day 2", "See you", "tomorrow.",
    "Day 3 · Capstone: MAP post-test, build in pairs, present",
    "Thursday 24 December 2026 · 1:00 – 5:00 PM"))

# ------------------------------------------------------------------ live demos (press N on the slide)
import runpy as _rp, pathlib as _pl
from task_menu import MENU as _MENU
_M = {m["id"]: m for m in _MENU}
_L2 = _rp.run_path(str(_pl.Path(__file__).with_name("build-day-2-lab.py")))
DL = "[the quarterly report](alshaya-quarterly-operations-report.pdf) · [the Day 2 dataset](alshaya-day-2-dataset.xlsx)"
DEMOS = {
 "voice": """Mirror your phone to the projector if you can (3 minutes).
1. In the Claude phone app, tap the **microphone** and read this aloud, then show the text before you send:

Goal: a short reply to a tenant who asked when the car park lights will be fixed. Context: the contractor starts on Sunday. Source: the work takes three nights. Expectations: polite, under 80 words.

2. Tap the **sound-wave** button for voice mode and say: A contractor is three weeks late and I meet them tomorrow. Ask me two questions, then give me a plan.
3. Answer one question out loud, then stop and show the transcript.
No phone mirroring? Show **Win + H** dictation in the browser instead.""",
 "conn": """Use your own account only, with a test mailbox or nothing confidential on screen (4 minutes).
1. Open **Settings** › **Connectors** and show the Gmail, Google Calendar and Microsoft 365 entries.
2. In a new chat, copy and send:
```
Find my last three emails about the quarterly review and list what is still open, with who owes what.
```
3. Then:
```
What is on my calendar tomorrow? Flag anything that clashes.
```
4. Close by saying it plainly: these trainee accounts do not have connectors, and that is fine for this course.""",
 "mem": """Show where each setting lives (2 minutes). Do not change company settings.
1. Click your initials (bottom left) › **Settings** › **Profile**: point to the personal preferences box.
2. Open **Memory** (or **Your Claude**): show the memory switches and what each one means.
3. Open **Projects**: say we build one in 20 minutes.""",
 "memgood": """Before and after, live (3 minutes).
1. New chat. Copy and send:
```
""" + _L2["TEST_Q"] + """
```
2. Paste these preferences into **Settings** › **Profile** and save:
```
I am a finance officer at a property developer in Kuwait. Use KWD with 3 decimals. Put numbers in tables. Keep answers short. Mark anything that is an estimate or an assumption.
```
3. New chat, same question. Show the difference: table, KWD, assumptions marked.
4. Remove your demo preferences afterwards if you do not want them.""",
 "proj": """Build one Project in front of the room (4 minutes). Download """ + DL + """.
1. **Projects** › **New project** › name it **Finance Assistant**.
2. Edit the instructions and paste:
```
""" + _L2["PROJ"]["Finance"][1] + """
```
3. Upload both files to the Project knowledge.
4. Start a chat in the Project and send:
```
""" + _L2["PROJ"]["Finance"][2] + """
```
5. Point out: it names the sheet, and it ends with what to check. That is the instructions working.""",
 "skillparts": """Create a skill live (4 minutes).
1. New chat. Copy and send:
```
""" + _M["ADM-1"]["skill"] + """
```
2. Scroll through the SKILL.md Claude writes: name, description, steps, rules.
3. Download the ZIP. Open **Customize** › **Skills** › **+** and upload it.
4. New chat. Copy and send:
```
Turn these notes into minutes:

""" + _M["ADM-1"]["source"] + """
```
5. Show that the minutes follow the skill: decisions, actions with owners, 'not agreed' where the notes are silent.""",
 "find": """Add a ready-made skill (2 minutes).
1. Download one: [minutes-to-actions](alshaya-skill-minutes-to-actions.zip) · [tenant-notice](alshaya-skill-tenant-notice.zip) · [variance-explainer](alshaya-skill-variance-explainer.zip)
2. **Customize** › **Skills** › **+** › upload the tenant-notice ZIP.
3. New chat. Copy and send:
```
Use the tenant-notice skill with these facts:

""" + _M["ENG-2"]["source"] + """
```
4. Say: read any skill before you add it. A skill is instructions you are trusting.""",
 "sched": """Set up one task live (3 minutes). If **Scheduled** is not in your sidebar, show this from the help page instead.
1. Click **Scheduled** › **New task** › **Create with Claude**.
2. Copy and send:
```
""" + _L2["WEEKLY"]["BD"] + """
```
3. Check the day, time and time zone (Kuwait, UTC+3), save, then click **Run now**.
4. Open the result and click one source link.""",
}
LAB_LINKS = {sid: f"[Open lab task L2.{sid[2:]} on the projector]({LAB}#t{int(sid[2:])})"
             for sid in ["l21", "l22", "l23", "l24", "l25", "l26", "l27"]}
LAB_LINKS["impl"] = f"[Open the implementation-hour task]({LAB}#t8)"
LAB_LINKS["carry"] = f"[Open L1.8 in the Day 2 lab]({LAB}#t9) · [Open L1.9]({LAB}#t10)"
for _i, _s in enumerate(S):
    if _s[0] in LAB_LINKS:
        S[_i] = _s[:4] + (((_s[4] + "\n\n") if len(_s) > 4 and _s[4] else "") + LAB_LINKS[_s[0]],)

if __name__ == "__main__":
    build(S, "coded-alshaya-day-2-deck.html",
          "Day 2 · Beyond Chat · CODED × Alshaya", "coded-alshaya-day-2.html", "Day 2", demos=DEMOS)
