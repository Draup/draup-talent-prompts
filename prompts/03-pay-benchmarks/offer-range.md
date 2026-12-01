[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Recommend an offer range for a req

> **Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A req is open and you need an offer range before the first candidate conversation, a candidate has named a number, or you carry up to 5 open reqs before a pipeline review or client call. Use "Counter a competing offer" when the candidate holds a rival offer, "Pay range for one role and city" for a benchmark without offer advice, "Set pay positioning by hiring difficulty" to set lead or match policy across several roles, "Check staff pay against market" for people already on the payroll, and "Will this offer compress our team?" before an offer lands above current staff. | Talent Acquisition Leader, Recruiter & Sourcer, Total Rewards & Compensation | Everyone | 2–4 min | Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Reqs]` | Product Manager \| Seattle \| 6 \| USD 158,000 (one req); or up to 5 lines, e.g. Data Engineer \| Austin \| 3; Financial Analyst \| Dallas \| 8 \| USD 115,000 |
| `[Pay policy]` | Optional: target the market median; up to the 75th percentile for hard-to-hire roles |
| `[Internal bands]` | Optional: Product Manager USD 135,000–175,000 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting compensation advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Reqs: [1–5, one per line: role | place | candidate's years | ask or current base (optional), e.g. "Product Manager | Seattle | 6 | USD 158,000"]
- Pay policy (optional): [default: step 4]
- Internal bands (optional): [per role, e.g. "Product Manager USD 135,000–175,000"]

STEPS
1. Resolve roles and places (see standard rules).
2. Per place, one pay lookup for all its roles (median, 10th, 90th, confidence, salaries, exchange rate) and one difficulty lookup (score, band, top driver).
3. Experience reference: Draup's modelled median for the years ±1; one lookup per place and band. City empty or unchanged from its all-experience median: use the country's experience median with its 10th and 90th, labelled "national". Role missing: all-experience median, "no experience figure". At, below or within 1% of the 10th = floored: use the 10th. 5+ years below the all-experience median = flat: show that median beside it.
4. Offer points (editable defaults; Pay policy overrides):
   - Floor = experience reference, never below the 10th.
   - Target = Floor + 0% (Low, Moderate), 5% (High) or 10% (Very High). Flat, or floored at 5+ years: at least halfway from Floor to the all-experience median.
   - Stretch = Floor × (estimated 75th ÷ median) for High+, else Floor + 5%; never below Target or above the 90th. Estimated 75th ≈ median + 0.53 × (90th − median).
5. Flag each req, first match wins: "Data thin" (under 30 salaries, Low confidence, 10th = 90th, or no difficulty score: no offer points); "Over band" (Target above the band maximum); "Under band" (Stretch below the band minimum: open there); "Ask above Stretch"; "Decline risk" (High+ difficulty and an ask above Target); else "On track". Sort by flag, then difficulty.

OUTPUT
- Bottom line: 2 sentences: the offer (several reqs: how many close at Target) and what needs approval.
- Recommended next step: one action, owner and date, and the figure behind it.
- "Offer points" table. One req: Point | Base (local) | USD | vs experience reference (%) | Risk (Floor: declines likely if High+; Target: competitive; Stretch: check peer pay; over band: approval). Several: Req (role, place, years) | Floor | Target | Stretch (local) | Flag.
- "Evidence" table: Req | Median (10th–90th) | Experience reference | Difficulty (score, band, top driver) | Salaries, confidence.
- Asks: one line each: % of experience reference, inside the band or not.
- One req: 3 talking points.
- Gaps: no sign-on, acceptance or collective-agreement data; years are not levels.
- Detail: USD, exchange rates, formulas.

RULES
- First pass: 5 reqs, 3 places; say what was left out.
- Label estimated percentiles "estimated".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 100 = directional, lean on the band; under 30 = indicative only, never the basis for advice.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Keep to about 450 words (550 for several reqs) including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Offer points for 1–5 reqs [Reqs] (role | place | years | ask, optional): floor, target and stretch base pay from Draup's benchmark, experience median and hiring difficulty, a flag per req, talking points for one req. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with [8] years of experience for the [Product Manager] req and show how the offer points move.
```

```text
Take the req flagged first and give me the one-req view: risk at each point and three manager talking points.
```

```text
Turn this into five base-pay-only talking points for my first candidate call, ending with the verbal offer at Target. Check your Draup licence before sharing Draup data outside the company.
```

```text
Run "Who pays most for this role" in [City] so I know which rivals the candidate may compare us with.
```

```text
Add these reqs and run them the same way: [role | place | years | ask].
```

## Tips for better results

- Give each candidate's real years of experience; the experience figure usually moves the offer more than the overall range, and when it sits at the bottom of the range, hiring difficulty and the ask matter more.
- Batch reqs by city where you can: reqs in the same place and experience band share lookups, so the run stays quick.
- Share the Evidence table with the hiring manager; it often settles a 'the market is higher' debate quickly, and the flag column orders your approval requests.
- Where pay follows a collective-agreement scale, as for many nursing roles, the scale step usually sets the offer; use Draup to show where that step sits against the market.

## Related prompts

- [Counter a competing offer](../../prompts/03-pay-benchmarks/counter-offer.md): A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
