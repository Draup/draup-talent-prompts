[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How big is the talent pool?

> **Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need a fast, defensible answer to 'how many of these people are there, and is the pool growing?' for a hiring plan, a business case or a hiring-manager conversation. Use "Compare one role across cities" instead when you are choosing between two or more places. | Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC, HR Business Partner, Staffing & RPO Firms | Everyone | 1–2 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Place]` | Hyderabad |
| `[Hiring need]` | Optional: 60 hires in the next 12 months |
| `[Context]` | Optional: we already employ 40 data engineers in Pune |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Engineer]
- Place: [city, metro area or country, e.g. Hyderabad]
- Hiring need (optional): [how many, by when, e.g. 60 hires in the next 12 months]
- Context (optional): [anything else, e.g. "we already employ 40 data engineers in Pune"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used (e.g. Hyderabad → Hyderabad Area, India). If Draup holds two close roles, use the one that matches my title and name the other.
2. Pull Draup's talent-size estimate for the role in the place: estimate, 95% range, projected supply growth, relative standard error, profiles behind it and the refresh month.
3. If Place is a city or metro, pull the same estimate for its country in a separate lookup (a city and its country in one lookup return a single figure). Work out the place's share of the national pool and compare the two growth figures.
4. Pull the experience mix for the role in the place: % of Draup profiles by years of total experience, median experience and median tenure at current employer. Group the years into 0–2, 3–5, 6–10, 11–15 and 16+.
5. If I gave a Hiring need, express it as a share of the estimate and of the bottom of the 95% range.

OUTPUT
- Bottom line: 2 sentences: how many people there are (estimate and range), whether the pool is growing faster or slower than the country's, and what that means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "The pool": Measure | Value | Unit and window. Rows: estimate; 95% range; projected supply growth; share of the national pool; national projected growth; profiles behind the estimate; precision; last refreshed.
- "Experience and tenure": Years of experience | % of profiles (5 rows), then one line with median experience and median tenure and what they suggest (median tenure under about 3 years often signals a mobile pool; over 5, a settled one that needs a stronger pitch).
- Gaps: what Draup doesn't have here (growth history, since the growth figure is a forecast; who is open to a move; contractors outside the estimate) and what to check internally (your time-to-fill, offer-acceptance rate and referral yield for this role).
- Detail: the year-by-year experience mix.

RULES
- Mark the estimate "low precision" if the relative standard error is above 20% or the range runs more than 25% either side of the estimate (editable defaults); then lead with the range, not the point estimate.
- Call the Hiring need a stretch for one place if it is above 5% of the estimate or 10% of the bottom of the range (editable defaults), and suggest checking nearby cities.
- If the growth figure is missing, write "Not in Draup"; never infer growth from profile counts.
- Under about 100 profiles, call the experience mix directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How many [Role] are there in [Place]? Give Draup's estimate with its 95% range, projected yearly growth against the national pool, the experience mix and median tenure, and whether [Hiring need] is realistic.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now compare the same role in [City 2] and [City 3] side by side.
```

```text
Split this pool into junior, mid and senior bands using Draup's experience cut-offs.
```

```text
Which industries hold most of these people, and which of those industries are hiring least?
```

```text
How many of these people also have [Skill]? Show how much the pool shrinks.
```

```text
Turn this into a three-line summary I can send the hiring manager.
```

## Tips for better results

- Use the title your hiring managers use; if Draup holds it under a slightly different name, the answer tells you which name it used. If your title may not be a Draup role at all, run "Find Draup's role for our job title" first.
- Lead with the range rather than the single number when you present to finance or leadership; it answers 'how sure are you?' before anyone asks.
- A plan to hire more than about 5% of a city's pool in a year is often a sign to add a second city or widen the role.

## Related prompts

- [Compare one role across cities](../../prompts/01-talent-supply/compare-cities.md): A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- [Junior, mid and senior availability](../../prompts/01-talent-supply/seniority-mix.md): How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.
- [Find Draup's role for our job title](../../prompts/00-start-here/title-to-role.md): The Draup role that matches one of your in-house job titles, chosen from up to 3 candidates by what the job does, the skills Draup lists for it, the titles employers post under it and its pool in your place, so every other supply prompt starts from the right role.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
