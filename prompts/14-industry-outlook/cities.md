[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where an industry hires, city by city

> **An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Choosing where to open or grow a site for an industry-specific workforce, or checking whether your city is gaining or losing ground in your industry. Use "Demand for one role, city by city" when you start from one role, and "Who I'd compete with in a city" for every employer in one city. | Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Industry ecosystem, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Life Sciences |
| `[Cities]` | Hyderabad, Bengaluru, Pune, Chennai |
| `[Context]` | Optional: we are Northwind Health choosing a city for a clinical analytics hub |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Cities: [2–4 cities, e.g. Hyderabad, Bengaluru, Pune, Chennai; more are offered as a second pass]
- Context (optional): [e.g. "we are Northwind Health choosing a city for a clinical analytics hub"]

STEPS
1. Resolve [Industry] and each city to Draup's exact names (metro names such as "Hyderabad Area, India") and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. For each city (one per lookup), pull job postings by industry for the 12 most recent full months and the 12 before (job portals excluded); the city baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Work out [Industry]'s postings, change, gap to the baseline's change (points) and share of the baseline.
3. Status per city, checked in this order, first match wins (editable defaults): "Small base" if [Industry] had under 200 postings in the earlier window; "Gaining" if its change beats the city baseline's change by 5 points or more; "Losing" if it trails by 5 points or more; "Holding" otherwise.
4. For the 2 cities with the most [Industry] postings, pull Draup's list of the industry's biggest employers in that city. Remove universities, public bodies and defunct names; flag service providers (e.g. IT services, staffing) and parent/subsidiary splits. Keep the top 8 in-house employers.
5. Name the employers in both cities' top 8: they are the ones your offer will be compared with most.

OUTPUT
- Bottom line: 2 sentences: which city has the deepest and fastest-moving [Industry] hiring, and what that means for where we hire or locate.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "City by city": City | [Industry] postings, last 12 months (share of city baseline) | Change vs city market (pts) | Status. Sorted by postings.
- "Who employs the industry there": City | Top 5 in-house employers (Draup-tracked workforce in the city) | Service providers flagged. 2 rows.
- Gaps: employer counts are all-function workforce, not openings; postings are demand, not hires; postings count under the employer's main industry.
- Detail: both windows per city with baselines and unassigned shares; employers 6–8; removed and flagged rows.

RULES
- Compare cities on change against their own city market, not raw change.
- If over 30% of a city's postings are unassigned (editable default), say its industry figures cover only part of the market.
- If [Industry] is under 1% of a city's baseline (editable default), call it a thin cluster there, whatever its growth.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, city and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce in the city, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Employer figures are Draup-tracked workforce in the city, not official headcount; never compare them with reported headcount.
- Label every figure with its city; employer figures describe the place, not a role's talent pool.
- In industry lists, flag defunct or implausible entries.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Industry] job postings across [Cities], last 12 months vs prior 12, against each city's industry-tagged market: share of city hiring, Gaining/Holding/Losing status, and the biggest in-house employers in the top 2 cities.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Fifth city] and [Sixth city] to the comparison.
```

```text
For the leading city, which roles does [Industry] post most there? Show the top 10 with variants merged.
```

```text
Run "One-page city talent profile" for the city marked Gaining.
```

```text
Write a one-paragraph site recommendation for our leadership team based on this comparison.
```

## Tips for better results

- A city where your industry is gaining share while the local market cools is often where competition for its talent will rise next.
- The same big employers often appear in several cities; your offer is benchmarked against them wherever you go.
- If a city returns very few postings, try the metro name Draup uses before concluding the industry is absent.

## Related prompts

- [Which industries are hiring more](../../prompts/14-industry-outlook/league-table.md): Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.
- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
