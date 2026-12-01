[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Country pay index for a global structure

> **A pay index for up to 12 countries against your reference country, built separately for store and head-office benchmark roles, with a suggested multiplier per country, a flag where one multiplier cannot fit both groups, and a raise, lower or hold call against your current multipliers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You run one global grade structure with country multipliers and need to reset them in the annual range cycle, or you're adding a country. Use "Remote and relocation pay zones" for city zones and individual moves, "Structure increase by country" for how far each country's structure should move this year, and "Pay zones across our store network" for zones inside one country. | Total Rewards & Compensation, CHRO & HR Leadership, HR Business Partner | In-house HR & TA | 4–6 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Reference country]` | United Kingdom |
| `[Countries]` | United States of America, Germany, Spain, Poland, Mexico, India, Japan |
| `[Store roles]` | Store Manager, Cashier |
| `[Office roles]` | Supply Chain Analyst, Category Manager |
| `[Current country multipliers]` | Optional: Germany 1.20, Poland 0.45; reference 1.00 |
| `[Statutory floors]` | Optional: Spain: EUR 16,576 a year |
| `[Context]` | Optional: Contoso Retail, ranges refresh in January |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my global reward analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Reference country: [the country your structure is anchored to, e.g. United Kingdom]
- Countries: [up to 12, in full, e.g. United States of America, Germany, Spain, Poland, India]
- Store roles: [1–2 frontline benchmark roles, e.g. Store Manager, Cashier]
- Office roles: [1–2 head-office or support benchmark roles, e.g. Supply Chain Analyst, Category Manager]
- Current country multipliers (optional): [e.g. "Germany 1.20, Poland 0.45; reference 1.00"]
- Statutory floors (optional): [annual full-time minimum per country, local currency, from payroll, e.g. "Spain: EUR 16,576 a year"]
- Context (optional): [e.g. "Contoso Retail, ranges refresh in January"]

STEPS
1. Resolve every role and country to Draup's exact names. A title Draup lacks gets the nearest role, said so.
2. Per role, one lookup across the reference country and all Countries: median, 10th and 90th percentiles, confidence, currency and exchange rate.
3. Per row, first match wins: missing = "Not in Draup"; Low confidence, 10th equal to the 90th, or a 10th under 40% of the median (editable default) = "placeholder"; store row with a median below that country's Statutory floor, if given = "below floor", kept out of the store index; otherwise usable.
4. Index per role and country = country median in USD ÷ reference median in USD × 100, usable rows only.
5. Store index and Office index per country = the median of that family's usable role indices; one usable role = "one role"; none = "unknown". Two roles more than 25% apart = "role-specific".
6. Split check: higher family index ÷ lower − 1 over 25% (editable default) = "split structure": one multiplier won't fit both.
7. Draup multiplier per country and family = index ÷ 100, rounded to 0.05.
8. With current multipliers, verdict per country and family, first match wins: unknown = "No data"; "one role" = "Directional"; unrounded Draup figure 10%+ above current (editable default) = "Raise"; 10%+ below = "Lower"; otherwise "Hold". Before showing a Raise or Lower (or, with no current multipliers, a Draup multiplier), pull that country's salary counts for all its roles in one lookup (the many-country figures carry none; at most 6 countries, the rest marked "unchecked"): a family resting on a role under 30 salaries becomes "Directional".

OUTPUT
- Bottom line: 2 sentences: how many countries can share one store and office multiplier, and the country furthest from market.
- Recommended next step: one action, owner and date, and the index behind it.
- "Country pay index" table: Country | Store index | Office index | Draup multiplier (store / office) | Flag. Highest office index first.
- "Against current multipliers" table (if given): Country | Current | Draup (store / office) | Gap (%) | Verdict. Raise and Lower first.
- Gaps: indices move with exchange rates, so part of any change is currency; Draup has no bonus, allowance, 13th-month or collective-agreement data; check local surveys first.
- Detail: per role and country, local median, USD, 10th–90th, confidence, exchange rate.

RULES
- Compare countries only in USD; never mix local figures.
- Indices within 5% of each other (of the higher one) are not a difference.
- Placeholder rows stay in Detail and never enter an index.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Label every figure as a country figure.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Index base pay for [Store roles] and [Office roles] in [Countries] against [Reference country], store and office roles separately; suggest a multiplier per country, flag where one can't fit both, and compare with [Current country multipliers].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with [United States of America] as the reference country and show which verdicts change.
```

```text
For the split-structure countries, show each role's 10th–90th range in local currency so I can set separate store and office multipliers.
```

```text
Add [Merchandiser] to the store roles and show whether any country's store index moves by 5 points or more.
```

```text
Run "Structure increase by country" for the four countries marked Raise.
```

```text
Turn this into a one-page note for the range committee with the method in two lines.
```

## Tips for better results

- Pick benchmark roles you employ in every country; an index built from different roles in different countries is hard to defend.
- Frontline and head-office pay often sit at different levels in lower-cost countries, so a single country multiplier tends to over-pay one group.
- Indices are in USD at Draup's exchange rate; when a currency moves sharply, re-run before the committee rather than relying on last quarter's figures.
- Base pay only: not bonus, equity or total compensation.

## Related prompts

- [Structure increase by country](../../prompts/03-pay-benchmarks/structure-increase.md): An indicative salary-structure increase for each of 2–4 countries, built from Draup's latest country inflation figure and where your midpoints sit against Draup's market medians, with the method shown so reward can adjust it.
- [Remote and relocation pay zones](../../prompts/03-pay-benchmarks/remote-zones.md): A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
