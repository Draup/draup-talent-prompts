[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Difficulty heatmap: roles by places

> **A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning a multi-site hiring plan or a new centre where several roles must be staffed. Use "Compare hiring difficulty across cities" for one role with pay and pool detail, "Rank open roles by hiring difficulty" for many roles in one site, and "Hardest roles across a company's sites" when the roles should come from one company's own postings. | Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC | Everyone | 2–4 min | Hiring difficulty, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Accountant, Financial Analyst, Payroll Administrator, Accounts Payable Administrator |
| `[Places]` | Manila, Krakow, Mexico City |
| `[Context]` | Optional: shortlisting a site for a 150-person finance centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 roles, e.g. Accountant, Financial Analyst, Payroll Administrator, Accounts Payable Administrator]
- Places: [2–4 cities, or 2–4 countries, e.g. Manila, Krakow, Mexico City]
- Context (optional): [e.g. "shortlisting a site for a 150-person finance centre"]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. Cities and countries go in separate grids: Draup scores cities against cities and countries against countries. Over 4 roles or 4 places: do the first 4 × 4 and offer to continue.
2. For each place, pull Draup's hiring-difficulty score for all the roles in one lookup (one lookup per place). Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band. A role missing from a place's answer is a "–" cell: "No Draup score".
3. For each place, pull the talent pool for all the roles in one lookup (size and 95% range), used to flag low-confidence cells and break ties.
4. Build the grid: rows = roles, columns = places, each cell = score and band letter (L, M, H, VH), e.g. "5.6 H". Add "*" to low-confidence cells.
5. For each role, name the easiest place (within 0.3 points is a tie, broken on the larger pool, editable default). For each place, give the average score across scored roles (say how many) and the count of High or Very High cells.
6. Give the top 2 drivers for the 3 hardest cells; if one driver tops all three, say so once and add the next one.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the easiest place overall and the role that is hard everywhere, and what that means for the site or hiring plan.
- Recommended next step: one action (who, what, by when), e.g. "Shortlist [place] and compare pay for the hardest role there this week", and the grid figure behind it.
- Table "Difficulty heatmap": Role | [Place 1] | [Place 2] | [Place 3] | [Place 4].
- Table "Place summary": Place | Average score (roles scored) | High or Very High cells | Easiest for.
- "Hardest cells": 3 bullets with drivers.
- Gaps: the score is relative, with no time-to-fill or cost data; pay, cost of living and site risk need their own checks.
- Detail: talent pool and growth/yr (projected) per cell; easiest place per role.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy. Leave "–" cells out of averages.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).
- Never average a city grid with a country grid.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a hiring-difficulty heatmap for [Roles] (up to 4) across [Places] (up to 4): Draup's 0–10 score and band per cell, easiest place per role, average per place and the drivers behind the 3 hardest cells.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Compare base pay for these roles across the same places.
```

```text
Why is [hardest role] hard in [place]? Explain each driver with evidence.
```

```text
Add [Another place] and rebuild the grid.
```

```text
Turn the heatmap into a one-slide summary for the site-selection steering group.
```

## Tips for better results

- Keep the grid to roles you will actually hire at volume; one niche role can dominate the averages.
- A role that is hard everywhere is a role problem, not a location problem: test adjacent roles or a training route.
- Read the place summary together with pay and site-risk checks before shortlisting.

## Related prompts

- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
