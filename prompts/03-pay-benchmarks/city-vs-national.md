[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# City pay versus national pay

> **For up to 10 roles, the city median beside the national median with each role's premium or discount, a verdict per role and a suggested city differential, so you know whether a national pay structure works there.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You run national pay bands and need to know whether a city needs its own differential, or a site leader is asking for a location premium. Use "One role's pay across cities" to compare several cities for one role, and "Remote and relocation pay zones" to group many cities into zones. | Total Rewards & Compensation, HR Business Partner, Location Strategy & GCC | In-house HR & TA | 1–2 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Manchester |
| `[Roles]` | Accountant, Data Analyst, Cyber Security Analyst, Registered Nurse |
| `[Our pay structure]` | Optional: UK-wide bands with the midpoint at the national median |
| `[Context]` | Optional: the Manchester site lead is asking for a 10% location premium |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [a metro, e.g. Manchester]
- Roles: [up to 8 roles that cover the site's workforce, e.g. Accountant, Data Analyst, Cyber Security Analyst, Registered Nurse]
- Our pay structure (optional): [e.g. "UK-wide bands with the midpoint at the national median"]
- Context (optional): [e.g. "the Manchester site lead is asking for a 10% location premium"]

STEPS
1. Resolve City to Draup's metro name and its country, and every role to Draup's exact name; say which were used.
2. In one lookup, pull Draup's base pay for all Roles in City and in the country: median, 10th and 90th percentiles, confidence level, reported salaries and exchange rate.
3. Check every role came back for both places. A role with a national figure but no city figure: write "no city-level pay in Draup" and leave its premium blank.
4. Premium per role = city median ÷ national median − 1.
5. Verdict per role (editable defaults; checked in this order, first match wins; no city figure = no verdict): above +10% "needs a city differential"; +3% to +10% "watch"; −3% to +3% "national works"; below −3% "national over-pays here".
6. City differential = the middle value (median) of the role premiums, using only rows with MEDIUM or HIGH city confidence and 100 or more city salaries (editable default). Say how many roles it rests on.
7. If Context names a requested premium, compare it with step 6 and say whether the data supports it.

OUTPUT
- Bottom line: 2 sentences: whether a national structure works in City, and the suggested differential.
- Recommended next step: one action with an owner and a date (e.g. "reward lead tables role-level differentials at next month's pay committee"), and the number behind it.
- "City vs national" table: Role | City median (local) | National median (local) | Premium (%) | Verdict. Biggest premium first, up to 8 rows.
- "Evidence" table: Role | City confidence | City salaries | National salaries.
- "Suggested city differential": one line with the figure, the roles it rests on and how it compares with any premium requested.
- Gaps: base pay only; a premium on medians says nothing about the top or bottom of the range; no cost-of-living or tax view; your own incumbents' pay in the city is the next check.
- Detail: USD equivalents, 10th–90th ranges for both places, exchange rate and refresh dates.

RULES
- Premiums use medians only, never the 10th or 90th percentiles.
- If verdicts split widely (at least one role above +10% and another below −3%), the city is role-specific: recommend role-level differentials rather than one city rate.
- City and country share a currency, so premiums need no conversion; show USD only in Detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [City], show Draup's city median beside the national median, each role's premium or discount, a verdict per role and a suggested city differential. Local currency, base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for [Second city] and compare the two city differentials.
```

```text
For the roles that need a differential, show the 10th–90th percentile in the city and nationally so I can set band edges.
```

```text
Run "Remote and relocation pay zones" for these roles across our other sites.
```

```text
Draft a short reply to the site lead explaining whether the requested premium is supported, base pay only.
```

## Tips for better results

- Use 5–10 roles that cover the site's workforce; one role rarely tells you whether a site needs a differential.
- When verdicts disagree across roles, role-level differentials usually work better than one city rate.
- Healthcare and other nationally bargained roles often show almost no city premium; don't let them dilute the differential for market-priced roles.

## Related prompts

- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- [Remote and relocation pay zones](../../prompts/03-pay-benchmarks/remote-zones.md): A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.
- [One-city centre business case](../../prompts/04-location-strategy/centre-business-case.md): A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
