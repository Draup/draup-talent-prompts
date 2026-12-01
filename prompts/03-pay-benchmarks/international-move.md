[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Relocation offer for an international hire

> **Destination-market offer points for a candidate moving between countries, with the origin and destination experience-band medians, the USD gap and what the move means against the candidate's current base.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're hiring someone who will move from one country to another (for example an internationally recruited nurse or an engineer transferring to a new hub) and need a destination base offer. Use "Remote and relocation pay zones" for a standing pay-zone policy or moves within one zone map, "Recommend an offer range for a req" for a local hire, "Offshoring savings on base pay" for whole-team cost cases, and "Source countries for international recruitment" to choose the countries first. | Recruiter & Sourcer, Total Rewards & Compensation, Talent Acquisition Leader | Everyone | 2–4 min | Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[Origin]` | Manila |
| `[Destination]` | Toronto |
| `[Candidate experience]` | 5 years |
| `[Candidate's current base]` | Optional: PHP 420,000 |
| `[Internal band at destination]` | Optional: CAD 82,000–102,000 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my international mobility and offers advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Registered Nurse]
- Origin: [city or country moving from, e.g. Manila]
- Destination: [city or country of the new job, e.g. Toronto]
- Candidate experience: [years, e.g. 5]
- Candidate's current base (optional): [annual, origin currency, e.g. PHP 420,000]
- Internal band at destination (optional): [e.g. CAD 82,000–102,000]

STEPS
1. Resolve Role, Origin and Destination to Draup's exact names.
2. One lookup for Role in both places: median, 10th and 90th, confidence, salaries, exchange rate. City under 30 salaries or empty in step 3? Use its country, labelled.
3. One lookup for Role in both places with Candidate experience ±1 year: Draup's modelled median in each. At, below or within 1% of that place's 10th = floored: use the 10th. 5+ years yet below that place's all-experience median: keep it, flag the flat model, show that median.
4. Hiring difficulty for Role in Destination: score and band.
5. Destination offer points (editable defaults):
   - Floor = Destination experience reference, never below its 10th.
   - Target = Floor + 0% (Low, Moderate), 5% (High) or 10% (Very High).
   - Stretch = Floor × (estimated 75th ÷ median) for High or Very High, otherwise Floor + 5%; never below Target or above the 90th. Estimated 75th ≈ median + 0.53 × (90th − median).
6. Gap: Destination ÷ Origin experience reference, both in USD, as a multiple.
7. Current base, if given: its % of the Origin experience reference, then Target ÷ current base in USD. Below 1.0 = "pay cut in USD": suggest a one-off relocation package rather than a base above the Destination evidence.
8. Price the base to the Destination market only, never origin pay plus uplift.

OUTPUT
- Bottom line: 2 sentences: the destination offer and what it means for the candidate in USD.
- Recommended next step: one action, owner and date and the figure behind it.
- "Destination offer points" table: Point | Base (local) | USD | vs experience reference (%) | Note.
- "Origin vs destination" table: Measure | Origin (local, USD) | Destination (local, USD). Rows: all-experience median (10th–90th), experience reference, confidence and salaries.
- What it means: 3 bullets: the USD gap, the change vs current base, where the band sits.
- Gaps: no cost-of-living, tax, housing, visa, licensing or relocation-allowance data; check your mobility policy and registration rules (e.g. nursing).
- Detail: rates, formulas.

RULES
- Compare in USD unless both places share a currency (e.g. EUR).
- Never present estimated percentiles as Draup figures.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, CAD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Destination offer for a [Role] with [Candidate experience] moving from [Origin] to [Destination]: origin and destination experience medians, the USD gap, offer points priced to the destination market, and the change against [Candidate's current base]. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with [Calgary] as the destination and compare the offer points in USD.
```

```text
Run "Remote and relocation pay zones" for [Role] so we have a standing policy for future moves.
```

```text
Draft a short, base-pay-only explanation of the offer for the candidate. Check your Draup licence before sharing Draup data outside the company.
```

```text
Show the same comparison for [8] years of experience.
```

## Tips for better results

- Price to the destination market; anchoring on origin pay tends to create pay gaps with local peers that are hard to fix later.
- When the move is to a lower-cost country, a one-off relocation package is usually easier to justify than a base above the local market.
- For licensed professions, the time to register in the destination often matters more to the start date than the offer itself.

## Related prompts

- [Remote and relocation pay zones](../../prompts/03-pay-benchmarks/remote-zones.md): A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Source countries for international recruitment](../../prompts/07-recruiting-and-sourcing/source-countries.md): For one role, up to 3 source countries per pass compared on talent pool and projected growth, base pay in USD against your destination market, how hard the role is to hire at home, and labour-market basics, with a verdict per country and the ethical-recruitment checks to run first.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
