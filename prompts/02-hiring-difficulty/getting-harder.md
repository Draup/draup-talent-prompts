[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is this role getting harder to hire?

> **A tightening, stable or easing verdict for one role in one place: 24 months of postings, the latest quarter against a year earlier, which employers moved in or pulled back, pool growth and today's difficulty score.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A leader asks whether the market for a role is tightening, or your own time-to-fill is creeping up and you want to know whether it's the market. Use "Is demand rising or falling?" for a demand-only trend broken down by industry, "Is our current site getting harder?" for a whole-site health check, and "Why is this role hard to hire?" for today's drivers in depth. | Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner | Everyone | 2–4 min | Hiring difficulty, Hiring demand, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Place]` | Toronto |
| `[Why I'm asking]` | Optional: our time-to-fill rose from 50 to 75 days this year |
| `[Context]` | Optional: we plan 10 hires here next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Scientist]
- Place: [one city or country, e.g. Toronto]
- Why I'm asking (optional): [e.g. "our time-to-fill rose from 50 to 75 days this year"]
- Context (optional): [e.g. "we plan 10 hires here next year"]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull monthly postings for the last 24 full months, in date order. Compute: last 12 months vs the 12 before; latest 3 months vs a year earlier; peak and low month.
3. Pull the talent pool: size, 95% range, projected supply growth per year (already yearly: never divide it).
4. Pull Draup's hiring-difficulty score with its six drivers, on the 0–10 scale (×10 if it comes back as 0–1) with its band. Draup keeps no score history: its demand-growth and pool-growth drivers are its only trend signals.
5. Pull the top 15 employers posting in each 12-month window; clean them, merge sites into their parent group, keep the top 8. Compare the top 8's share of all postings in each window, newcomers to the top 8, and employers that dropped out or halved.
6. Verdict (editable defaults; first match wins):
   - Tightening: postings up 10%+ (or the latest quarter up 15%+) and growing faster than projected pool growth per year (no growth figure: postings test alone); or the top 8's share up 5+ points.
   - Easing: postings down 10%+, the latest quarter also down, and the top 8's share not up 5+ points.
   - Stable: anything else.
   Say which test decided it.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: tightening, stable or easing, and what that means for our hiring plan over the next two quarters.
- Recommended next step: one action (who, what, by when), and the figure that justifies it.
- Table "Then vs now": Measure | Previous 12 months | Last 12 months | Change. Rows: postings; latest 3 months vs a year earlier; top 8 employers' share of postings; new names in the top 8.
- Table "Who moved": Employer | Postings before | Postings now | Change. Up to 6 of the biggest risers and fallers, staffing firms flagged.
- "Supply side": one line: pool with 95% range and growth/yr (projected); today's score, band and two trend drivers.
- Gaps: Draup has no score history, time-to-fill or applicant data; set the verdict against your own time-to-fill trend for the role.
- Detail: the 24 monthly counts, oldest first; all driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply).

RULES
- A change under 10% either way (editable default) is "flat", not a trend.
- Under 200 postings in either 12-month window (editable default): call the trend directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings: leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = last 12 months vs the previous 12, from two explicit windows.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Role] getting harder to hire in [Place]? Compare 24 months of postings, the latest quarter vs a year ago, which employers ramped up, pool growth and today's 0–10 difficulty score. Verdict: tightening, stable or easing.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which employers are ramping up fastest for this role here, and what do their postings ask for?
```

```text
Run the same check for [Second city] and tell me whether moving the search there helps.
```

```text
Turn this into a three-line update for our monthly hiring review.
```

```text
Why is [Role] hard to hire here today? Explain each driver with evidence.
```

## Tips for better results

- Fill in Why I'm asking: a slower time-to-fill with a flat or easing market usually points inward, to process, pay or the role spec.
- Watch the top-employer share as well as total postings: a few big employers hiring harder can tighten a market even when total postings dip.
- Rerun it each quarter for your hardest two or three roles; the trend matters more than any single reading.

## Related prompts

- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
