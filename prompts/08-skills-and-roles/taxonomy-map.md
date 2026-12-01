[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Map our skills list to the market

> **Each item in your internal skills framework matched to Draup's market skill name (exact, close, partial or no market equivalent), with postings demand, the skills employers pair it with, and a short list of items to rename or retire.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are starting a skills-based organisation project, cleaning up a skills framework or connecting your learning catalogue to market language. Use "Which roles need this skill" to go deep on one skill, "Rising and fading skills for a role" to see which skills are growing within a role, and "Is our curriculum still current?" to check course modules against posting trends. | L&D & Skills, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our skills]` | Stakeholder engagement, Data storytelling, Process automation, SQL, Customer empathy |
| `[Location]` | India |
| `[Context]` | Optional: "Fabrikam Manufacturing's new operations skills framework" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-taxonomy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our skills: [up to 5 items per pass, worded as in your framework, e.g. Stakeholder engagement, Data storytelling, Process automation, SQL, Customer empathy]
- Location: [country or city, e.g. India; default: global]
- Context (optional): [e.g. "Fabrikam Manufacturing's new operations skills framework"]

STEPS
1. Resolve the location to Draup's exact name and say which was used.
2. For each item, search Draup's skill names. Take the exact match if there is one; otherwise up to 2 of the closest Draup skills, with one line on how each differs in meaning. Mark the match: Exact; Close (same meaning, different wording); Partial (narrower or broader); or None (nothing close, or only role names come back).
3. For each matched Draup skill, pull job postings asking for it in the location (last 12 months, job boards left out) with the top 4 skills in those postings. The first row should be the skill itself: its count is the skill's postings and confirms the match. The next 3 rows are the skills employers most often pair it with. If the first row is a different skill, the match failed: say so and try the next candidate once.
4. Pull total postings in the location once (the total across all industries, job boards left out), then band each skill by its share of them (editable defaults): High = 0.1%+; Medium = 0.01–0.099%; Low = 0.002–0.0099%; Thin = under 0.002%.
5. Spot behaviours and values (e.g. "customer empathy", "ownership"): job-posting skill lists often don't carry them. Mark them "behaviour: not a posted skill" instead of forcing a match.
6. Build the rename-or-retire list: items with a Close match whose Draup wording is clearer, items marked None, and items with Thin demand.

OUTPUT
- Bottom line: 2 sentences: how much of our list maps cleanly to market language and the one change that would help most.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills map": Our skill | Draup skill | Match | Postings (last 12 months) | Demand band. One row per item (two rows if it maps to two Draup skills).
- "Often paired with": one line per mapped skill naming its 3 companion skills: useful wording for framework definitions.
- "Rename or retire": up to 5 items, each with a suggested market wording or the reason to retire it.
- Gaps: Draup's skill names reflect posting language, not proficiency levels or how a skill is used on the job; behaviours need your own definitions; check with framework owners and managers.
- Detail: every candidate Draup skill considered per item.

RULES
- Never force a match: if the closest Draup skill changes the meaning, mark it Partial and say why.
- Never add two skills' postings together: one posting can name both. Show each on its own row.
- Postings counts are not comparable between a broad skill (e.g. SQL) and a niche one; read the band, not the rank, when deciding what to keep.
- Work 5 items per pass, then offer to continue with the next 5.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a skill's demand from job postings (counted); never from a role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map our skills list [Our skills] to Draup's skill names (exact, close, partial or none), with postings in [Location] over the last 12 months, the skills employers pair each with, and items to rename or retire.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Continue with the next 5 items: [paste].
```

```text
For the items marked Close, rewrite our framework definitions using Draup's wording and their companion skills.
```

```text
Run "Which roles need this skill" for [Mapped skill] to see which roles should carry it in our framework.
```

```text
Compare postings for our High-demand skills last 12 months vs the previous 12 to see which are growing.
```

## Tips for better results

- Paste items exactly as your framework words them; the match column is most useful when it shows where your wording drifts from the market's.
- Behaviours and values rarely map to posting skills; keep them in your framework, but define them yourself.
- Run the map in the country where most of your people sit; the same skill can sit in a different band elsewhere.

## Related prompts

- [Which roles need this skill](../../prompts/08-skills-and-roles/roles-for-a-skill.md): For one skill in your market: the job titles, functions and kinds of work that ask for it, and the skills most often paired with it, so you know who to train first and what to bundle into a learning pathway.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
