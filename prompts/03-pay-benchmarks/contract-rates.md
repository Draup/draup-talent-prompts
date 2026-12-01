[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Contract rates for a role

> **Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're pricing a contractor or temp, quoting a bill or pay rate to a client, or checking whether a contract rate will attract applicants. Use "Is our posted pay range competitive?" for annual salary ranges in postings, "Hourly equivalents for frontline roles" for employee hourly figures, "Pay range for one role and city" for the employee benchmark alone, "Bill rate versus market pay" to test a supplier's rates, and "Contract rate card for a bid" for many roles at once. | Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation, Staffing & RPO Firms | Everyone | 2–4 min | Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Place]` | Chicago |
| `[Rate period]` | Optional: hourly (default: whichever of hourly or daily more pay-stating postings use) |
| `[Our rate]` | Optional: USD 65 an hour |
| `[Paid hours, days or weeks a year]` | Optional: 2,080 hours; 220 days; 52 weeks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my contingent-workforce pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Engineer]
- Place: [city or country, e.g. Chicago]
- Rate period (optional): [hourly, daily or weekly (travel and fixed-term packages); default: whichever more pay-stating postings use]
- Our rate (optional): [e.g. USD 65 an hour]
- Paid hours, days or weeks a year (optional): [default 2,080 hours, 220 days or 52 weeks; 1,872 hours for 36-hour nursing weeks]

STEPS
1. Resolve Role and Place.
2. Count pay-stating postings by pay period; for nursing, also count postings titled "travel nurse" or "travel RN" (often untagged to the role).
3. Pick the Rate period: hourly, daily or weekly, never annual or monthly. Under 30 postings in it (editable default) = directional; under 10 = too thin: stop and say so.
4. Employee benchmark for Role in Place: median, 10th and 90th, confidence, salaries, exchange rate. Employee equivalent = median ÷ paid hours (or days, or weeks), labelled "employee base ÷ hours", never "contract rate".
5. Cut-offs: 100%, 150% and 200% of the employee equivalent (editable defaults), in whole currency units, plus Our rate. Count Rate-period postings whose rate starts at or above each, and those topping out at or below Our rate. Ranges crossing a cut-off count in neither. Share = count ÷ Rate-period postings.
6. Outside the US, run the step-5 start counts twice: cut-offs as typed and converted to USD at Draup's rate. Readings more than 10 points apart (editable default): show both as a range, call it directional, never pick one.
7. Middle of the market: say "most posted rates start between X and Y", where Y is the lowest cut-off that fewer than half of postings start at or above and X the cut-off below it; if half or more start at or above 200%, say "most start above 2×"; if fewer than half start at or above 100%, say "most start below 1×".
8. Our rate: share starting above and topping out below it, and its multiple of the employee equivalent.

OUTPUT
- Bottom line: 2 sentences: where most posted contract rates sit against the employee equivalent, and whether Our rate keeps up.
- Recommended next step: one action, owner and date (e.g. "account manager quotes at least USD 67 an hour this week"), and the share behind it.
- "Posted rates vs employee equivalent" table: Cut-off | Multiple of employee equivalent | Postings starting at or above | Share. Our rate as its own row.
- Context: pay-stating postings by period, the employee benchmark.
- What it means: 2 bullets: the contractor premium the market shows, and any currency or thin-data caution.
- Gaps: Draup benchmarks employee base pay, not contractor or bill rates; posted rates may include agency margin and, in weekly packages, untaxed stipends; check your placements and rate cards.
- Detail: counts per cut-off for each reading, hours or days used, exchange rate.

RULES
- Shares use Rate-period postings only.
- Never call the employee equivalent a contract or bill rate.
- Never turn a count from one pay period into a share of another.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data.
- Put the window and the unit on every number (e.g. "hourly-rate postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Benchmark: show the salaries behind it; under 30 or Low confidence = indicative only.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Place], where do hourly or daily rates in contract postings (last 12 months) sit against Draup's employee base-pay equivalent, and where does [Our rate] fall? US figures are firmest. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with our rate at [USD 72 an hour] and show the new shares.
```

```text
Repeat this for [Second place] and compare the employee equivalents in USD.
```

```text
Run "Is our posted pay range competitive?" for the permanent version of this role.
```

```text
Write the rate line for our contract job ad. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Contract rates usually sit above the employee equivalent because contractors carry their own gaps between assignments and benefits; the multiple column shows by how much.
- US postings state pay most consistently; elsewhere read the answer as a range and lean on the employee benchmark.
- If very few postings state a rate, widen the place to the country before drawing conclusions.

## Related prompts

- [Is our posted pay range competitive?](../../prompts/03-pay-benchmarks/posted-range-check.md): How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment.
- [Hourly equivalents for frontline roles](../../prompts/03-pay-benchmarks/hourly-frontline.md): Draup's annual base pay for store, warehouse and other frontline roles turned into hourly equivalents at your standard hours, by place, with the 10th–90th range, salaries behind each figure, a flag where part-time pay may drag the low end down, and your current rates placed against market.
- [Bill rate versus market pay](../../prompts/16-contingent-and-vendors/bill-rate-check.md): A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise.
- [Contract rate card for a bid](../../prompts/16-contingent-and-vendors/rate-card.md): A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
