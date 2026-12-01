[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Find Draup's role for our job title

> **The Draup role that matches one of your in-house job titles, chosen from up to 3 candidates by what the job does, the skills Draup lists for it, the titles employers post under it and its pool in your place, so every other supply prompt starts from the right role.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before sizing a role whose in-house title may not be a Draup role (e.g. Controls Engineer, PLC Programmer, Firmware Engineer), or when two Draup roles both look plausible. Use "Match your watch-list to Draup's names" instead to match a whole job catalogue at once, and "Score a niche role Draup doesn't name" when you need a difficulty read for a niche specialism, or "Stand-in roles for titles Draup doesn't name" when no Draup role fits and you want a saved stand-in. | Workforce Planner & People Analytics, Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Talent supply, Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our job title]` | Controls Engineer |
| `[Place]` | Charlotte |
| `[What the job does]` | Optional: programs PLCs and commissions packaging lines |
| `[Must-have skills]` | Optional: PLC programming, Allen-Bradley, SCADA |
| `[Context]` | Optional: we call the same job Automation Engineer at two sites |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our job title: [the title on our requisitions, e.g. Controls Engineer]
- Place: [city, metro area or country, e.g. Charlotte]
- What the job does (optional): [one line, e.g. "programs PLCs and commissions packaging lines"]
- Must-have skills (optional): [up to 5, e.g. PLC programming, Allen-Bradley, SCADA]
- Context (optional): [e.g. "two sites call it Automation Engineer"]

STEPS
1. Resolve Place. Search Draup's roles for our title as written, then without plurals, level words and team tags, then in plain singular words (e.g. "control engineer"), then the job's core word alone (e.g. "informatics" for Nurse Informaticist). A hit can share our words yet be a different job (e.g. "controls engineer" can hit a project-controls role doing cost and schedule work): never accept a hit on wording alone.
2. Shortlist up to 3 candidates: exact hits, then Draup's suggested roles, then peer roles from the best candidate's record. If our title is itself a Draup role, keep it plus one alternative.
3. For each candidate, pull Draup's role record (description, responsibilities, peer roles); ignore its skill list.
4. For each candidate, pull Draup's ordered skill list (top 15) and count the Must-have skills on it, matching spelling variants (e.g. "PLC programming" and "Programmable Logic Controller (PLC)"); a brand against its generic skill (e.g. Epic vs EHR) counts as "category only". With no Must-have skills, compare against What the job does.
5. Size all candidates in the place in one lookup: estimate, 95% range, projected supply growth, profiles.
6. For the top 2 candidates, pull the top 12 posted job titles in the place (last 12 months, job boards out); note whether our title or a close variant appears, and its rank.
7. Verdict per candidate, first match wins: "Different job" (the description describes other work, or most posted titles belong to another occupation); "Best match" (closest job content; ties go to more Must-have skills, then to posted titles that include ours); "Close alternative" (same core work, narrower or adjacent scope); else "Partial".

OUTPUT
- Bottom line: 2 sentences: which Draup role to use and why, and its pool here.
- Recommended next step: one concrete action (e.g. "Save Control Engineer as our name for Controls Engineer this week") and the data point behind it.
- "Candidates": Draup role | Verdict | Skills matched (of N) | Talent (95% range) | Our title posted? Best match first.
- "Why": one line per candidate: the deciding difference in what the job does.
- Gaps: what Draup doesn't show (how your levels map to its roles) and what to check internally (your job descriptions, hiring-manager sign-off).
- Detail: skills per candidate, posted titles, useful peer roles, exact names used.

RULES
- Pool size never decides the match: a large wrong role is still wrong. Use it only to break a tie on equally close job content.
- If Draup shows a candidate as "< 50", masked or at a floor (estimate equal to its lower bound, no growth figure), write "not sized" and judge it on job content.
- If no candidate fits, say so, name the nearest as "Partial" and suggest "Stand-in roles for titles Draup doesn't name" (or "Score a niche role Draup doesn't name" for a difficulty read).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill and place to Draup's exact name and say which name was used. Check each came back: a missing row means an unrecognised name or no data there, not zero; say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Take a role's skills from Draup's skill list for the role, never from the role description's skill list.
- At most 2 tables up front (5 columns, 10 rows); the rest under Detail. Keep to about 400 words; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which Draup role matches our title [Our job title] in [Place]? Compare up to 3 candidates on what the job does, skills, posted titles and pool size; flag look-alikes that are a different job; recommend one.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "How big is the talent pool?" for the best match in [Place].
```

```text
Size the best match and the close alternative together across [City 2] and [City 3].
```

```text
Which of my must-have skills are missing from the best match's skill list, and how much would requiring them shrink the pool?
```

```text
Map these other titles the same way: [Title 2], [Title 3].
```

## Tips for better results

- Add one line on what the job does; it often settles a close call faster than the title does.
- Titles with words like controls, systems or operations can match roles in more than one occupation, so read the description before you accept a hit.
- Once you've chosen, save the Draup name in your context so later prompts use the same role.

## Related prompts

- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [Stand-in roles for titles Draup doesn't name](../../prompts/00-start-here/stand-ins.md): For each specialty, contract or local title Draup doesn't list (an ICU nurse, a travel nurse, a unit secretary), the nearest Draup role, how much of the title's own postings it holds, a narrower cut from posting titles or a Draup skill with its real share, what the stand-in misses, and a paste-ready STAND-INS block for later chats.
- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Compare supply across several roles](../../prompts/01-talent-supply/compare-roles.md): A side-by-side view of 2–10 roles in one place: pool size with range, projected yearly growth, typical experience and the industries each role is concentrated in, so you can see which roles are thin and which compete for the same people.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
