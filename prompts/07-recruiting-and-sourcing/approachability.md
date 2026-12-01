[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How movable is this talent pool

> **How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before planning outreach volume or deciding which target companies to work first. Use "Target companies to source from" first if you don't yet know which employers hold the talent, "Outreach volume for one req" for a weekly contact plan to a slate date, and "How a target company levels a role" when a target shows few people under your title. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Talent pool profiles, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Site Reliability Engineer |
| `[City]` | Bengaluru |
| `[Target employers]` | Optional: contosocloud.com, wingtipsoftware.com, alpinesoftware.com |
| `[Experience band]` | Optional: 4–10 years |
| `[Context]` | Optional: must start within 60 days |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Site Reliability Engineer]
- City: [metro area, e.g. Bengaluru]
- Target employers (optional): [up to 4 company websites, e.g. contosocloud.com, wingtipsoftware.com; default: the 4 largest in-house employers of this talent]
- Experience band (optional): [total years, e.g. 4–10; default: all]
- Context (optional): [anything else, e.g. "must start within 60 days"]

STEPS
1. Resolve Role, City and each target employer (by website); say which names were used. If a website returns a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Pool tenure: for people holding [Role] in [City] (Draup profiles, experience band if given), pull years at current employer. Report the median and the shares under 1, 1–2, 3–5, 6–10 and over 10 years, all from this one distribution (lowest bucket = under 1 year; top bucket = 20+).
3. Time in title: years in current title for the same group: the median, and the share with 3+ years (editable default for "due a step up").
4. Experience: median total experience and median tenure at current company from Draup's seniority breakdown for [Role] in [City], with its profile count.
5. With no target employers given, take the 4 largest in-house current employers of the same group (skip services firms unless I ask). For each, pull years at current employer for [Role] in [City] there: matching profiles, median, share under 3 years.
6. Read each employer in this order, first match wins (editable defaults): under 30 matching profiles = counts only (other titles may hold this work); Restless = median 2 years or less, or half or more under 3 years; Settled = median 5 years or more; Mixed = the rest.

OUTPUT
- Bottom line: 2 sentences: how movable this pool looks and where to start.
- Recommended next step: one action (e.g. "work the two Restless employers first this week") and the data point behind it.
- "Pool at a glance": Measure | Value | Base (profiles). Rows: median years at employer; under 3 years; over 10 years; median years in title; 3+ years in title; median total experience.
- "By target employer": Company | Matching profiles | Median years at employer | Under 3 years | Read.
- "What this means for outreach": 3 bullets of advice (how wide to cast the net, which message suits short- vs long-tenure groups).
- Gaps: tenure, not intent to move; check response rates by source company.
- Detail: full tenure distribution, grouped; filters applied.

RULES
- Short tenure is a proxy for openness, not proof: never call a group "ready to move".
- Treat 2–5 years at the current employer as the outreach sweet spot and under 1 year as harder to move (editable defaults).
- Take shares only from within one distribution. If the seniority breakdown's profile count differs from the tenure total, show both; don't reconcile them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "years at current employer, median, current profiles"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Seniority and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How long have [Role] people in [City] been at their employer and in their title? Median, share under 3 years, and the same for [Target employers], each labelled Settled, Mixed or Restless.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the employer table for 4 more companies: [websites].
```

```text
Show tenure for people with 3–8 years of total experience only.
```

```text
Which of the Restless employers are also posting this role right now?
```

```text
Write two outreach openers: one for people under 3 years at their employer, one for people over 6 years. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A Restless employer is a good place to start, but a relevant message usually matters more than timing.
- Give target employers by website so Draup lands on the right company.
- Re-run every quarter: tenure patterns often shift after reorganisations and layoffs.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Outreach volume for one req](../../prompts/07-recruiting-and-sourcing/outreach-volume.md): How many people to contact each week to reach a slate of a given size by your date, built from the measured reach of your search, the share of that pool likely to move and your own response and conversion rates, with a warning when the plan would exhaust the market.
- [Junior, mid and senior availability](../../prompts/01-talent-supply/seniority-mix.md): How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.
- [Is a balanced shortlist realistic here?](../../prompts/11-diverse-talent/slate-check.md): A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
