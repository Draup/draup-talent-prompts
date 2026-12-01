[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Structure increase by country

> **An indicative salary-structure increase for each of 2–4 countries, built from Draup's latest country inflation figure and where your midpoints sit against Draup's market medians, with the method shown so reward can adjust it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're budgeting next year's structure movement across several countries and need a consistent, explainable starting point. Use "Market pay movement since our last review" when you have last year's market figures, "Audit our pay ranges against market" to test individual ranges, and "Country risk screen" for the wider country picture. | Total Rewards & Compensation, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Pay & rewards, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Countries]` | United Kingdom, India |
| `[Roles and midpoints]` | Data Analyst: UK GBP 43,000, India INR 1,250,000; Supply Chain Analyst: UK GBP 38,000, India INR 1,100,000 |
| `[Target position]` | Optional: 100% of Draup's median (default) |
| `[Context]` | Optional: Contoso Retail budget round; finance wants one figure per country by mid-January |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my global reward analyst preparing the structure-increase budget. Use Draup for Talent for every fact.

INPUTS (edit these)
- Countries: [2–4 per run, in full, e.g. United Kingdom, India; for more, run in batches of 4 and ask me to merge the tables]
- Roles and midpoints: [up to 4 roles, your current midpoint in each country, e.g. "Data Analyst: UK GBP 43,000, India INR 1,250,000"]
- Target position (optional): [default 100% of Draup's median]
- Context (optional): [e.g. "finance wants one figure per country by mid-January"]

STEPS
1. Resolve countries and roles to Draup's exact names.
2. Per country, one pay lookup for all roles at country level: median, 10th and 90th, confidence, salaries, exchange rate, refresh month.
3. Per country, one location lookup: the latest inflation figure (consumer prices, % year on year), its month, and the figure about four months earlier. Label it a country figure.
4. Position per role and country = midpoint ÷ Draup median × 100. Data thin (under 30 salaries, Low confidence or a 10th equal to the 90th): shown, left out of step 5.
5. Country position = the median of its usable role positions; under 2 usable roles: "unknown".
6. Indicative increase per country (editable defaults; method, not a Draup figure):
   - Start from the latest inflation figure, rounded to the nearest 0.5.
   - Position under 95% of target: add half the gap to the target, at most 3 points.
   - Position over 105% of target: subtract 1 point, never below 0.
   - Position unknown or no midpoints: inflation only, labelled "no market adjustment".
   - Inflation missing: "unknown"; never fill it in.
7. Trend flag: latest inflation 0.5+ points above the earlier figure = "rising: revisit mid-year"; 0.5+ below = "easing". Latest inflation 10% or more (editable default) = "high inflation: consider a mid-year review" whatever the trend, and compare positions in local currency only.

OUTPUT
- Bottom line: 2 sentences: the indicative increase per country and the country that needs the most attention.
- Recommended next step: one action, owner and date, and the figure behind it.
- "Structure increase by country" table: Country | Inflation (% YoY, month) | Position vs market (%) | Indicative increase (%) | Flag.
- "Role positions" table: Role | one column per country (position %, Data thin marked).
- How it was built: 3 bullets: the inflation base, the market adjustment, the trend flags.
- Gaps: no salary-increase survey, merit-budget, minimum-wage or collective-agreement data in Draup; inflation is a country figure, not a city or sector one; check vendor surveys first.
- Detail: medians with 10th–90th, salaries, confidence, USD equivalents, exchange rates.

RULES
- Every inflation figure is a country figure; never apply it to one city.
- Never call the indicative increase a market movement or a Draup recommendation.
- Positions compare figures in the same currency only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so.
- Label every location figure city or country. Governance, inflation and tax are country figures.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Countries], suggest an indicative structure increase per country from Draup's latest inflation figure and my [Roles and midpoints] against Draup's medians, with the method shown. Country figures only. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with a target position of [105%] for [Data Analyst] and show the change per country.
```

```text
Run "Market pay movement since our last review" for these roles so I can set movement beside inflation.
```

```text
Add [Mexico] with our midpoints there and run it the same way.
```

```text
Turn this into a one-page note for finance with the method stated in two lines.
```

## Tips for better results

- Agree the method with finance before showing numbers; a shared rule settles more debates than any single figure.
- Structure increases and merit budgets usually differ; keep them in separate lines of the budget.
- Where inflation is rising, a mid-year checkpoint is often cheaper than over-budgeting now.

## Related prompts

- [Market pay movement since our last review](../../prompts/03-pay-benchmarks/market-movement.md): How far Draup's current market medians sit from the figures you used last cycle, per role and place, with a verdict on each, the midpoint each range needs to hold its position, and a clear warning where the comparison isn't like for like.
- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
