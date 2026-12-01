[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Build our annual market data file

> **A fixed-column market data file for up to 10 job codes in one country and up to 2 cities: Draup's median, 10th–90th percentiles, salaries, confidence, refresh date and a usable, thin, indicative or placeholder flag per row, as a table and a paste-ready comma-separated block you can load and keep as next cycle's baseline.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the start of the annual range cycle, when you need Draup's figures in one consistent format for your range workbook, or to save this year's cut so next year's comparison is like for like. Use "Audit our pay ranges against market" to test existing ranges, "Check Draup against our salary survey" to compare with a survey, and "Country pay index for a global structure" for country multipliers. | Total Rewards & Compensation, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Country]` | Spain |
| `[Cities]` | Optional: Madrid, Barcelona |
| `[Roles]` | RT-110 Store Manager; RT-120 Cashier; HO-310 Category Manager; HO-320 Inventory Analyst |
| `[Levels]` | Optional: HO-310 = 3–6 years |
| `[Cycle label]` | FY27 range refresh, November cut |
| `[Context]` | Optional: Contoso Retail; loads into our range workbook |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation data analyst building this cycle's market data file. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [one country, in full, e.g. Spain]
- Cities (optional): [up to 2 you price separately, e.g. Madrid, Barcelona]
- Roles: [up to 10, each with your job code, e.g. "RT-110 Store Manager; RT-120 Cashier; HO-310 Category Manager; HO-320 Inventory Analyst"]
- Levels (optional): [years a code is priced at, e.g. "HO-310 = 3–6 years"; default: all-experience only]
- Cycle label: [e.g. "FY27 range refresh, November cut"]
- Context (optional): [e.g. "Contoso Retail; loads into our range workbook"]

STEPS
1. Resolve every role and place to Draup's exact names. A title that is not a Draup role gets the nearest role, marked "stand-in"; if several fit equally, ask.
2. One lookup for all Roles at country level: median, 10th and 90th percentiles, confidence, reported salaries, exchange rate and refresh date.
3. One lookup per City, same fields. No city row = "Not in Draup" for that city; never copy the country figure into it.
4. If Levels is given: one lookup per place and band. A role missing from it, or a median identical to its all-experience median, has no level figure: write "no level figure", cell empty. A level median at or within 1% of the all-experience 10th percentile is "floored".
5. Usability flag per row, first match wins: no data = "Not in Draup"; Low confidence, a 10th equal to the 90th, or a median repeated across places = "placeholder"; under 30 salaries = "indicative"; under 100 salaries (editable default) = "thin"; otherwise "usable". If confidence and salary count disagree, the weaker sets the flag.
6. USD median = local median ÷ Draup's exchange rate, to the nearest 10.

OUTPUT
- Bottom line: 2 sentences: how many rows are usable, and the codes to price from another source.
- Recommended next step: one action, owner and date (e.g. "reward analyst sends the placeholder codes to the survey vendor by 15 December"), and the count behind it.
- "Market data file" table: Code | Draup role | Place (city or country) | Median (local) | Flag. Country rows only, usable first, up to 10; city rows in the file block.
- File block: the same rows as plain comma-separated text with a header row, ready to paste into a spreadsheet, columns in this order: Cycle, Job code, Draup role, Stand-in (Y/N), Place, Place level, Currency, Median, 10th percentile, 90th percentile, Median (USD), Exchange rate, Salaries, Confidence, Refresh date, Level years, Level median, Flag. No thousands separators; empty cells stay empty, never zero.
- Notes: up to 4 bullets: stand-ins, floored or missing level figures, cities 15+ points off that city's typical gap to the country (editable default).
- Gaps: no 25th or 75th percentile and no pay history; check job matches against your survey codes.
- Detail: names resolved and anything left out.

RULES
- Table and file block carry the same figures, to whole units; never restate one differently.
- Each row carries its own refresh date.
- First pass: 10 roles, 1 country, 2 cities; offer the next batch with the same columns so blocks append.
- Remind me once to save the file block: next cycle it is the baseline for "Market pay movement since our last review".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit on every number and label it city or country. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the nearest role, else write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words plus the file block.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a market data file labelled [Cycle label] for [Roles] (with job codes) in [Country] and [Cities]: Draup median, 10th–90th, salaries, confidence, refresh date and a usability flag per row, plus a comma-separated block to paste and save. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the next 10 codes for [Country] with the same columns so I can append them.
```

```text
Run the same codes for [Next country] and keep the column order identical.
```

```text
For the placeholder and indicative rows, suggest the nearest Draup role with usable data and show its figures beside the original.
```

```text
Add the level figures for [Code] at [years] and mark any that come back floored or missing.
```

```text
Turn the flags into a one-paragraph data-quality note for the range committee.
```

## Tips for better results

- Keep your own job code in every row: it is the key that joins Draup's figures to your workbook and to next year's file.
- Save each cycle's block with its date; Draup shows current figures, so a stored cut is the only like-for-like baseline next year.
- Batch by country rather than by role: one country's figures share a currency and usually a refresh date.
- Treat stand-in rows as job-match questions for your survey vendor, not as final prices.

## Related prompts

- [Market pay movement since our last review](../../prompts/03-pay-benchmarks/market-movement.md): How far Draup's current market medians sit from the figures you used last cycle, per role and place, with a verdict on each, the midpoint each range needs to hold its position, and a clear warning where the comparison isn't like for like.
- [Check Draup against our salary survey](../../prompts/03-pay-benchmarks/survey-check.md): For up to 10 role-and-place rows, your survey median beside Draup's market median with the gap, an agree, explainable-gap, divergent or check-job-match verdict, whether the differences are systematic or role-specific, and which rows Draup supports and which to price on the survey alone.
- [Check Draup's coverage of your markets](../../prompts/00-start-here/coverage-check.md): A Strong / Usable / Thin rating of Draup's pay, talent size, hiring difficulty and job-posting data for each of your roles in each place, with a fallback for every weak spot.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
