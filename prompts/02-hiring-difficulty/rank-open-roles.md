[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Rank open roles by hiring difficulty

> **Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At a quarterly hiring-plan review or kickoff, when you must decide where recruiter time and agency budget go across many roles in one site. Use "Difficulty heatmap: roles by places" when the roles span several locations, "Why is this role hard to hire?" to dig into the hardest one, "Triage my stalled reqs" when reqs are already stuck and you need the fastest single fix for each, "Score a niche role Draup doesn't name" when a requisition title has no close Draup role, and "Set fill-time targets by role difficulty" to turn the same scores into agreed days-to-fill targets. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 2–4 min | Hiring difficulty, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Location]` | Manchester, UK |
| `[Open roles]` | Software Development Engineer ×4, DevOps Engineer ×2, Payroll Administrator ×1 |
| `[Recruiters]` | Optional: 3 recruiters |
| `[Context]` | Optional: agency budget for two roles this quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-operations analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Location: [one city or country, e.g. Manchester, UK]
- Open roles: [up to 10, with openings, e.g. Software Development Engineer ×4, DevOps Engineer ×2, Payroll Administrator ×1]
- Recruiters (optional): [e.g. 3 recruiters]
- Context (optional): [e.g. "agency budget for two roles this quarter"]

STEPS
1. Resolve the location and roles to Draup's exact names. Map internal titles to the closest Draup role and flag approximate matches; if two roles fit one high-volume title, size both and keep the plausible pool. Over 10 roles: do the 10 with most openings first and offer to continue.
2. Pull Draup's hiring-difficulty score for all the roles in the location in one lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band. Keep the highest of its driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) as the main driver; if the same driver tops every role, say so once and show the second-highest instead.
3. Pull the talent pool for all the roles in one lookup: size, 95% range, projected supply growth per year.
4. Rank hardest first and group: Very High and High = Hard; Moderate = Medium; Low = Easy. Scores within 0.3 are tied (editable default): tied roles get the harder one's approach.
5. Effort split (editable default): weight = openings × score; share recruiter time by weight. If I gave Recruiters, show shares as recruiter equivalents.
6. Flag surprises (editable defaults): High or Very High on a pool over 5,000, or Moderate or Low on a pool under 200, with the driver that explains it.

OUTPUT (phone-first: 2 tables before Gaps)
- Bottom line: 2 sentences: the hardest requisitions, and what that means for recruiter staffing this quarter.
- Recommended next step: one action (who, what, by when) and the score behind it.
- Table "Requisitions ranked by difficulty": Rank | Role (openings) | Score and band | Main driver | Talent pool (95% range).
- Table "Where recruiter time should go": Role | Weight | Share of time | Suggested approach. Approach by band (editable default): Very High = specialist search partner or role redesign; High = dedicated sourcing and referrals; Moderate = job ads plus light sourcing; Low = job ads and internal mobility.
- "Surprises": up to 3 bullets.
- Gaps: no time-to-fill, applicant or offer data in Draup; adjust the split with your own pipeline numbers.
- Detail: growth/yr (projected) per role; the full driver scores for the 3 hardest roles.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy. Weight it at openings × the other roles' average score, labelled "estimate".
- Mark a score "low confidence" when its pool is under 50, masked, under 10 times my openings for a stand-in role, or its 95% range exceeds ±15% of the estimate (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank my open roles in [Location] by Draup's 0–10 hiring-difficulty score: [Open roles] (with openings). Show band, main driver and talent pool, flag surprises, then split [Recruiters] by openings × difficulty.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Why is [hardest role] hard to hire here? Explain each driver with evidence.
```

```text
Suggest easier adjacent roles for the two hardest requisitions.
```

```text
Run the same ranking for our [Second site] requisitions: [Roles with openings].
```

```text
Compare median base pay for the three hardest roles here, with the 10th–90th percentile range.
```

## Tips for better results

- Use Draup role names rather than internal titles where you can: the closer the match, the more the score means.
- Titles that sound easy can score High; small specialist pools often matter more than seniority.
- The effort split measures workload (openings × difficulty), not where outside help adds most: for agency budget, start from the hardest roles, then adjust with your own pipeline data.

## Related prompts

- [Difficulty heatmap: roles by places](../../prompts/02-hiring-difficulty/heatmap.md): A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- [Hardest roles to hire in my industry](../../prompts/14-industry-outlook/hard-roles.md): Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.
- [Recruiter capacity for our hiring plan](../../prompts/09-workforce-planning/recruiter-capacity.md): The number of recruiters your hiring plan needs each quarter, with every plan line weighted by Draup's hiring difficulty, pool pressure and competing employers, the gap against your team today, and where to add sourcing or agency support.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
