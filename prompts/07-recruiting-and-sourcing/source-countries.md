[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Source countries for international recruitment

> **For one role, up to 3 source countries per pass compared on talent pool and projected growth, base pay in USD against your destination market, how hard the role is to hire at home, and labour-market basics, with a verdict per country and the ethical-recruitment checks to run first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You can't fill a role at home (nurses, engineers, technologists) and are weighing recruiting people who will relocate from abroad. Use "Nearshore options for a high-cost home team" instead when the work can move to the people, and "Relocation offer for an international hire" once you have a candidate and need the offer. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 6–10 min | Talent supply, Pay & rewards, Hiring difficulty, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[Destination]` | United Kingdom |
| `[Source countries]` | Philippines, India, Kenya |
| `[Experience wanted (optional)]` | 3+ years |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my international-recruitment analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Registered Nurse]
- Destination: [where they will work, e.g. United Kingdom]
- Source countries: [up to 3 per pass, e.g. Philippines, India, Kenya]
- Experience wanted (optional): [total years, e.g. 3+]

STEPS
1. Resolve Role, Destination and each country to Draup's exact names (countries in full). More than 3 sources: run the first 3 and offer the rest (keeps the run near 12 lookups).
2. Pay, in one lookup for the Destination and every source: annual base median, 10th–90th percentile, confidence and USD. Work out each source median as a % of the Destination median (the pay pull). If Experience wanted is given, add the Destination's modelled median for that band (a second lookup), labelled.
3. Pool: for each source, one per lookup: talent size, 95% range, projected supply growth.
4. Home competition: hiring-difficulty score in each source country (one per lookup) with band and strongest driver; also the Destination's score, as the reason to look abroad.
5. Basics: one lookup for all sources: labour force, unemployment rate, median age, cost-of-living index. Top country only: political stability and rule of law.
6. Verdict, first match wins (editable defaults): Unknown = no pool or no usable pay (never ranked first); Hold = a pool under 1,000, or difficulty at home 0.5+ points above the Destination's (health and care roles: 5 or more), since recruiting there deepens a home shortage; Shortlist = the rest, ranked by pool, then growth (missing growth = "unknown", ranked last at a tie). A pay pull under 40% is a strong incentive to move, not a reason to rank higher. All Hold? Say the role is scarce everywhere; rank by pool and growth.

OUTPUT
- Bottom line: 2 sentences: the best one or two source countries for [Role] and what that means for our hiring plan.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Source countries side by side": Country | Pool (growth/yr, projected) | Median base, USD (% of destination) | Difficulty at home | Verdict.
- "Why recruit abroad": the Destination's difficulty score and top driver; its median base and 10th–90th range.
- "Before you recruit": 3 questions to settle outside Draup: does the sector's ethical-recruitment code or a restricted-country list cover a shortlisted country; is the qualification recognised; which visa route applies.
- Gaps: no visa rules, registration pass rates, migration intent or recruitment costs in Draup; ask licensed agencies and the regulator.
- Detail: pay ranges and confidence; pool ranges; basics; governance.

RULES
- Never present the pay gap as a saving: it is the incentive to move. Offers follow Destination pay.
- A source whose pay has Low confidence, or a 10th percentile equal to its 90th, is a placeholder: show and flag it, keep it out of the verdict.
- Use respectful language about source countries and the people who move.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and country to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words; top results first, then offer to continue.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers; scores within 0.3 points are a tie.
- Unemployment and governance are country figures describing the place, not the talent pool.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] relocating to [Destination], compare [Source countries] (up to 3): talent pool and growth, base pay in USD against the destination, hiring difficulty at home, labour-market basics, a verdict per country and ethical-recruitment checks.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add [Fifth country] and [Sixth country] to the comparison.
```

```text
Show the Destination's modelled median for 0–2, 3–5 and 6–10 years so we can set the offer band for international recruits.
```

```text
Run "Relocation offer for an international hire" for a [Role] moving from [Top country] to [Destination] with [N] years' experience.
```

```text
Write a one-page business case for an international recruitment campaign from this. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- In healthcare, check the WHO Global Code of Practice on the International Recruitment of Health Personnel and your own country's code (for example the UK's code of practice for international recruitment) before approaching any source country.
- A low hiring-difficulty score at home often means local employers have room to absorb talent; a high score can mean recruiting there deepens a local shortage.
- The pay gap is the reason people move, not your budget: offers usually follow destination pay and the experience band.
- Run the role with the destination as the first country you name so its pay sits in the same lookup as the sources.

## Related prompts

- [Nearshore options for a high-cost home team](../../prompts/04-location-strategy/nearshore.md): For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country.
- [Relocation offer for an international hire](../../prompts/03-pay-benchmarks/international-move.md): Destination-market offer points for a candidate moving between countries, with the origin and destination experience-band medians, the USD gap and what the move means against the candidate's current base.
- [Country risk screen](../../prompts/04-location-strategy/country-risk.md): A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.
- [Where the talent sits in a country](../../prompts/01-talent-supply/country-hotspots.md): A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_base_pay_by_role_locations`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `demographics_data`, `get_location_ecosystem_analyze_locations_v3`

Status: **tested live**. Prompt id: `sourcing-source-countries`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
