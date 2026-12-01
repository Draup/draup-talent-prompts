[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Monthly scorecard for my critical roles

> **One monthly page for up to 4 critical roles in one market: posting momentum against a year ago, hiring difficulty, your pay against the median, who is hiring now and an Act now / Watch / Hold priority for each role.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| In the first week of each month, before the TA leadership or req-review meeting, when you need one view of where recruiter time and agency budget should move. Use "What changed this month for my role" for a deeper monthly brief on one role with news, "Triage my stalled reqs" when specific reqs are already stuck, "Demand grid for my roles and cities" when the same roles sit in several cities, and "Quarterly TA review with market context" at quarter end to set your own results against the market. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 4–6 min | Hiring demand, Hiring difficulty, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | Charlotte, North Carolina |
| `[Critical roles]` | Registered Nurse ×60, Respiratory Therapist ×8, Pharmacist ×3 |
| `[Our pay]` | Optional: Registered Nurse USD 82,000 |
| `[Context]` | Optional: respiratory reqs average 70 days open |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-acquisition operations analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one metro or country, e.g. Charlotte, North Carolina]
- Critical roles: [up to 4, with open reqs, e.g. Registered Nurse ×60, Respiratory Therapist ×8, Pharmacist ×3]
- Our pay (optional): [annual base per role, e.g. "Registered Nurse USD 82,000"]
- Context (optional): [e.g. "respiratory reqs average 70 days open"]

STEPS
1. Resolve the place. Over 4 roles, take the 4 with most open reqs; offer to continue. Run step 3 first to check roles: a role missing from its results wasn't recognised; look up only that role's closest Draup name, say which, and use it everywhere.
2. Monthly postings per role, 24 latest complete months, re-sorted by month. Momentum = last 3 months vs the same 3 a year earlier (%), both shown; add last 12 months vs the 12 before as context only.
3. Hiring difficulty, all roles in one pull, 0–10 (×10 if given 0–1), with band and top driver.
4. Base pay, all roles in one pull: median, 10th–90th, confidence, salaries behind it; Our pay as % of median.
5. Top 15 posting companies per role, latest 3 complete months, job portals excluded. Merge one group's sites, entities and brands (e.g. a health system's hospitals; ask if a name could be another organisation; mark generic names such as a place "unverified"). Staffing firms (travel too) get their own line; mark consulting or engineering firms hiring for client projects "(consulting)".

OUTPUT
- Bottom line: 2 sentences: which roles need action this month, and what it means for recruiter time and agency spend.
- Recommended next step: one action, owner, date and the number behind it.
- Table "Scorecard": Role (open reqs) | Momentum and status | Difficulty (0–10, band) | Our pay vs median | Priority. Act now first.
- Table "Who is hiring now": Role | Top 3 in-house hirers (postings, last 3 months) | Staffing share, top 15.
- What changed: up to 3 bullets (e.g. a new top-3 hirer, a status change).
- Gaps: postings, not hires; monthly counts include job-board reposts, the hirer list doesn't; no time-to-fill, vacancy or agency-spend data in Draup: add your days open per row.
- Detail: monthly counts, pay ranges, salaries.

RULES
- Status (first match wins; editable defaults): Not rated = under 100 postings in the last 12 months; Heating = momentum +10% or more; Cooling = −10% or less; else Steady.
- Priority (first match wins; editable defaults): Act now = High or Very High difficulty AND (Heating OR our pay under 95% of median); Watch = any one of those three; Hold = the rest. A missing score or pay makes that test "unknown", never passed; a Not rated role is at most Watch.
- Pay on under 30 salaries, Low confidence or a 10th or median matching the 90th is indicative and can't set a priority.
- Difficulty within 0.3 is a tie: don't call one role "the hardest".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data and say which name was used; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, and if still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services, engineering and consulting employers from companies hiring for themselves.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its top drivers, one location at a time.
- Pay is annual base pay in local currency (with USD at Draup's exchange rate), 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Monthly scorecard for [Critical roles] in [Place]: last 3 months' postings vs a year earlier, hiring difficulty, [Our pay] vs median, top 3 in-house hirers, staffing share, and an Act now / Watch / Hold priority per role.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Act now role, explain each hiring-difficulty driver and give one lever per driver.
```

```text
Show the full ranked list of employers posting for the top Act now role over the last 3 months, with staffing firms on their own line.
```

```text
Turn this scorecard into a 5-bullet update for our CHRO and hiring leaders, keeping every number's window and unit.
```

```text
Add two more critical roles and rerun the scorecard in the same layout.
```

```text
For any role where our pay is under the median, recommend an offer range at our pay policy.
```

## Tips for better results

- Save the first month's output and paste it in next month: the 'What changed' bullets are often the most useful part of the meeting.
- Put your own days-open and offer-decline numbers beside each row; a Heating role with rising days open usually needs a pay or spec decision, not more sourcing.
- If a big local employer appears under several hospital or legal-entity names, tell the assistant which names belong together once and it will merge them for the rest of the chat.

## Related prompts

- [Demand grid for my roles and cities](../../prompts/06-hiring-demand/role-city-grid.md): One grid of up to 4 roles × 3 cities with 12-month postings, growth on last year, 6-month momentum and a Heating / Cooling / Turning / Flat status in every cell, plus each role's strongest city and each city's fastest-moving role.
- [Compare demand across several roles](../../prompts/06-hiring-demand/compare-roles.md): Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.
- [What changed this month for my role](../../prompts/15-talent-signals/role-market-monthly.md): A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.
- [Triage my stalled reqs](../../prompts/02-hiring-difficulty/triage-stalled-reqs.md): Up to four stalled reqs across up to three places, each classed as pay-blocked, spec-blocked, market-hard or likely process, ranked by how fast one change would unblock it, with an owner and a check-back date for each.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
