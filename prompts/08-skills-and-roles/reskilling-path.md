[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Reskilling path between two roles

> **The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are planning an internal mobility or redeployment programme (e.g. moving network engineers into cloud roles) or testing whether reskilling beats hiring. Use "Which of our roles reskill best" when several current roles could feed one target, "Career ladder for a job family" for moves up within one family, "Which roles need this skill" when you start from a skill rather than a role, and "Behavioural skills for a role move" for the non-technical side of the same move. | L&D & Skills, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand, Pay & rewards, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[From role]` | Network Engineer |
| `[To role]` | Cloud Engineer |
| `[Location]` | India |
| `[People in scope]` | Optional: 60 network engineers in Pune and Chennai |
| `[Context]` | Optional: "data-centre work moves to the cloud over two years" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my internal-mobility and reskilling advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- From role: [current role, e.g. Network Engineer]
- To role: [target role, e.g. Cloud Engineer]
- Location: [country or city, e.g. India]
- People in scope (optional): [e.g. 60 network engineers in Pune and Chennai]
- Context (optional): [e.g. "data-centre work moves to the cloud over two years"]

STEPS
1. Resolve both roles and the location to Draup's exact names; say which were used.
2. Pull Draup's role record for both roles: family, description, automation label and peer roles. Any peer of either role whose work sits between the two is a possible stepping stone; across families, check the target's peers first.
3. Pull the top 25 skills in job postings for each role in the location (last 12 months, job boards left out) and both roles' total postings (the total across all industries).
4. Classify each target-role skill: Shared (also in the current role's top 25); Adjacent (a close relative of a current skill, with a one-line reason); Gap (neither). Rank by share of target-role postings.
5. Sequence the learning (editable defaults): wave 1 = Adjacent skills plus Gap skills in 50%+ of target postings; wave 2 = other Gap skills in 30%+; wave 3 = the rest.
6. Pull median base pay for both roles in the location (one comparison) and both talent pools' size and projected supply growth per year.

OUTPUT
- Bottom line: 2 sentences: how big the jump is and whether building looks better than buying.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skill bridge": Skill | Status | Share of target postings | Wave. Top 10 by share; the rest under Detail.
- "Coverage": % of the target's top 25 that is Shared, Adjacent and Gap, with a verdict: light (over 70% Shared + Adjacent), moderate (40–70%) or major (under 40%). (Editable rules of thumb, not Draup measures.)
- "Stepping stones": up to 3 peer roles, one line each.
- "Build vs buy": Role | Median annual base pay (local, USD) | 10th–90th percentile | Talent pool (95% range) | Growth/yr (projected).
- Gaps: posting skills show what employers ask for, not proficiency or learning time; Draup has no role-to-role move data here; check internal skills assessments; if the step-up is flagged, run "Keep the people we reskill" before the cohort finishes.
- Detail: both roles' full skill lists.

RULES
- If the target pays the same or less, say so: the case rests on demand and pool size; if it pays 15%+ more (editable default), flag the step-up and the retention risk it creates once people finish. If either median is Low confidence or rests on under 30 salaries, call the step-up indicative; it never decides build vs buy.
- Adjacent is your judgement: label it so.
- Under 100 postings for either role in the location, use the country and say so (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that both roles and the place came back in each answer; a missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Reskilling path from [From role] to [To role] in [Location]: shared skills, gap skills ranked by share of target-role postings, stepping-stone roles, base pay for both roles, and both talent pools' size and growth.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn waves 1 and 2 into a 12-week learning plan with milestones.
```

```text
Run "Rank our people for a reskilling cohort" for [To role] in [Location] with these anonymised skill lists: [paste list].
```

```text
Repeat this for the stepping-stone role as the target.
```

```text
Which companies hire the most [To role] in [Location]? Show in-house employers first.
```

```text
Run "Build, buy or borrow a capability" for [To role] in [Location] to add hiring difficulty to the build-vs-buy case.
```

## Tips for better results

- Pick the city where the people actually sit if it has enough postings; skill mixes can differ between hubs.
- Stepping-stone roles often make the move feel smaller to employees and managers: a good way to frame the programme.
- When pay is similar, retention after reskilling usually depends on the work and career path, so pair the programme with a clear next role.

## Related prompts

- [Which of our roles reskill best](../../prompts/08-skills-and-roles/best-feeder-roles.md): A ranking of 2–4 of your current roles by how much of a target role's posted skill set they already cover, so you know which teams to recruit into a reskilling programme first and what the best feeder still has to learn.
- [Career ladder for a job family](../../prompts/08-skills-and-roles/career-ladder.md): A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
