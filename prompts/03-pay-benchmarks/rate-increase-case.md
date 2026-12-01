[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Build the case for higher rates

> **For one contract role in one market, evidence for or against a rate increase at a client review: how far posted contract rates have moved past your current rate in a year, which test increase still keeps your market position, demand and hiring-difficulty pressure, and the counter-points the client will raise.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a client or managed service provider (MSP) rate renewal, or when a client asks you to freeze or cut rates. Use "Contract rates for a role" for a one-off quote with no history, "Contract rates across several cities" to compare markets, and "Contract rate card for a bid" to price many roles at once. | Recruiter & Sourcer, Staffing & RPO Firms, Talent Acquisition Leader | Staffing & RPO firms | 4–6 min | Pay & rewards, Hiring demand, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[Place]` | Houston |
| `[Current rate]` | contractor pay USD 50 an hour |
| `[Rate period]` | hourly (weekly for travel packages) |
| `[Paid hours a year]` | Optional: 1,872 for 36-hour nursing weeks |
| `[Client]` | Optional: northwindhealth.com |
| `[Context]` | Optional: client wants rates frozen |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my staffing-firm pricing analyst for a client rate review. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role we place on contract, e.g. Registered Nurse]
- Place: [one metro or country, e.g. Houston]
- Current rate: [bill rate or contractor pay rate, and which, e.g. "contractor pay USD 50 an hour"]
- Rate period: [hourly, daily or weekly (travel packages)]
- Paid hours a year (optional): [default 2,080; 1,872 for 36-hour nursing weeks]
- Client (optional): [website, e.g. northwindhealth.com]
- Context (optional): [e.g. "client wants rates frozen"]

STEPS (about 13 lookups; 14 with a Client)
1. Resolve Role and Place; find any Client by website (wrong organisation: retry once by name, show both, ask me).
2. Windows: Recent = latest 6 complete months; Year-ago = same months a year earlier. Print both.
3. Posted rates: in each window, count pay-stating postings for Role in Place in the Rate period. Nursing on weekly: count postings titled "travel nurse" or "travel RN" instead; travel packages are often untagged to the role. Under 30 in either window (editable default) = directional; under 10 = stop.
4. Employee benchmark for Role in Place: median, 10th–90th, confidence, salaries. Employee equivalent = median ÷ paid hours, ÷ 220 days or ÷ 52 weeks.
5. Shares, both windows: Rate-period postings starting at or above (a) Current rate and (b) 1× the employee equivalent, ÷ that window's Rate-period postings. Shift = Recent − Year-ago share, in points.
6. Ask test, Recent window: share starting at or above Current rate +6%; test +3% only if +6% fails (editable). An increase "holds our position" if that share is no more than 1 point (editable default) below the Year-ago share at Current rate.
7. Demand pressure: monthly postings, last 24 complete months by date (last 12 vs previous 12, growth %); hiring difficulty (band, top two drivers); Client's postings for Role, both windows from one monthly count.
8. Verdict, first match wins (editable defaults): Not enough data = step 3 stopped; Strong = shift at Current rate +5 points or more, with postings growth −5% or better or difficulty 5+; Moderate = shift at Current rate or 1× +3 points or more; Weak = shift at Current rate −3 points or worse, or postings down 10%+ with difficulty under 5; Hold = the rest.

OUTPUT
- Bottom line: 2 sentences: the verdict and the largest test increase that holds our position (or none).
- Recommended next step: one action, owner and date (e.g. "account manager tables a +3% ask by 15 January"), and the figure behind it.
- "Rate evidence": Measure | Year-ago | Recent | Shift. Rows: Rate-period postings; share at or above Current rate, 1× and each test increase (Recent only).
- "Market pressure": postings growth, difficulty, client postings, employee benchmark.
- Counter-evidence: one line on what a client will raise (falling postings, thin data).
- Gaps: no bill rates, margins, MSP caps or contractor pay records in Draup; weekly packages may include stipends; check your own rate history.
- Detail: counts per cut-off and window, hours, exchange rate.

RULES
- Use the Rate-period count only; never turn a count from one pay period into a share of another.
- Never call the employee equivalent a bill or contract rate, or the gap above it a margin.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency, with USD at Draup's rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries or Low confidence = indicative only.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Growth comes from two explicit windows; leave out the partial current month.
- Keep to about 450 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Place], compare posted contract rates (last 6 months vs a year earlier) with our [Current rate] per [Rate period]: how strong is the case for an increase, and does +3% or +6% hold our position?
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run the ask test with increases of +4% and +8% and show which still hold our position.
```

```text
Run the same review for weekly travel packages for this role in the same market.
```

```text
Write a one-page rate-review note for the client from this evidence, in client-facing wording. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Contract rates across several cities" for this role to see whether the client's market is rich or lean against nearby metros.
```

## Tips for better results

- Lead the client conversation with the posted-rate shift and the hiring-difficulty band; falling postings are the point a client will raise first, so address it up front.
- Pay rates and bill rates move together only if your markup holds; run the review on the contractor pay rate and apply your markup afterwards.
- Travel nursing packages are often posted under travel job titles rather than the nursing role, so the weekly view usually needs the travel-title count.
- Six-month windows smooth out a single busy month; rerun a quarter later before a second ask.

## Related prompts

- [Contract rates for a role](../../prompts/03-pay-benchmarks/contract-rates.md): Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.
- [Contract rates across several cities](../../prompts/03-pay-benchmarks/contract-rate-map.md): For one role you place on contract, a map of up to 4 cities showing where posted hourly and weekly rates run richest or leanest against local staff base pay, so you know where to send available contractors and what to quote.
- [Contract rate card for a bid](../../prompts/16-contingent-and-vendors/rate-card.md): A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price.
- [Bill rate versus market pay](../../prompts/16-contingent-and-vendors/bill-rate-check.md): A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
