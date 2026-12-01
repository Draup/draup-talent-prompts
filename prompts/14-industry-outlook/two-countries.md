[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare an industry in two countries

> **One industry side by side in two countries: job postings and their change against each country's market, the departments hiring most, the biggest posters and employers in each, and the companies present in both, so you can see where the industry's talent market is deeper or moving faster.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning a multi-country workforce, choosing which country to grow a team in for one industry, or explaining why hiring feels different in two markets. Use "Industry talent snapshot" for one industry in one market with growers, shrinkers and startups, "Compare two industries for talent" when the choice is between industries, and "Where an industry hires, city by city" when you are comparing cities rather than countries. | Workforce Planner & People Analytics, Location Strategy & GCC, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Industry ecosystem, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Country A]` | United Kingdom |
| `[Country B]` | Poland |
| `[Context]` | Optional: we are Northwind Health, adding health insurance in both |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my international workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Insurance]
- Country A: [full country name, e.g. United Kingdom]
- Country B: [full country name, e.g. Poland]
- Context (optional): [e.g. "we are Northwind Health, adding health insurance in both"]

STEPS
1. Resolve [Industry] and both countries to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences, not Biotechnology, which returns empty lists) and say if you used a parent.
2. Hiring, per country and window (one lookup each): job postings by industry, 12 most recent full months and the 12 before, job portals excluded. In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Work out [Industry]'s postings, change, change against the baseline (points), baseline share and the unassigned share of all postings.
3. Status per country, checked in this order, first match wins (editable defaults): "Small base" if [Industry] held under 0.1% of the earlier baseline; "Gaining" if it beats the baseline's change by 5 points or more; "Losing" if it trails by 5 or more; "Holding" otherwise.
4. Departments: the top 6 departments behind [Industry]'s postings in each country (latest 12 months), as shares of the department-tagged total; name the biggest share gap.
5. Posters: the top 15 companies posting in [Industry] in each country (latest 12 months); keep 8 after the posting rules. Flag companies posting mostly for a business outside the industry, and any company with over 10% of the country's [Industry] postings (editable default): it can swing the change.
6. Employers: Draup's list of [Industry]'s biggest employers in each country. Remove universities, public bodies, defunct names and entries named for a third country; keep 8.

OUTPUT
- Bottom line: 2 sentences: which country's [Industry] market is deeper and which is moving better against its own market, and what it means for us.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Side by side": Measure | [Country A] | [Country B]. Rows: postings (last 12 months); change; baseline change; vs baseline (pts) and status; share of baseline; top 3 departments; top 3 posters.
- "Who is in both" (our offer's benchmark in both markets): Company | Postings A | Postings B | Workforce A | Workforce B. Up to 6 rows.
- Gaps: postings count under the employer's main industry and are demand, not hires; employer figures are all-function workforce; not every posting carries a department; check your own headcount by country.
- Detail: both windows per country with baselines and unassigned shares; removed and flagged rows.

RULES
- Compare the countries on change against their own baseline, never raw change; never set postings against workforce counts.
- Over 30% of a country's postings unassigned (editable default): say its industry figures cover only part of that market.
- Under 3 points apart on change against baseline is a tie (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, country and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company figures here are people Draup tracks, not reported headcount; never compare the two.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Industry] in [Country A] and [Country B]: postings last 12 months vs prior 12 against each country's industry-tagged market, top departments, top posters and biggest employers in each, and companies present in both.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Hardest roles to hire in my industry" for [Industry] in the country marked Gaining.
```

```text
For the companies in both countries, which roles do they post most in [Country B]? Show the top 5 for each.
```

```text
Add [Country C] to the side-by-side table with the same measures.
```

```text
Turn this into a one-page note for our leadership team on where to grow our [Industry] workforce. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Posting habits differ a lot between countries, so the change against each country's own market often tells you more than raw volumes.
- Companies that appear in both countries are usually the ones candidates compare you with on both sides; their pay and brand set the bar.
- If one employer dominates a country's postings, re-read the change without it before drawing conclusions.

## Related prompts

- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [Compare two industries for talent](../../prompts/14-industry-outlook/compare.md): Two industries side by side on hiring volume and momentum against the market, department mix and overlap, the scale of growth and decline among the industry's fastest movers, and revenue direction, ending with which one suits your purpose: recruiting from it, expanding into it or building a desk for it.
- [Where a company's people are, by country](../../prompts/13-company-workforce/country-footprint.md): A company's top countries by the people Draup tracks: each country's share now vs 24 months ago, growth, hires and exits, and whether the company is building, holding or shrinking there.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
