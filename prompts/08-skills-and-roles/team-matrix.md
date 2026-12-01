[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Skills matrix for a cross-functional team

> **For up to 4 roles that work in one team, the top skills employers ask for in each role, the skills the roles share and the ones only one role carries, as a matrix for team design, hiring order and a shared learning plan.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are designing a new squad, planning cross-training, or building one learning plan for several roles in a team. Use "Reskilling path between two roles" for one move between two roles, "Map our skills list to the market" to match your own framework's wording, "Map a company's roles and skills" to see how a named company groups its roles, and "Learning priorities for a job family" for a trend-based learning plan. | L&D & Skills, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Product Manager, UI/UX Designer, Software Test Engineer, Site Reliability Engineer |
| `[Location]` | Toronto |
| `[Team purpose]` | Optional: Contoso Retail's checkout and payments squad |
| `[Context]` | Optional: "we can hire two people this year and cross-train the rest" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my team-design and skills analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 roles per pass, e.g. Product Manager, UI/UX Designer, Software Test Engineer, Site Reliability Engineer]
- Location: [city or country, e.g. Toronto; default: global]
- Team purpose (optional): [e.g. Contoso Retail's checkout and payments squad]
- Context (optional): [e.g. "we can hire two people this year and cross-train the rest"]

STEPS
1. Resolve each role and the location. Common job titles may not be Draup roles: use the nearest role, confirm a suggested match returns postings, and say so. If I list more than 4 roles, do the first 4 and offer the rest as a second pass.
2. For each role, pull the top 15 skills in postings in the location (last 12 months, job boards left out) and total postings (the total across all industries). If a role has under 50 postings, use the country for that role and say so (editable default).
3. Work out shares: postings naming the skill ÷ that role's total postings. A skill missing from a role's top 15 is "below top 15 (under X%)", X being that role's 15th skill's share.
4. Merge only true duplicates in Draup's naming (e.g. a skill and its "design" variant) and say what you merged.
5. Classify each skill, first match wins (editable defaults): Role name = repeats a role's own name (list it, keep it out of the matrix); Shared core = 20%+ of postings in 3 or more roles; Shared pair = 20%+ in exactly 2 roles; Owned = 20%+ in one role only; Supporting = in a role's top 15 but under 20% everywhere.
6. From the Owned skills, name the role whose skills no one else in the team covers most (the hardest seat to back up), and from the Shared core, the skills worth one joint learning programme.

OUTPUT
- Bottom line: 2 sentences: how much the roles overlap and what it means for hiring order and cross-training.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills matrix": Skill | one column per role (share of postings, last 12 months). Up to 10 rows: Shared core first, then Shared pair, then the largest Owned skills.
- "Shared learning plan": up to 3 shared skills, each with the roles and shares behind it.
- "Single owners": per role, up to 3 Owned skills, with cross-training ideas labelled as your judgement.
- Hiring order: one line on which seat to fill first and why, labelled as your judgement.
- Gaps: posting skills show demand, not proficiency or how work is split in your team; check with team leads and your own skills inventory.
- Detail: each role's top 15 skills with counts and shares, total postings per role, and merges.

RULES
- Compare shares, never raw counts: roles differ in posting volume.
- Never add shares across roles; one person can hold skills from several columns.
- With 4 roles the matrix has 5 columns; if I add a fifth role, split the matrix into two tables.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a skills matrix for [Roles] in [Location] from job postings (last 12 months): each role's top skills by share, skills shared across roles, skills only one role carries, and a shared learning plan.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the second pass for the remaining roles and merge them into one matrix.
```

```text
Turn the shared learning plan into a 3-module outline with the share of postings behind each module.
```

```text
For the hardest seat to back up, run "Reskilling path between two roles" from the closest other role.
```

```text
Show the same matrix for [Second location] and highlight what differs.
```

## Tips for better results

- Pick roles that genuinely work together day to day; the matrix is most useful for one squad, not a whole department.
- Shared skills are usually the cheapest learning investment: one programme serves several roles.
- A role with many Owned skills is often the riskiest single point of failure; it is worth backing up before adding headcount elsewhere.

## Related prompts

- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Map our skills list to the market](../../prompts/08-skills-and-roles/taxonomy-map.md): Each item in your internal skills framework matched to Draup's market skill name (exact, close, partial or no market equivalent), with postings demand, the skills employers pair it with, and a short list of items to rename or retire.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
