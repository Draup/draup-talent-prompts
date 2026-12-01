[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Destination roles for an exposed role

> **For one role Draup labels as highly exposed to automation, up to 3 less exposed destination roles ranked by how much of their posted skill set your people already share, with the bridge skills for the top two.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A role is shrinking or flagged as exposed (e.g. tellers, data entry, claims processing) and you need realistic places to move its people. Use "Automation exposure for a role mix" first to find which roles are exposed, "Which of our roles reskill best" when you start from one target role and several sources, and "Reskilling path between two roles" for the full plan once a destination is chosen. | L&D & Skills, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Exposed role]` | Bank Teller |
| `[Location]` | India |
| `[Candidate destinations]` | Optional: Banking Relationship Manager, Retail Banking Specialist |
| `[People in scope]` | Optional: 300 tellers across 40 branches |
| `[Context]` | Optional: "branch transactions are moving to self-service" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my redeployment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Exposed role: [e.g. Bank Teller]
- Location: [country or city, e.g. India]
- Candidate destinations (optional): [up to 3 roles you are already considering, e.g. Banking Relationship Manager, Retail Banking Specialist]
- People in scope (optional): [e.g. 300 tellers across 40 branches]
- Context (optional): [e.g. "branch transactions are moving to self-service"]

STEPS
1. Resolve the role, any candidates and the location to Draup's exact names; say which were used.
2. Pull the exposed role's record: automation label, family, responsibilities and peer roles. If its label is not Digitally Disrupted or Highly Automated, say so and ask whether to continue.
3. Build up to 3 candidates: my listed roles first, then peer roles whose work builds on the exposed role's responsibilities. If fewer than 2 candidates keep a less exposed label after step 4, propose up to 2 roles from neighbouring families that use the same core tasks, mark them "suggested beyond Draup's peer list" and confirm each exists in Draup.
4. Pull each candidate's record for its automation label and family. Order labels from least to most exposed: Digital Natives, Digitally Influenced, Digitally Disrupted, Highly Automated. Keep candidates with a less exposed label than the exposed role; list the rest as "also exposed".
5. Pull the top 20 skills in job postings for the exposed role and each kept candidate in the location (last 12 months, job boards left out). Drop items that aren't skills for the role. If the exposed role's top skill has under 30 postings, use the country or global for it and say so.
6. For each kept candidate, mark its 20 skills Shared (also in the exposed role's top 20), Adjacent (a close relative, with a one-line reason) or Gap. Overlap = (Shared + half the Adjacent) ÷ 20.
7. Rank candidates by Overlap. For the top 2, list the 3 Gap skills ranked highest in their postings.

OUTPUT
- Bottom line: 2 sentences: the most realistic destination and how big the move is.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Destinations": Candidate | Automation label | Shared | Adjacent | Overlap. Best first; mark "thin evidence" where it applies.
- "Bridge skills": the 3 Gap skills for each of the top 2 destinations, with their postings.
- "Also exposed": one line naming candidates dropped for their label.
- Gaps: Draup has no data on moves between roles; demand for each destination isn't checked here (run "Is demand rising or falling?"); check internal vacancies and managers' views.
- Detail: each role's top 20 skills with marks.

RULES
- Show the automation label as a label only, never a number, and never present it as a prediction of job losses or a timeline.
- Adjacent is your judgement: label it so, and link each candidate skill to at most one current skill.
- If a role's most-named skill appears in fewer than 30 postings, mark it "thin evidence" and don't rank it above a candidate with real evidence (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Exposed role] in [Location], find up to 3 destination roles with a less exposed automation label (from Draup's peer roles or my list), ranked by overlap with their top posted skills, plus bridge skills for the best two.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Reskilling path between two roles" from [Exposed role] to the top destination in [Location].
```

```text
Add [Another candidate role] to the comparison.
```

```text
Which companies in [Location] post most for the top destination? In-house employers first.
```

```text
Draft a one-page note for employees in [Exposed role] explaining the destination options. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- List the roles you can actually open internally as candidates; the best market match is only useful if you have vacancies in it.
- Customer-facing exposed roles often move best into advisory or relationship roles in the same family, where product and compliance knowledge carries over.
- Share the bridge skills with employees early: a named destination usually makes reskilling feel less like a threat.

## Related prompts

- [Automation exposure for a role mix](../../prompts/08-skills-and-roles/automation-labels.md): Your role mix grouped by Draup's automation label, with each role's two-year posting trend in your market, so you can see which exposed roles are already losing demand and where to start reskilling.
- [Which of our roles reskill best](../../prompts/08-skills-and-roles/best-feeder-roles.md): A ranking of 2–4 of your current roles by how much of a target role's posted skill set they already cover, so you know which teams to recruit into a reskilling programme first and what the best feeder still has to learn.
- [Where can our affected staff find work?](../../prompts/09-workforce-planning/outplacement-map.md): An outplacement map for up to 4 roles being cut in up to 2 cities: how many openings exist for each role now and whether demand is rising or falling, the in-house employers hiring it, adjacent roles worth pointing people to, and the local base-pay range, with a Tight/Workable/Absorbable outlook per role and city.
- [Redeployment memo for roles at risk](../../prompts/17-executive-briefings/redeployment-memo.md): A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
