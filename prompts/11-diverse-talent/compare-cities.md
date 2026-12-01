[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare gender mix across cities

> **A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are shortlisting locations for a new team, hub or capability centre and representation is one of the criteria. Use "Cities with more women in a role" instead when you have no shortlist yet and want to discover cities inside one country. | Location Strategy & GCC, DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent supply, Talent pool profiles, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Places]` | Hyderabad, Warsaw, Dublin, Singapore, São Paulo |
| `[Job title]` | Optional: data scientist |
| `[Context]` | Optional: new 80-person analytics hub; target 35% women |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [Draup role name, e.g. Data Scientist]
- Places: [2–5 cities or metro areas, e.g. Hyderabad, Warsaw, Dublin, Singapore, São Paulo]
- Job title (optional): [as written on profiles, e.g. data scientist]
- Context (optional): [e.g. "new 80-person analytics hub; target 35% women"]

STEPS
1. Resolve the role and each place to Draup's exact names and list them. Note each place's country. First pass: up to 5 places; offer to continue.
2. For each place, one at a time (combined pulls blend places), pull Draup's gender split for the role: % women, men, unknown. Pull the role worldwide once; a place split identical to it means the place wasn't applied: retry once with Draup's spelling.
3. In one search across the places, count Draup profiles currently holding the job title per place, women only; then everyone. Per place: women profiles, all profiles and women ÷ all (a second, profile-based share).
4. In one side-by-side pull, get women's share of the workforce for each country (latest value; year only if shown).
5. Rank places by women among known (step 2) and work out each place's gap in points to its country's workforce share.

OUTPUT
- Bottom line: 2 sentences: the best and hardest place for a gender-balanced team in this role (or say they are similar), and what that means for my shortlist.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Side by side": Place | Women among known % | Unknown % | Women profiles | Country workforce women %. Highest share first.
- "What stands out": 3 bullets: highest share, most women profiles and biggest gap to the workforce share, each with its number and what it means.
- Gaps: what this doesn't cover (pool size, pay, competition, cost, policies such as parental leave) and what to check internally (representation and retention at your existing sites).
- Detail: men %, each place's role-split women % next to its profile-based share, the worldwide reference, country figures (year if shown).

RULES
- A place with under 100 profiles with the job title (editable default) is "thin": show it, don't name it the winner.
- If a place's two women's shares (role split, profile-based) differ by over 5 points (editable default), call it less certain.
- Treat differences under 2 points as similar (editable default).
- If my Context mentions size or cost, say this table doesn't cover them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "% of workforce, latest"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by location. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Never divide a count from one kind of list by a count from another; the one exception is women ÷ all for the same place from the same search run with and without the women filter.
- Label every location figure city or country; the workforce share describes the country's whole workforce, not this talent pool.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare the inferred gender mix of [Role] across [Places]: women's share among known gender, unknown share, women profiles per place and each country's women's workforce share, ranked highest share first, thin places flagged.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add median annual base pay for the role in each of these places, with Draup's 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
```

```text
Add Draup's talent-size estimate for the role in each place, with the 95% range and projected supply growth (yearly average over the next 3 years).
```

```text
For the top place, which employers have the most women in this role?
```

```text
Run "Women's share of the workforce by country" for these countries to see the 5-year direction.
```

## Tips for better results

- Look at both columns: a high share in a small city can mean fewer women in total than a lower share in a big hub.
- If two places are within a couple of points, let pay, pool size and cost decide; representation differences that small are rarely decisive.
- Country workforce figures describe every job in the country; they hint at long-run pipeline, not at today's pool for one role.

## Related prompts

- [Cities with more women in a role](../../prompts/11-diverse-talent/women-hotspots.md): A ranked list of cities in one country where people in a role work, with the number of women (inferred) and their share in each city against the national share, so you can see where to source beyond the main hub.
- [Women's share of the workforce by country](../../prompts/11-diverse-talent/country-workforce.md): A side-by-side of 2–8 countries: women's share of the national workforce with its 5-year direction, labour-force size and unemployment, plus women's share of your role's pool in each, to judge where gender-balanced hiring is easiest.
- [Shortlist cities for a new hub](../../prompts/04-location-strategy/hub-shortlist.md): A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- [Compare cities for graduate hiring](../../prompts/12-campus-and-early-careers/compare-cities.md): A side-by-side scorecard for 2–4 candidate cities, in any countries, on field graduates, entry-level postings, junior base pay in USD and the clearest trade-off between them.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
