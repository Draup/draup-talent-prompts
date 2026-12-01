[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Check staff pay against market

> **For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Pay review season, a retention scare or an equity check on a team. Use "Recommend an offer range for a req" for new hires, "Audit our pay ranges against market" to test the ranges themselves rather than people, "Pay by years of experience" for the full ladder of one role, and "Will this offer compress our team?" to test one new-hire offer against the current team. | Total Rewards & Compensation, HR Business Partner | In-house HR & TA | 4–6 min | Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Employees]` | E1, Data Analyst, Atlanta, 6, USD 82,000; E2, Data Analyst, Atlanta, 2, USD 70,000; E3, Human Resources Business Partner, Chicago, 10, USD 105,000 |
| `[Market thresholds]` | Optional: below 90% = below market; above 110% = above market |
| `[Context]` | Optional: two resignations on this team last quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my pay-review analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Employees: [up to 10 rows: code, role, city, years, annual base; codes only, e.g. "E1, Data Analyst, Atlanta, 6, USD 82,000"]
- Market thresholds (optional): [default: under 90% of the experience median = below; over 110% = above]
- Context (optional): [e.g. "two resignations on this team last quarter"]

STEPS
1. Resolve every role and city to Draup's exact names.
2. For each employee, pull Draup's modelled median for their years ±1 (within 0–20), role and city; shared role, city and band = one lookup. No city figure: use the country, labelled "country". No experience figure in either (common for thin or Low-confidence roles; a figure identical to the all-experience median counts as none): show the all-experience median in Detail only, mark the ratio "no level match" and the priority "review", never "no action".
3. Per role and city, pull the all-experience median, 10th, 90th and confidence.
4. Market ratio = employee base ÷ experience median × 100.
5. Flag each employee with the Market thresholds. An experience median at, below or within 1% of the all-experience 10th percentile is "floored": the ratio may flatter them. 5+ years and an experience median below the all-experience median = "flat": show that median in Detail.
6. Pull Draup's hiring difficulty per role and city (one lookup per city).
7. Priority: below market and High or Very High difficulty = "fix first"; below market otherwise = "review"; at or above market = "no action"; no difficulty score = "review".
8. Cost to fix: raise per below-market employee to the lower threshold and to the experience median; totals by currency.

OUTPUT
- Bottom line: 2 sentences: how many are below market; who to fix first.
- Recommended next step: one action, owner and date, and the ratio behind it.
- "Market position" table: Employee | Role, city | Years | Base vs experience median (%) | Priority. Fix first, then review, then no action.
- "Cost to fix" table: Currency | To threshold | To experience median | Employees.
- "Difficulty by role and city" table: Role | City | Difficulty (0–10, band) | Main driver.
- Gaps: Draup medians describe the market, not performance or internal equity; check job matching and compa-ratios.
- Detail: experience medians and all-experience benchmarks.

RULES
- Use employee codes only; never ask for or repeat names.
- Never compare an employee with the all-experience median or range.
- First pass: at most 8 experience lookups; name employees left for a second pass.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Employees] (code, role, city, years, base pay), compare each with Draup's experience-band median for that role and market, flag below 90% or above 110%, add hiring difficulty and rank retention fixes with the cost to fix. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with a 95% threshold and show who moves into review.
```

```text
For the fix-first employees, run "Who pays most for this role" in their city to see which employers might be recruiting them.
```

```text
Draft a short pay-committee note for the fix-first cases, base pay only, using employee codes.
```

```text
Add these employees and re-run the full table: [Employees].
```

## Tips for better results

- Use employee codes, never names; the analysis needs only role, city, years and base pay.
- Group the review by team: employees sharing a role, city and experience band share one lookup, which keeps big reviews quick.
- A floored experience figure means Draup's model is flat at that level; lean on your own data for those cases.

## Related prompts

- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.
- [Keep an employee leaving for a rival](../../prompts/05-talent-competitors/keep-a-leaver.md): A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
