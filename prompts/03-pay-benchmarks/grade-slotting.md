[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Slot roles into our grade structure

> **Each benchmark role placed in the grade whose midpoint is closest to Draup's market median in one place, with borderline and wide-market roles flagged, a fit, possible-move or regrade-review verdict against today's grade, and any roles whose market order contradicts your grade order.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are regrading after a job-architecture change, adding new roles to an existing grade structure, or checking that the grade order still matches the market before the pay cycle. Use "Draft pay ranges for a job family" to build new ranges rather than place roles into existing ones, and "Audit our pay ranges against market" to test whether each grade's range itself is positioned right. | Total Rewards & Compensation, HR Business Partner | In-house HR & TA | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | United Kingdom |
| `[Grades]` | G1 GBP 22,000; G2 GBP 27,000; G3 GBP 33,000; G4 GBP 40,000; G5 GBP 48,000; G6 GBP 58,000 |
| `[Roles]` | Shop Assistant (G1), Store Manager (G4), Buyer (G4), Category Manager (G5) |
| `[Levels]` | Optional: Category Manager = 6–10 years |
| `[Context]` | Optional: Contoso Retail, regrading before April |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reward analyst slotting roles into our grades. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one country or city, e.g. United Kingdom]
- Grades: [grade midpoints in local currency, lowest first, e.g. "G1 GBP 22,000; G2 GBP 27,000; G3 GBP 33,000; G4 GBP 40,000; G5 GBP 48,000; G6 GBP 58,000"]
- Roles: [up to 10 benchmark roles, with today's grade if known, e.g. "Shop Assistant (G1), Store Manager (G4), Buyer (G4), Category Manager (G5)"]
- Levels (optional): [years a role is pitched at, e.g. "Category Manager = 6–10 years"; default: all-experience median]
- Context (optional): [e.g. "Contoso Retail, regrading before April"]

STEPS
1. Resolve roles and place to Draup's exact names. In-house titles may not be Draup roles: use the nearest and say so.
2. One pay lookup for all Roles: median, 10th, 90th, confidence, salaries, exchange rate. No city figure: use the country, labelled so.
3. Levels given: one lookup per distinct band for the modelled median. Within 1% of the 10th, or below the all-experience median for a band starting at 5+ years = "odd curve": use the all-experience median.
4. Data check, first match wins: no figure = "Not in Draup"; Low confidence, 10th equal to 90th, or under 30 salaries = "directional"; otherwise usable.
5. Market grade = the grade midpoint closest to the reference median in % terms. Next grade within 3 points of the same distance (editable default) = "borderline": name both. Over 10% beyond the top or bottom midpoint (editable default) = "off scale".
6. Four or more grade midpoints (editable default) between Draup's 10th and 90th = "wide market: grade depends on level".
7. Verdict against today's grade, first match wins: no current grade = "Place in [grade]"; directional = "Check before moving"; two or more grades away = "Regrade review"; one grade away and not borderline = "Possible move"; otherwise "Grade fits".
8. Order break: a role in a higher grade whose median is 5%+ below a lower-graded role (editable default).

OUTPUT
- Bottom line: 2 sentences: how many roles fit their grade; which is furthest out.
- Recommended next step: one action, owner and date (e.g. "reward lead takes regrade reviews to the job-evaluation panel"), and the median behind it.
- "Grade placement" table: Role | Draup median (local) | Market grade | Current grade | Verdict. Regrade review first; up to 10 rows.
- Watch-outs: up to 4 bullets: order breaks (both roles, % gap), wide-market and off-scale roles, titles that may not match your job.
- Gaps: Draup prices market roles, not job-evaluation points or scope; check job content and internal relativities first.
- Detail: 10th–90th, confidence, salaries, USD, level median, % distance to neighbouring grades.

RULES
- Place roles on Draup's median only, never on the 10th or 90th.
- Directional roles never drive a regrade verdict or the bottom line.
- One place per run; never mix currencies.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit on every number (e.g. "median annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only. Low confidence or a 10th equal to the 90th = placeholder: say so, list it last, never rank on it.
- Experience-band pay is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Place [Roles] into our grades [Grades] in [Place] using Draup's median base pay: nearest grade midpoint, borderline and wide-market flags, verdict against today's grade, and roles whose market order breaks our grade order. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with Levels for the roles flagged wide market and show which placements change.
```

```text
For the roles marked Regrade review, run "Audit our pay ranges against market" on their current ranges.
```

```text
Repeat the same placement for [second country] using our local grade midpoints.
```

```text
For any role whose Draup title may not match our job, run "Find Draup's role for our job title" before I move it.
```

```text
Draft a one-page note for the job-evaluation panel on the regrade reviews, with the market evidence per role.
```

## Tips for better results

- Give today's grade for each role: the verdict and the order check are where the useful conversation starts.
- Roles flagged wide market often hide two jobs under one title; splitting them by level usually settles the grade.
- Market pricing is one input to grading: job content and internal relativities often matter as much, so treat a regrade review as a question, not an answer.

## Related prompts

- [Draft pay ranges for a job family](../../prompts/03-pay-benchmarks/range-grid.md): A draft salary-range grid (minimum, midpoint, maximum) for up to 4 roles × 3 experience levels in up to 2 places, built from Draup's experience-level medians, with floored or flat levels flagged, policy steps labelled and the range spread stated.
- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Turn our job levels into experience bands](../../prompts/00-start-here/job-levels.md): Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.
- [Career ladder for a job family](../../prompts/08-skills-and-roles/career-ladder.md): A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
