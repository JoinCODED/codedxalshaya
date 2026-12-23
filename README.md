# CODED × Alshaya · AI in Workflow for Professionals

Workshop site for **Alshaya Property Development Co.** and **Al-Injaz Contracting Company**.

| | |
|---|---|
| **Cohort** | 4 |
| **Dates** | Tuesday 22 – Thursday 24 December 2026 |
| **Timing** | 1:00 – 5:00 PM Kuwait time, daily · 12 hours total |
| **Location** | CODED Campus, Kuwait |
| **Instructor** | Ali Taqi (1:00 – 4:00 PM) |
| **Implementation hour** | Ahmad Maher (4:00 – 5:00 PM, hands-on, every day) |
| **Trainees** | 12, mixed departments (HR, Finance, BD, engineering, admin) · 6 pairs on Day 3 |
| **Tool** | Claude. Every trainee has an account with file creation on and **no** email or Office connectors |
| **Prompt framework** | Microsoft's Goal · Context · Source · Expectations ([source](https://support.microsoft.com/topic/f6c3b467-f07c-4db1-ae54-ffac96184dd5)) |
| **Level** | Beginner-friendly · no coding |

The message of the course: **AI can take over the manual parts of your job.** Claude is the tool we practice in,
not the point of the course; everything taught transfers to other AI tools. Everything productive comes from
what trainees upload or paste, not from connectors.

## The three days

| Day | Theme | 1:00 – 4:00 PM (Ali) | 4:00 – 5:00 PM (Ahmad) |
|---|---|---|---|
| 1 · Tue 22 Dec | Chat | Roadmap, MAP pre-test, web search, robot-cat describe-and-draw, Goal/Context/Source/Expectations, uploads (PDF, Excel, screenshot), Artifacts and files (calculator, dashboard, .pptx, .docx) | 3 manual tasks → one framework prompt → one file or Artifact |
| 2 · Wed 23 Dec | Beyond chat | Dictation vs voice, connectors (demo only), memory and preferences, Projects, skills, finding skills, scheduled tasks, one task start to finish | Own department Project with one skill |
| 3 · Thu 24 Dec | Capstone | MAP post-test, planning in 6 pairs (S1–S7 or own workflow), build five deliverables, presentations (~8 min per pair) | 30-day plan, feedback survey, close |

If Day 1 runs long, tasks **L1.8** (slide deck) and **L1.9** (Word document) are optional on Day 2: lab tasks 9 and 10 hold
finished files to download, so nobody has to make them before carrying on. No Day 2 task needs them.
Both slides carry a "Can move to Day 2" tag, and the Day 2 deck has a "Carried over from Day 1" slide.

## Deploying

Static site, no build step on the server. Everything served from `site/`.

`vercel.json` sets `outputDirectory: site` and `cleanUrls: true`, so pages resolve at
`/coded-alshaya-day-1` as well as `/coded-alshaya-day-1.html`.

If Vercel asks during import: **Framework preset** = Other, **Output Directory** = `site`,
**Build Command** = none.

Preview locally: `python3 -m http.server 8777 --directory site`, then open http://localhost:8777.

## What's in `site/`

| File | What it is |
|---|---|
| `index.html` | Landing page: hero and the three programme cards |
| `coded-alshaya-day-1.html` | Day 1 plan: brief, run of show, implementation hour, resources |
| `coded-alshaya-day-1-deck.html` | Day 1 deck · 33 slides |
| `coded-alshaya-day-1-lab.html` | Day 1 trainee lab · 10 tasks (L1.1 – L1.9 + implementation hour) |
| `alshaya-quarterly-operations-report.pdf` | Day 1 L1.3 document · 5 pages, sample data, 5 planted faults |
| `alshaya-payment-certificate.png` | Day 1 L1.5 screenshot · fictional payment certificate, 1 planted fault |
| `microsoft-prompt-framework.png` | Microsoft's prompt framework image (credited on the slide; embedded in the deck as a data URI) |
| `coded-alshaya-day-2.html` | Day 2 plan |
| `coded-alshaya-day-2-deck.html` | Day 2 deck · 32 slides |
| `coded-alshaya-day-2-lab.html` | Day 2 trainee lab · 10 tasks (L2.1 – L2.7, implementation hour, then L1.8 and L1.9 as optional carry-overs) |
| `alshaya-skill-*.zip` | Day 2 L2.5 · three ready-made skills (minutes-to-actions, tenant-notice, variance-explainer) |
| `alshaya-quarterly-report-deck.pptx`, `alshaya-word-example-*.docx` | Finished results of L1.8 and L1.9 (one Word file per role), offered in Day 2 lab tasks 9 and 10 |
| `alshaya-day-2-dataset.xlsx` | Workbook used on Day 1 (L1.4, L1.7) and Day 2 (Projects) · 6 sheets, sample data |
| `coded-alshaya-day-3.html` | Day 3 plan: MAP post-test, capstone, presentations |
| `coded-alshaya-day-3-deck.html` | Day 3 deck · 21 slides |
| `coded-alshaya-day-3-lab.html` | Day 3 capstone lab · 8 tasks (C3.1 – C3.7 + implementation hour) |
| `alshaya-capstone-s1.xlsx` … `s7.xlsx` | Day 3 scenario workbooks · one self-contained file per pair |

| `*-ar.*` | The Arabic version of each page and sample file above, e.g. `coded-alshaya-day-1-lab-ar.html` (see "Arabic version") |

Every page is a single self-contained HTML file: CSS and JS inline, logo and images as data URIs,
fonts from Google. No bundler, no dependencies. Every page carries `noindex`.

Decks: arrow keys or a presenter remote to move, **T** starts the exercise timer at the task's length,
**N** (or the faint notebook icon top right) opens the notes drawer, **?** lists all controls. `#s12` in the URL opens slide 12.
Notes are instructor checklists (bullets of at most 7 words, enforced by the build) in the `NOTES` and `DEMOS` dicts; many slides carry a
**Live demo** with steps, tap-to-copy prompts and sample-file downloads, and every exercise slide links to its lab task.
Labs: `#t3` in the URL opens task 3; each exercise slide links straight to its lab task.

## Arabic version

Every page has a language button. It opens the same page in the other language, on the same slide or lab task.
`/ar` opens the Arabic home page. The Arabic pages are right to left and link to Arabic sample files (workbooks,
report PDF, certificate, framework image, skill ZIPs). Portal links are the same in both languages.

`build/build-arabic.py` writes all of it from the finished English pages, so **run it last, after any English change**.
It stops with a list of any English text that has no Arabic yet; add the Arabic and run it again.

| File in `build/arabic/` | Holds |
|---|---|
| `strings.json` | English to Arabic text for every page, slide, note and lab task. Keep the `<1>` tags |
| `workbooks.json`, `skills.json` | Sheet names and cells; the three skills |
| `report.html`, `certificate.html`, `framework.html` | Sources of the Arabic PDF and the two images |
| `ui.py` | Button labels, option labels, page titles, answers accepted in Arabic |

```bash
python3 build/build-arabic.py           # pages, workbooks, skills (needs openpyxl)
python3 build/build-arabic.py --media   # also the PDF and the two images (needs google-chrome and internet)
```

## How tasks are written

Every lab task is a **guided flow**: numbered steps, one action each, with the control for that action inside the
step (Open Claude button, role or scenario chips, tap-to-copy box, download, quick check with instant feedback, or an
answer field checked on the spot). Steps after a choice stay locked until the trainee chooses; then only the content
for their role, scenario or task appears. A choice carries over within the day (role in L1.1 is preselected in L1.2;
the scenario in C3.1 carries through C3.6). Answer checks store a hash, not the answer, so the page source does not
give answers away.

Two rules the build enforces: trainees are never sent somewhere else to fetch an input, and never asked to invent
content. The implementation hours use a **task menu** of 10 common manual tasks (`build/task_menu.py`), each with
fictional sample material, a framework prompt, Project instructions and a skill prompt. `lab_kit.py` fails the build
if a step has no instruction, a per-option value is missing, or a `[placeholder]` is left in a prompt.

## Sample data

All figures across the PDF, the screenshot and the workbooks describe one **fictional** three-property
portfolio, and they reconcile with each other by design. Nothing here is an Alshaya or Al-Injaz record.

The quarterly report contains **five deliberate factual faults** (Day 1 L1.3), the payment certificate
contains **one arithmetic fault** (Day 1 L1.5), and each Day 3 scenario workbook carries **one planted
inconsistency**, catchable inside the pair's own file. They are documented in `instructor/`
(`coded-alshaya-day-1-answer-key.html` and `coded-alshaya-capstone-data-key.html`), kept **outside `site/`**
on purpose so they never deploy. Open them locally for the debriefs.

## MAP test

`instructor/coded-alshaya-map-test-key.html` is the answer key for the pre/post knowledge test:
30 questions (10 true/false, 11 multiple choice, 9 scenarios), 30 minutes, sat twice: Day 1 before
teaching starts, and Day 3 at 1:00 PM before the capstone.
The test itself lives in the CODED portal as two published surveys. The day pages and decks link to them:

| Survey | Linked from | Link used on the pages |
|---|---|---|
| MAP pre · Day 1, before class | `coded-alshaya-day-1.html`, Day 1 deck | `platform.joincoded.com/sv/alshaya-map-test-ai-in-workflow-pre-cohort-4` |
| MAP post · Day 3, 1:00 PM | `coded-alshaya-day-3.html`, Day 3 deck | `platform.joincoded.com/sv/alshaya-map-test-ai-in-workflow-post-cohort-4` |
| Workshop feedback · Day 3, implementation hour | `coded-alshaya-day-3.html`, Day 3 deck and lab | `platform.joincoded.com/sv/alshaya-ai-in-workflow-final-survey-cohort-4` |

The questions live in `build/map_questions.py` (the key is generated from it by `build/build-map-key.py`).
The feedback survey is a separate 18-question satisfaction form (6-point scale, Ali Taqi and Ahmad Maher sections).
All three are cohort 4 copies (ALSHA-Dec/Dec-26), published and shared with ahmadmaher@, moudhi@ and yousif.d@joincoded.com.

The key stays outside `site/` with the other instructor material, so it never deploys.

## Rebuilding

The generators in `build/` produce the decks, labs, day pages and sample files. Decks and labs share
`build/deck_kit.py` and `build/lab_kit.py`; each `build-day-N-*.py` holds only that day's content.

The kits read the reference deck and the CODED logo from the **coded-workshop-builder** plugin
(`references/workshop-builder-templates/`). By default they look in
`~/.claude/plugins/cache/coded-local/coded-workshop-builder/0.4.0/...`; set `CODED_WB_TEMPLATES` to point
somewhere else.

```bash
cd build
python3 build-day-1-deck.py
python3 build-day-1-lab.py
python3 build-day-2-deck.py
python3 build-day-2-lab.py
python3 build-day-3-deck.py
python3 build-day-3-lab.py
python3 build-day-pages.py          # run after the decks and labs: it reads their slide and task counts
python3 build-payment-certificate.py # needs google-chrome (or CHROME=/path)
python3 build-skills.py              # the three L2.5 skill ZIPs (text in skills_data.py)
python3 build-carryover-files.py     # finished L1.8 / L1.9 files, English and Arabic (python-docx, python-pptx)
python3 build-map-key.py             # instructor MAP key from map_questions.py (never into site/)
# lab content lives in build-day-N-lab.py, task_menu.py and capstone_data.py
# unchanged since cohort 3, only if the data must change:
python3 build-day-2-dataset.py      # needs openpyxl
python3 build-ops-report.py         # needs reportlab
python3 build-capstone-data.py      # needs openpyxl; reads the Day 2 dataset
```

`index.html` has no generator; edit it directly. Then run `python3 build/build-arabic.py`: it puts the language button
back on rebuilt English pages and rewrites the Arabic ones.
