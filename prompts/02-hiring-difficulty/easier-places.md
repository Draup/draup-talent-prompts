[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Find easier cities for a hard role

> **The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A role is hard in your current city and you're open to remote hiring, a second site or relocation, but don't yet have a city list. Use "Compare hiring difficulty across cities" when you already know the places, and "Easier roles to hire instead" to keep the city and change the role. Use "Cheaper second-tier cities in a country" when cost, not difficulty, drives the move, and "Which cities can absorb our hiring?" when hiring volume does. | Location Strategy & GCC, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 2–4 min | Talent supply, Hiring difficulty, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Embedded Software Engineer |
| `[Country]` | Germany |
| `[Current city]` | Optional: Munich |
| `[Number of metros to score]` | Optional: 6 (default) |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Embedded Software Engineer]
- Country: [one country, e.g. Germany]
- Current city (optional): [where the role is hard today, e.g. Munich]
- Number of metros to score (optional): [default 6]

STEPS
1. Resolve the role, country and current city to Draup's exact names.
2. Pull Draup's ranked list of the largest metros for the role in the country (top 8): pool and median base pay. Ignore any difficulty figure in this list: it is a different measure from the score below.
3. Pull Draup's hiring-difficulty score in each of the top 6 metros (or my number), one metro per lookup, plus the current city if missing. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band and top 2 drivers.
4. Pull median annual base pay for the same metros and the country in one lookup.
5. Rank scored metros easiest first (within 0.3 is a tie, broken on the larger pool; editable default). Shortlist up to 3 that score 0.5+ below the current city (or the hardest metro if none given) with a pool of at least 25% of the current city's (editable defaults).
6. Flag pay trade-offs: a shortlisted metro whose median base is 10%+ above the current city or the national median (editable default).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the easiest viable metro versus the current city, and what that means for remote hiring, a second site or, for on-site roles, relocation sourcing.
- Recommended next step: one action (who, what, by when), and the score and pool behind it.
- Table "Metros ranked by difficulty": Metro | Score and band | Talent pool | Median base (local, USD) | Confidence.
- "Shortlist": up to 3 metros, each with one line on why and any pay trade-off.
- Gaps: these figures describe the talent pool only, not cost of living, site risk or licensing rules between regions; Draup has no time-to-fill data.
- Detail: driver scores per metro; 10th–90th percentile pay per metro; metros with no score; the national median base.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy.
- Mark a score "low confidence" when its metro pool is under 50 (editable default).
- Rank metros only against metros; keep the country's own score out of it.
- Call a pay figure "indicative" when its confidence is low or its 10th–90th spread looks implausible; never let it decide the shortlist.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate. The metro list gives size only, with no range or growth figure: say so once; don't look them up metro by metro.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Where in [Country] is [Role] easiest to hire? Take Draup's largest metros for the role, score each on 0–10 difficulty, add pool and median base pay, and shortlist up to 3 cities easier than [Current city].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Profile the top shortlisted city: cost of living, stability and top employers.
```

```text
Why is [Role] easier in [shortlisted metro]? Explain the drivers.
```

```text
Run the same search for [Second country].
```

```text
Draft a remote-eligible job ad aimed at [shortlisted metro]. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Large pools aren't always easy: the biggest metro is often the most contested, so read score and pool together.
- A metro missing a score in the list usually has too little data for one; treat it as unknown, not easy.
- An easier city can still cost more; check the pay column before you promise savings.

## Related prompts

- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Easier roles to hire instead](../../prompts/02-hiring-difficulty/easier-roles.md): Up to 8 adjacent roles ranked by how much easier they are to hire than your target role in the same place, with talent pool, score, shared skills and the bridge skills a hire would need to learn.
- [Cheaper second-tier cities in a country](../../prompts/04-location-strategy/second-tier-cities.md): The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
