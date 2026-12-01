[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Offshoring savings on base pay

> **A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're building a business case for a capability centre, nearshore hub or offshore team, or testing a vendor's savings claim. Use "One role's pay across cities" for a quick single-role comparison, and "Cheaper second-tier cities in a country" to find candidate cities first. | Location Strategy & GCC, Total Rewards & Compensation, Workforce Planner & People Analytics, CHRO & HR Leadership | Everyone | 4–6 min | Pay & rewards, Talent supply, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Current location]` | London |
| `[Destinations]` | Krakow, Manila, Mexico City |
| `[Team]` | Accountant ×20, Customer Service Agent ×30, Java Developer ×15 |
| `[Load factor]` | Optional: 1.3 in London, 1.25 in each destination |
| `[Context]` | Optional: Northwind Health shared-services move, phased over 18 months |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy and total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Current location: [e.g. London]
- Destinations: [up to 3 cities or countries, e.g. Krakow, Manila, Mexico City]
- Team: [up to 4 roles with headcount, e.g. Accountant ×20, Customer Service Agent ×30, Java Developer ×15]
- Load factor (optional): [your employer-cost multiplier, e.g. 1.3 in London, 1.25 elsewhere; default none]
- Context (optional): [e.g. "Northwind Health shared-services move over 18 months"]

STEPS
1. Resolve every role and place to Draup's exact names; say which were used.
2. For each role (one lookup per role), pull Draup's base pay in Current location and all Destinations: median, 10th and 90th percentiles, confidence and exchange rate.
3. Per role and destination: saving per head = current minus destination median, in USD and %.
4. Team view per destination: team base cost = sum of headcount × median, for current and destination; saving in USD and %, applying any Load factor to each side.
5. Talent depth: for each destination, pull Draup's talent size for all Team roles in one lookup: estimate, 95% range and projected supply growth. Depth ratio = talent size ÷ planned headcount; under 20 (editable default) = "thin"; no talent size = "unknown", never deep.
6. Inflation: for each destination, pull the latest inflation rate (country figure); fast-rising prices erode the gap.
7. Quality flag: a 10th percentile under 40% of the median or a 90th over 2.5 times it (editable default) = "range unreliable": show the saving, but keep it out of the Bottom line.

OUTPUT
- Bottom line: 2 sentences: the destination with the largest credible saving and the constraint that could break the case.
- Recommended next step: one action with an owner and a date (e.g. "location lead gets load factors from finance before the steering committee"), and the figure behind it.
- "Team saving by destination" table: Destination | Team base cost (USD) | Saving vs current (USD) | Saving (%) | Thinnest role (depth ratio).
- "Per-role view" table: Role | Destination | Median (USD) | Saving per head (%) | Talent size (95% range). Up to 10 rows.
- Risks to the case: 3 bullets on depth, data confidence and inflation.
- Gaps: no social charges, benefits, facilities, transition, attrition or vendor margin; Draup has no fully loaded cost.
- Detail: local-currency medians and ranges, exchange rates, growth/yr (projected), inflation month.

RULES
- Call it a base-pay saving, never a total cost saving.
- Round team totals to the nearest USD 10,000 and percentages to whole numbers.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, PHP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Label every location figure city or country. Inflation is a country figure. If a city has no city-level data, use the country and say so.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Base-pay saving if we move [Team] from [Current location] to [Destinations]: per-head and team saving in USD, talent depth, confidence and country inflation per destination, and what the case leaves out. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a load factor of [1.3] in [Current location] and [1.2] in each destination and re-run the team view.
```

```text
Where a pool is thin, swap [Role] for its closest Draup peer role in [Destination] and show the new depth ratio.
```

```text
Run "Cheaper second-tier cities in a country" for [Role] in [Country] to see whether a second city has more depth.
```

```text
Turn the case into a 5-bullet summary for the steering committee, with the risks first.
```

## Tips for better results

- Put headcount on every role: the team view is what a business case needs, and depth ratios show where you would strain the local market.
- Contact-centre and support work can be spread across several Draup roles; if a pool looks small, check the closest peer roles before ruling a city out.
- Ask finance for a load factor per country; base pay is only the starting point of a fully loaded cost.

## Related prompts

- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- [Remote and relocation pay zones](../../prompts/03-pay-benchmarks/remote-zones.md): A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [Industry top-role pay in two countries](../../prompts/14-industry-outlook/top-role-pay.md): Median base pay for your industry's most-posted roles in two countries, in local currency and USD with the 10th–90th percentile range, confidence and number of salaries, plus the percentage gap per role and which gaps are firm enough to use.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
