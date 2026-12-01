[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Nearshore options for a high-cost home team

> **For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your home team (for example in the US, UK, Germany or the Nordics) is too costly or hard to grow and you're weighing Latin America, Central and Eastern Europe, Africa or Asia. Use "Country risk screen" for a deeper governance check and "Cheaper second-tier cities in a country" once you've picked a country. | Location Strategy & GCC, Workforce Planner & People Analytics, Total Rewards & Compensation, CHRO & HR Leadership | Everyone | 4–6 min | Pay & rewards, Talent supply, Hiring difficulty, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Java Developer |
| `[Home city]` | Dallas |
| `[Countries]` | Mexico, Colombia, Costa Rica, Brazil (for a UK or German team: Poland, Portugal, Romania, South Africa) |
| `[Team size]` | Optional: 20 |
| `[Context]` | Optional: needs at least 4 hours' overlap with US Central time |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my nearshoring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Java Developer]
- Home city: [e.g. Dallas]
- Countries: [3–4, e.g. Mexico, Colombia, Costa Rica, Brazil]
- Team size (optional): [e.g. 20]
- Context (optional): [e.g. "4+ hours' overlap with US Central time"]

STEPS
1. Resolve the role, home city and countries to Draup's exact names.
2. Pay: in one pull, the role's median annual base pay for the home city and each country, with 10th–90th percentiles and confidence; convert to USD with Draup's rate. Saving per head = home median − country median.
3. Supply: in one pull, the role's estimated talent pool for the home city and each country.
4. Difficulty: the role's hiring-difficulty score in the home city and each country.
5. Place: one side-by-side pull for the countries: cost of living, crime, unemployment, labour force and corporate tax.
6. For the top 2 countries on saving and pool, pull the country profile for rule of law, political stability, inflation and time zone; if one fails the rule-of-law test, pull the next.
7. For the top country, pull its 5 largest metros for the role with talent pool and median base pay.

OUTPUT
- Bottom line: 2 sentences: the best nearshore option for this role and the saving it offers.
- Recommended next step: one concrete action (e.g. which metro to pilot, by when) and the data point behind it.
- "Nearshore comparison": Country | Talent pool | Median base (USD; confidence) | Saving per head vs home (USD; %) | Difficulty (band). Home city first.
- "Inside [top country]": Metro | Talent pool | Median base (local; USD). Top 5.
- Gaps: what Draup doesn't cover (employer costs, vendor margins, legal entity, language) and what to check internally.
- Detail: local-currency pay ranges; place and governance figures; team saving at Team size.

RULES
- Team saving = saving per head × Team size, labelled "base pay only" (not fully loaded cost).
- A country pool smaller than 20 × Team size is "thin" (editable default). Country pools are national; size the hub from the metro table.
- Rank countries by saving, then pool. A country with Very High difficulty or rule of law below −0.5 can't rank first; one with no pay figure or LOW confidence ranks last on saving (editable defaults).
- Use the hiring-difficulty score, not the metro list's hotspot indicator.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate. This screen shows size only; offer the 95% range and projected supply growth (yearly average over the next 3 years) for the finalists.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Label every location figure city or country. Governance, inflation and tax are country figures. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[Role] in [Home city] vs [Countries]: talent pool, median base pay in USD, saving per head and for [Team size], hiring difficulty, governance and time zone; best metros inside the top country.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Country risk screen" on the top 2 countries.
```

```text
Run "Cheaper second-tier cities in a country" for [Role] in the top country.
```

```text
Add [Country] to the comparison.
```

```text
Write a one-page nearshoring business case for finance. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Savings are base pay only; employer costs, benefits and vendor margins can change the ranking.
- Check the metro table: a country can be deep overall but thin in the metro you'd actually use.
- Pay confidence matters most in smaller markets; treat LOW rows as indicative.
- Time zone isn't recorded for every country; when it's missing, check it yourself before shortlisting.

## Related prompts

- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [Source countries for international recruitment](../../prompts/07-recruiting-and-sourcing/source-countries.md): For one role, up to 3 source countries per pass compared on talent pool and projected growth, base pay in USD against your destination market, how hard the role is to hire at home, and labour-market basics, with a verdict per country and the ethical-recruitment checks to run first.
- [Offshoring savings on base pay](../../prompts/03-pay-benchmarks/offshoring-savings.md): A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
