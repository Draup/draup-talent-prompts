[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Check an adviser's city report

> **A claim-by-claim check of a site-selection adviser's city report against Draup (talent pools, base pay, hiring difficulty, postings, peer centres and place figures), with a Consistent / Directional / Material gap verdict on each and the questions to send back.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a consultant, real-estate adviser or the city's investment agency has handed you a city report and you must vouch for its numbers before a board or steering committee. Use "Check Draup against our salary survey" when the outside source is a pay survey covering many roles, and "One-page city talent profile" when you want Draup's own view of the city without an outside report. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Talent supply, Pay & rewards, Hiring difficulty, Hiring demand, Company workforce, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Hyderabad |
| `[Adviser's claims]` | Data Analyst pool 40,000; Underwriter median base pay INR 7 lakh; 30 insurers run centres here |
| `[Industry (optional)]` | Insurance |
| `[Context (optional)]` | board meets in 3 weeks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my location-strategy analyst checking an outside adviser's numbers. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [the city the report covers, e.g. Hyderabad]
- Adviser's claims: [up to 8 numbers, each with its role or topic, e.g. "Data Analyst pool 40,000; Underwriter median base pay INR 7 lakh; 30 insurers run centres here"]
- Industry (optional): [for peer-centre claims, e.g. Insurance — skip if you ran the start-here prompt]
- Context (optional): [e.g. "board meets in 3 weeks"]

STEPS
1. Search each report title in full before taking a nearest role. A title that isn't a Draup role gets the nearest role, said; that claim is "Not comparable".
2. Type each claim: talent pool, pay, hiring difficulty, postings, peer centres or place (cost of living, inflation, governance). Anything else (rents, incentives, forecasts) is "Outside Draup".
3. Pull only what the claims need (about 6 lookups): pools for all roles in one pull; base pay for all roles in one pull; difficulty in one pull; city postings, one role per lookup (up to 2), given as a monthly average over the last 12 months (× 12 for a yearly figure); Industry companies with a capability centre in the city, plus all companies with one; place figures (city, else country, labelled).
4. Gap = adviser ÷ Draup − 1; for pools, also test Draup's 95% range.
5. Verdict per claim (rules below) and a likely reason for any gap (role definition, one industry vs all, total vs base pay, city boundary, date).

OUTPUT
- Bottom line: 2 sentences: how far to trust the report, and the claim that would change the decision if wrong.
- Recommended next step: one action (which claims go back to the adviser, by when) and the gap behind it.
- "Claim check": Claim | Adviser | Draup (window, unit) | Gap | Verdict. Largest gap first, up to 8 rows.
- "Questions for the adviser": up to 4, each tied to a claim.
- Gaps: what Draup can't settle; ask for the adviser's source and date.
- Detail: ranges, confidence, salary counts, difficulty drivers.

RULES
- Verdict, first match wins (editable defaults): Outside Draup (type not covered); Not comparable (different measure, e.g. total pay vs base pay, a company count vs a job count, or a stand-in role); Not in Draup (no row, a pool under 50, or placeholder pay); Consistent (pool inside Draup's 95% range, a difficulty word in Draup's band, or any other figure within ±15%); Directional (gap 15–40%, or a difficulty word one band away); Material gap (gap over 40% either way, or two or more bands away).
- Placeholder pay = LOW confidence, under 30 salaries, or a 10th percentile equal to the median.
- Peer centres: Draup counts companies whose main industry is Industry with a tagged centre in the city; advisers often count wider sets. Show both Draup counts; unmatched definitions are "Not comparable".
- A city claim checked against a country figure is at best "Directional".
- Never call the adviser wrong; say where sources differ and why.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, city and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling, nearest role or wider area, then write "Not in Draup".
- Put the window and unit on every number (e.g. "median annual base pay, INR"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then offer to continue.
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers; one location at a time.
- Label every location figure city or country. Governance, inflation and tax are country figures.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Check [up to 8 adviser claims] for [City] against Draup's talent pools, base pay, difficulty, postings and peer-centre counts: gap and verdict per claim, and questions to send back to the adviser.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite the Claim check as a short note to the adviser asking them to reconcile the Material gaps, with their source and date for each.
```

```text
Run the same check on the adviser's second-choice city with these claims: [paste claims].
```

```text
For the claims marked Not comparable, show Draup's figure on the adviser's definition where Draup has one (for example the all-financial-services centre count).
```

```text
Turn the Claim check into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Ask the adviser for each number's source, date and role definition before the meeting; most gaps come from definitions, not errors.
- Advisers often quote total cost or total pay; Draup's pay is base pay only, so compare like with like.
- A pool claim inside Draup's 95% range is as close as two models usually get; spend your time on the Material gaps.
- Keep the questions courteous; the aim is a shared number for the board, not a scorecard on the adviser.

## Related prompts

- [Check Draup against our salary survey](../../prompts/03-pay-benchmarks/survey-check.md): For up to 10 role-and-place rows, your survey median beside Draup's market median with the gap, an agree, explainable-gap, divergent or check-job-match verdict, whether the differences are systematic or role-specific, and which rows Draup supports and which to price on the survey alone.
- [One-page city talent profile](../../prompts/04-location-strategy/city-profile.md): A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.
- [Industry peers with centres in a city](../../prompts/04-location-strategy/industry-centres.md): How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.
- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_talent_demand_across_locations`, `get_universe_companies_count`, `demographics_data`

Status: **tested live**. Prompt id: `location-adviser-report-check`.

</details>

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
