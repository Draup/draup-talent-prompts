[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is demand rising or falling?

> **A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before committing headcount, changing a sourcing plan or briefing leaders on market momentum. Use "Demand for one role, city by city" to compare momentum across locations, "Compare demand across several roles" for up to 4 roles side by side, and "Hiring demand snapshot for one role" for the full picture in one go. | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role or skill]` | Cyber Security Analyst |
| `[Market]` | United Kingdom |
| `[Compare with]` | Optional: Cloud Security Engineer |
| `[Context]` | Optional: we plan to add 10 analysts to our security operations centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my labour-market trend analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role or skill: [one role or skill, e.g. Cyber Security Analyst]
- Market: [one city, metro or country, e.g. United Kingdom]
- Compare with (optional): [a second role or skill, e.g. Cloud Security Engineer]
- Context (optional): [e.g. "adding 10 analysts to our security operations centre"]

STEPS
1. Resolve each role or skill to Draup's exact name (say whether it is a role or a skill) and [Market] to Draup's exact location (a metro, or a full country name such as "United States of America"). Say which names you used.
2. Pull monthly postings for the 24 most recent complete months and re-sort them by date before any maths.
3. Compute: last-12-month and previous-12-month totals; growth %; the latest 3 and latest 6 months vs the same months a year earlier; the busiest and quietest month in each year.
4. Drivers: pull the industry breakdown for each of the two 12-month windows with job portals excluded. Sum each window (unassigned row included) to cross-check step 3; flag a gap over 5% (editable default). Then find the industries with the biggest rise and fall.
5. If I gave a second role or skill, repeat steps 2–4 for it.
6. Verdict (editable defaults; check in this order, first match wins): No base = under 30 postings in the previous 12 months; Cooling = 12-month growth 0% or higher but the latest quarter down more than 10% on a year earlier; Recovering = 12-month growth below 0% but the latest quarter up more than 10%; Rising = 12-month growth above +5%; Falling = below −5%; otherwise Flat.

OUTPUT
- Bottom line: 2 sentences: the verdict with the 12-month growth figure, and what it means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Trend at a glance": Measure | Value | Window. Rows: postings (last 12 months); postings (previous 12); growth; latest 3 months vs a year earlier; latest 6 months vs a year earlier; busiest month; quietest month.
- "What moved it": Industry | Postings now | Postings a year ago | Change. Up to 3 risers and 3 fallers, only industries with at least 2% of postings and 30 postings in either window (editable default); if fewer than 3 grew, say so.
- If a second role or skill was given: add it as a column in both tables and compare the verdicts in one line.
- Gaps: postings are advertised demand, not hires; Draup doesn't show time-to-fill or applicant volumes; check your requisition ageing and offer-acceptance trend.
- Detail: the monthly series in date order (Month | Postings | Change vs same month last year).

RULES
- Never call a trend from one or two months; compare like-for-like months (seasonal dips recur).
- Under 300 postings in 12 months (editable default): call the verdict directional.
- Report the unassigned industry row in the cross-check but leave it out of the risers and fallers.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is demand for [Role or skill] in [Market] rising or falling? Monthly postings for 24 months, 12-month growth, latest quarter vs a year earlier, busiest and quietest months, the industries driving the change, and a verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same trend for this role in three other cities with "Demand for one role, city by city".
```

```text
Which employers cut postings most between the two years, and which grew?
```

```text
Show the trend for postings asking 0–2 years only: is entry-level demand moving differently?
```

```text
Write a 100-word update for my leadership team on what this trend means for our hiring timeline.
```

```text
Set this up as a monthly check with "What changed this month for my role".
```

## Tips for better results

- Compare like-for-like months (this October vs last October); December is quiet almost everywhere.
- A Cooling or Recovering verdict is often the most useful signal: the annual total hides a turn that is already under way.
- If one industry explains most of the change, check whether a handful of its employers drove it before you treat it as a market-wide shift.

## Related prompts

- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- [Compare demand across several roles](../../prompts/06-hiring-demand/compare-roles.md): Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.
- [What changed this month for my role](../../prompts/15-talent-signals/role-market-monthly.md): A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.
- [Supply against hiring demand](../../prompts/01-talent-supply/vs-demand.md): For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
