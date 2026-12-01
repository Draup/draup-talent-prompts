[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pay zones across our store network

> **A draft geographic pay-zone map for a national store network: each metro's median base pay for your main store roles as a percentage of the national median, a zone per metro, role-specific and placeholder metros flagged, and moves against your current zones.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You set store or branch pay by zone (for example a London or big-city premium) and are refreshing the zone map in the annual cycle or opening stores in new metros. Use "City pay versus national pay" for many roles in one city, "Remote and relocation pay zones" for office roles and individual relocations, and "Hourly equivalents for frontline roles" to turn the zone medians into hourly rates. | Total Rewards & Compensation, HR Business Partner, Location Strategy & GCC | In-house HR & TA | 4–6 min | Pay & rewards, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Country]` | United Kingdom |
| `[Store roles]` | Cashier, Store Manager, Merchandiser |
| `[Our store metros]` | Optional: Greater London, Greater Manchester, Kent, Bristol, Glasgow |
| `[Zone cut-offs]` | Optional: A 110+, B 100–109, C 90–99, D under 90 |
| `[Current zones]` | Optional: London A, Manchester B, Kent C |
| `[Context]` | Optional: Contoso Retail, new zone map from April |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reward analyst setting geographic pay zones for a national store network. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [in full, e.g. United Kingdom]
- Store roles: [1–3 roles covering most store headcount, e.g. Cashier, Store Manager, Merchandiser]
- Our store metros (optional): [up to 10, e.g. Greater London, Greater Manchester, Kent, Bristol, Glasgow; default: Draup's top metros for the first role]
- Zone cut-offs (optional): [metro median as % of national; default A 110+, B 100–109, C 90–99, D under 90]
- Current zones (optional): [e.g. "London A, Manchester B, Kent C"]
- Context (optional): [e.g. "Contoso Retail, new zone map from April"]

STEPS
1. Resolve the country, roles and metros to Draup's exact names. Store titles may not be Draup roles ("Retail Associate" to Shop Assistant): use the nearest role and say so.
2. Per role, one lookup of Draup's top 15 metros in the country: median base pay and modelled talent size. "Rest of" areas are regional remainders.
3. Per role, one lookup for the national figure plus Our store metros (or the top 10 from step 2): median, 10th and 90th, confidence.
4. Per role and metro, first match wins: missing = "national rate"; Low confidence or a 10th equal to the 90th = "placeholder"; metros sharing the same median (to the unit, even when their 10th and 90th differ) = "repeated figure: placeholder"; talent size under 500 (editable default) = "small pool: indicative". Placeholders never set a zone. If the national figure is Low confidence or repeated by a metro, flag that role's indices.
5. Index per role and metro = metro median ÷ national median × 100.
6. Basket index = median of the metro's usable role indices; none = "unknown". Role indices more than 10 points apart (editable default) = "role-specific".
7. Zone each metro by basket index; unknown metros stay on the national rate.
8. If Current zones are given: "Move up" or "Move down" only when the basket index is 3+ points past the cut-off, else "Same (borderline)" or "Same".

OUTPUT
- Bottom line: 2 sentences: how many zones the network needs and the metro whose zone most needs to change.
- Recommended next step: one action, owner and date, and the index behind it.
- "Draft pay zones" table: Metro | Basket index | Zone | Change (if given) | Flag. Highest index first; up to 12 rows.
- "Index by role" table: Metro | one column per role. Up to 10 rows.
- Gaps: Draup has no store-level pay, shift premiums, minimum or living wage or collective-agreement scales; metro medians can mix full-time and part-time pay; check payroll and local agreements first.
- Detail: per role and metro, median, 10th–90th, confidence; national figure; talent size (modelled estimate).

RULES
- Indices compare a metro with its own national median only.
- A gap under 3 index points between two metros is not a difference.
- Talent size is context only: never rank or zone on it.
- First pass: 3 roles, 12 metros; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit on every number (e.g. "annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and metro I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Store roles] in [Country], index each metro's median base pay to the national median, group metros into pay zones using [Zone cut-offs], flag placeholders and compare with [Current zones].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with cut-offs of [115 / 105 / 95] and show which metros change zone.
```

```text
Add [Leeds] and [Cardiff] to our store metros and tell me which zone each lands in.
```

```text
Turn the zone medians into hourly equivalents at [1,950] hours with "Hourly equivalents for frontline roles".
```

```text
Draft a one-page note for retail operations explaining the new zones and the method.
```

## Tips for better results

- Zone on the roles that make up most store headcount; a manager role often shows a smaller metro premium than frontline roles.
- Metros with a small talent pool often swing more year to year; consider keeping them in their current zone unless the gap is large.
- Check the legal minimum or living wage yourself before publishing a lower zone; Draup doesn't hold it.
- Base pay only: not bonus, equity or total compensation.

## Related prompts

- [City pay versus national pay](../../prompts/03-pay-benchmarks/city-vs-national.md): For up to 10 roles, the city median beside the national median with each role's premium or discount, a verdict per role and a suggested city differential, so you know whether a national pay structure works there.
- [Hourly equivalents for frontline roles](../../prompts/03-pay-benchmarks/hourly-frontline.md): Draup's annual base pay for store, warehouse and other frontline roles turned into hourly equivalents at your standard hours, by place, with the 10th–90th range, salaries behind each figure, a flag where part-time pay may drag the low end down, and your current rates placed against market.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [Where the talent sits in a country](../../prompts/01-talent-supply/country-hotspots.md): A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
