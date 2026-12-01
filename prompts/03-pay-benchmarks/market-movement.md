[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Market pay movement since our last review

> **How far Draup's current market medians sit from the figures you used last cycle, per role and place, with a verdict on each, the midpoint each range needs to hold its position, and a clear warning where the comparison isn't like for like.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The annual range refresh starts and you need to know how far the market moved since last year's benchmarks. Use "Audit our pay ranges against market" to test today's ranges without a baseline, "Structure increase by country" to turn positions into a per-country increase, and "Draft pay ranges for a job family" to rebuild ranges from scratch. | Total Rewards & Compensation, HR Business Partner | In-house HR & TA | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Baseline]` | Data Analyst \| United Kingdom \| GBP 41,000 \| Draup, Nov last year; Supply Chain Analyst \| India \| INR 1,120,000 \| salary survey, Oct last year |
| `[Range midpoints]` | Optional: Data Analyst UK GBP 43,000; Supply Chain Analyst India INR 1,150,000 |
| `[Movement threshold]` | Optional: ±3% (default) |
| `[Context]` | Optional: next year's ranges, Contoso Retail analytics and supply-chain teams |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reward analyst running the annual range refresh. Use Draup for Talent for every fact.

INPUTS (edit these)
- Baseline: [up to 8 rows: role | place | last cycle's market median | source and date, e.g. "Data Analyst | United Kingdom | GBP 41,000 | Draup, Nov last year"; works best with last cycle's Draup figures: a survey baseline gives a gap, not movement]
- Range midpoints (optional): [per row, e.g. "Data Analyst UK GBP 43,000"]
- Movement threshold (optional): [default ±3%]
- Context (optional): [e.g. "next year's ranges, Contoso Retail analytics team"]

STEPS
1. Resolve every role and place to Draup's exact names. Keep each row's level (city or country).
2. Per place, one lookup for all its roles: median, 10th and 90th, confidence, salaries, exchange rate and refresh month.
3. Currency: a baseline not in Draup's local currency = "currency mismatch": no movement; ask me for the local figure.
4. Movement = (Draup median ÷ baseline − 1) × 100.
5. Verdict per row, first match wins:
   - "Data thin": under 30 salaries, Low confidence or a 10th equal to the 90th: movement shown in Detail only.
   - "Not like for like": baseline from another source than Draup, role name or place level: movement shown, no verdict (it mixes method and market).
   - "Check": beyond ±25% (editable default): likely a data or method change; confirm first.
   - "Moved up": at or above +threshold. "Moved down": at or below −threshold. Otherwise "Flat".
6. Midpoints, if given: last cycle's position = midpoint ÷ baseline × 100. Midpoint to hold that position = Draup median × position ÷ 100. Change needed = new ÷ current midpoint − 1. Only for Moved up, Moved down and Flat rows.
7. Per country: median movement across its Moved up, Moved down and Flat rows, with the count; under 3 rows: no country figure.

OUTPUT
- Bottom line: 2 sentences: how far the market moved overall and where ranges need to move first.
- Recommended next step: one action, owner and date (e.g. "reward lead adds the two Moved-up UK midpoints to the January update"), and the movement behind it.
- "Market movement" table: Role, place | Last cycle (local) | Now (local, refresh month) | Movement (%) | Verdict. Moved up first, then Moved down, Flat, Check, Not like for like, Data thin.
- "Midpoint to hold position" table (if midpoints given): Role, place | Midpoint now | Position last cycle (%) | Midpoint to hold | Change (%).
- Country lines: median movement and row count.
- Gaps: Draup holds today's figures, not past ones, so movement mixes real market change with Draup's data refresh and method; no merit or increase-budget data; check your survey vendors.
- Detail: 10th–90th, salaries, confidence, USD equivalents, Data thin rows.

RULES
- Never call movement "inflation" or a merit budget.
- Never compute movement across currencies, or between a city and a country figure.
- A gap under 1 point between two rows is not a difference.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare my last-cycle market medians [Baseline] with Draup's current medians: movement % per role and place, a verdict, the midpoint that keeps each range's position, and where the comparison isn't like for like. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add these rows from last cycle and run them the same way: [role | place | median | source and date].
```

```text
Run "Audit our pay ranges against market" with our full range table for the rows that moved up.
```

```text
Run "Structure increase by country" for [United Kingdom, India] using these positions.
```

```text
Turn this into a one-page note for the pay committee, Moved-up rows first, with the like-for-like caveat stated once.
```

## Tips for better results

- Keep the Draup figures you pull this year with their refresh month; next year's comparison is only like for like if you do.
- A survey baseline and a Draup figure often differ by method alone; treat the first year's comparison as a calibration, not a trend.
- Look at the country median movement before single rows; one odd role rarely justifies moving a whole structure.

## Related prompts

- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Structure increase by country](../../prompts/03-pay-benchmarks/structure-increase.md): An indicative salary-structure increase for each of 2–4 countries, built from Draup's latest country inflation figure and where your midpoints sit against Draup's market medians, with the method shown so reward can adjust it.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
