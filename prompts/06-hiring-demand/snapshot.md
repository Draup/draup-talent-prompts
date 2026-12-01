[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Hiring demand snapshot for one role

> **A one-page read on demand for one role in one market: postings and growth, who is hiring, the skills and experience asked for, and the contract and remote mix.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your first look at a role before an intake meeting, a hiring plan or a new agency desk. Use "Who is hiring this role most" when you only need the employer list, and "Is demand rising or falling?" for the full month-by-month trend and what drove it. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Product Manager |
| `[Market]` | Bengaluru |
| `[Context]` | Optional: we plan to hire 15 product managers in Bengaluru next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Product Manager]
- Market: [one city, metro or country, e.g. Bengaluru]
- Context (optional): [e.g. "hiring 15 product managers here next year"]

STEPS
1. Resolve [Role] and [Market] to Draup's exact names (a metro such as "Bengaluru Area, India", or a full country name); say which you used. If the role is only suggested, confirm postings come back.
2. Volume and momentum: pull monthly postings for the 24 most recent complete months and re-sort them by date. Sum the last 12 and the 12 before for growth; compare the latest 3 months with the same 3 a year earlier.
3. Who is hiring: pull employers for the last 12 months with job portals excluded, twice: the top 25 whose main industry in Draup is IT Services, Professional Services or Product Engineering Services (recruitment agencies carry the Professional Services tag and can fill the first 10), and the top 15 excluding those industries. Merge legal-entity and named-site variants of one company. Check untagged employers by name (often staffing or consulting firms); flag wrong-looking industry tags.
4. Skills: pull the top 12 skills and the industry breakdown for the same filters. Sum every industry row, unassigned included, for the total; show each skill as a share of it.
5. Experience (last 12 months, also for step 6): pull the minimum-experience distribution. Report Draup's median and the shares at 0–2, 3–5, 6–9 and 10+ years as shares of postings that state experience, and say what share of all postings that is; ignore values above 20 years as parsing noise.
6. Work mix: pull the work-type and location-type splits. Give work-type shares of postings stating a type, plus the share stating none; report only the explicitly remote share.

OUTPUT
- Bottom line: 2 sentences: how big and fast-moving demand is, and what that means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Demand at a glance": Measure | Value | Window. Rows: postings; growth vs prior 12 months; latest 3 months vs a year earlier; busiest month; median years required; share open to 0–2 years; contract share (of postings stating a type); explicitly remote (at least).
- "Who is hiring": Employer | Postings (last 12 months) | Type. Top 7 in-house employers, then the top 3 IT-services or consulting firms.
- "What they ask for": the top 8 skills with their share of postings, on one line.
- Gaps: Draup doesn't show pay in postings, time-to-fill or hires, and volumes include job-board and staffing reposts; check your requisitions and offer data.
- Detail: the monthly series and both employer lists in full.

RULES
- Growth within ±5% is flat (editable default).
- Under 300 postings in 12 months (editable default): call the market thin and the figures directional.
- If more than 60% of postings state no work type (editable default), call the contract share directional.
- Use step 2 for volume and growth and step 4's total for shares; counts are postings, not hires.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Treat remote and hybrid shares as "at least X% explicitly remote"; don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup demand snapshot for [Role] in [Market]: 12-month postings and growth, latest-quarter momentum, top in-house and IT-services hirers, top 8 skills by share of postings, median experience asked, contract share and explicitly remote share.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Is demand rising or falling?" for the same role and market and show what drove the change.
```

```text
Compare this with the same role in two other cities using "Demand for one role, city by city".
```

```text
Which of the top in-house employers grew their postings most year on year?
```

```text
Turn this snapshot into a 120-word intake-meeting briefing for the hiring manager.
```

```text
Test whether our plan to hire this many here is realistic with "Can we hire this many here?".
```

## Tips for better results

- Use the metro or country name Draup knows ("Bengaluru Area, India" rather than "Bangalore"); the prompt resolves it for you, but check the name it used.
- If most postings don't state a work type, read the contract share as a hint, not a fact; your agency or contingent spend data is often the better guide.
- For a thin market (a few hundred postings a year), a handful of employers can swing the numbers; look at the employer list before acting on growth.

## Related prompts

- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- [What changed this month for my role](../../prompts/15-talent-signals/role-market-monthly.md): A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
