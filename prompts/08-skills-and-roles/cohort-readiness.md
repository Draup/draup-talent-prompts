[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Rank our people for a reskilling cohort

> **A readiness ranking of up to 20 anonymised employees against one target role's posted skill set, with bands, a first-cohort list and the 5 modules the cohort most needs.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have picked the target role and the team to draw from, and now need to choose individuals for the first reskilling cohort. Use "Which of our roles reskill best" to choose which team to draw from in the first place, and "Reskilling path between two roles" for the full skill bridge, pay and pool sizes between two roles. | L&D & Skills, HR Business Partner | In-house HR & TA | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target role]` | Risk Analyst |
| `[Location]` | United Kingdom |
| `[People and their skills]` | E104: Microsoft Excel, Auditing, Internal Controls, Power BI; E117: Customer Service, Microsoft Office, Complaints Handling |
| `[Cohort size]` | Optional: 8 seats |
| `[Context]` | Optional: "Northwind Health operations staff moving into risk" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my internal-mobility analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [the role the cohort will move into, e.g. Risk Analyst]
- Location: [country or city, e.g. United Kingdom]
- People and their skills: [up to 20 people per pass, employee codes only, e.g. "E104: Microsoft Excel, Auditing, Internal Controls, Power BI; E117: Customer Service, Microsoft Office, Complaints Handling"]
- Cohort size (optional): [e.g. 8 seats]
- Context (optional): [e.g. "Northwind Health operations staff moving into risk"]

STEPS
1. Resolve the target role and location to Draup's exact names; say which were used. If the list holds names, emails or anything beyond codes and skills, stop and ask me to remove it.
2. Pull the top 25 skills in job postings for the target role in the location (last 12 months, job boards left out). Drop non-skills. Weight = a skill's postings ÷ postings behind all 25. If the top skill has under 30 postings, use the country or global and say so.
3. Map each person's skills to the target's 25: Shared (same Draup skill, or an obvious spelling variant), Adjacent (a close relative, with a one-line reason) or not relevant. Look up unclear names only when they could change a match (at most 5); list the rest "not mapped".
4. Score each person: Readiness = weights of Shared skills + half the weights of Adjacent skills, as a %. Also count Shared skills.
5. Band each person, first match wins (editable defaults):
   a. List too short: fewer than 4 skills listed. Don't rank; ask for more.
   b. Ready now: Readiness 40%+.
   c. Ready with training: 20–39%.
   d. Long jump: under 20%.
   Within 3 points is a tie: say so rather than ordering them.
6. Build the first cohort: highest Readiness first, up to the cohort size (default: all Ready now or with training); ties go to more Shared skills. Then list the 5 heaviest target skills the cohort most often lacks: the core modules.

OUTPUT
- Bottom line: 2 sentences: how many are ready now or with training, and their shared gap.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Readiness ranking": Code | Shared | Adjacent | Readiness | Band. Top 10 up front, best first; the rest in Detail.
- "Cohort modules": Skill | Weight | People in the cohort missing it. 5 rows.
- Gaps: skill lists say nothing about proficiency; Draup has no data on your people or on moves between roles; check assessments and each person's interest before selecting.
- Detail: the target's 25 skills with weights; each person's marks; unmapped items.

RULES
- Adjacent is your judgement: label it so, and link each target skill to at most one of a person's skills.
- Never add a skill a person didn't list; rank only on the skills given.
- Never infer age, gender or any other protected trait from codes or skills.
- Readiness opens a conversation; it is not a selection decision: say so once.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data stays aggregate and anonymous: work only with the codes given and never ask for or output names or contact details.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Score each of [People and their skills] (employee codes only) against the top 25 posted skills for [Target role] in [Location], band them by readiness and pick a first cohort of [Cohort size] with its core modules.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the cohort modules into a 12-week learning outline with the weight of each skill behind every module.
```

```text
Re-score with these updated skill lists after the skills survey: [paste anonymised list].
```

```text
Run "Reskilling path between two roles" from [Current role] to [Target role] in [Location] to add pay and pool sizes.
```

```text
Score the same people against [Second target role] and show who fits either role better.
```

## Tips for better results

- Ask people to list skills in the words their job uses; a short survey with a pick-list of the target's skills gives cleaner matches than free text.
- Use the same skill list format for everyone: one detailed list and one sparse list will rank on effort, not ability.
- A Long-jump person with strong interest can still join a later cohort; readiness is about the first module, not the ceiling.

## Related prompts

- [Which of our roles reskill best](../../prompts/08-skills-and-roles/best-feeder-roles.md): A ranking of 2–4 of your current roles by how much of a target role's posted skill set they already cover, so you know which teams to recruit into a reskilling programme first and what the best feeder still has to learn.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
