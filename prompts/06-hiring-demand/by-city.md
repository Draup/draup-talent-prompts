[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Demand for one role, city by city

> **A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Shortlisting locations, deciding where to open or slow requisitions, spotting where competition for a role is turning, or choosing where an agency team should recruit. Use "Demand across one state or province" to sweep every major metro in one state, "Is demand rising or falling?" for one place in depth, "Who is hiring this role most" for the full employer list in one city, and "Compare demand across several roles" to compare roles in one place, and "Demand grid for my roles and cities" for several roles across several cities. | Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC, Recruiter & Sourcer | Everyone | 4–6 min | Hiring demand, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Cities]` | Warsaw, Kraków, Wrocław (or a country, e.g. Poland) |
| `[Context]` | Optional: we are choosing a second delivery site in Poland |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Cities: [up to 5, e.g. Warsaw, Kraków, Wrocław; or a country, e.g. Poland, and use Draup's suggestions]
- Context (optional): [e.g. "we are choosing a second delivery site in Poland"]

STEPS
1. Resolve [Role] and each city to Draup's exact names (metros such as "Krakow, Poland"; bare city names return nothing). Given only a country, take the 5 metros with the largest talent pools for the role and say they were picked by pool size, not demand. Say which names you used.
2. Per city: monthly postings for the 24 most recent complete months (no partial month), re-sorted by date. Compute last-12 and previous-12 postings, growth %, and momentum: the last 6 months vs the same 6 a year earlier.
3. Per city: the top 15 employers, last 12 months, job portals excluded. Merge named sites and subsidiaries, drop job boards still listed, tag in-house, IT services or consulting, or staffing, and keep the cleaned top 5; employers within 10% of each other tie. Flag an employer far above its neighbours as possible repeated or contract postings.
4. Status, first match wins (editable defaults): Too few to rate = under 100 postings in either 12-month window (counts only); Turning = growth and momentum have opposite signs and differ by 10+ points; Heating = growth +10% or more; Cooling = −10% or worse; Flat = the rest. If every city shares one status, say the shift is market-wide.
5. Who drove it: for the 2 cities with the largest absolute change, pull the previous 12 months' top 15, match to step 3 (merging name variants across years) and name who added or cut most. One employer behind more than half a city's change: call the shift concentrated.

OUTPUT
- Bottom line: 2 sentences: where demand is largest, where it is heating or cooling, and what that means for where I recruit or locate.
- Recommended next step: one action (who, by when) and the data point behind it.
- "Cities compared": City | Postings, last 12 months (share of my cities' total) | Growth vs prior 12 | Last 6 months vs a year earlier | Status. Sorted by postings.
- "Who posts and who drove it": City | Top 3 employers (postings, last 12 months) | Biggest mover (2 biggest-change cities) | IT-services or staffing share of the cleaned top 5.
- Gaps: postings show competition for talent, not the talent there; pair with pool size, hiring difficulty and pay. City totals include job boards while company tables don't: never add company rows up to a city total. Draup's metros may not match your commuting zone.
- Detail: the monthly series (month × city), in date order, ready for a chart.

RULES
- No prior-year postings: growth "unknown" and no Heating, Cooling or Turning.
- Never put a metro and a country in the same comparison table.
- The first pass covers 5 cities (14–16 lookups); offer to run more.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare demand for [Role] across [Cities] (up to 5): postings last 12 months, growth vs prior 12, last 6 months vs a year earlier, a Heating/Cooling/Turning/Flat status, top 3 employers per city and who drove the change.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top two cities, run "Who is hiring this role most" and compare the in-house employers.
```

```text
Add talent pool size, hiring difficulty and median base pay for the same cities so I can weigh demand against supply.
```

```text
For the fastest-heating city, show the skills employers now ask for most vs a year ago.
```

```text
Run the same cities for a related role: is the slowdown role-specific or city-wide?
```

```text
Summarise this as a one-slide location shortlist with a recommendation.
```

## Tips for better results

- Start from a country if you don't have a shortlist yet; the prompt picks candidate metros from where the talent already is.
- High demand is a double-edged signal: more employers hiring means a proven talent market, but also more competition for every candidate.
- Momentum (the last 6 months) often catches a turn earlier than the 12-month change; use full months, as the current month is partial.
- Big swings often come from one or two IT-services firms or a single large employer; the mover column shows whether the shift is broad-based.

## Related prompts

- [Demand across one state or province](../../prompts/06-hiring-demand/state-sweep.md): Postings for one role across the main metros of one state or province, this year vs last, ranked, with the share of demand outside those metros and the top employers in the busiest and fastest-growing metro.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
