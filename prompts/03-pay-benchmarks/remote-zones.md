[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Remote and relocation pay zones

> **A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're setting or refreshing a remote or hybrid pay policy, or someone is relocating and you need the adjusted salary. Use "One role's pay across cities" for a single role's index, "City pay versus national pay" for one city against its national median, and "Relocation offer for an international hire" for one candidate moving between countries. Use "Pay zones across our store network" to zone a national store or branch network from Draup's own metro list, and "Country pay index for a global structure" for country multipliers. | Total Rewards & Compensation, HR Business Partner, Location Strategy & GCC | In-house HR & TA | 2–4 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Benchmark roles]` | Data Analyst, Product Manager, Java Developer |
| `[Base]` | San Francisco (or a country for a national base, e.g. United States) |
| `[Cities]` | New York, Austin, Denver, Raleigh, Phoenix, Atlanta |
| `[Zone cut-offs]` | Optional: Zone 1 = 95+, Zone 2 = 85–94, Zone 3 = 75–84, Zone 4 = under 75 |
| `[Relocation]` | Optional: USD 140,000, Product Manager, San Francisco to Denver |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards policy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Benchmark roles: [2–4 roles that represent the workforce, e.g. Data Analyst, Product Manager, Java Developer]
- Base: [the city or country your pay structure is anchored to, e.g. San Francisco]
- Cities: [up to 8, e.g. New York, Austin, Denver, Raleigh, Atlanta]
- Zone cut-offs (optional): [default: Zone 1 = 95 or more, Zone 2 = 85–94, Zone 3 = 75–84, Zone 4 = under 75]
- Relocation (optional): [salary, role and move, e.g. USD 140,000, Product Manager, San Francisco to Denver]

STEPS
1. Resolve Benchmark roles, Base and Cities to Draup's exact names; say which were used.
2. For each benchmark role (one lookup per role), pull Draup's base pay in Base and all Cities: median, 10th and 90th percentiles, confidence and exchange rate.
3. Index per role and city = city median in USD ÷ Base median in USD × 100.
4. Basket index per city = the average of its role indices, leaving out LOW-confidence rows.
5. Disagreement: if a city's highest and lowest role indices differ by more than 10 points (editable default), flag it "role-specific".
6. Zone each city from its basket index using the Zone cut-offs.
7. Relocation (if given): adjusted salary = salary × destination index ÷ origin index, using that role's own index if it is a benchmark role, otherwise the basket index; say which; show the change in local currency and %.

OUTPUT
- Bottom line: 2 sentences: how many zones the cities fall into and the one city that breaks the pattern.
- Recommended next step: one action with an owner and a date (e.g. "reward lead circulates the draft zone map to HRBPs by the 20th"), and the index behind it.
- "Pay zones" table: City | Basket index | Zone | Roles used | Flag. Highest index first.
- "Index by role" table: City | one column per benchmark role. Up to 10 rows.
- "Relocation" (if given): one line with the adjusted salary, the % change and the index used.
- Policy notes: 3 bullets: where one zone fits all roles, where role-specific differentials are needed, which cities are too thin to zone.
- Gaps: these are market-pay zones, not cost-of-living or tax zones; check local pay-transparency rules before posting ranges by zone.
- Detail: medians in local currency and USD, confidence, exchange rates.

RULES
- A city missing for a role is left out of that role's column and basket.
- Round indices to whole numbers and show medians to the nearest USD 1,000.
- A relocation cutting pay by more than 10% (editable default) gets a one-line note on a phase-in or one-off adjustment, for me to decide.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit on every number, and Draup's refresh month where the lookup gives one (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Pay zones for [Cities] against [Base] from Draup median base pay for [Benchmark roles]: index per role and city, basket index, zone, role disagreements, and the adjusted salary for [Relocation]. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [City] and [City] to the zone map and tell me which zone each lands in.
```

```text
Re-run with the national figure as the base instead of [Base] and compare the zones.
```

```text
For the role-specific cities, show each role's 10th–90th range so I can set role-level differentials.
```

```text
Draft a one-page remote pay policy summary from these zones for the HR leadership team.
```

## Tips for better results

- Pick benchmark roles that cover your workforce mix; one technical and one business role is often enough to start.
- Run it once with headquarters as the base and once with the national figure; the second suits a national pay structure.
- Cities flagged role-specific are where a single zone will under-pay one group and over-pay another.

## Related prompts

- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- [City pay versus national pay](../../prompts/03-pay-benchmarks/city-vs-national.md): For up to 10 roles, the city median beside the national median with each role's premium or discount, a verdict per role and a suggested city differential, so you know whether a national pay structure works there.
- [Hybrid and remote evidence for leadership](../../prompts/17-executive-briefings/flex-policy-evidence.md): An evidence page for a hybrid or remote policy decision: the explicitly remote share of job ads at you and up to 3 peers, the market floor for your key roles, and Draup's Work Design & Flexibility employee score for each company, with a read-out and three implications.
- [Other cities to source from](../../prompts/07-recruiting-and-sourcing/other-cities.md): A ranked list of other cities in the country where people in your role live, with Draup profile counts and local base pay against your home city, so you can open remote or relocation searches where the pool is deep and pay expectations fit.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
