[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Site-visit briefing for one city

> **A one-page brief to take on a site visit: the talent picture for your roles, the employers and hirers you'd meet or compete with, the last 90 days' openings and layoffs, place facts, and questions to ask agencies, universities, peer employers and the city's investment agency.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A few weeks before visiting a shortlisted city. Use "One-page city talent profile" for a desk profile without a visit agenda, "Who I'd compete with in a city" for the full competitor read, and "Industry peers with centres in a city" to list peers that already run a centre there. | Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Talent supply, Hiring difficulty, Hiring demand, Industry ecosystem, News signals, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Porto |
| `[Roles]` | Mechanical Engineer, Embedded Software Engineer |
| `[Industry]` | Automotive |
| `[My company]` | Optional: Fabrikam Manufacturing |
| `[Context]` | Optional: visiting with the COO; meeting the investment agency and two universities |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my site-visit briefing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [the city you're visiting, e.g. Porto]
- Roles: [up to 3, e.g. Mechanical Engineer, Embedded Software Engineer]
- Industry: [as Draup names it, e.g. Automotive]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]
- Context (optional): [e.g. "meeting the investment agency and two universities"]

STEPS
1. Resolve the city, roles and industry (say if the city resolves to a wider area).
2. Talent: one pull for all roles (pool, 95% range, growth/yr, projected); one for difficulty with drivers (the country's if none, labelled).
3. Hirers: the 15 companies posting most for the roles in the city (12 months, job boards excluded); keep 8 after removing boards and flagging staffing firms. The pull adds roles up: never split it by role.
4. Industry employers: the city's 50 largest; drop universities, public bodies, dealers and retail outlets (unless Industry is retail) and defunct names; merge parent/subsidiary pairs; keep 8.
5. News: one search for the city, last 90 days: centre setups and expansions, and layoffs; keep items naming the company and the city.
6. Place: cost of living, crime, commute, unemployment and corporate tax.

OUTPUT
- Bottom line: 2 sentences: the case for this city, and the one thing the visit must confirm.
- Recommended next step: the first meeting to book and the data point behind it.
- "Talent at a glance": Role | Talent pool (95% range; growth/yr, projected) | Difficulty (0–10, band).
- "Who to meet or watch": Company | Why (big employer, hires our roles, opening or cutting) | Evidence (figure, window). Up to 8.
- Questions to ask: 2–3 each for agencies, universities, peer employers and the investment agency, each naming the finding it tests.
- In the news: up to 5 lines (date, company, what happened, as reported).
- Place facts: one line, levels labelled.
- Gaps: what Draup doesn't cover (rents, incentives, visas, labour law, languages, university intake).
- Detail: drivers, cleaned lists, news dropped.

RULES
- A pool under 50 or without a range is "too thin to estimate": ask agencies; don't conclude.
- Big Industry employer = top third of the cleaned list (editable default); one that also hires our roles is a direct competitor: mark it.
- Questions must be answerable on the visit and never ask for individuals' details.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Job postings cover about the last 12 months. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Employer counts are Draup-tracked people in the city, all functions: not reported headcount, not your roles.
- News: state the window (90 days). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job numbers are "as reported".
- Label every location figure city or country; if a city has no city-level data, use the country and say so.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Brief me for a site visit to [City] for [Roles] in [Industry]: talent pool and difficulty, top hirers, big local employers, last 90 days' openings and layoffs, place facts, and questions for agencies, universities, peers and officials.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add "Who could build our centre for us?" for [City] to the pack.
```

```text
Run "Find a leader for the new centre" in [City] before the visit.
```

```text
Turn this into a two-page visit pack for the travelling team. Check your Draup licence before publishing Draup data externally.
```

```text
After the visit, compare what we heard with this brief: [paste notes].
```

## Tips for better results

- Send the questions to your hosts a week ahead; agencies and universities answer better with notice.
- The investment agency usually has incentive and rent figures Draup doesn't; bring the talent numbers to anchor the conversation.
- A company that is both a big local employer and a top hirer for your roles is worth meeting as a peer, and watching as a competitor.
- Run "Monthly watch on our candidate cities" in the weeks before the trip so the news is fresh.

## Related prompts

- [One-page city talent profile](../../prompts/04-location-strategy/city-profile.md): A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.
- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.
- [Talent brief for entering a new country](../../prompts/17-executive-briefings/country-entry-brief.md): A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
