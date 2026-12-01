[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Quote a placement fee from market pay

> **Placement-fee estimates for up to 5 roles built from Draup's market base pay and your fee rate, with a low-to-high fee range, a confidence label per role and a check of the client's salary budget against market.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're a staffing, search or RPO firm quoting fees on a new client brief, or checking whether a client's salary budget will support the fee you expect. Use "Recommend an offer range for a req" for offer points on the same reqs (up to 5), "Contract rates for a role" for contract and temp rates, and "Which of these roles pays more" for a plain pay comparison. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Accountant 8 years, Accounting Controller, Financial Analyst 8 years |
| `[Place]` | Dallas |
| `[Fee rate]` | 20% of first-year base |
| `[Client's base budget]` | Optional: Financial Analyst USD 105,000; Accounting Controller USD 135,000 |
| `[Minimum fee]` | Optional: USD 15,000 |
| `[Context]` | Optional: retained search for a mid-size manufacturer |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my staffing-firm pricing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 5, with years if known, e.g. Accountant 8 years, Accounting Controller, Financial Analyst 8 years]
- Place: [one city or country, e.g. Dallas]
- Fee rate: [e.g. 20% of first-year base]
- Client's base budget (optional): [per role, e.g. "Financial Analyst USD 105,000"]
- Minimum fee (optional): [e.g. USD 15,000]
- Context (optional): [e.g. "retained search for a mid-size manufacturer"]

STEPS
1. Resolve every role and Place to Draup's exact names.
2. One lookup for all Roles in Place: median, 10th and 90th, confidence, salaries, exchange rate.
3. Roles with years: one lookup per experience band (years ±1) for Draup's modelled median. A role missing from that answer: use the all-experience median, labelled "no experience figure". Floored (at, below or within 1% of the 10th): use the 10th. 5+ years and below the all-experience median: keep it, say the model is flat there, and show the fee at the all-experience median beside it.
4. Base reference: the step-3 figure if years were given, otherwise the all-experience median.
5. Fees (editable defaults):
   - Expected = Fee rate × base reference, never below the Minimum fee.
   - Low–High without years: at the estimated 25th and 75th: median − 0.53 × (median − 10th) and median + 0.53 × (90th − median).
   - Low–High with years: base reference ± 10% (an experience figure has no range).
6. Confidence, first match wins: "indicative only" = under 30 salaries, Low confidence or a 10th equal to the 90th: quote no Draup fee, use the client's budget; "directional" = 30–99 salaries; "solid" = 100+.
7. Budget, if given: % of the base reference. Under 90% (editable default) = "below market": expect a longer search; show the fee at budget too. Above the 90th = "above market": confirm the level.
8. Rank by expected fee; indicative-only roles last.

OUTPUT
- Bottom line: 2 sentences: the total expected fee and the one budget or data issue to raise with the client.
- Recommended next step: one action, owner and date (e.g. "account lead sends the fee schedule by Thursday"), and the figure behind it.
- "Fee estimates" table: Role | Base reference (local) | Expected fee | Low–High fee | Confidence. Then a total.
- "Budget check" table (if given): Role | Client budget | vs market (%) | Fee at budget.
- Client talking points: 3 bullets, base pay only.
- Gaps: fee bases that include bonus or first-year total pay will be higher; no fill-time, guarantee or fee-benchmark data; check your recent placements.
- Detail: medians and 10th–90th, experience figures, USD equivalents, formulas.

RULES
- Never present estimated percentiles as Draup figures.
- One place per answer; round fees to the nearest 100 (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Placement-fee estimates for up to 5 [Roles] (with years where known) in [Place] at [Fee rate] of base: Draup's market base, expected and low-to-high fee, confidence per role, and a check of [Client's base budget]. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the fees at [22%] and show the change in the total.
```

```text
Repeat the fee schedule for [Phoenix] and compare the totals in USD.
```

```text
Draft a one-paragraph note to the client explaining the budget gap, base pay only. Check your Draup licence before sharing Draup data outside the company.
```

```text
Run "Recommend an offer range for a req" for these roles so the client sees offer points too.
```

## Tips for better results

- Quote the fee on the base reference and show the low-to-high range; clients often accept a range more readily than a single number.
- Raise a below-market budget at intake; it is easier to adjust before the search starts than after the first declines.
- Agree with the client whether the fee base is base pay or first-year total pay; Draup's figures are base pay only.

## Related prompts

- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Contract rates for a role](../../prompts/03-pay-benchmarks/contract-rates.md): Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.
- [Price a hard-to-fill search](../../prompts/02-hiring-difficulty/search-pricing.md): A data-backed case for retained, exclusive or contingent terms on one hard search: difficulty score and drivers, pool, postings pressure, rival recruiters already posting, the experience bar, and your fee at three points of the base-pay range.
- [Which roles should our desk specialise in?](../../prompts/06-hiring-demand/desk-niche.md): An Enter / Defend / Avoid call for up to 4 candidate roles in one market, scored on posting volume and growth, how much of the market already runs through agencies, hiring difficulty (fee potential) and median base pay (fee size), with the rival agencies already working each Enter role.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
