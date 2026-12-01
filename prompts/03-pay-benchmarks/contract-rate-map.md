[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Contract rates across several cities

> **For one role you place on contract, a map of up to 4 cities showing where posted hourly and weekly rates run richest or leanest against local staff base pay, so you know where to send available contractors and what to quote.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You redeploy contractors or travel staff coming off assignment, or price the same role for clients in several cities. Use "Contract rates for a role" for one city in depth (several cut-offs and your own rate), "Contract rate card for a bid" for many roles in one city, and "One role's pay across cities" for employee salaries only. | Recruiter & Sourcer, Staffing & RPO Firms, Talent Acquisition Leader | Staffing & RPO firms | 4–6 min | Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[Places]` | Phoenix, Dallas, Charlotte, Seattle |
| `[Hours]` | 1,872 a year for 36-hour nursing weeks; weekly view uses 52 weeks |
| `[Our rates]` | Optional: Phoenix USD 2,100 a week; Dallas USD 58 an hour |
| `[Context]` | Optional: 12 travel nurses coming off assignment in January |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my contingent-workforce pricing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role you place on contract, e.g. Registered Nurse]
- Places: [up to 4 metros in one country, e.g. Phoenix, Dallas, Charlotte, Seattle]
- Hours: [paid hours a year, e.g. 2,080; 1,872 for 36-hour nursing weeks]
- Our rates (optional): [e.g. "Phoenix USD 2,100 a week"]
- Context (optional): [e.g. "12 travel nurses come off assignment in January"]

STEPS (first pass: 4 places, about 3 lookups each; then offer more)
1. Resolve Role and places to Draup's exact names. One country per map.
2. One lookup for all places: employee benchmark for Role (median annual base, 10th–90th, confidence, exchange rate). Employee equivalents: hourly = median ÷ Hours; weekly = median ÷ 52. Label them "employee base per hour / per week", never "contract rate".
3. Per place: pay-stating postings for Role by pay period (last 12 months); for nursing, the weekly view also counts postings titled "travel nurse" or "travel RN", often untagged to the role. Use the hourly and weekly (travel and fixed-term packages) views.
4. Per place and view: postings whose rate starts at or above 1× the employee equivalent (whole currency units). Share = that count ÷ the view's postings.
5. Outside the US, run step 4 twice: the cut-off as typed and converted to USD at Draup's rate. Readings over 10 points apart: show both as a range, call the place directional and leave it out of the verdict.
6. Map average per view = mean share across places with 30+ postings. Verdict per place and view, first match wins (editable defaults): Not shown = under 10 postings; Thin = 10–29; Rich = 10+ points above the map average; Lean = 10+ points below; In line = the rest.
7. Our rates (if given): each as a multiple of its employee equivalent; do most postings in that view start above it?
8. Offer a 1.5× cut-off for Rich places as a second pass.

OUTPUT
- Bottom line: 2 sentences: where contract rates run richest and leanest against local staff pay, naming the view.
- Recommended next step: one action, owner and date and the share behind it.
- "Rate map": Place | Employee base per hour; per week | Hourly postings (share at or above 1×) | Weekly postings (share at or above 1×) | Verdict (hourly / weekly). Rich first.
- "Where to point the desk": 2–3 bullets: where to send available contractors, where to hold your rate (Our rates, if given, as a multiple), where data is thin.
- Gaps: posted rates may include agency margin and, in weekly packages, untaxed stipends; Draup has no bill rates or contractor pay records.
- Detail: medians, 10th–90th, confidence, counts, hours, exchange rate.

RULES
- Hourly and weekly are different markets (local per-diem and staff contracts vs travel packages): never compare one view's share with the other's, and never turn a count from one pay period into a share of another.
- Never call the employee equivalent, or the gap above it, a bill rate or a margin.
- This benchmark has no salary count: before quoting on it, check it with "Pay range for one role and city".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Identical medians across places, a 10th equal to the 90th, or Low confidence mark a placeholder: say so and never rank on it.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] across [Places] (up to 4 cities in one country), where do posted hourly and weekly contract rates (last 12 months) most often start above local staff base pay? Rich, In line, Lean or Thin per city.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the 1.5× cut-off for the two Rich cities so I can see how far the top of the market runs.
```

```text
Check the benchmark behind our biggest city with salary counts and confidence before we quote.
```

```text
Which employers post the most weekly-rate jobs for this role in the richest city? Flag staffing and travel firms.
```

```text
Run the same map for Licensed Practical Nurse in the same cities.
```

```text
Turn the rate map into a one-paragraph note for our recruiters. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Hourly and weekly postings often describe different work (local per-diem shifts vs travel packages), so read each column on its own.
- Set Hours to your real paid hours; 36-hour nursing weeks raise the hourly equivalent by about a tenth against a 40-hour default.
- A city where weekly packages run rich but hourly rates run lean often signals a travel market with lower local staff pay; quote by view, not one city-wide number.
- Keep a map to one country; cross-border rates are clearer as two maps compared in USD.

## Related prompts

- [Contract rates for a role](../../prompts/03-pay-benchmarks/contract-rates.md): Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.
- [Contract rate card for a bid](../../prompts/16-contingent-and-vendors/rate-card.md): A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price.
- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- [Which employers to market a candidate to](../../prompts/07-recruiting-and-sourcing/market-candidate.md): For up to 5 anonymised candidate profiles, the in-house employers posting that profile now in the candidate's city, which of them are new or ramping up, and how hard the role is to hire there, so you know where to send each profile first.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
