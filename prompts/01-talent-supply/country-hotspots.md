[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where the talent sits in a country

> **A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You know the country but not the cities: site selection, a second hub, or where to point sourcing. Use "Cheaper second-tier cities in a country" instead when you already have a hub and want lower-cost alternatives to it, "Find easier cities for a hard role" when hiring difficulty is the problem, "Which cities can absorb our hiring?" when a fixed hiring number must fit, and "Where a skill clusters in a country" when a skill, not the title, defines the hire. | Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Talent supply, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Country]` | Germany |
| `[Cities to check]` | Optional: Leipzig |
| `[Context]` | Optional: open to a second site outside our Munich office |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Scientist]
- Country: [e.g. Germany]
- Cities to check (optional): [metros you already have in mind, e.g. Leipzig]
- Context (optional): [e.g. "open to a second site outside our Munich office"]

STEPS
1. Resolve the role, country and any Cities to check to Draup's exact names and say which were used.
2. Pull Draup's national talent-size estimate for the role: estimate, 95% range and projected supply growth.
3. Pull Draup's ranked list of metros for the role in the country, 10 rows: talent and median annual base pay per metro. Ignore any difficulty score; if fewer than 10 come back, say so.
4. Work out each metro's share of the national estimate, the combined share of the top 3 and the top 10, and each metro's median pay against the largest metro (%).
5. For the top 3 metros and any Cities to check, pull the metro estimate for its 95% range and projected growth (one lookup per metro). Show a named city outside the top 10 in a separate row.
6. Pull pay detail for the listed metros, Cities to check and the country in one lookup: 10th–90th percentile and Draup's confidence level.

OUTPUT
- Bottom line: 2 sentences: where the talent is concentrated, how much, and the best-value sizeable alternative to the largest metro, or that Draup's pay data can't name one.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Top metros": Rank | Metro | Talent (share of country) | Median base pay, local (USD) | Pay vs no. 1. Up to 10 rows.
- "Concentration and growth": one line: top 3 hold X%, top 10 hold Y%, and the rest of the country Z%; then the top 3 metros' 95% range and projected growth against the national figure.
- Gaps: what Draup doesn't show (relocation appetite, office costs, local competition) and what to check internally (where your employees and managers live).
- Detail: 10th–90th percentile and confidence for each metro and the country.

RULES
- Call the market concentrated if the largest metro holds over 40% of the national estimate (editable default).
- A sizeable alternative holds at least 10% of the largest metro's talent with median base pay at least 10% lower (editable defaults); name the best one and point to "Cheaper second-tier cities in a country" for the full screen.
- Satellite cities overlap their main city: say so; never count them as separate options.
- Pay is not comparable if it is low confidence, repeats exactly across several metros, or sits over 40% from the country median (editable default): write "not comparable" under Pay vs no. 1 and name no alternative from it. If the largest metro's own pay is not comparable, compare metros with the country median instead and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where in [Country] do [Role] work? Rank the top 10 metros by Draup talent size with share of the national pool and median base pay, show how concentrated it is, and growth in the top 3.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top 3 metros, compare the pool with job postings in the last 12 months to see where competition is highest.
```

```text
Which cheaper cities hold at least 10% of [Largest metro]'s talent? Show pay savings and growth.
```

```text
Profile the talent in [Metro]: top current employers, schools and certifications, in aggregate.
```

```text
Repeat this for [Second role] and show which metros hold both roles in depth.
```

## Tips for better results

- If one metro holds most of the country's talent, a second site elsewhere usually depends on relocation or remote hiring.
- Pay here is a metro median for context; if several cities show the same figure, treat it as a placeholder, and for offers use a pay benchmark with the full range and confidence.
- Name any city you already favour in Cities to check; the answer shows its figures even if it misses the top 10.

## Related prompts

- [Where a skill clusters in a country](../../prompts/01-talent-supply/skill-hotspots.md): For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.
- [Compare one role across cities](../../prompts/01-talent-supply/compare-cities.md): A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [Profile the talent pool](../../prompts/07-recruiting-and-sourcing/pool-profile.md): An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
