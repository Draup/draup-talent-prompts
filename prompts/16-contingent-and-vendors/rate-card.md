[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Contract rate card for a bid

> **A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're a staffing, RPO or managed-service firm pricing a multi-role bid, or an employer building a should-cost card before a supplier renewal. Use "Contract rates for a role" to see where posted contract rates sit for one role, "Quote a placement fee from market pay" for permanent placements, and "Bill rate versus market pay" to test rates you already have. | Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation, Staffing & RPO Firms | Everyone | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Business Analyst, Java Developer, Data Engineer, DevOps Engineer, Scrum Master, Cloud Architect |
| `[Place]` | Toronto |
| `[Rate unit and hours]` | hourly at 1,950 hours a year |
| `[Levels]` | Optional: Junior 0–2 years, Mid (all experience), Senior 7–12 years |
| `[Multipliers]` | Optional: 1.3 / 1.55 / 1.8 |
| `[Bid currency]` | Optional: USD |
| `[Context]` | Optional: bank renewal, about 40 contractors |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my contract-rate pricing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 10, e.g. Business Analyst, Java Developer, Data Engineer, DevOps Engineer, Scrum Master, Cloud Architect]
- Place: [one city or country, e.g. Toronto]
- Rate unit and hours: [e.g. hourly at 1,950 hours a year; default 2,080 hours, or 220 days if daily]
- Levels (optional): [up to 3 bands, e.g. Junior 0–2 years, Mid (all experience), Senior 7–12 years]
- Multipliers (optional): [floor, target, ceiling; default 1.3 / 1.55 / 1.8]
- Bid currency (optional): [e.g. USD; default local]
- Context (optional): [e.g. "bank renewal, about 40 contractors"]

STEPS
1. Resolve each role and the place to Draup's exact names. Not a Draup role: use the nearest role and say so; flag suggested near matches. Over 10: price 10, offer more.
2. One lookup for all roles in the place: median, 10th and 90th percentiles, confidence, salaries counted, exchange rate, date updated.
3. If I gave Levels: one lookup per band, all roles together, for Draup's modelled median (an all-experience band uses step 2). First match wins: role missing = "no level figure" (blank cell; price at Mid); junior figure at, within 1% of, or below the 10th = "floored", use the 10th; senior figure below the all-experience median = "flat", use that median; senior figure above the all-experience 90th, or experience coverage a quarter or less = keep, mark "check".
4. Pay basis = annual base ÷ billable hours (or days), labelled "employee base per hour", never "contractor pay rate".
5. Bill rates = pay basis × each multiplier, rounded to whole currency units (editable default); convert to the bid currency at Draup's exchange rate if asked.
6. Flag, first match wins: "Price manually" = Low confidence, 10th equal to the 90th, under 30 salaries, or the same median as two or more other roles; "Directional" = 30–99 salaries; "Solid" = 100+.
7. If the 90th percentile exceeds 1.8 × the 10th (editable default), add "wide range: price by level".

OUTPUT
- Bottom line: 2 sentences: the card's target-rate range and the roles to price with care.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Rate card": Role | Pay basis per hour (or day) | Target bill rate | Floor–Ceiling | Flag. Sorted by target; "Price manually" rows last, without bill rates.
- "Target by level" (if Levels given; roles with a level figure): Role | Junior | Mid | Senior, noting "no level figure", "floored", "flat" or "check".
- "Notes for the bid": 2–3 bullets: what the multiplier covers (contractor premium, employer costs, overhead, margin; not split in Draup), wide-range roles, hours.
- Gaps: Draup has no bill rates, contractor pay rates, margins or statutory costs; check current rate cards.
- Detail: annual median, 10th–90th, confidence, salaries, date updated, USD; hours and multipliers.

RULES
- Multipliers are your commercial choice (editable defaults); 1.3–1.8 sits inside the Mid band of "Bill rate versus market pay". Never call the gap between pay basis and bill rate a margin.
- One place per card; for a multi-city bid, run one card per place and compare in USD.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the unit on every number (e.g. "target bill rate, CAD per hour"). Never fill gaps from memory or outside sources.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range or salary count of its own; don't pair it with the all-experience range.
- Show the salaries behind each figure; under 30 is indicative only. Identical medians across roles, a 10th equal to the 90th, or Low confidence mark a placeholder: never rank on it.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Contract rate card for up to 10 [Roles] in [Place]: Draup's market base pay per [Rate unit and hours], floor, target and ceiling bill rates at [Multipliers], rates by [Levels] if given, thin-data roles flagged. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the card with multipliers of [1.4 / 1.6 / 1.9] and show how the target column moves.
```

```text
Build the same card for our other delivery cities, such as [Montreal], one card per place, and show each role's target rate in USD with the gap to the cheapest site.
```

```text
Run "Contract rates for a role" for the role with the widest pay range to see where posted contract rates sit.
```

```text
Turn the card into a client-ready rate schedule with a short assumptions note. Check your Draup licence before publishing Draup data externally.
```

```text
For the roles flagged "Price manually", suggest the nearest Draup roles with solid pay data.
```

## Tips for better results

- Agree billable hours with the client before you price; a different number of hours changes every rate on the card.
- Bid by level when a role's pay range is wide; a single blended rate can win the bid and lose money on senior placements.
- A floor for roles you must win and a ceiling for scarce skills often fits a real bid better than one multiplier for every role.

## Related prompts

- [Bill rate versus market pay](../../prompts/16-contingent-and-vendors/bill-rate-check.md): A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise.
- [Agency or direct for this role?](../../prompts/16-contingent-and-vendors/agency-or-direct.md): A Direct, Agency or Retained call for up to 3 open reqs in one place, each backed by Draup's 0–10 difficulty score, talent pool, the share of postings placed by staffing firms and market base pay, with the fee cost at your own fee rate.
- [Contract rates for a role](../../prompts/03-pay-benchmarks/contract-rates.md): Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.
- [Quote a placement fee from market pay](../../prompts/03-pay-benchmarks/placement-fee.md): Placement-fee estimates for up to 5 roles built from Draup's market base pay and your fee rate, with a low-to-high fee range, a confidence label per role and a check of the client's salary budget against market.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
