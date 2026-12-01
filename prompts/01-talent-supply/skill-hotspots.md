[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where a skill clusters in a country

> **For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A skill, not the title, defines the hire (e.g. AUTOSAR for embedded engineers, a specific control platform for controls engineers) and you need to know which cities to source from or site in. Use "Where the talent sits in a country" for the role without a skill filter, and "Size a niche skill combination" to test several must-have skills in one place. | Talent Acquisition Leader, Recruiter & Sourcer, Location Strategy & GCC, Workforce Planner & People Analytics | Everyone | 4–6 min | Talent supply, Roles & skills, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Embedded Software Engineer |
| `[Skill]` | AUTOSAR |
| `[Country]` | United States |
| `[Cities to check]` | Optional: Greenville (South Carolina) |
| `[Context]` | Optional: Fabrikam Manufacturing needs 8 AUTOSAR engineers for a vehicle-controls programme |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one job title, e.g. Embedded Software Engineer]
- Skill: [one skill or product, e.g. AUTOSAR]
- Country: [e.g. United States]
- Cities to check (optional): [up to 2, e.g. Greenville (South Carolina)]
- Context (optional): [e.g. "Fabrikam Manufacturing needs 8 AUTOSAR engineers"]

STEPS
1. Resolve Role, Skill, Country (in full) and any Cities to check. A product can map to several Draup skills (e.g. AUTOSAR → AUTOSAR Software, AUTOSAR Adaptive Platform): list them and count people listing any, unless I say otherwise.
2. Pull Draup's metro ranking for the role in the country twice (top 15), with and without the skill: the first only picks metros to size; the second gives each metro's role pool and median pay. Ignore any difficulty score.
3. Shortlist 4 metros: the top of the skill ranking, Cities to check replacing the lowest. Pull each one's estimate with the skill required (one lookup per metro): estimate, 95% range, profiles.
4. Pull the role's country estimate with and without the skill (two lookups).
5. Metro share = metro skill estimate ÷ metro role pool (step 2); national share = country skill estimate ÷ country role estimate; concentration = metro share ÷ national share.
6. Pull the role's base pay for the 4 metros and the country in one lookup; pay vs national = metro ÷ country median − 1 (role pay, not a skill premium).
7. Verdict per metro, first match wins: "Not sized" ("< 50" or masked); "Skill cluster" (concentration 2×+ and 50+ people listing the skill; editable defaults); "Big but diluted" (under 0.8×); else "In line with national".

OUTPUT
- Bottom line: 2 sentences: where the skill clusters and what that means for sourcing or siting.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Skill clusters": Metro | Listing the skill (95% range) | Share of role pool | Concentration | Verdict. Largest first.
- "Pay check": Metro | Median base pay (local, USD) | vs national | Confidence.
- Gaps: what Draup doesn't show (skill depth, unlisted use, growth for skill-filtered pools) and what to check internally (where your skill holders came from).
- Detail: both rankings (top 10), country figures, exact skill names.

RULES
- Never add metros into a national total or divide a metro's skill estimate by the country's.
- If over 20% of the role lists the skill nationally (editable default), call it common and rank metros by people listing it.
- Under about 30 profiles behind a skill estimate, call it directional, never a cluster.
- Identical medians across metros, a 10th percentile equal to the 90th, or Low confidence = placeholder pay: never rank on it.
- Call the result "people listing the skill", not proven proficiency.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people listing the skill, Draup estimate"; "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range. Skill filters shrink the pool and remove the growth figure: say which were applied.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where in [Country] do [Role] who list [Skill] cluster? Size the skill pool in the top metros with range, its share of each metro's role pool versus national, median base pay, and recommend where to source.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for [Second skill] and show which metros hold both.
```

```text
For the top cluster, which employers do people listing this skill work for today?
```

```text
Split the people listing [Skill] in [Metro] into junior, mid and senior bands.
```

```text
Compare the top cluster with our current site for this role: pool, pay and how contested it is.
```

## Tips for better results

- A metro with a modest role pool but a high concentration is often where the specialist employers sit, and where a targeted search pays off fastest.
- If a product has several editions or modules, decide up front whether any of them will do; it can change the answer a lot.
- Big hubs often rank first on raw numbers and low on concentration; look at both before you choose where to source.
- If most people in the role already list the skill, run "Where the talent sits in a country" instead; concentration adds little for a common skill.

## Related prompts

- [Where the talent sits in a country](../../prompts/01-talent-supply/country-hotspots.md): A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs.
- [Size a niche skill combination](../../prompts/01-talent-supply/skill-combo.md): How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [How hard is this skill to hire?](../../prompts/02-hiring-difficulty/skill-hard.md): For one skill in one place (often a new AI skill), how many people in the roles that hold it list it, what share of those pools that is, how fast postings asking for it are growing, and a plain verdict with the best role to hire from or build on.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
