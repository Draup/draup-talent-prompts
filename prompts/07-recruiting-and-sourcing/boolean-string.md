[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Build a Boolean search string

> **Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're starting a search in LinkedIn Recruiter, a job board or your ATS. Use "Adjacent titles to widen the search" first if you're unsure which titles count as the same job, and "Sourcing plan for one req" when you want one string inside a full day-one plan. If the job is a specialty inside a broader role (e.g. ICU nurse), run "Find a specialty inside a broad role" first for the titles and credential in use. | Recruiter & Sourcer, Staffing & RPO Firms | Everyone | 4–6 min | Roles & skills, Hiring demand, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Salesforce Developer |
| `[City]` | Pune |
| `[Must-have skills]` | Optional: Apex, Lightning Web Components |
| `[Exclude]` | Optional: intern, trainee, sales executive |
| `[Search tool]` | Optional: LinkedIn Recruiter |
| `[Context]` | Optional: product companies only |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing specialist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Salesforce Developer]
- City: [metro area, e.g. Pune]
- Must-have skills (optional): [e.g. Apex, Lightning Web Components]
- Exclude (optional): [titles to keep out, e.g. intern, trainee]
- Search tool (optional): [e.g. LinkedIn Recruiter; default: generic Boolean]
- Context (optional): [e.g. "product companies only"]

STEPS
1. Resolve Role, City and must-haves to Draup's exact names; say which were used. If Role is a specialty of a broader Draup role (e.g. ICU nurse → Registered Nurse), use that role, say so, and keep the specialty words. Use Draup's skill names for reach checks, everyday wording in the string.
2. Titles: the top 15 normalised posting titles for [Role] in [City], last 12 months (drop one-offs), and the top 15 profile titles of people holding [Role] in [City] (merge spelling variants). With specialty words, add the top 10 posting titles containing them or their variants (e.g. ICU, critical care), minus neighbouring specialties (e.g. NICU).
3. Skills: the top 20 posting skills for [Role] in [City], last 12 months, with counts; pick 3–5 role-defining ones plus my must-haves.
4. Peer roles: up to 3 from Draup's role definition doing the same job, as widening titles (none? say so); ignore its skill list.
5. Blocks. Title: OR of quoted title variants from step 2, seniority words removed. Specialty: OR of specialty titles. Skill: OR of role-defining skills and must-haves (specialty but no must-haves? use its closest Draup skill). Exclusion: NOT my exclusions plus obvious false positives.
6. Strings. Narrow: titles AND each must-have AND any role skill. Balanced: titles AND any must-have (none given: any role skill). Broad: titles plus peer titles AND any role skill or must-have. With a specialty: Narrow = specialty titles AND any must-have; Balanced = specialty titles OR (titles AND any must-have). Add exclusions to all three; fit my search tool's syntax.
7. Reach in [City] profiles, one count each (totals only, no gender split): titles alone, Narrow, Balanced, Broad as built (exclusions left out). Specialty Balanced: count specialty titles alone and titles AND any must-have; reach = their sum minus Narrow. Zero? Retry once with the posting-skill spelling. If Narrow keeps under a quarter of Balanced (editable default), name the likely must-have behind the drop.

OUTPUT
- Bottom line: 2 sentences: which string to start with, and its reach.
- Recommended next step: one action and the data point behind it.
- "Your strings": three code blocks, each headed with its reach ("Balanced: about N profiles in [City]").
- "How each block narrows": Version | Title terms | Skill terms | Matching profiles | vs title-only.
- Gaps: Draup's reach is a guide, not your tool's result count; spot-check the first results.
- Detail: titles and skills used; terms left out and why.

RULES
- Compare reach counts only with each other.
- Quote multi-word terms; use wildcards only if my tool supports them; keep strings under 1,000 characters (editable default).
- Never build strings aimed at named individuals or contact details.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build Narrow, Balanced and Broad Boolean strings for [Role] in [City] from posting titles, profile titles, posting skills and peer roles, each with its measured reach in Draup profiles.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Make a version for [Search tool] that fits its character limit.
```

```text
Add a block that targets people currently at these companies: [companies].
```

```text
Measure the Balanced string's reach in [Other city] as well.
```

```text
Drop any must-have that cuts reach by more than half and show the new Narrow string.
```

## Tips for better results

- Start with Balanced: narrow strings often miss good people who list fewer skills on their profile.
- Name your search tool so the syntax and length fit it.
- If reach drops sharply when a must-have is added, check with the hiring manager whether it really is a must-have; "Are my must-have skills too narrow?" sizes the pool with each one.
- For a specialty, profiles often show only the broad title: the specialty-titles half of Balanced and the must-have half find different people, so keep both.

## Related prompts

- [Adjacent titles to widen the search](../../prompts/07-recruiting-and-sourcing/adjacent-titles.md): The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out.
- [Sourcing plan for one req](../../prompts/07-recruiting-and-sourcing/req-plan.md): A one-page day-one sourcing plan for a single req: five companies to search first, the titles to use, a ready-to-paste Boolean string with its reach, two or three back-up cities, and one pitch line, each tied to the number behind it.
- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
