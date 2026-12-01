[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Automation exposure for a role mix

> **Your role mix grouped by Draup's automation label, with each role's two-year posting trend in your market, so you can see which exposed roles are already losing demand and where to start reskilling.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are preparing an AI and automation workforce briefing, prioritising reskilling budgets, or sanity-checking an outside automation estimate. Use "Destination roles for an exposed role" to find where a flagged role's people could move, "Reskilling path between two roles" once you know the destination, and "AI skills in non-tech job postings" to see AI showing up inside roles rather than replacing them. | L&D & Skills, Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Customer Service Agent, Accountant, Data Entry Operator, Financial Analyst |
| `[Location]` | Philippines |
| `[Headcount per role]` | Optional: Customer Service Agent 420, Accountant 85, Data Entry Operator 60 |
| `[Context]` | Optional: "the board wants an automation view of our Manila shared-services centre" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my future-of-work analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 roles per pass, e.g. Customer Service Agent, Accountant, Data Entry Operator, Financial Analyst]
- Location: [country or city, e.g. Philippines]
- Headcount per role (optional): [e.g. Customer Service Agent 420, Accountant 85, Data Entry Operator 60]
- Context (optional): [e.g. "the board wants an automation view of our Manila shared-services centre"]

STEPS
1. Resolve every role and the location to Draup's exact names; say which were used, list any role that didn't resolve, and flag any role mapped to a broader Draup role whose description doesn't match the work (e.g. mortgage vs insurance underwriting).
2. For each role, pull Draup's role record: automation label, family and responsibilities. Treat spelling variants of a label (e.g. different capitalisation) as the same label. A role with no label is "No label in Draup".
3. Order the labels from least to most exposed: Digital Natives, Digitally Influenced, Digitally Disrupted, Highly Automated. Group the roles by label.
4. For each role, pull monthly job postings in the location for the last 24 complete months and re-sort them by month. Compute Recent (last 12 months) and Previous (the 12 before) totals and the % change. Pull the same two totals once for all postings in the location; "vs market" = the role's % change minus the market's. If one month holds over a third of a role's Recent postings, call it a hiring burst, not a trend.
5. Flag (editable defaults): Act now = Digitally Disrupted or Highly Automated AND down 15+ points vs market; Watch = any other exposed role, or a less exposed role down 15+ points vs market; Stable = the rest.
6. For each Act-now role, pick the 2 responsibilities from its list most likely to change and say why in one line. Label this as your judgement, not Draup's.
7. If I gave headcount, total it by label.

OUTPUT
- Bottom line: 2 sentences: how much of the mix sits in the two most exposed labels and whether market demand is confirming it.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Role mix by label": Role | Automation label | Postings, last 12 months | Change vs previous 12 (vs market) | Flag. One row per role, most exposed first.
- "Headcount by label" (only if I gave headcount): Label | Roles | Headcount | Share of headcount.
- "Act-now notes": the 2 responsibilities likely to change for each flagged role.
- Gaps: the label is Draup's role-level view, not a task-level study or a job-loss forecast; check internal workload data and process-automation plans.
- Detail: monthly postings per role, in date order.

RULES
- Show the label only: never show, rank or average a numeric automation score.
- Never present a label as a prediction of job losses or a timeline.
- If a role has under 100 postings in either window, mark its trend "low volume" and don't flag on it (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Group [Roles] by Draup's automation label (labels only, no scores) and add each role's postings in [Location], last 12 months vs the previous 12 and vs the whole market; flag exposed roles falling faster than the market.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Destination roles for an exposed role" for [Act-now role] in [Location].
```

```text
Run "Reskilling path between two roles" from [Act-now role] to [Target role].
```

```text
Turn this into a one-page board note with the table and three recommendations. Check your Draup licence before publishing Draup data externally.
```

```text
Show which AI and automation terms appear in postings for [Act-now role] this year vs last.
```

## Tips for better results

- Use your own role names in Roles, but expect Draup to map them to its market roles; check the resolved names before reading the table.
- A falling posting trend in an exposed role is a stronger signal than the label alone; a label with rising demand often means the work is changing, not disappearing.
- Keep the responsibilities step as a conversation starter with managers, not a decision.

## Related prompts

- [Destination roles for an exposed role](../../prompts/08-skills-and-roles/exposed-role-destinations.md): For one role Draup labels as highly exposed to automation, up to 3 less exposed destination roles ranked by how much of their posted skill set your people already share, with the bridge skills for the top two.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [AI impact one-pager for leadership](../../prompts/17-executive-briefings/ai-impact-onepager.md): A one-page leadership view of how AI is reshaping hiring in your industry: AI-related job postings, their growth and share of all postings, which functions and peers lead, Draup's automation label for your key roles with reskilling options, and three moves to make.
- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
