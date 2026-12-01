[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Audit our pay ranges against market

> **For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Annual range review, new pay-transparency rules, or a leader saying your ranges are behind. Use "Check staff pay against market" for individual employees' pay, "Is our posted pay range competitive?" for one range against rival job postings, "Draft pay ranges for a job family" to build ranges from scratch, and "Market pay movement since our last review" to see how far the market moved against last cycle's figures. | Total Rewards & Compensation, HR Business Partner | In-house HR & TA | 4–6 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Ranges]` | R1, Data Analyst, Chicago, USD 75,000–105,000, 12; R3, Supply Chain Analyst, United Kingdom, GBP 32,000–44,000, 9 |
| `[Levels]` | Optional: R1 and R2 = 4–7 years |
| `[Thresholds]` | Optional: midpoint under 95% of market = lag; over 105% = lead |
| `[Context]` | Optional: new pay-transparency rules start next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Ranges: [up to 10 rows: code, role, place, minimum–maximum, headcount (optional), e.g. "R1, Data Analyst, Chicago, USD 75,000–105,000, 12; R3, Supply Chain Analyst, United Kingdom, GBP 32,000–44,000, 9"]
- Levels (optional): [years a range is meant for, e.g. "R1 and R2 = 4–7 years"; default: all-experience median]
- Thresholds (optional): [default: midpoint under 95% of market = lag; over 105% = lead]
- Context (optional): [e.g. "new pay-transparency rules start next quarter"]

STEPS
1. Resolve every role and place to Draup's exact names.
2. Per place, one lookup for all its roles: median, 10th and 90th percentiles, confidence, salaries and exchange rate. No city figure: use the country, labelled "country".
3. Where Levels gives years, pull Draup's modelled median for those years. A role missing from that lookup, or a figure identical to its all-experience median, has no level figure: try the country once, else use the all-experience median labelled "no level figure" and set the position to "directional"; "floored" if at, below or within 1% of the all-experience 10th percentile; "odd curve" if a band starting at 5+ years comes back below the all-experience median: use the all-experience median as the reference for that row and say so.
4. Midpoint = (minimum + maximum) ÷ 2. Market ratio = midpoint ÷ reference × 100; reference = the level median if pulled, else the all-experience median.
5. Position (first match wins): no Draup figure = "unknown"; placeholder, floored or thin (under 100 salaries or Low confidence, editable default) = "directional", left out of totals; under the lag threshold = "lag"; over the lead threshold = "lead"; otherwise "match".
6. Edge check, all-experience rows only: minimum below Draup's 10th percentile or maximum above the 90th, and by how much (%). Spread = maximum ÷ minimum − 1.
7. Cost to move each lagging midpoint to market = (reference − midpoint) × headcount, totalled by currency; blank where headcount is missing.

OUTPUT
- Bottom line: 2 sentences: how many ranges lag, match or lead, and the one to fix first.
- Recommended next step: one action with an owner and a date, and the ratio behind it.
- "Range audit" table: Code | Role, place | Midpoint (local) | vs market (%) | Position. Lag first, then lead, match, directional, unknown.
- "Cost to move" table: Currency | Ranges lagging | Uplift per head (lowest–highest) | Total.
- Edge and spread notes: up to 4 bullets.
- Gaps: a range can match market while people sit low in it: check compa-ratios next.
- Detail: reference per row (level or all-experience; city or country), salaries, USD equivalents.

RULES
- Without Levels, warn that the range may target another level.
- Use range codes and headcounts only; never employee names or individual pay.
- First pass: 10 ranges in up to 3 places; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Audit [Ranges] (code, role, place, minimum–maximum, headcount) against Draup: each midpoint as % of the market median or the [Levels] median, lag/match/lead, edges outside the 10th–90th, and the cost to fix lagging ranges. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with Levels for every range and show which positions change.
```

```text
For the lagging ranges, run "Set pay positioning by hiring difficulty" so I know where leading the market is worth it.
```

```text
Run "Check staff pay against market" for the people in [Range code], using employee codes.
```

```text
Draft a short pay-committee note on the ranges to move this cycle, with the cost to move.
```

## Tips for better results

- Add the years each range is meant for: an experienced-hire range compared with the all-experience median often looks further behind than it is, and a junior range looks better.
- Headcount turns a list of gaps into a budget; even rough numbers help the conversation.
- Ranges whose maximum sits above Draup's 90th percentile are worth a look before you publish them under pay-transparency rules.

## Related prompts

- [Check staff pay against market](../../prompts/03-pay-benchmarks/staff-market-check.md): For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix.
- [Is our posted pay range competitive?](../../prompts/03-pay-benchmarks/posted-range-check.md): How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
