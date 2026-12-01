[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Compare the senior bench across cities

> **For one role across up to 5 places: how many experienced people sit in one common senior band, what share of each pool that is, and a deep, workable or thin verdict for staffing leads and managers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your site or hub decision depends on leads and managers rather than total headcount, and you have a shortlist of places. Use "Junior, mid and senior availability" instead for the full junior-to-senior split in one place, and "Compare one role across cities" for total pools with experience and tenure medians. | Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 2–4 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cloud Engineer |
| `[Places]` | Toronto, Manchester, Kuala Lumpur |
| `[Senior band]` | Optional: 12+ years |
| `[Senior hires]` | Optional: 6 in the next 12 months |
| `[Context]` | Optional: the hub needs its own leads |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Cloud Engineer]
- Places: [2–5 cities or metro areas, e.g. Toronto, Manchester, Kuala Lumpur]
- Senior band (optional): [years of experience, e.g. 12+ years; default: Draup's upper cut-off for the first place]
- Senior hires (optional): [leads and managers you need, e.g. 6 in the next 12 months]
- Context (optional): [e.g. "the hub needs its own leads"]

STEPS
1. Resolve the role and each place to Draup's exact names. First pass: up to 5 places.
2. If I gave no Senior band, pull Draup's experience cut-offs for the role in the first place and use its upper cut-off and above as the senior band, with 40 years as the top so people past 20 count (if that cut-off is 20 or more, ask me). Apply it to every place and print it.
3. Pull Draup's all-experience talent estimate for the role in every place in one lookup. Ignore any rate it returns.
4. For each place separately, pull the talent estimate filtered to the senior band: estimate, 95% range and the number of Draup profiles behind it.
5. Work out each place's senior estimate as a share of its all-experience estimate, rank the places by senior estimate and show each as a multiple of the smallest. If I gave Senior hires, show them as a share of each place's senior estimate.

OUTPUT
- Bottom line: 2 sentences: which place has the deepest senior bench, where seniors are scarce, and what that means for where leads and managers should sit.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Senior bench": Place | Senior talent (95% range) | Share of the place's pool | × smallest | Verdict. Largest first.
- "What it means": 3 bullets: deepest senior bench, largest senior share (a mature market) and smallest senior share (a younger market that may need leaders moved in), each with its number; if the shares sit within 3 percentage points (editable default), say the markets are alike instead.
- Gaps: what Draup doesn't show (who has managed people, how titles map to your grades, senior pay) and what to check internally (your leveling guide, internal successors, leaders willing to relocate).
- Detail: the band, the first place's two cut-offs, each place's all-experience estimate and the profiles behind each senior estimate.

RULES
- Verdict: Thin if the senior estimate is under 150 people or Senior hires exceed 10% of it; Deep if it is over 500 and Senior hires are under 3% of it; otherwise Workable (editable defaults).
- Call a senior estimate directional if fewer than about 100 profiles sit behind it, and too small to size if Draup masks the profile count.
- Senior estimates are a split of the same model's total, not independent counts: never mix them with profile counts or attach the role's growth figure.
- Use one band for every place.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "years of total experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range. Experience filters shrink the pool and remove the growth figure: say which band was applied.
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] across [Places], how deep is the senior bench? Use one experience band ([Senior band] or Draup's cut-off) everywhere: senior talent with 95% range, share of each pool, and a deep, workable or thin verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show each place's own experience cut-offs and say whether the ranking changes with them.
```

```text
Add the modelled median base pay for the senior band in each place.
```

```text
Rerun with an 8–12 year band to see the lead-level pool rather than the most experienced people.
```

```text
For the place with the thinnest bench, which nearby cities hold more senior talent for this role?
```

## Tips for better results

- Quote the band in years when you brief hiring managers; 'senior' means different years in different markets.
- A place with a small senior share can still work if you move a few leaders in from an existing site.
- Senior benches are often thin in fast-growing markets, because most people there are early in their careers.

## Related prompts

- [Junior, mid and senior availability](../../prompts/01-talent-supply/seniority-mix.md): How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.
- [Compare one role across cities](../../prompts/01-talent-supply/compare-cities.md): A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- [Find a leader for the new centre](../../prompts/04-location-strategy/site-leader.md): The leadership bench in one candidate city: how deep the local pool is for 2–3 leadership roles and its senior band, how experienced and settled those people are, which employers hold the most senior leaders locally (counts only) and who else is recruiting leaders there.
- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
