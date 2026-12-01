[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Most in-demand roles in a market

> **What a city, country or industry is hiring for: departments ranked by postings with change on last year, the top roles inside the biggest and fastest-growing departments, and the largest employers posting there.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Entering a new location, choosing desks or specialisms (agencies), or briefing leaders on what the local market competes for. Use "Which roles should our desk specialise in?" to choose between a few candidate roles, "Demand for one role, city by city" when you already know the role, and "Which industries hire for a skill" when you start from a skill. | Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC, Recruiter & Sourcer | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Market]` | Dublin |
| `[Industry]` | Optional: Banking & Financial Services |
| `[Department focus]` | Optional: IT |
| `[Context]` | Optional: we are opening a technology recruitment desk in Dublin |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my market-entry talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market: [one city, metro or country, e.g. Dublin]
- Industry (optional): [e.g. Banking & Financial Services; default: all industries]
- Department focus (optional): [e.g. IT; default: pick the departments for me]
- Context (optional): [e.g. "we are opening a technology recruitment desk in Dublin"]

STEPS
1. Resolve [Market] to Draup's exact location (a metro such as "Dublin, Ireland" or "Greater Manchester, United Kingdom", or a full country name) and, if given, [Industry] to Draup's exact industry name. Say which names you used.
2. Departments: pull up to 25 departments (business functions) by postings for the 12 most recent complete months and for the 12 before, job portals excluded (and limited to employers in [Industry] if given). Shares are of postings tagged with a department. Compute each department's change on the year.
3. Choose up to 3 departments to open up: [Department focus] if given; otherwise the 2 largest plus the fastest-growing department holding at least 3% of tagged postings now (editable default).
4. For each chosen department, pull the top 25 job titles (latest 12 months). Merge seniority and spelling variants into one role (e.g. "senior data engineer" and "data engineer" → Data Engineer; "solution architect" and "solutions architect" → Solutions Architect), note the share that is senior or lead, and keep the top 6 roles.
5. Pull the top 20 employers for the market (latest 12 months, job portals excluded, same industry limit); whole-market lists often lead with job boards and staffing firms. Drop job boards still listed, merge duplicates, tag each as in-house, IT services or consulting, or staffing, and keep the top 10.

OUTPUT
- Bottom line: 2 sentences: what this market hires for most, what is growing, and what that means for my plan or desk.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Departments": Department | Postings (last 12 months) | Share | Change vs prior 12 months. Top 10.
- "Top roles": Department | Role (variants merged) | Postings (last 12 months) | Senior or lead share. Up to 10 rows across the chosen departments (4, 3 and 3).
- "Biggest employers posting here": the top 5 with their type, on 2 lines.
- Gaps: titles and departments are Draup's normalised labels; postings are demand, not supply or pay; check the talent pool and pay for the roles you pick.
- Detail: all 6 roles per chosen department and the full employer list.

RULES
- Show change only for departments with at least 1% of tagged postings and 100 postings in the earlier window (editable default).
- A role needs at least 30 postings (editable default) to make the top roles table.
- For an agency reading: staffing firms in the employer list compete for the same desks; say how many of the top 10 they are.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every place and industry I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
What is [Market] hiring for? Departments by postings, last 12 months vs prior 12; top roles in the 3 biggest or fastest-growing departments (variants merged); top employers with staffing firms flagged. Optional [Industry] filter.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top role in the fastest-growing department, run "Hiring demand snapshot for one role" in this market.
```

```text
Compare this market's department mix with a second city we are considering.
```

```text
Which of the top roles also grew fastest year on year? Show the top 5 with their change.
```

```text
Write a one-paragraph market-entry summary for our leadership team from these results.
```

## Tips for better results

- Add an industry when you only serve one sector; the whole-market view is dominated by the largest employers.
- Agencies: departments that are both large and growing are usually the safest new desks; fast growth on a small base is a test-and-learn bet.
- Roles are merged from posted titles, so a role with many senior variants is a signal that employers want experience there.

## Related prompts

- [Which roles should our desk specialise in?](../../prompts/06-hiring-demand/desk-niche.md): An Enter / Defend / Avoid call for up to 4 candidate roles in one market, scored on posting volume and growth, how much of the market already runs through agencies, hiring difficulty (fee potential) and median base pay (fee size), with the rival agencies already working each Enter role.
- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- [Which industries are hiring more](../../prompts/14-industry-outlook/league-table.md): Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
