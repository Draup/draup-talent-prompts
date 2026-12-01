[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Hourly equivalents for frontline roles

> **Draup's annual base pay for store, warehouse and other frontline roles turned into hourly equivalents at your standard hours, by place, with the 10th–90th range, salaries behind each figure, a flag where part-time pay may drag the low end down, and your current rates placed against market.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Setting or reviewing hourly rates for stores, distribution centres, contact centres or care settings, planning peak-season hiring, or quoting temp rates. Use "Contract rates for a role" for hourly rates quoted in contract postings, "One role's pay across cities" for salaried roles across places, and "Pay range for one role and city" for one salaried benchmark. Use "Pay zones across our store network" to set metro pay zones for a whole store estate. | Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Warehouse Associate, Cashier, Shop Assistant, Store Manager |
| `[Places]` | Dallas, Chicago, United Kingdom |
| `[Standard hours]` | Optional: 2,080 a year (40 × 52); United Kingdom 1,950 |
| `[Our rates]` | Optional: Warehouse Associate USD 18.50 in Dallas; Cashier USD 15.00 in Dallas |
| `[Statutory minimum]` | Optional: the adult legal minimum per place, from payroll |
| `[Context]` | Optional: peak-season hiring of 300 associates across two distribution centres |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my frontline pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 frontline roles, e.g. Warehouse Associate, Cashier, Shop Assistant, Store Manager]
- Places: [up to 3 cities or countries, e.g. Dallas, United Kingdom]
- Standard hours (optional): [paid full-time hours a year, per place if they differ; default 2,080 (40 × 52), e.g. "United Kingdom 1,950"]
- Our rates (optional): [current hourly rates, e.g. "Warehouse Associate USD 18.50 in Dallas"]
- Statutory minimum (optional): [the legal minimum hourly rate per place for adult workers, from your payroll or legal team]
- Context (optional): [e.g. "peak hiring of 300"]

STEPS
1. Resolve every role and place to Draup's exact names. Frontline titles often map to a differently named Draup role ("Retail Associate" to Shop Assistant): use the nearest role and say so.
2. Per place, one lookup for all Roles: annual median, 10th, 90th, confidence, salaries, exchange rate. No city figure: use the country, labelled "country".
3. Hourly equivalent = annual 10th, median and 90th ÷ that place's Standard hours. Label figures "annual base ÷ hours", never "hourly rate".
4. A 10th under 60% of the median (editable default) suggests part-time pay in the data: flag "low end may include part-time pay" and quote the median, not the 10th. If Statutory minimum is given and Draup's hourly median or 10th is below it, flag "below legal minimum: figure likely mixes part-time, youth or older pay", never recommend a rate below the minimum, and treat that row as indicative.
5. Manager or lead role in Roles: show its hourly equivalent as a multiple of each frontline role in the same place; skip placeholder or indicative rows.
6. If Our rates are given: each as % of Draup's hourly median, and where it sits (below the 10th, 10th–median, median–90th, above the 90th).

OUTPUT
- Bottom line: 2 sentences: the market hourly figure per place for the main role; whether our rates keep up.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Hourly equivalents" table: Role | Place | Median per hour (local) | 10th–90th per hour | Flag. Grouped by place; up to 12 rows.
- "Our rates vs market" (if given): Role | Place | Our rate | vs median (%) | Position.
- What it means: 3 bullets: rates that trail, distorted low ends, supervisor gap.
- Gaps: Draup has no hourly pay, shift premiums, overtime, collective-agreement scales or minimum wage; check payroll before setting rates.
- Detail: annual figures, hours used per place, exchange rates, salaries.

RULES
- Divide by the hours I give; never assume part-time hours.
- Compare places with different currencies only in USD per hour; keep local currency in the main table.
- Round to two decimals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Hourly equivalents for [Roles] in [Places]: Draup's annual base divided by [Standard hours], with the 10th–90th range, salaries behind each figure, a part-time flag, and [Our rates] placed against market. Annualised base only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Fourth place] and show where our rate sits there.
```

```text
Re-run with 1,820 standard hours (35 a week) for the stores and compare.
```

```text
For Warehouse Associate, run "One role's pay across cities" across our distribution-centre cities.
```

```text
Draft the hourly pay line for our peak-season job ad. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Use the paid hours your payroll actually uses for a full-time year; the hourly figure moves a lot with that one number.
- Country-wide frontline figures often have a long low tail from part-time pay; a metro figure is usually steadier.
- Check the legal minimum wage yourself before quoting any rate; Draup doesn't hold it.
- Nursing and care roles are often paid on collective-agreement scales; compare the scale's hourly step with Draup's median rather than setting a new rate.

## Related prompts

- [Contract rates for a role](../../prompts/03-pay-benchmarks/contract-rates.md): Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.
- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- [Plan a seasonal frontline hiring peak](../../prompts/09-workforce-planning/seasonal-peak.md): For high-volume frontline roles (store, warehouse, contact centre), the months the market's hiring peaks in both of the last two years, how much temporary and part-time hiring the market uses, your peak as a share of the pool and of peak postings, base pay with an hourly estimate, and a month-by-month hiring calendar.
- [Contract rate card for a bid](../../prompts/16-contingent-and-vendors/rate-card.md): A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
