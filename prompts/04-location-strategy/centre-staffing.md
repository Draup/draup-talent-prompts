[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Can this city staff our new centre?

> **A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You've picked (or nearly picked) a city and a role mix for a new centre, hospital, clinic, plant or distribution site and need to know whether the city can fill it on your timeline. Use "Shortlist cities for a new hub" while you're still choosing the city, "Peer centre ramp and attrition benchmarks" to set a realistic Ramp from how fast peers grew in the city, "Split one team across two cities" when one city can't carry a role, "One-city centre business case" to put cost, staffing, peers and country risk on one page for finance, and "Stress-test our hiring plan" when the plan spans several locations or you want budgets checked against market pay. | Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership | Everyone | 4–6 min | Talent supply, Hiring difficulty, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Pune |
| `[Role mix]` | Java Developer 120, Customer Service Representative 100, Data Analyst 50, Business Analyst 30 |
| `[Ramp]` | Optional: 12 months |
| `[Context]` | Optional: operations team leads must be in place before agents start |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my centre-setup analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Pune]
- Role mix: [up to 6 roles with planned hires, e.g. Java Developer 120, Customer Service Representative 100, Data Analyst 50, Business Analyst 30]
- Ramp (optional): [months to full headcount; default 12]
- Context (optional): [e.g. "team leads before agents"]

STEPS
1. Resolve the city and roles to Draup's exact names.
2. Supply: one pull for all roles: pool, 95% range, growth/yr (projected).
3. Difficulty: one pull for all roles, with drivers (the country's, labelled, if the city has none).
4. Competition: city postings for the 4 largest roles, one role per pull (combined pulls add up): monthly average, last 12 months.
5. Per role: share of pool = hires ÷ pool; pace = hires ÷ Ramp months, and as a share of monthly postings.
6. Give each role a verdict, name the bottleneck (most hires above 5% of its pool, else highest share; ties by difficulty) and draft waves.
7. For the bottleneck role, pull the country's 5 largest metros; if none beats this city, name the next-largest as a split site, or a partner or second country.

OUTPUT
- Bottom line: 2 sentences: can this city staff the centre on this ramp; which role decides it.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Role check": Role | Hires as % of pool | Postings/month (last 12 months) | Difficulty (0–10, band) | Verdict. Largest role first.
- "Ramp plan": Wave | Months | Roles and hires | Why. Up to 3 waves.
- "Fallback" (if needed): Metro | Talent pool. Top 5.
- Gaps: offer acceptance, notice periods, internal moves, vendor capacity: check locally.
- Detail: pools (95% range, growth/yr, projected), planned hires, pace, difficulty drivers.

RULES
- Verdict, first match wins: No data (no row, or a pool under 50: "Not in Draup"; test with an agency first); Place elsewhere (hires over 5% of the pool); Stretch (2–5% of the pool, Very High difficulty, or pace above 20% of monthly postings); else Staffable, written "Staffable (difficulty unknown)" when Draup has no difficulty row for the role in the city. Ramps under 12 months: halve the pool thresholds. Roles under 10 hires: judge on difficulty and a pool of 50+ only (editable defaults).
- Under 10 postings a month: show the count, no pace share.
- Waves: Context prerequisites first; Stretch roles start in wave 1 and spread; Staffable roles fill evenly; Place-elsewhere roles go to the fallback metro or a partner (editable defaults).
- Use Draup's difficulty score, not the fallback list's hotspot flag.
- Specialist roles (claims, underwriting, actuarial): add their 2–3 largest peer roles to step 2; a peer 5×+ larger gets a "Hire as [peer role]" row and verdict (business confirms the work).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and city to Draup's exact name before pulling data and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Job postings cover about the last 12 months unless I give dates; city posting counts include every posting company.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Can [City] staff our centre of [Role mix] within [Ramp]? Per role: planned hires vs talent pool, competing postings per month, hiring difficulty and a Staffable, Stretch or Place elsewhere verdict; name the bottleneck role and suggest hiring waves.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with an 18-month ramp and show which verdicts change.
```

```text
Split [Bottleneck role] between [City] and [Second city] with "Split one team across two cities".
```

```text
Run "Who could build our centre for us?" in [City] for the roles rated Stretch or Place elsewhere.
```

```text
Put the base-pay cost of this role mix next to [Second city] with "Team cost across three locations".
```

```text
Turn this into a one-page staffing plan for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Name the roles the centre needs first (team leads, trainers, a site HR lead) in Context so the wave plan puts them up front.
- A role at 2–5% of the local pool is often fillable, but plan for a longer time-to-fill and some pay pressure.
- Monthly postings show how many other employers recruit the same people every month; your own pace is usually safest as a small share of that.
- If a narrow role returns no data, re-run it with a broader Draup role before ruling the city out.

## Related prompts

- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Split one team across two cities](../../prompts/04-location-strategy/team-split.md): A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb.
- [Stress-test our hiring plan](../../prompts/09-workforce-planning/plan-stress-test.md): A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- [Team cost across three locations](../../prompts/09-workforce-planning/team-cost-scenario.md): A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
