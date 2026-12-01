[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is our curriculum still current?

> **A module-by-module health check of your learning catalogue: which modules teach skills that job postings are dropping, which stay current, and which rising skills no module covers yet, based on two years of postings for the roles the curriculum serves.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are running the annual review of an academy or learning catalogue and want to know which modules to refresh, retire or add. Use "Learning priorities for a job family" when you have no catalogue yet and want a priority list from scratch, and "Map our skills list to the market" to translate a skills framework into market wording without trends. | L&D & Skills, HR Business Partner | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Audience roles]` | Financial Analyst |
| `[Location]` | United Kingdom |
| `[Modules and the skills each teaches]` | FP&A Foundations: Financial Planning, Variance Analysis; Excel for Finance: Microsoft Excel, VBA; Planning Systems: Oracle Hyperion, Anaplan |
| `[Context]` | Optional: "finance academy, refreshed every April" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my curriculum analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Audience roles: [1–2 roles the curriculum serves, e.g. Financial Analyst]
- Location: [country or city, e.g. United Kingdom; default: global]
- Modules and the skills each teaches: [up to 8 modules per pass, e.g. "FP&A Foundations: Financial Planning, Variance Analysis; Excel for Finance: Microsoft Excel, VBA; Planning Systems: Oracle Hyperion, Anaplan"]
- Context (optional): [e.g. "finance academy, refreshed every April"]

STEPS
1. Resolve the roles and location to Draup's exact names; say which were used.
2. Windows: Recent = the last 12 full months; Previous = the 12 before. Print both.
3. For each audience role and window, pull the top 100 skills in job postings in the location (job boards left out, identical filters). Share = a skill's postings ÷ the sum across that window's top 100. Momentum = Recent share ÷ Previous share.
4. Map every module skill to a Draup skill: match the pulled lists first, then search the misses (at most 6; the rest "not checked yet"), retrying once with Draup's spelling. Mark each Exact, Close or None; behaviours (e.g. "resilience") are "not a posted skill".
5. Classify each mapped skill per role, first match wins (editable defaults):
   a. Not checked: no Draup match, or a behaviour.
   b. Niche: below the top 100 in both windows ("too niche to judge for this role"; never Fading).
   c. Thin: under 30 postings in the Recent window.
   d. Fading: momentum 0.85 or lower, or dropped out of the Recent top 100; if still in the Recent top 10, "core, easing" instead.
   e. Rising: momentum 1.25+, or new to the Recent top 100.
   f. Steady: the rest.
   If the roles disagree, show both.
6. Rate each module from its checked skills (editable defaults), first match wins: Refresh = half or more Fading; Current = at least one Rising and none Fading; Keep = the rest. No checked skills = "not rated".
7. Coverage gaps: Rising skills in either role's Recent top 30 that no module teaches, ranked by Recent share. Merge true duplicates and drop non-skills; list both.

OUTPUT
- Bottom line: 2 sentences: how current the curriculum is and which module to refresh first.
- Recommended next step: one action (who does what, by when) and the momentum figure behind it.
- "Module health": Module | Skills checked | Rising | Fading | Rating. One row per module, Refresh first.
- "Skills no module teaches": Skill | Role | Recent share | Momentum. Up to 8 rows.
- "Retire or shrink": one line per Fading skill with its module and momentum.
- Gaps: postings show employer demand, not course quality; Draup has no completion, rating or price data; check learner feedback.
- Detail: the mapping, both windows' shares, merges and drops.

RULES
- A skill outside a window's top 100 is "below top 100", never zero.
- Foundation tools (spreadsheets, office suites) often fade in share while staying essential: label them "foundation" and never rate a module Refresh on them alone.
- A fading broad label while its tools rise (e.g. "Data Analysis" down, Power BI up) is "renamed, not gone": say so before Retire.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted), never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Audience roles] in [Location], map the skills in each of my [Modules and the skills each teaches] to job postings, last 12 months vs the previous 12, and tell me which modules to refresh, which are current and which rising skills no module teaches.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft a refreshed outline for the top Refresh module, replacing fading skills with the rising ones nearest to them, with the momentum figure behind each change.
```

```text
Run "Learning priorities for a job family" for [Audience roles] and a third role in [Location] to see what a new module should cover.
```

```text
Check the next 8 modules in the catalogue with the same roles and windows.
```

```text
Write a one-page curriculum review for our learning board from these results. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- List the skills a module actually teaches, not its title: a module called "Data for Finance" may be mostly spreadsheet work.
- Pick the role your learners are heading into, not only the one they hold today, if the curriculum is meant to move people.
- A country often gives steadier trends than a city; use a city only when the role has a few thousand postings there.
- Treat "Niche" as a prompt to check with subject experts, not as a reason to cut a module.

## Related prompts

- [Learning priorities for a job family](../../prompts/08-skills-and-roles/learning-priorities.md): A ranked teach-now, teach-next and stop list for up to 3 roles in one job family, backed by two years of skill trends in job postings, each role's automation label, the certifications employers ask for and, if you paste them, your team's own skill counts.
- [Map our skills list to the market](../../prompts/08-skills-and-roles/taxonomy-map.md): Each item in your internal skills framework matched to Draup's market skill name (exact, close, partial or no market equivalent), with postings demand, the skills employers pair it with, and a short list of items to rename or retire.
- [Skills employers want from juniors](../../prompts/12-campus-and-early-careers/entry-skills.md): The skills that junior postings for a role ask for compared with experienced postings, as shares of postings, so you can see which skills a graduate programme must teach and which come later.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
