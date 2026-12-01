[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Can each place staff our team pyramid?

> **For a planned team shape (roles × junior, mid and senior targets) in 2–3 places, the share of each level's local pool your targets would take, a Can staff / Staff with changes / Can't staff call per place, and the band or place swap that fixes each stretched cell.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A new team or hub has a planned shape (for example 40 people at 60/30/10 junior, mid and senior) and you are choosing or defending the place. Use "Junior, mid and senior availability" for one role in one place, "Size several roles across several places" for all-experience pools with no team shape, and "Can this city staff our new centre?" when the city is chosen and timeline and competition matter. | Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader | Everyone | 4–6 min | Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Places]` | Lisbon, Pune, Kraków |
| `[Team shape]` | 40 people: 20 Data Engineers, 12 Data Scientists, 8 Cyber Security Engineers; 60% junior, 30% mid, 10% senior |
| `[Bands]` | Optional: Junior 0–3, Mid 4–8, Senior 9+ years |
| `[Context]` | Optional: Northwind Health is choosing where to stand up a data and security hub next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Places: [2–3 cities, metro areas or countries, e.g. Lisbon, Pune, Kraków]
- Team shape: [total, role mix and level split, e.g. "40 people: 20 Data Engineers, 12 Data Scientists, 8 Cyber Security Engineers; 60% junior, 30% mid, 10% senior"]
- Bands (optional): [years of experience per level; default Junior 0–3, Mid 4–8, Senior 9+ (editable default)]
- Context (optional): [e.g. "Northwind Health is choosing where to stand up a data and security hub next year"]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used; a common title may not be a Draup role (e.g. Software Engineer → Software Development Engineer): use the nearest role and say so. First pass: 4 roles × 3 places; offer the rest.
2. Target per role and level = role count × level share, rounded to whole people so each role still adds up (or my counts as given). Print the target grid.
3. For each place separately (a combined pull adds places), pull the estimate for all roles once per band: estimate, 95% range, profiles. Use 40 years as the senior band's top so people past 20 count.
4. Share per cell = target ÷ that band's estimate in that place.
5. One call per cell, first match wins: "Not sized" ("< 50", masked or no estimate); "Stretch" (over 10%); "Tight" (3–10%); else "Comfortable" (editable defaults). Add "(directional)" under about 30 profiles.
6. Place verdict, first match wins: "Can't staff this shape" (3+ Stretch cells, or a Not sized cell holding 3+ hires); "Staff with changes" (any Stretch or Not sized cell); else "Can staff".
7. For each Stretch or Not sized cell, name the better fix: hire one band lower and grow into the level (only if that band is at least twice as large there), or move the cell to a listed place where it is Comfortable.

OUTPUT
- Bottom line: 2 sentences: which place can staff the pyramid as planned, and which level breaks it elsewhere.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "Place verdict": Place | Verdict | Stretch or not-sized cells | Thinnest cell (target vs talent) | Suggested fix.
- "Cells to fix": Role and level | Place | Target vs talent (95% range) | Share | Call. Largest share first.
- Gaps: what Draup doesn't show (pay by level, growth for banded pools, how Draup's years map to your grades) and what to check internally (internal transfers, offer acceptance by level).
- Detail: the full grid per place and the bands used.

RULES
- Same bands in every place; band estimates are a modelled split of each place's pool, not independent counts.
- Never add bands, roles or places together, or mix band estimates with profile counts.
- A Comfortable cell can still be slow where demand is heavy; suggest a difficulty check for Tight cells.
- A Not sized cell never counts as the easiest cell.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "years of total experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range. Experience filters shrink the pool and remove the growth figure: say which bands were applied.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Can [Places] staff [Team shape]? For each role and level, show our target as a share of the local pool in that experience band, call each place Can staff / Staff with changes / Can't staff, and suggest fixes.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun with the team shape at 70% junior, 20% mid and 10% senior and show which cells change.
```

```text
For the stretched cells, check hiring difficulty for those roles in each place.
```

```text
Add base pay for each role in each place so I can cost this pyramid.
```

```text
Turn this into a one-page note for the hub business case. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Senior targets usually break first in younger markets; moving a few senior roles to an established hub often fixes the whole shape.
- Set bands to match your grade ladder before you run it; the default bands are a starting point, not your levels.
- A cell under 3% of its pool is usually comfortable, but a heavy hiring spike by others can still slow it down.

## Related prompts

- [Junior, mid and senior availability](../../prompts/01-talent-supply/seniority-mix.md): How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
