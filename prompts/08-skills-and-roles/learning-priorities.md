[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Learning priorities for a job family

> **A ranked teach-now, teach-next and stop list for up to 3 roles in one job family, backed by two years of skill trends in job postings, each role's automation label, the certifications employers ask for and, if you paste them, your team's own skill counts.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are building next year's learning plan or curriculum budget for a job family and need one evidence-based priority list. Use "Rising and fading skills for a role" to go deep on a single role, "Which certifications to fund" for a full fund-or-hire verdict on credentials, and "Build or buy each skill" when the question is whether to train or hire for specific skills. | L&D & Skills, HR Business Partner | In-house HR & TA | 4–6 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles in the job family]` | Accountant, Financial Analyst, Payroll Analyst |
| `[Location]` | Canada |
| `[Certification role]` | Optional: Accountant |
| `[Team skill counts]` | Optional: Accountant 40 people: Payroll Processing 12, Enterprise Resource Planning 18, Variance Analysis 25 |
| `[Context]` | Optional: "Northwind Health's finance academy" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my learning-strategy advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles in the job family: [up to 3, e.g. Accountant, Financial Analyst, Payroll Analyst]
- Location: [country or city, e.g. Canada; default: global]
- Certification role (optional): [one of the roles; default: the first]
- Team skill counts (optional): [e.g. "Accountant 40 people: Payroll Processing 12, Variance Analysis 25"]
- Context (optional): [e.g. "Northwind Health's finance academy"]

STEPS
1. Resolve the roles, location and my team's skills to Draup's exact names; say which were used.
2. Windows: Recent = the last 12 full months; Previous = the 12 before. Print both.
3. For each role and window, pull the top 50 skills in job postings in the location (job boards left out, identical filters). Share = a skill's postings ÷ the sum across that window's top 50. Momentum = Recent share ÷ Previous share. Merge true duplicates and drop non-skills; list both.
4. For each role, note the automation label from Draup's role record ("No label in Draup" if none).
5. For the certification role only, pull certifications in its postings (last 12 months); merge variants, drop junk, degrees and other professions' designations; keep the top 5 as context, outside the ranking.
6. Coverage = people holding the skill ÷ the role's headcount; "unknown" without team counts.
7. Classify each skill per role, first match wins (editable defaults):
   a. Too thin: under 30 postings in either window (new skills: Recent only). If all of a role's skills are too thin, rerun it once wider (country or global) and label it.
   b. Stop (no new content): momentum 0.85 or lower, or dropped out of the top 50.
   c. Teach now: momentum 1.25+ (or new to the top 50), Recent share 1%+, coverage under 50% or unknown.
   d. Teach next: momentum 1.25+ (or new) with a share under 1% or coverage 50%+; or one of the role's 10 largest skills with known coverage under 50%.
   e. Maintain: the rest.
8. Rank Teach now: skills in 2+ roles first, then momentum. If roles disagree on a skill, show both verdicts. In a Digitally Disrupted or Highly Automated role, mark Teach-now skills also in a less exposed role's top 50 "transferable".

OUTPUT
- Bottom line: 2 sentences: the 2–3 skills to teach first, what to stop, and why.
- Recommended next step: one action (who, what, by when) and the momentum figure behind it.
- "Teach now": Skill | Roles | Recent share | Momentum | Coverage. Up to 8 rows.
- "Teach next and stop": Skill | Roles | Verdict | Momentum | Reason. Up to 8 rows.
- "Role context": per role, the automation label and its 3 largest Maintain skills.
- "Certifications employers ask for": top 5, merged mentions, last 12 months.
- Gaps: postings show demand, not proficiency; no course prices or completion data; check your learning system.
- Detail: both windows' top-50 tables, merges, drops, too-thin skills.

RULES
- A skill outside a window's top 50 is "below top 50", never zero.
- A fading broad label (e.g. "Data Analysis") often means postings now name tools: say so before Stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted), never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 600 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles in the job family] in [Location], compare skills in job postings, last 12 months vs the previous 12, add each role's automation label and top certifications, and give me a ranked teach-now, teach-next and stop list.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the Teach-now list into a 3-module curriculum outline, with the momentum figure behind each module.
```

```text
Run "Which certifications to fund" for [Certification role] in [Location] to decide which credentials to sponsor.
```

```text
Which companies in [Location] post most for [Role] with the Teach-now skills? In-house employers first.
```

```text
Draft a one-page learning-plan summary for our leadership team from these results. Check your Draup licence before publishing Draup data externally.
```

```text
Re-run the classification with these updated team skill counts: [counts].
```

## Tips for better results

- Paste team skill counts if you have them, even rough ones from a skills survey: they turn a market trend list into a gap list.
- A country often gives steadier trends than a city; use a city only when each role has a few thousand postings there.
- Skills that rise in several roles of the family are often the cheapest wins, because one module serves everyone.
- Treat a high-momentum skill with a small share as a pilot module, not a full programme.

## Related prompts

- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [Which certifications to fund](../../prompts/08-skills-and-roles/certifications-to-fund.md): A shortlist of certifications to fund for a team, ranked by how often employers ask for them in postings and how rare they are among people already in the role, so budget goes where hiring is hardest.
- [Most requested certifications for a role](../../prompts/06-hiring-demand/certifications.md): The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
