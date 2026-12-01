[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Check Draup against our salary survey

> **For up to 10 role-and-place rows, your survey median beside Draup's market median with the gap, an agree, explainable-gap, divergent or check-job-match verdict, whether the differences are systematic or role-specific, and which rows Draup supports and which to price on the survey alone.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you lock new ranges, when a survey figure looks off, or when you add Draup as a second source beside a licensed survey. Use "Market pay movement since our last review" to see how far the market moved since last cycle, and "Pay range for one role and city" for a full benchmark of a single role. | Total Rewards & Compensation, Workforce Planner & People Analytics | In-house HR & TA | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Survey rows]` | Buyer, United Kingdom, GBP 41,000; Buyer, London, GBP 48,000; Store Manager, Mexico, MXN 420,000 |
| `[Survey definition]` | Optional: annual base, aged to 1 April, large retail peers |
| `[Agreement band]` | Optional: within ±10% = agree |
| `[Context]` | Optional: survey is our primary source |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my compensation analyst checking our salary survey against Draup. Use Draup for Talent for every fact.

INPUTS (edit these)
- Survey rows: [up to 10: role, place, survey base-pay median in local currency, e.g. "Buyer, United Kingdom, GBP 41,000; Buyer, London, GBP 48,000; Store Manager, Mexico, MXN 420,000"]
- Survey definition (optional): [what the figure is and its aged-to date, e.g. "annual base, aged to 1 April, large retail peers"]
- Agreement band (optional): [default: within ±10% = agree]
- Context (optional): [e.g. "survey is our primary source"]

STEPS
1. Resolve roles and places to Draup's exact names. Survey titles may not be Draup roles: use the nearest, say so and mark the row "match check".
2. Per place, one pay lookup for all its roles: median, 10th, 90th, confidence, salaries, exchange rate, refresh date. City rows: add the national median from one country-level lookup for those roles (reuse the country row if already pulled). No city figure: use the country, labelled so.
3. Gap = survey median ÷ Draup median − 1, local currency only.
4. Verdict per row, first match wins:
   - No Draup figure = "Survey only".
   - Low confidence, 10th equal to 90th, or under 30 salaries = "Survey only (Draup thin)".
   - Survey median outside Draup's 10th–90th = "Check job match".
   - Gap within the agreement band = "Agree".
   - Gap up to twice the band (editable default) = "Explainable gap"; beyond = "Divergent".
5. Pattern: at least three usable gaps, and two-thirds of usable rows, in the same direction within 5 points of each other (editable default) = "systematic difference" (likely definition, peer group or ageing, not market); give its size. Otherwise "role-specific".
6. For each Divergent or Check job match row, the likeliest reason from what Draup shows: a broader Draup role (wide 10th–90th), a narrower survey peer group, the city premium (city vs national), or an older survey date.

OUTPUT
- Bottom line: 2 sentences: how many rows agree; systematic or role-specific differences.
- Recommended next step: one action, owner and date (e.g. "comp analyst re-matches divergent roles with the survey provider by 20 January"), and the gap behind it.
- "Survey vs Draup" table: Role, place | Survey median (local) | Draup median (local) | Gap (%) | Verdict. Divergent first; up to 10 rows.
- Pattern and reasons: one line on the pattern, then one bullet per Divergent or Check job match row.
- How to weight: 2 bullets: rows Draup supports; rows to price on the survey alone.
- Gaps: Draup covers the whole market, not your peer group; it has no pay history to check survey ageing; no 25th or 75th percentiles.
- Detail: Draup 10th–90th, confidence, salaries, refresh date, national median, USD.

RULES
- Never call either source "right": show where they agree and where to look.
- Thin rows never count toward the pattern or the bottom line.
- Never blend survey and Draup figures unless I ask.
- First pass: 10 rows in up to 3 places; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, MXN"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; one median repeated across places = placeholder: say so, list it last.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare my survey medians [Survey rows] with Draup's base-pay medians: gap per row, agree / explainable / divergent / check job match, whether gaps are systematic, and which rows to price on the survey alone. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Check job match rows, run "Find Draup's role for our job title" and re-check the gap with the better role.
```

```text
Show the same rows at the experience level our survey matched, using Draup's experience-band medians.
```

```text
Turn the systematic difference into a one-line note for our pay methodology document.
```

```text
List the rows where Draup is too thin, so I can ask the survey provider for more data there.
```

## Tips for better results

- Tell it what your survey figure is (base or total cash, aged-to date, peer group): most big gaps turn out to be definitions rather than market.
- A steady gap in the same direction across many roles usually reflects the survey peer group or ageing, so adjust once rather than row by row.
- Store and frontline titles often mean different jobs in different surveys; check the job match before you trust a large gap.

## Related prompts

- [Market pay movement since our last review](../../prompts/03-pay-benchmarks/market-movement.md): How far Draup's current market medians sit from the figures you used last cycle, per role and place, with a verdict on each, the midpoint each range needs to hold its position, and a clear warning where the comparison isn't like for like.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Find Draup's role for our job title](../../prompts/00-start-here/title-to-role.md): The Draup role that matches one of your in-house job titles, chosen from up to 3 candidates by what the job does, the skills Draup lists for it, the titles employers post under it and its pool in your place, so every other supply prompt starts from the right role.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
