[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Hardest roles across a company's sites

> **For one company across 2–3 of its sites: its most-posted roles in the last 12 months, each scored on Draup's 0–10 hiring-difficulty scale site by site and sorted into hard everywhere, a local problem or manageable, with the action each pattern calls for.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A multi-site employer, or a client with hospitals, plants or offices in several markets, asks where hiring is hardest and whether the problem is the role or the place. Use "A client's hardest roles to fill" for one market with the rival employers chasing each role, "Difficulty heatmap: roles by places" when you already have your own role list, and "Find easier cities for a hard role" to look beyond the company's current sites. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 4–6 min | Company workforce, Hiring demand, Hiring difficulty, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | lamnahealthcare.com |
| `[Sites]` | Chicago, Milwaukee, Charlotte |
| `[Function focus]` | Optional: clinical roles |
| `[Context]` | Optional: a health-system client asked us where hiring is hardest |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my multi-site talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, ours or a client's, e.g. lamnahealthcare.com]
- Sites: [2–3 cities, or 2–3 countries, e.g. Chicago, Milwaukee, Charlotte]
- Function focus (optional): [e.g. clinical roles]
- Context (optional): [e.g. "a health-system client asked us where hiring is hardest"]

STEPS
1. Find the company by website; with no match or only loose name matches, retry once by name and ask me if they differ. Confirm it's the parent, not a subsidiary. Resolve the sites (over 3: do 3, offer the rest).
2. Match any function focus to one of its top business functions there.
3. Pull its top 15 posting titles across all sites (last 12 months, within that function). Drop junk, intern and graduate titles; merge level and specialty variants (e.g. "senior", "emergency department") into groups with summed postings.
4. Map the biggest groups (5+ postings, editable default) to the closest Draup roles (flag approximate matches) until you have 4.
5. Per site, pull the hiring-difficulty score for the 4 roles in one lookup (0–10) with band and top driver, then their pools in one lookup.
6. A group whose summed site pools fall below its own postings is a bad match: leave it unranked; use the next group.
7. Pattern per role (editable defaults; first match wins):
   - Not enough data: under 2 sites scored.
   - Hard everywhere: High or Very High at every scored site ("worst in [site]" if 1.5+ points above the easiest).
   - Local problem: High or Very High at one site, 1.0+ points lower at another.
   - Manageable: Moderate or Low everywhere.
   - Mixed: anything else.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the roles hard everywhere, the local problems, and what that means for recruiting effort.
- Recommended next step: one action (who, what, by when), and the score gap behind it.
- Table "Difficulty by site": Role (postings) | [Site 1] | [Site 2] | [Site 3] | Pattern. Cells like "7.3 VH"; "–" = No Draup score; "*" = low confidence.
- Table "Where to act": Role | Pattern | Easiest site (ties within 0.3: larger pool) | Approach (editable defaults: Hard everywhere = redesign, training or specialist partner; Local problem = shift headcount to, or source from, the easier site; Manageable = job ads; Mixed = site by site).
- "Angles to use": 3 bullets, each with one number and its window.
- Gaps: no time-to-fill or vacancy data in Draup; postings under facility or brand names may be missing; titles aren't split by site, so check the company hires a role at its easiest site before moving work.
- Detail: titles before merging; mapping notes; per-cell driver, pool and growth/yr (projected).

RULES
- No score returned = "No Draup score": keep it out of patterns and never call it easy.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% (editable default); a low-confidence cell alone never decides a pattern.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Company] across [Sites] (up to 3): its most-posted roles in the last 12 months, Draup's 0–10 difficulty score at each site, and which roles are hard everywhere versus a local problem. Recommend where to act first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Why is [Local-problem role] so much harder in [hardest site]? Explain each driver with evidence.
```

```text
For [Hard-everywhere role], suggest easier adjacent roles we could hire and train at every site.
```

```text
Who else is hiring [hardest role] in [hardest site], and which of them are staffing firms?
```

```text
Turn this into a one-page market note for the company's talent leadership. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A role that is hard at every site is usually a role problem: redesign, training or a specialist partner tends to help more than moving the work.
- A local problem is often the best pitch or planning angle: the easier site's market can feed the hard one through relocation or travel sourcing.
- Not sure which sites to name? Run "Map a company's sites and new locations" first and pick the two or three with the most postings.
- Two sites keep the run quicker; three gives a clearer pattern.

## Related prompts

- [A client's hardest roles to fill](../../prompts/02-hiring-difficulty/client-hard-roles.md): For one client or prospect: what it posted most in your market over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.
- [Difficulty heatmap: roles by places](../../prompts/02-hiring-difficulty/heatmap.md): A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells.
- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [Hardest roles to hire in my industry](../../prompts/14-industry-outlook/hard-roles.md): Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
