[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Define a role from market data

> **A one-page role profile: Draup's definition, responsibilities, occupation code, automation label and nearby roles, plus the skills and job titles employers actually post for it in your market.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are creating or refreshing a role in your job architecture, briefing a hiring manager, or checking what a title really means in a new market. Use "Draft a job description from postings" when you need a ready-to-edit job ad, "Rising and fading skills for a role" when the question is how the skill mix is changing, and "Same role, two markets" to compare two countries. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Product Owner |
| `[Location]` | Toronto |
| `[Our title or definition]` | Optional: Digital Product Owner, band 7, plus a pasted summary |
| `[Context]` | Optional: "new role for our Toronto digital hub" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the role to define, e.g. Product Owner]
- Location: [city or country for the posting data, e.g. Toronto; default: global]
- Our title or definition (optional): [your internal title, level or a pasted role summary, e.g. "Digital Product Owner, band 7"]
- Context (optional): [anything else, e.g. "new role for our Toronto digital hub"]

STEPS
1. Resolve the role to Draup's exact role name and the location to Draup's place name, and say which names were used. If only near matches exist, show the 3 closest and pick the best, saying why.
2. Pull Draup's role record: role family, occupation, description, responsibilities, occupation code (O*NET code and title), automation label and peer roles. Ignore any skill list inside the role record.
3. Pull job postings for the role in the location, last 12 months, leaving out job boards: the top 15 skills by number of postings, the top 8 job titles, and total postings (the total across all industries).
4. Pull Draup's ordered skill list for the role (top 20). Mark each posting skill "core" if it is also in Draup's list, or "market-specific" if it is not. List Draup-list skills missing from postings as "check".
5. Pick the 8 peer roles closest in work (same family first) and say in one line each how they differ, from their names and this role's record only.
6. If I gave our title or definition, compare it with steps 2–4 and list up to 5 gaps: skills or responsibilities the market expects that ours lacks, or the reverse.

OUTPUT
- Bottom line: 2 sentences: what this role is in this market and the one thing most role definitions miss.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Role at a glance": family, occupation, occupation code and title, automation label, and posting volume (postings, last 12 months, location).
- "What employers ask for": Skill | Postings (last 12 months) | Share of postings | Core or market-specific. Top 10 by postings; the next 5 under Detail.
- "What the role does": the responsibilities, tightened to 6–8 bullets.
- "Titles used": the top 8 titles with posting counts.
- "Nearby roles": 8 peer roles with a one-line difference each.
- "Gaps vs our definition": only if I gave one.
- Gaps: what Draup doesn't have here (e.g. level-by-level definitions, your internal grades) and what to check internally.
- Detail: skills 11–15, Draup's full ordered skill list and the "check" items.

RULES
- Share of postings = postings naming the skill ÷ total postings for the role in the same location and window. Under 50 total postings, widen to the country (or to global if I gave a country) and say so (editable default).
- If the role was matched to a near name, say so in the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Profile the [Role] role in [Location] from Draup: definition, responsibilities, occupation code, automation label, 8 nearby roles, top skills in job postings (last 12 months, share of postings) and the job titles used.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Rising and fading skills for a role" for this role and location.
```

```text
Turn this profile into a job description for our team. Check your Draup licence before publishing Draup data externally.
```

```text
Compare this role with the peer role that looks closest, skill by skill.
```

```text
Show the same profile for [Second location] and highlight what differs.
```

## Tips for better results

- Give a city when hiring is local: skill mixes often differ between markets for the same title.
- Paste your current role summary into the optional input; the gap list is usually the most useful part for HRBPs.
- If the role name doesn't resolve, try the plainest version of the title ("Product Owner" rather than "Senior Digital Product Owner II").

## Related prompts

- [Draft a job description from postings](../../prompts/08-skills-and-roles/jd-draft.md): An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [Find Draup's role for our job title](../../prompts/00-start-here/title-to-role.md): The Draup role that matches one of your in-house job titles, chosen from up to 3 candidates by what the job does, the skills Draup lists for it, the titles employers post under it and its pool in your place, so every other supply prompt starts from the right role.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
