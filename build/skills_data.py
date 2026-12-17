# -*- coding: utf-8 -*-
"""Text of the three Day 2 sample skills (used by build-skills.py and build-day-2-lab.py)."""

SKILLS = {
"minutes-to-actions": ("Turns raw meeting notes into decisions, an action table with owners and due dates, open questions, "
                       "and a short follow-up email.", """
# Minutes to actions

Use this skill when the user pastes meeting notes and wants minutes, actions or a follow-up email.

## Steps
1. Read the notes. List who attended if the notes say so.
2. Make a table of **decisions**: what was agreed, in one line each.
3. Make a table of **actions**: action, owner, due date. If the notes do not name an owner or a date,
   write "not agreed". Never invent an owner or a date.
4. List **open questions**: anything discussed but not decided.
5. Draft a follow-up email under 120 words that thanks attendees, lists the actions, and asks owners to
   confirm any "not agreed" items.

## Rules
- Use only what is in the notes.
- Plain English, short lines.
- End with "Please check: " and list any action with no owner or date.
"""),
"tenant-notice": ("Writes a clear tenant notice for planned works or closures: what, when, impact, who to call. "
                  "English then Arabic, under 120 words each.", """
# Tenant notice

Use this skill when the user gives facts about planned works, a closure or a change that tenants or visitors
must know about.

## Steps
1. Find the four facts: **what** is happening, **when** (dates and times), the **impact** on tenants, and
   **who to call**. If one is missing, say so at the top and leave a [blank] for it.
2. Write a short title that says what is happening.
3. Write the notice in English: under 120 words, short sentences, calm and specific.
4. Write the same notice in Arabic.
5. Offer it as a downloadable .docx file, A4 portrait, English first.

## Rules
- Never promise an end time or a result that is not in the facts.
- No jargon. No blame.
"""),
"variance-explainer": ("Explains a budget against actual table: variance in KWD and %, ranked, top three explained in plain "
                       "English, unknown causes marked 'to confirm'.", """
# Variance explainer

Use this skill when the user pastes a budget against actual table and wants the variances explained.

## Steps
1. Recalculate each variance: actual minus budget, in KWD with 3 decimals, and as a % of budget.
2. Rank the lines from largest overspend to largest underspend.
3. Show a table: line, budget, actual, variance KWD, variance %.
4. Explain the three largest variances in one plain-English bullet each. If the data does not show the cause,
   write "cause to confirm".
5. Give the net total variance.

## Rules
- Show your working for every number.
- Never invent a cause.
- End with "Numbers to check before sending".
"""),
}


def skill_md(name):
    desc, body = SKILLS[name]
    return f"---\nname: {name}\ndescription: {desc}\n---\n{body}"
