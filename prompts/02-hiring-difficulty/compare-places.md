[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare hiring difficulty across cities

> **One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're deciding where to open requisitions or add headcount for one role and already have a short list of places. Use "Difficulty heatmap: roles by places" when several roles are involved, and "Find easier cities for a hard role" when you don't have a city list yet. | Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC | Everyone | 2–4 min | Hiring difficulty, Talent supply, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Places]` | Dallas, Toronto, Hyderabad |
| `[Hires needed]` | Optional: 6 in the next two quarters |
| `[Context]` | Optional: we already have a team of 12 in Toronto |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Places: [2–5 cities, or 2–5 countries, e.g. Dallas, Toronto, Hyderabad]
- Hires needed (optional): [e.g. 6 in the next two quarters]
- Context (optional): [e.g. "we already have a team of 12 in Toronto"]

STEPS
1. Resolve the role and places to Draup's exact names. Keep cities and countries in separate tables: Draup scores each against its own level.
2. Pull Draup's hiring-difficulty score for the role in each place, one place per lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band, plus its driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) (higher = more pressure).
3. Pull the talent pool in each place, one place per lookup (several places at once are added together): size, 95% range, projected supply growth per year.
4. Pull median annual base pay for all the places in one lookup.
5. Rank places easiest first. Scores within 0.3 are tied (editable default); break ties on the larger pool. If every place ties, say so and decide on pool, pay and stretch.
6. If I gave Hires needed, flag a place as a stretch when the hires exceed 2% of its pool (editable default).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the easiest and hardest place, and what that means for where I open the role.
- Recommended next step: one action (who, what, by when), and the figure that justifies it.
- Table "Difficulty by place", easiest first: Place | Score and band | Top 2 drivers | Talent pool (95% range) | Growth/yr (projected).
- Table "Base pay": Place | Median (local) | USD | 10th–90th percentile | Confidence.
- "What drives the gap": 3 bullets comparing the easiest and hardest place's driver scores; if all are tied, what separates them (pool, pay, stretch).
- "Stretch check" (if I gave Hires needed): one line per flagged place.
- Gaps: no time-to-fill, applicant or offer data in Draup; check your own applicant-tracking data.
- Detail: all driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) per place.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).
- If the easiest place is also the most expensive, or the cheapest, say so in the Bottom line.
- Low-confidence pay, a 10th percentile equal to the 90th, or the same median in several places is a placeholder: label it, never decide on it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How hard is [Role] to hire in [Places] (up to 5)? Draup's 0–10 difficulty score and band per place, top 2 drivers, talent pool with 95% range, projected growth per year and median base pay. Recommend where to hire first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Why is [Role] hard to hire in the hardest of these places? Explain each driver with evidence.
```

```text
Which adjacent roles would be easier to hire in the hardest place?
```

```text
Add [Another city] to the comparison and re-rank.
```

```text
Turn this into a five-line summary I can paste into our hiring-plan review.
```

## Tips for better results

- Compare cities with cities and countries with countries: Draup scores each against its own level, so a country score next to city scores can mislead.
- A gap of a few tenths rarely matters on its own; for in-demand tech roles several hubs often tie, and pool size, pay and the stretch check then decide.
- Add Hires needed: a plan that would absorb a visible share of a small pool is often harder in practice than the score alone suggests.

## Related prompts

- [Difficulty heatmap: roles by places](../../prompts/02-hiring-difficulty/heatmap.md): A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells.
- [Find easier cities for a hard role](../../prompts/02-hiring-difficulty/easier-places.md): The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today.
- [Compare one role across cities](../../prompts/01-talent-supply/compare-cities.md): A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- [Which cities can absorb our hiring?](../../prompts/09-workforce-planning/cities-absorb.md): A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
