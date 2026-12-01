[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Counter a competing offer

> **A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A candidate tells you a named employer has offered them a specific base pay and you must respond within a day or two. Use "Who pays most for this role" to see what rivals pay across the market, "Recommend an offer range for a req" to build offer points (one req or up to 5) before any rival offer exists, and "Keep an employee leaving for a rival" when the person already works for you. | Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation | Everyone | 2–4 min | Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[City]` | Chicago |
| `[Candidate experience]` | 5 years |
| `[Rival employer]` | Capital One (adatumbank.com) |
| `[Rival offer]` | USD 150,000 base |
| `[Our current offer]` | USD 128,000 |
| `[Internal band]` | Optional: USD 115,000–145,000 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my offer-negotiation advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Engineer]
- City: [city or country, e.g. Chicago]
- Candidate experience: [years, e.g. 5]
- Rival employer: [name and website, e.g. Capital One (adatumbank.com)]
- Rival offer: [annual base, e.g. USD 150,000]
- Our current offer: [annual base, e.g. USD 128,000]
- Internal band (optional): [e.g. USD 115,000–145,000]

STEPS
1. Resolve Role, City and Rival employer to Draup's exact names. If the company returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Benchmark for Role in City: median, 10th and 90th, confidence, salaries, exchange rate.
3. Experience reference: Draup's modelled median for Candidate experience ±1 year. At, below or within 1% of the 10th = floored: use the 10th.
4. Hiring difficulty for Role in City: score, band, top driver.
5. Rival's reported pay: search Draup's employer pay list for Role in City for the Rival employer and its parent brand; if the list is too long to read in full, say so. No City list: try the country once, labelled "national". A figure exactly equal to the market median, 10th or 90th = "not employer-specific".
6. Experience stretch = experience reference × (estimated 75th ÷ median), never above the 90th; estimated 75th ≈ median + 0.53 × (90th − median).
7. Recommendation, first match wins (editable defaults):
   - Rival offer not confirmed as base = "Clarify first".
   - Our offer at or above it = "Hold: we already lead".
   - Above the 90th = "Verify first": a market outlier; confirm it is base.
   - Above the band maximum = "Escalate" for approval; give the gap.
   - At or below the experience stretch: "Beat" (+2%, within the band) if High or Very High, else "Match".
   - Above it: "Escalate" if High or Very High, else "Hold": lead with non-pay strengths.
8. Rival offer over 15% (editable default) above the rival's reported median on 30+ salaries: flag it: possibly total pay.

OUTPUT
- Bottom line: 2 sentences: the recommendation and the figure that decides it.
- Recommended next step: one action, owner and date (e.g. "recruiter requests match approval today"), and the figure behind it.
- "Offer comparison" table: Measure | Base (local) | Rival offer as % of it. Rows: experience reference, all-experience median, experience stretch, rival's reported median (salaries), Our current offer, band maximum; then hiring difficulty (score, band, top driver).
- Gaps: no offer, sign-on or bonus data; check the offer letter.
- Detail: USD, exchange rate, formulas.

RULES
- Never present estimated percentiles as Draup figures.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show the salaries behind each figure; under 3 = anecdotal, under 30 = indicative only, never the basis for advice.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply).
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
A [Role] candidate in [City] with [Candidate experience] holds a [Rival employer] offer of [Rival offer] against our [Our current offer]: compare it with Draup's experience median and the rival's reported pay; recommend match, beat, escalate or hold. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with the rival offer at [USD 145,000] and show whether the recommendation changes.
```

```text
Run "Who pays most for this role" in [City] so I can see which other employers the candidate may be talking to.
```

```text
Draft the recruiter's call script for this counter, base pay only, in under 120 words. Check your Draup licence before sharing Draup data outside the company.
```

```text
Run "Benefits rivals advertise for a role" for [Rival employer] so I can answer the non-pay side.
```

## Tips for better results

- Ask the candidate whether the rival figure is base pay or includes bonus, sign-on or allowances (in some markets offers are quoted as total cost to the employer); that one question often settles the counter.
- Big employers have many reported salaries, so their figure is a steadier check than a small firm's; treat thin rows as a hint, not proof.
- If the recommendation is Hold, lead with the reasons people stay: role scope, team and flexibility, rather than a smaller pay bump.

## Related prompts

- [Who pays most for this role](../../prompts/03-pay-benchmarks/by-employer.md): Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Keep an employee leaving for a rival](../../prompts/05-talent-competitors/keep-a-leaver.md): A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points.
- [Check our graduate offer package](../../prompts/12-campus-and-early-careers/offer-check.md): A verdict on your graduate offer in one place: base pay against the junior market figure, the benefits juniors see most in postings, and where named rivals score weakest on pay, growth and flexibility, with three concrete changes.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
