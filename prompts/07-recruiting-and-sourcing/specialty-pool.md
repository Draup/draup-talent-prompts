[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Find a specialty inside a broad role

> **The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The req is a specialty (ICU, ED or OR nurse; payments QA engineer; SAP FICO consultant) and broad-role answers feel generic. Use "Target companies to source from" instead when the job is a Draup role in its own right, and "Build a Boolean search string" afterwards to turn the titles into a string. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Talent pool profiles, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Specialty]` | ICU nurse |
| `[Specialty words]` | ICU, critical care, intensive care |
| `[City]` | Dallas–Fort Worth |
| `[Specialty skill (optional)]` | critical care |
| `[Leave out (optional)]` | NICU, PICU, pediatric |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Specialty: [the job as the hiring manager says it, e.g. ICU nurse]
- Specialty words: [title words that mark it, e.g. ICU, critical care, intensive care]
- City: [metro area, e.g. Dallas–Fort Worth]
- Specialty skill (optional): [e.g. critical care]
- Leave out (optional): [neighbouring specialties, e.g. NICU, PICU, pediatric]
- Context (optional): [e.g. "adult ICU, nights"]

STEPS
1. Resolve the broader Draup role behind Specialty (e.g. ICU nurse → Registered Nurse), City and Specialty skill to Draup's exact names; say which were used. If Specialty is itself a Draup role, say so and suggest "Target companies to source from".
2. Posting titles: the top 15 normalised posting titles for the broader role in [City], last 12 months, containing any Specialty word. Drop titles with a Leave out word or for a different job (e.g. nurse practitioner, student programmes); merge variants.
3. Who posts them: the top 15 companies posting those titles, same window. Merge brands and subsidiaries into the parent where the link is clear; flag staffing firms; drop look-alikes.
4. Specialty pool: count [City] profiles whose current title contains a Specialty word and a word of the broader role (e.g. nurse, RN); pull their top 15 titles. With a Specialty skill, also count broader-role holders listing it. Show both counts; never add them.
5. Who holds them: current employers of the specialty-titled profiles. From the top 30, merge the same way; drop junk, look-alikes and employers outside the specialty's setting (e.g. city governments); keep the top 10, marked Yes or No for appearing in step 3.
6. Marking credential: certifications on the same profiles. Merge spellings ("CCRN", "critical care registered nurse (ccrn)"); drop licences, degrees, issuing bodies, course badges and credentials every broader-role holder needs (e.g. basic life support). Name the top 1–2 left, with merged counts.
7. Titles to search: the 5–7 titles from steps 2 and 4 covering most of both, seniority words aside.

OUTPUT
- Bottom line: 2 sentences: the specialty-titled pool in [City] (a floor, not the whole pool) and where most of it works.
- Recommended next step: one action (who, what, by when) and its data point.
- "Where the specialty works" (top 10): Employer | Specialty-titled profiles | Also posting? (Yes with postings, or No).
- "How to spot them": titles to search; marking credential with merged count; Specialty skill count if given.
- Gaps: many specialists list only the broader title, so title counts under-count the pool; Draup has no unit, shift, licence or contract data; check your ATS for past specialty hires.
- Detail: posting titles with counts; companies posting (staffing flagged); profile titles; credential variants merged.

RULES
- Posting and profile counts are different measures: separate columns, never combined, divided or ranked together.
- Under 50 specialty-titled profiles (editable default)? Call the specialty thin in [City] and suggest "Other cities to source from".
- Never name a credential every broader-role holder needs as the marker.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "specialty-titled profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Specialty] in [City], filed under a broader Draup role: specialty-titled profiles (a floor), top 10 employers holding them, who posts those titles (last 12 months), titles to search and the credential that marks the specialty.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build Narrow, Balanced and Broad Boolean strings for this specialty using the titles and marking credential above.
```

```text
Run the same specialty map for San Antonio and Houston and compare the specialty-titled pools.
```

```text
Which of the top 5 holding employers have announced job cuts in the last 90 days?
```

```text
Write a two-line outreach opener for specialty nurses at the top holding employers. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give two or three Specialty words: specialists title themselves in many ways (ICU, critical care, intensive care, CVICU).
- Use Leave out generously: neighbouring specialties (neonatal, pediatric) often share the same words and can swamp an adult search.
- An employer that holds many specialists but rarely posts the titles is often a steadier source than a heavy poster that is short-staffed itself.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Build a Boolean search string](../../prompts/07-recruiting-and-sourcing/boolean-string.md): Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- [Demand by specialty within a role](../../prompts/06-hiring-demand/specialties.md): For one role in one market: postings grouped into up to 5 specialties, units or practice areas from posted titles (e.g. ICU, emergency and operating room for nurses; audit, tax and cost for accountants), this year vs last, with the top employers in the largest and fastest-growing specialty.
- [Stand-in roles for titles Draup doesn't name](../../prompts/00-start-here/stand-ins.md): For each specialty, contract or local title Draup doesn't list (an ICU nurse, a travel nurse, a unit secretary), the nearest Draup role, how much of the title's own postings it holds, a narrower from posting titles or a Draup skill with its real share, what the stand-in misses, and a paste-ready STAND-INS block for later chats.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_job_title_v3`, `talent_demand_top_companies_v3`, `recruitment_visualize_gender`, `visualize_job_title`, `visualize_account`, `visualize_certifications`

Status: **tested live**. Prompt id: `sourcing-specialty-pool`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
