[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# One role's pay across cities

> **A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're deciding where to hire a role, quoting pay to a candidate in another city, or testing whether a cheaper location is really cheaper. Use "Remote and relocation pay zones" to set a policy across several roles, and "Cheaper second-tier cities in a country" when you don't yet know which cities to compare. | Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer, Location Strategy & GCC | Everyone | 1–2 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Full Stack Engineer |
| `[Base city]` | Austin |
| `[Compare places]` | Chicago, Guadalajara, Krakow, Pune, Hyderabad, Manila, Portugal |
| `[Context]` | Optional: we pay USD 150,000 for this role in Austin |
| `[Reporting currency]` | Optional: EUR |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Full Stack Engineer]
- Base city: [where your pay structure is anchored, e.g. Austin]
- Compare places: [up to 8 cities or countries, e.g. Chicago, Guadalajara, Krakow, Hyderabad, Portugal]
- Context (optional): [e.g. "we pay USD 150,000 for this role in Austin"]
- Reporting currency (optional): [e.g. EUR; default USD]

STEPS
1. Resolve Role, Base city and every Compare place to Draup's exact names. Countries stay countries.
2. In one lookup, pull Draup's base pay for Role in Base city and all Compare places: median, 10th and 90th percentiles, confidence and exchange rate.
3. Check every place came back. For a missing city, pull its country once and label the row "country". If a row looks odd (e.g. under half its country's median), check its salary count once; under 100 = thin (editable default).
4. Index = place USD median ÷ Base city USD median × 100 (Draup's exchange rates). With a Reporting currency, also show each median in it: USD × Draup's rate for it; the index is unchanged.
5. Flag each row: LOW confidence; a 10th percentile under 40% of the median or a 90th over 2.5 times it (editable default) = "range unreliable".
6. If Context gives a base-city salary, translate it to each place: salary × index ÷ 100, in USD and local currency.

OUTPUT
- Bottom line: 2 sentences: the cheapest and dearest places that pass the quality check, and what it means for where you hire.
- Recommended next step: one action, owner and date (e.g. "TA lead shortlists two deep-discount cities by month end"), and the index behind it.
- "Geo pay index" table: Place | Median (local) | Median (USD or reporting currency) | Index (base = 100) | Confidence. Cheapest first; mark the base city.
- "Range check" table: Place | 10th–90th percentile (local) | Flag. Base city plus flagged rows.
- What it means: 3 bullets: real discount, marginal, too weak to act on.
- "Your salary translated" (only if Context has a salary): Place | Equivalent (local) | Equivalent (USD). Label it market-equivalent, not an offer.
- Gaps: no social costs, taxes or allowances; no experience split; no talent-supply view, so check depth first.
- Detail: exchange rates and country-level rows.

RULES
- Index bands on the whole-number index (editable default): over 110 "premium", 90–110 "near parity", 70–89 "moderate discount", 50–69 "deep discount", under 50 "offshore-level".
- Never add or average local-currency amounts across places.
- If two places in the same country differ by more than 15% in local-currency median (editable default), say so: one country rate would mislead.
- A row flagged "range unreliable", thin or LOW confidence keeps its flag and stays out of the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit on every number, and Draup's refresh month where the lookup gives one (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup median base pay for [Role] in [Base city] and up to 8 [Compare places], in local currency and USD, indexed to the base city (100), with range and confidence, cheapest first. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add Draup's talent size and projected supply growth for the three cheapest places, so I can see whether there are enough people.
```

```text
Re-run the index for [Second role] with the same places and show both roles side by side.
```

```text
Run "Offshoring savings on base pay" for a team of [N] in the cheapest place that passed the quality check.
```

```text
Draft a short note to the hiring manager explaining why the offer in [Place] is lower than in [Base city].
```

## Tips for better results

- Choose the base city where your pay structure is anchored, usually headquarters; the index then reads as a direct pay multiplier.
- Mix cities and countries freely; a country figure is a useful fallback when a smaller city has no data.
- A deep discount on a LOW-confidence figure is often a data gap, not a bargain; confirm it before building a case on it.

## Related prompts

- [Remote and relocation pay zones](../../prompts/03-pay-benchmarks/remote-zones.md): A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.
- [Offshoring savings on base pay](../../prompts/03-pay-benchmarks/offshoring-savings.md): A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
