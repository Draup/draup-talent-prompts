[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Rising and fading skills for a role

> **A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are refreshing a learning curriculum, a skills framework or an interview scorecard and need evidence of what is changing. Use "Define a role from market data" for a one-off snapshot of the role, "Learning priorities for a job family" to plan across several roles, and "AI skills in non-tech job postings" when the question is about AI across many functions. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Location]` | United Kingdom |
| `[Window end]` | Optional: end of last month |
| `[Context]` | Optional: "refreshing our analyst academy curriculum for next year" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Analyst]
- Location: [country or city, e.g. United Kingdom; default: global]
- Window end (optional): [a date; default: the end of the last full month]
- Context (optional): [e.g. "refreshing our analyst academy curriculum for next year"]

STEPS
1. Resolve the role and location to Draup's exact names and say which were used.
2. Set two explicit windows: Recent = the 12 months ending at Window end; Previous = the 12 months before that. Print both date ranges.
3. For each window, pull the top 50 skills in job postings for the role in the location (job boards left out), with posting counts. Use identical filters in both pulls.
4. For each window, pull total postings for the role (the total across all industries) and report the % change separately.
5. Work out each skill's share of skill mentions: its postings ÷ the sum of postings across the top 50 skills in that window. This corrects for volume changes. Momentum = Recent share ÷ Previous share.
6. Merge only true duplicates (a product and its "(Generic Product)" form, spelling variants; keep near-synonyms separate but side by side) and drop items that aren't skills for this role. Two differently named skills whose counts are within 1% of each other in both windows are one tag counted twice: keep the larger and list the merge. If a platform the role clearly depends on (e.g. a cloud provider) is missing from both top 50s, say it is probably filed as a product rather than a skill and point to "Software and tools named in postings". List what you merged or dropped.
7. Classify (editable defaults): Emerging = momentum 1.25 or higher, or new to the top 50 with a Recent share of 0.5% or more; Fading = momentum 0.85 or lower, or dropped out of the top 50; Stable = the rest. Check low volume first, then Emerging, then Fading. The 5 largest Stable skills are the "foundation skills".

OUTPUT
- Bottom line: 2 sentences: the clearest shift and what it means for training or hiring for this role.
- Recommended next step: one action (who does what, by when) and the momentum figure behind it.
- "Emerging": Skill | Recent share | Previous share | Momentum | Recent postings. Top 8 by momentum, then one line for skills new to the top 50 with their Recent share.
- "Fading": same columns. Top 6, lowest momentum first.
- "Foundation skills": one line listing the 5 largest Stable skills with their Recent share.
- "Volume context": total postings in each window, the % change and one line on what it means.
- Gaps: postings show skills employers name, not proficiency levels; check your own assessment data and manager input.
- Detail: the full top-50 table for both windows, plus merges and drops.

RULES
- Never call a skill emerging because its raw postings rose: use momentum.
- Skip momentum for skills under 30 postings in either window and mark them "low volume" (editable default).
- A skill outside one window's top 50 is "below top 50" in that window, never zero.
- A fading broad label (e.g. "Data Analysis") often means postings now name specific tools: say so before suggesting content cuts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Location], compare the top 50 skills in job postings, last 12 months vs the previous 12: emerging, fading and foundation skills, using each skill's share of skill mentions so volume changes don't mislead.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which companies post the most for this role with the emerging skills? Show the top 10, in-house employers first.
```

```text
Run the same comparison for [Second location] and show where the two markets differ.
```

```text
Turn the emerging skills into a 3-module learning outline with the share of postings behind each module.
```

```text
Run "Which roles need this skill" for the top emerging skill.
```

## Tips for better results

- A country usually gives steadier results than a city; use a city only when it has a few thousand postings for the role.
- Skills with high momentum but small shares are often early signals: worth a pilot module, not a full programme.
- Pair the fading list with your course catalogue: content built around fading skills is often the easiest budget to free up.

## Related prompts

- [Define a role from market data](../../prompts/08-skills-and-roles/role-profile.md): A one-page role profile: Draup's definition, responsibilities, occupation code, automation label and nearby roles, plus the skills and job titles employers actually post for it in your market.
- [Learning priorities for a job family](../../prompts/08-skills-and-roles/learning-priorities.md): A ranked teach-now, teach-next and stop list for up to 3 roles in one job family, backed by two years of skill trends in job postings, each role's automation label, the certifications employers ask for and, if you paste them, your team's own skill counts.
- [Fast-growing tech and the skills it needs](../../prompts/14-industry-outlook/tech-skills.md): The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.
- [AI skills asked for in my roles](../../prompts/06-hiring-demand/ai-skills-roles.md): For up to 3 roles in one market: the share of postings that ask for AI, machine-learning or large-language-model skills this year vs last, a Mainstreaming / Growing / Flat / Fading label per role, and the employers leading AI-flavoured hiring for those roles.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
