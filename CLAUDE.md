# CLAUDE.md · CODED × Alshaya, AI in Workflow for Professionals

Read this first. It records the brief, the rules the client owner (Ali Taqi) set while building cohort 4, how the
site is built, and what is still open. README.md has the deploy steps and the file table.

## The workshop (cohort 4)

- Client: Alshaya Property Development Co. and Al-Injaz Contracting Company.
- Tue 22 to Thu 24 Dec 2026, 1:00 to 5:00 PM Kuwait time, CODED Campus. 12 beginner trainees from HR, Finance, BD,
  engineering and admin. No coding.
- Ali Taqi teaches 1:00 to 4:00 PM. **Ahmad Maher** leads a hands-on implementation hour 4:00 to 5:00 PM every day.
- Trainees have Claude accounts, **no email or Office connectors**, file creation **on**.
- The message: **AI can take over the manual parts of your job.** Claude is the tool we practice in, not the point;
  everything taught must transfer to other AI tools. Never frame the course as "Claude can…".
- Prompt framework: Microsoft's **Goal, Context, Source, Expectations** (image `site/microsoft-prompt-framework.png`,
  credited to Microsoft, "Get started writing prompts in Microsoft Copilot",
  https://support.microsoft.com/topic/f6c3b467-f07c-4db1-ae54-ffac96184dd5). With no connectors, Source = the files
  and text you give Claude. CTFT is gone; do not bring it back. Gamma and the prompt-library session are gone
  (Projects and skills replace them).
- Days: Day 1 Chat · Day 2 Beyond chat · Day 3 Capstone (6 pairs, scenarios S1 to S7 or "Own" = their menu task).
  Run of show lives in `build/build-day-pages.py`; L1.8 and L1.9 may move to Day 2 (tagged on the slides, copied into
  the Day 2 lab as tasks 9 and 10).

## Rules Ali set (apply to everything, and to future workshops)

1. **Self-contained tasks.** Never send a trainee elsewhere to fetch something that could be in the task (another
   sheet, task, day, website, "the template"). Text goes in a tap-to-copy box, files download inside the step. The only
   reason to leave the lab tab is to use Claude.
2. **Never ask trainees to invent anything**: requirements, examples, scenarios, sample data, test cases, answers to
   Claude's questions, "a task from your own week". Give ready options: role tabs, the task menu, fact blocks.
3. **Guided flow, one action per step.** Every lab task is numbered steps, each with its control inside it: step 1
   opens Claude; choosing a role/scenario is a step whose chips unlock the following steps; only the chosen option's
   copy box then appears; quick checks give instant feedback; single right answers are checked on the spot (hashed,
   so the page source does not reveal them). No info blocks the trainee must interpret, no mixed formats.
4. **Speaker notes are instructor checklists**: bullets of at most 7 words, ticked off in the N drawer. Not a script.
   Where a slide suits it, a "Live demo" section: short bullet steps, prompts as copy blocks, sample files as downloads.
   Slides with notes show a faint notebook icon top right. The build enforces the 7-word limit.
5. **Readable from 10 to 15 m.** Slide type scales with the projector (body about 2vw, headings about 4.5vw). Keep
   slides light; detail goes in notes. Check fit at 1440×810 and 1920×1080 (`qa/fit.cjs`).
6. **Web search has no switch.** Claude decides when to search. Teach how to tell (searching step, source links) and
   how to steer in words. Never write "turn web search on/off".
7. **Professional only.** Property, contracting, HR, finance, operations. No games or toy examples (the robot-cat
   describe-and-draw is the one kept exercise, as the lead-in to the framework).
8. **Plain English for Gulf ESL readers, no em dashes** in anything a trainee or the room sees. American spelling in
   new copy (British spelling inside the kept data files is fine; Ali does not mind).
9. **Fictional data only**, with placeholders like `[PROPERTY A]`, `[TENANT A]`, `[CONTRACTOR B]`. Never a real
   client name on sample data. Answer keys stay in `instructor/`, which never deploys.
10. **Workflow:** plan first; finish content before MAP questions; show Ali the site locally
    (`python3 -m http.server 8777 --directory site`) before any push; check every change in a browser.

## How it is built

Everything in `site/` is generated except `index.html` (edit by hand) and the sample data files.

| File | Holds |
|---|---|
| `build/deck_kit.py` | Deck shell (CSS from the coded-workshop-builder plugin's reference deck), slide helpers, room-scale type, notes drawer, markdown for notes, `check_notes` (7-word rule) |
| `build/build-day-N-deck.py` | That day's slides, then `NOTES` (checklists), `DEMOS` (live demos), `LAB_LINKS` |
| `build/lab_kit.py` | Guided-flow lab runner and helpers: `OPEN`, `CHOOSE`, `CHECK`, `ANSWER`, `BUILDER`; `_check` fails on steps with no instruction, missing per-option values or `[placeholders]` |
| `build/build-day-N-lab.py` | That day's tasks as flows. Day 2 copies L1.8/L1.9 from Day 1 at build time |
| `build/task_menu.py` | 10 manual tasks (2 per department) with sample source, framework prompt, Project instructions, skill prompt. Drives all implementation hours and the Day 3 Own option |
| `build/capstone_data.py` | S1 to S7 scenario text, per-scenario initiative/audience/charts, capstone Project instructions |
| `build/skills_data.py` + `build-skills.py` | The three L2.5 skill ZIPs |
| `build/build-day-pages.py` + `templates/day-page-shell.html` | Day pages; reads slide and task counts from the built decks and labs |
| `build/build-carryover-files.py` | Finished L1.8 deck and L1.9 Word files (both languages) for Day 2 lab tasks 9 and 10. The deck leaves out the report figures with planted faults |
| `build/build-payment-certificate.py` | L1.5 screenshot (one planted fault: line 4; correct net KWD 11,264.000) |
| `build/build-day-2-dataset.py`, `build-ops-report.py`, `build-capstone-data.py` | Data files (seeded, deterministic). Need openpyxl / reportlab |

| `build/build-arabic.py` + `build/arabic/` | Arabic version of everything (`site/*-ar.*`) and the language button on every page |

**Arabic:** run `python3 build/build-arabic.py` last after any English change; without it a rebuilt English page loses its
language button and the Arabic goes stale. It fails on untranslated text, notes over 7 words and em dashes. Never edit
`site/*-ar.*` by hand. If the report, certificate or framework image changes, edit its HTML in `build/arabic/` and add
`--media`. Lab option IDs stay English inside the Arabic labs so progress carries across languages; labels are in `ui.py`.
Claude's own button names stay in English. Data values are identical in both languages, so the answer checks are shared.

The kits read the plugin templates from `~/.claude/plugins/cache/coded-local/coded-workshop-builder/0.4.0/...`;
set `CODED_WB_TEMPLATES` to override. Rebuild order and commands: README.md, "Rebuilding".

Conventions inside the content:
- Slide `Lx.y` = lab task `#ty`; every exercise slide's notes link to its lab task.
- A choice in a lab (role, scenario, task) is remembered for the whole day.
- Answer-check values come from the real files: rent roll KWD 4,550,000; earliest handover 14 July; certificate
  line 4, net KWD 11,264; dataset: Finance net overspend 6,250, high-priority open tickets 7, rent lost at
  [PROPERTY A] Jan to Jun 17,964, lowest survey question Growth Opportunities, open tickets 40; calculator tests
  2,160 and 28,000. If a data file changes, recompute these.
- The Apr to Jun 2026 budget is **Q2** everywhere (report, dataset, S2). The dataset README explains why the report's
  property-level and year-to-date cost lines differ from the portfolio quarter.

## QA before showing or pushing

```bash
python3 -m http.server 8777 --directory site &      # then, with Playwright installed:
node qa/pages.cjs   # every page loads with no JS errors; deck timer and notes work
node qa/sweep.cjs   # every lab task under every option: nothing locked, empty, null or unfilled
node qa/arabic.cjs  # Arabic pages: leftover English, links, answer checks, language button
node qa/fit.cjs     # every slide fits above the nav bar at 1440x810 and 1920x1080
grep -ri ctft site build --exclude=map_questions.py   # expect nothing
```
Set `CHROME=/path/to/chrome` and `NODE_PATH` to your Playwright install if needed. Known fit flags that are fine:
the cover's "press → to begin" hint and slide 3's hidden "Clear all" button. Also look at screenshots yourself, and
use an independent reviewer agent for content against the rules above; self-review missed things every round.

## Claude product facts (checked against support.claude.com, Dec 2026)

- File creation: Settings › Capabilities, "Code execution and file creation". XLSX upload needs it on.
- Dictation is a Claude **mobile app** feature; on laptops use Win + H (Windows) or Fn twice (Mac). Voice mode is
  beta on mobile, desktop and web.
- Profile preferences: Settings › Profile. Memory: Settings › Memory (newer layout: Settings › Your Claude).
- Projects: left sidebar; project files up to 30 MB each.
- Skills: a folder with SKILL.md, uploaded as a ZIP at Customize › Skills; needs code execution on; on Team and
  Enterprise an owner controls skills. Descriptions max 200 characters.
- Scheduled tasks: "Scheduled" in the sidebar, New task › Create with Claude. Pro and Max, or admin-enabled.
- Connectors: Gmail, Google Calendar, Microsoft 365 (Outlook, SharePoint, OneDrive, Teams); on Team/Enterprise an
  owner enables each; Microsoft 365 also needs Entra admin consent.
Recheck these before each cohort; the UI changes often.

## Open items

- Portal (cohort 4, ALSHA-Dec/Dec-26, folder "Alshaya Surveys", all published, all shared with ahmadmaher@,
  moudhi@ and yousif.d@joincoded.com):
  - PRE `0ee4fe82-9e2a-440a-9a55-9100afb81aa6` · platform.joincoded.com/sv/alshaya-map-test-ai-in-workflow-pre-cohort-4
  - POST `e740f0ca-2e66-431b-bc12-4c354206cb8a` · …/alshaya-map-test-ai-in-workflow-post-cohort-4 (copy of PRE)
  - Final `84a9a437-f55a-41af-a4ab-ece04c3e616a` · …/alshaya-ai-in-workflow-final-survey-cohort-4 (cohort 3 items,
    3 replaced: search/sources, Goal/Context/Source/Expectations, Project + skill; plus an Ahmad Maher section)
- MAP questions live in `build/map_questions.py` (single source: portal payload, key line, instructor key via
  `build/build-map-key.py`). If a question changes, update the portal PRE and POST with the same text, then rerun
  the key. 14 questions changed from cohort 3; the key lists old vs new.
- The portal tools cannot set the intro and closing screens: all three still show the default "Welcome / We'd love
  to hear from you" intro. Set them in the portal editor if wanted.
- Check by hand in a trainee account before Day 1: Artifacts and file creation on; a this-week question returns
  sources; Profile and Memory visible; skill upload allowed; Scheduled in the sidebar; voice mode works.
- The notes drawer shows on the projected screen when open; open it only when needed if presenting from one screen.
