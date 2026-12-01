[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Will this offer compress our team?

> **For one new-hire offer, which current employees in the same role and place would earn less than the newcomer despite equal or more experience, where each stands against Draup's experience-band median, and what each fix would cost.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're about to make an offer that looks high next to the existing team, or a manager worries a new hire will out-earn longer-serving staff. Use "Recommend an offer range for a req" to set the offer first, "Check staff pay against market" to review a whole team without an offer in play, and "Counter a competing offer" when a rival offer is driving the number. | Total Rewards & Compensation, Talent Acquisition Leader, HR Business Partner | In-house HR & TA | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[New-hire offer]` | Data Analyst \| Atlanta \| 3 years \| USD 88,000 |
| `[Team]` | T1, 7, USD 84,000; T2, 4, USD 86,500; T3, 2, USD 74,000; T4, 9, USD 96,000 |
| `[Squeeze margin]` | Optional: 3% (default) |
| `[Context]` | Optional: two analysts left this year; budget for fixes is tight |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reward analyst checking internal equity before an offer goes out. Use Draup for Talent for every fact.

INPUTS (edit these)
- New-hire offer: [role | place | years | base, e.g. "Data Analyst | Atlanta | 3 years | USD 88,000"]
- Team: [up to 10 people in the same role and place: code, years, base; codes only, e.g. "T1, 7, USD 84,000; T2, 4, USD 86,500"]
- Squeeze margin (optional): [default 3%]
- Context (optional): [e.g. "budget for fixes is tight"]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Benchmark for the role and place: median, 10th and 90th, confidence, salaries, exchange rate.
3. Experience medians: one lookup per band in use (editable defaults 0–2, 3–5, 6–9, 10+ years; at most 4). City empty or unchanged from its all-experience median: use the country, labelled "national". At, below or within 1% of the 10th = floored. 5+ years and below the all-experience median = flat: say so; show that median beside it.
4. Offer position = offer ÷ the hire's band median × 100.
5. For each person: vs offer = base ÷ offer × 100; vs market = base ÷ their band median × 100.
6. Flag each person, first match wins:
   - "Data thin": benchmark under 30 salaries, Low confidence or a 10th equal to the 90th: positions shown, no costs.
   - "Inverted": same or more years than the new hire and base below the offer.
   - "Squeezed": same or more years, base within the Squeeze margin above the offer.
   - "Below market": under 90% of their band median (editable default).
   - Otherwise "Clear" (fewer years and below the offer is expected).
7. Options, each with people touched and annual cost (local):
   - A. Offer at the lowest Inverted base; as % of the hire's band median, under 95% = "below market for the hire".
   - B. Raise Inverted people to the offer.
   - C. Raise Inverted and Squeezed people to offer plus margin, or their band median if higher.

OUTPUT
- Bottom line: 2 sentences: how many people the offer would invert or squeeze, and the cheapest fair option.
- Recommended next step: one action, owner and date (e.g. "HRBP takes option B to the hiring manager"), and the figure behind it.
- "Team against the offer" table: Code | Years | vs offer (%) | vs market (%) | Flag. Inverted first, then Squeezed, Below market, Clear.
- "Options" table: Option | Offer | People raised | Annual cost.
- Gaps: Draup medians describe the market, not performance, level or scope; this is not a pay-equity analysis; check job levels.
- Detail: band medians, benchmark, salaries, USD equivalents.

RULES
- Use codes only; never ask for or repeat names, gender or other personal traits.
- Never compare a person with the all-experience range.
- Costs are annual base only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Check a [New-hire offer] (role | place | years | base) against my team [Team] (code, years, base): who would earn less with equal or more experience, each person against Draup's experience-band median, and the cost of each fix. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with the offer at [USD 85,000] and show which flags change.
```

```text
Run "Check staff pay against market" for the whole team, including people outside this role.
```

```text
Draft three manager talking points for option [B], base pay only, codes only.
```

```text
Add these people and run the same check: [code, years, base].
```

## Tips for better results

- Inversions found before the offer is made are far cheaper to fix than ones staff discover later.
- Experience is only a proxy for level; confirm each flagged person's job level before costing a raise.
- If option A lands below market for the hire, the team is probably below market too; that is a range problem, not an offer problem.

## Related prompts

- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Check staff pay against market](../../prompts/03-pay-benchmarks/staff-market-check.md): For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix.
- [Keep an employee leaving for a rival](../../prompts/05-talent-competitors/keep-a-leaver.md): A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points.
- [Turn our job levels into experience bands](../../prompts/00-start-here/job-levels.md): Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
