[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Location decision memo

> **A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Leadership must sign off a site for a new team or centre and wants one page, not a deck. Use "Two cities head to head" or "Shortlist cities for a new hub" first if you are still finding candidates, and "Own centre or partner: decision memo" once the city is set and the question is build or outsource. | CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Candidate cities]` | Guadalajara, Bogotá, Kuala Lumpur |
| `[Team]` | 25 Financial Analysts, 15 Accountants |
| `[Timeline]` | fully staffed within 12 months |
| `[Comparison location]` | Optional: Dallas, where the work sits today |
| `[Must-haves]` | Optional: Spanish-speaking, overlap with US Central time |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy adviser writing a decision memo. Use Draup for Talent for every fact.

INPUTS (edit these)
- Candidate cities: [2–3 cities, e.g. Guadalajara, Bogotá, Kuala Lumpur]
- Team: [up to 3 roles with headcount, e.g. 25 Financial Analysts, 15 Accountants]
- Timeline: [e.g. fully staffed within 12 months]
- Comparison location (optional): [where the work sits today, e.g. Dallas]
- Must-haves (optional): [e.g. Spanish-speaking, overlap with US Central time]

STEPS
1. Resolve cities and roles to Draup's exact names.
2. Per city, one lookup each for all roles: talent size (95% range, growth/yr, projected) and hiring difficulty with drivers. If a role shows no size or only "fewer than 50", use the country figure and label it.
3. Base pay: one lookup per role across all cities and the comparison location (median, 10th–90th percentile, confidence, USD; no salary counts here: say so). No city row, or a placeholder: use the country and label it.
4. Team cost per city: headcount × median base pay, summed, in USD; show the saving or premium versus the comparison location.
5. Competition: postings for these roles in each city, last 12 months (sum across industries), and the share from IT-services and professional-services employers.
6. One side-by-side lookup for the cities and their countries: unemployment, cost-of-living index, corporate tax, crime index.
7. Score each city (editable defaults) on its tightest role (that role's headcount ÷ its pool): under 2% Green, 2–5% Amber, over 5% Red; hardest role Very High = Red, High = Amber. Recommend the cheapest city with no Red, never on placeholder or missing pay; if all have a Red, the least risky, with a mitigation.

OUTPUT
- Bottom line: 2 sentences: the recommended city and why; name any must-have it may fail.
- Recommended next step: the decision to request ("Approve [city] for [team] by [date]") and one action with owner.
- "Options compared": City | Tightest role, share of its pool (R/A/G) | Hardest role (0–10, band) | Annual base cost (USD; vs comparison) | Postings, last 12 months.
- "Why [city]": 3 bullets, fact → implication.
- "Risks and mitigations": up to 3 bullets.
- Gaps: rents, incentives, visas, labour law and language skills are not in Draup.
- Detail: Role | City | Talent size (range; growth) | Difficulty (drivers) | Median base pay (local, USD, 10th–90th, confidence); then country basics.

RULES
- Must-haves Draup can't measure go in the memo as assumptions, never as scores.
- Write "annual base pay only" next to every cost figure.
- Call a band good or bad only when the direction is clear (lower crime is better).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Postings: last 12 months; separate IT-services and consulting employers from in-house hirers.
- Label every location figure city or country; tax and inflation are country figures. No city-level data: use the country and say so.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Decision memo: put [Team] in one of [Candidate cities] within [Timeline]. Compare talent pool, hiring difficulty, annual base-pay cost vs [Comparison location], local competition and country basics; recommend one, list risks and the decision to take.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [City] as a fourth option and re-score all four.
```

```text
For the recommended city, which employers post most for these roles, and which of them are IT-services or staffing firms?
```

```text
Show junior, mid and senior availability for [Role] in the recommended city.
```

```text
Turn this memo into one slide for the executive committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give real headcount per role; the tightest role's share of its own pool often does most of the work in this memo.
- A large share of postings from IT-services and consulting firms usually means you compete with vendors for the same people; that is worth a sentence in the risks.
- Keep must-haves that Draup can't measure in the memo as explicit assumptions so the committee sees them.
- If a city falls back to country figures for several roles, treat its scores as provisional and say so in the recommendation.

## Related prompts

- [Own centre or partner: decision memo](../../prompts/17-executive-briefings/captive-or-partner-memo.md): A one-page memo on whether to staff a block of work in one city with your own centre or an outsourcing partner: talent pool and difficulty per role, your own annual base-pay cost, how strongly service providers already hire these roles there, what peers do, a lean with the reasons, risks and the decision to take.
- [Board brief on a talent market](../../prompts/17-executive-briefings/board-market-brief.md): A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- [Two cities head to head](../../prompts/04-location-strategy/head-to-head.md): A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
