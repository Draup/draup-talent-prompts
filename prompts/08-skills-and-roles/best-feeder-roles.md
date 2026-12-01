[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which of our roles reskill best

> **A ranking of 2–4 of your current roles by how much of a target role's posted skill set they already cover, so you know which teams to recruit into a reskilling programme first and what the best feeder still has to learn.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have one role to fill from inside (e.g. business analysts or data analysts) and several teams that could supply people. Use "Reskilling path between two roles" once you have picked the feeder and need the full skill bridge, pay and pool sizes, "Rank our people for a reskilling cohort" to pick individuals once the team is chosen, and "Destination roles for an exposed role" when you start from one role that is going away and need somewhere to move its people. | L&D & Skills, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target role]` | Business Analyst |
| `[Current roles]` | Claims Assessor, Business Operations Analyst, Reconciliation Specialist |
| `[Location]` | United Kingdom |
| `[People per current role]` | Optional: Claims Assessor 80, Business Operations Analyst 25, Reconciliation Specialist 40 |
| `[Context]` | Optional: "staffing Northwind Health's new process team from operations" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my internal-mobility analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [the role you want to fill from inside, e.g. Business Analyst]
- Current roles: [2–4 roles per pass, e.g. Claims Assessor, Business Operations Analyst, Reconciliation Specialist]
- Location: [country or city, e.g. United Kingdom]
- People per current role (optional): [e.g. Claims Assessor 80, Business Operations Analyst 25, Reconciliation Specialist 40]
- Context (optional): [e.g. "staffing Northwind Health's new process team from operations"]

STEPS
1. Resolve every role and the location to Draup's exact names; say which were used. Flag any of our roles mapped to a broader Draup role whose top posted skills describe other work, and treat its row as a proxy.
2. Pull the top 25 skills in job postings for the target role in the location (last 12 months, job boards left out) and its total postings (the total across all industries). A skill's share = its postings ÷ that total.
3. Pull the top 25 skills in postings for each current role, with the same location and filters. Drop items that aren't skills for the role.
4. For each current role, mark every target skill: Shared (also in that role's top 25), Adjacent (a close relative of one of its skills, with a one-line reason) or Gap.
5. Score each current role: Coverage = the number of Shared plus Adjacent skills out of the target's 25; Weighted coverage = (postings behind Shared skills + half the postings behind Adjacent skills) ÷ postings behind all 25 target skills. Rank by Weighted coverage; within 5 points is a tie (editable default).
6. For the top-ranked role, list the 5 Gap skills with the highest target share: these form the core of the programme.
7. If I gave headcount, total the people in the top two roles.

OUTPUT
- Bottom line: 2 sentences: which current role is the best feeder and how its gap compares with the others.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Feeder ranking": Current role | Shared | Adjacent | Weighted coverage | Verdict. One row per role, best first. Verdict (editable rules of thumb, not Draup measures): strong feeder (Weighted coverage 25% or more), possible (12–24%), long jump (under 12%).
- "What the best feeder must learn": Skill | Share of target postings | Status. The top 5 Gap skills, plus up to 3 Adjacent skills that need a refresher.
- "Headcount view" (only if I gave headcount): one line.
- Gaps: posted skills show what employers ask for, not your people's proficiency; Draup has no data on moves between roles; check internal skills assessments.
- Detail: each role's top 25 skills, marked.

RULES
- If a current role's most-named skill appears in fewer than 30 postings, mark it "thin evidence", retry it once at country level and say so (editable default).
- Adjacent is your judgement: label it so, and link each target skill to at most one current skill.
- Only identical Draup skill names count as Shared; near-synonyms (e.g. "Data Analysis" and "Data Analytics") are Adjacent.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Current roles] as feeders for [Target role] in [Location]: how much of the target's top 25 posted skills each already shares or is close to, weighted by demand, and the gap skills for the best feeder.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Reskilling path between two roles" from the top feeder to [Target role] in [Location].
```

```text
Add [Fourth current role] and [Fifth current role] to the ranking with the same target.
```

```text
Turn the best feeder's gap skills into a 10-week learning outline with the share of postings behind each module.
```

```text
Run "Rank our people for a reskilling cohort" for [Target role] in [Location] with these anonymised skill lists from the top feeder: [paste list].
```

## Tips for better results

- Use the Draup role closest to what your people actually do, not their grade title; check the resolved names before reading the ranking.
- A feeder with lower coverage but many more people can still be the better first cohort: weigh the ranking against headcount and appetite.
- Roles in the same family often share generic tools (office software, ticketing systems); the gap skills usually matter more than the shared list.

## Related prompts

- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Rank our people for a reskilling cohort](../../prompts/08-skills-and-roles/cohort-readiness.md): A readiness ranking of up to 20 anonymised employees against one target role's posted skill set, with bands, a first-cohort list and the 5 modules the cohort most needs.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
