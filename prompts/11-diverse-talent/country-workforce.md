[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Women's share of the workforce by country

> **A side-by-side of 2–8 countries: women's share of the national workforce with its 5-year direction, labour-force size and unemployment, plus women's share of your role's pool in each, to judge where gender-balanced hiring is easiest.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Early in a location or capability-centre decision, a global representation target-setting exercise, or when leadership asks why representation differs by country. Use "Compare gender mix across cities" instead when you are comparing specific cities for one role. | Location Strategy & GCC, DEI & Early Careers, CHRO & HR Leadership, Workforce Planner & People Analytics | Everyone | 2–4 min | Location ecosystem, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Countries]` | India, Poland, Mexico, Philippines, Malaysia, Egypt |
| `[Role]` | Optional: Data Scientist |
| `[Context]` | Optional: choosing a second global delivery centre; group target is 40% women by 2030 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my global workforce strategist with a DEI lens. Use Draup for Talent for every fact.

INPUTS (edit these)
- Countries: [2–8 countries, e.g. India, Poland, Mexico, Philippines, Malaysia, Egypt]
- Role (optional): [Draup role name, e.g. Data Scientist]
- Context (optional): [e.g. "choosing a second global delivery centre; group target is 40% women by 2030"]

STEPS
1. Resolve each country (and the role, if given) to Draup's exact names and say which were used. If I name a city, use its country and say so.
2. In one side-by-side pull, get each country's women's share of the workforce, labour force, working population, unemployment rate and median age (latest values).
3. For the 2 countries with the highest women's share and the 1 with the lowest (editable default), pull the full country profile to get the 5-year trend of women's share, its latest year and its source as Draup lists it.
4. If a role is given, pull Draup's gender split for the role in each country (enter the country as the place, one per pull, first pass up to 5 countries: % women, men, unknown) and once for the role worldwide. If a country's split is identical to the worldwide one, the place wasn't applied: retry once with Draup's spelling.
5. Work out the role's women among known per country and its gap in points to the national workforce share.

OUTPUT
- Bottom line: 2 sentences: where the national workforce and the role pool are most and least gender-balanced, and what that means for my location or goal decision.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Country comparison": Country | Women in workforce % | Labour force (millions) | Unemployment % | Role: women among known %. Highest workforce share first.
- "Direction and gaps": 3 bullets: the fastest-rising women's share (points over 5 years), the largest role-versus-workforce gap, and the country where the role already matches or beats the workforce share, each with what it means.
- Gaps: Draup's location data doesn't break down participation by age, education, sector or city, or cover policy such as parental leave, childcare or shift rules: check with local HR and counsel.
- Detail: working population, median age, the 5-year trend values, the role's men and unknown shares, the worldwide role reference.

RULES
- Women's share of the workforce is women as a % of the whole workforce (a country figure); don't call it a participation rate.
- A change under 1 point over 5 years is "flat" (editable default).
- Role shares come from Draup profiles and national shares from official statistics: compare them only as point gaps; never blend them into one figure.
- Keep the role column "Not in Draup" for any country whose role split can't be confirmed as country-specific.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of workforce, latest"; "% of Draup profiles, current"; "unemployment %, latest value"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Label every location figure city or country. Labour-force, population and women's workforce figures describe the country, not the talent pool.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Countries]: women's share of the national workforce with its 5-year direction, labour force and unemployment, plus women's share of [Role] in each country from Draup, and the gap between the two in points.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top two countries, compare the gender mix of this role across their main cities.
```

```text
Add Draup's talent-size estimate for the role in each country, with the 95% range and projected supply growth (yearly average over the next 3 years).
```

```text
Add each country's governance and political-stability scores so we can see the trade-offs side by side.
```

```text
Write a one-page note for leadership on why representation targets should differ by country. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A low national share doesn't rule a country out: a role pool that already matches its workforce share can be a strong base for a balanced team.
- The 5-year direction is often more useful than the level when setting multi-year targets.
- Policy matters as much as supply: check parental-leave, childcare and shift rules with local HR before committing to a target.

## Related prompts

- [Compare gender mix across cities](../../prompts/11-diverse-talent/compare-cities.md): A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision.
- [Gender mix of a talent pool](../../prompts/11-diverse-talent/gender-mix.md): The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- [Talent brief for entering a new country](../../prompts/17-executive-briefings/country-entry-brief.md): A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.
- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
