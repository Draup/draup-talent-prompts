[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare supply across several roles

> **A side-by-side view of 2–10 roles in one place: pool size with range, projected yearly growth, typical experience and the industries each role is concentrated in, so you can see which roles are thin and which compete for the same people.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are choosing between job designs, planning a mixed team, or deciding which roles to hire versus build. Use "How big is the talent pool?" instead when you only need one role in depth, and "Size several roles across several places" when you are comparing places as well. | Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Cloud Engineer, DevOps Engineer, Site Reliability Engineer, Cyber Security Engineer |
| `[Place]` | Dublin |
| `[Context]` | Optional: we are deciding which of these to make our core platform hire |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–10 job titles, e.g. Cloud Engineer, DevOps Engineer, Site Reliability Engineer, Cyber Security Engineer]
- Place: [one city, metro area or country, e.g. Dublin]
- Context (optional): [e.g. "we are deciding which of these to make our core platform hire"]

STEPS
1. Resolve each role and the place to Draup's exact names and list them (e.g. Site Reliability Engineer → Site Reliability Engineer (SRE)). First pass: up to 5 roles; offer to run the rest.
2. Pull Draup's talent-size estimate for all the roles in the place in one lookup: estimate, 95% range, projected supply growth, relative standard error and profiles per role. Check every role came back.
3. Pull Draup's industry mix for the same roles in the place in one lookup: each role's top 3 industries with share and talent, and Draup's confidence rating for that role's mix.
4. For each role, pull the experience mix (one lookup per role, because roles pulled together are pooled into one answer): median experience and median tenure at current employer.
5. Rank the roles by estimate and by growth. Where two roles' 95% ranges overlap, treat their sizes as similar rather than ranking one above the other.

OUTPUT
- Bottom line: 2 sentences: which role has the deepest pool, which is thinnest or slowest-growing, and what that means for my hiring plan or role design.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Supply side by side": Role | Talent (95% range) | Growth/yr (projected) | Median experience | Top industry (share). Largest pool first.
- "Who else wants them": one line per role on its top 3 industries, then one line naming any roles that draw on the same industries (they compete for the same people, so hiring an adjacent role will not widen the pool much).
- Gaps: what Draup doesn't have here (how many people have held two of these titles, pay, current hiring demand) and what to check internally (your own moves between these roles, time-to-fill).
- Detail: relative standard error, profiles, median tenure and industry-mix confidence per role.

RULES
- Call a role "thin" if its estimate is under a quarter of the largest role's or under 500 people, and "slow-growing" if its projected growth is under half the group median (editable defaults).
- Show industry shares as Draup gives them (they already add up to about 100% per role); label industries Draup marks as below its threshold "small".
- Don't add the role estimates into one total unless I ask; if I do, say that people move between these titles, so the sum overstates distinct people.
- If a role's industry mix has a low confidence rating, call its split indicative. Call experience medians resting on under about 100 profiles directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Experience breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare Draup talent supply for [Roles] in [Place]: pool size with 95% range, projected yearly growth, median experience and top 3 industries per role. Flag thin or slow-growing roles and roles that compete for the same people.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the thinnest role, which industries hold the talent and which of them are hiring least?
```

```text
Run the same comparison in [Second place] and show where the ranking changes.
```

```text
Size the thinnest role with and without [Skill] as a must-have.
```

```text
Split the two largest roles into junior, mid and senior bands.
```

## Tips for better results

- Compare roles you could realistically substitute for one another; very different roles give a ranking but not a decision.
- Overlapping ranges mean two pools are about the same size, so a small gap shouldn't decide a job design.
- Draup's role names sometimes carry an abbreviation in brackets; the answer lists the exact names it used so you can reuse them.

## Related prompts

- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
