[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare a scarce skill across countries

> **For one role and one skill across 3–5 countries, how many people list the skill, its share of each country's role pool, the role's national base pay in USD, and which country is deepest and which is best value.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A skill, not the title, decides the hire and the country is still open, for example a lakehouse team or a cloud-security platform team. Use "Where a skill clusters in a country" for metros inside one country, "Size a niche skill combination" for several must-have skills in one place, and "Source countries for international recruitment" when people will relocate to you. | Workforce Planner & People Analytics, Location Strategy & GCC, Total Rewards & Compensation | Everyone | 4–6 min | Talent supply, Roles & skills, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Skill]` | Databricks |
| `[Countries]` | Poland, Portugal, Romania, India |
| `[Context]` | Optional: Contoso Retail needs a 15-person lakehouse team and is open on country |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one job title, e.g. Data Engineer]
- Skill: [one skill or product, e.g. Databricks]
- Countries: [3–5, in full, e.g. Poland, Portugal, Romania, India]
- Context (optional): [e.g. "Contoso Retail needs a 15-person lakehouse team and is open on country"]

STEPS
1. Resolve Role, Skill and each country (in full, e.g. United Kingdom) and say which names were used. A product may carry another Draup name or map to several skills (e.g. Databricks may also appear as Databricks Lakehouse): list them and count people listing any. First pass: 4 countries; offer the rest.
2. For each country separately, pull the role's estimate twice: without the skill (estimate, 95% range, projected growth) and with it required (estimate, 95% range, profiles).
3. Skill share = skill estimate ÷ role estimate, same country only.
4. Pull the role's base pay for every country in one lookup: median (local and USD), 10th–90th percentile, confidence. Role pay, not a skill premium.
5. One call per country, first match wins: "Not sized" ("< 50" or masked); "Thin" (under 100 people listing the skill, or under about 30 profiles; editable defaults); "Deepest" (largest skill estimate, or a 95% range overlapping it); "Workable" (at least 25% of the deepest; editable default); else "Small".
6. Best value: among Deepest and Workable countries with comparable pay, the lowest USD median, with its gap to the dearest listed country (%). Low confidence or a 10th percentile equal to the 90th = not comparable: never pick on it.

OUTPUT
- Bottom line: 2 sentences: where the skill is deepest, where it is best value, and what that means for siting or sourcing.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "Skill by country": Country | Listing the skill (95% range) | Share of role pool | Role pool (growth/yr, projected) | Call. Largest first.
- "Pay check": Country | Median base pay (local; USD) | 10th–90th percentile | Confidence | vs dearest (USD).
- Gaps: what Draup doesn't show (employer costs on top of base pay, skill depth, growth for skill-filtered pools, work permits) and what to check internally (employment-cost quotes, where your skill holders were hired).
- Detail: exact skill names, profiles behind each estimate, Draup's exchange rates.

RULES
- If over 20% of the role lists the skill in every country (editable default), call it common for the role and judge countries on people listing it and pay, not on share.
- Skill shares within 3 percentage points are a tie: say "no meaningful difference" (editable default).
- Never add countries together or divide one country's skill estimate by another's.
- Call the result "people listing the skill", not proven proficiency.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people listing the skill, Draup estimate"; "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which were applied.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Label every figure country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Role] who list [Skill] across [Countries]: people listing the skill with range, its share of each country's role pool, national median base pay in USD, and which country is deepest and best value.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
In the best-value country, which metros hold most of the people listing this skill?
```

```text
Run the same comparison for [Second skill] and show which countries hold both.
```

```text
Add hiring difficulty for the role in the top two countries.
```

```text
Turn this into a short country-choice note for our location steering group.
```

## Tips for better results

- If the skill is common for the role, the decision usually comes down to pool size and pay; skill share adds little.
- Base pay gaps between countries are only part of cost; employer charges and benefits can narrow them a lot.
- Decide up front whether related products or editions count as the skill; it can change the ranking.

## Related prompts

- [Where a skill clusters in a country](../../prompts/01-talent-supply/skill-hotspots.md): For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.
- [Size a niche skill combination](../../prompts/01-talent-supply/skill-combo.md): How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.
- [Source countries for international recruitment](../../prompts/07-recruiting-and-sourcing/source-countries.md): For one role, up to 3 source countries per pass compared on talent pool and projected growth, base pay in USD against your destination market, how hard the role is to hire at home, and labour-market basics, with a verdict per country and the ethical-recruitment checks to run first.
- [How hard is this skill to hire?](../../prompts/02-hiring-difficulty/skill-hard.md): For one skill in one place (often a new AI skill), how many people in the roles that hold it list it, what share of those pools that is, how fast postings asking for it are growing, and a plain verdict with the best role to hire from or build on.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
