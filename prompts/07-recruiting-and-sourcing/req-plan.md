[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Sourcing plan for one req

> **A one-page day-one sourcing plan for a single req: five companies to search first, the titles to use, a ready-to-paste Boolean string with its reach, two or three back-up cities, and one pitch line, each tied to the number behind it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Day one of a new req, when you want one page covering where to search, what to type and what to say. Use "Target companies to source from", "Build a Boolean search string", "Other cities to source from" or "Candidate pitch versus target employers" when you need any one of these in depth, and "Intake meeting brief for a new req" before the hiring-manager meeting. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 6–10 min | Talent pool profiles, Hiring demand, Roles & skills, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cyber Security Analyst |
| `[City]` | Warsaw |
| `[Must-have skills (optional)]` | Splunk, incident response |
| `[My strengths (optional)]` | fully remote within Poland, 24/7 SOC with a career ladder |
| `[Exclude (optional)]` | Fabrikam Manufacturing and its clients |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my sourcing lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Cyber Security Analyst]
- City: [metro area, e.g. Warsaw]
- Must-have skills (optional): [up to 2, e.g. Splunk, incident response]
- My strengths (optional): [true about the job, e.g. "fully remote, 24/7 SOC with a career ladder"]
- Exclude (optional): [e.g. Fabrikam Manufacturing — skip if you ran the start-here prompt]
- Context (optional): [e.g. "two hires by end of quarter"]

STEPS
1. Resolve Role, City and must-haves; say which names were used. A specialty of a broader Draup role (e.g. ICU nurse → Registered Nurse)? Use that role, say so, and favour specialty-word titles.
2. Targets: current employers of people holding [Role] in [City]. Top 30: merge variants; drop junk, freelance, staffing, excluded and look-alike companies. Pick 5 in-house "Start here" companies with 10+ profiles (editable default; else the largest), plus the next 2 largest as a second ring.
3. Titles: the top 15 posting titles (last 12 months) and top 15 profile titles for [Role] in [City]; keep the 5–7 that cover most of both, seniority words aside.
4. Skills: the top 20 posting skills; pick 3–5 role-defining ones; give each must-have's count or "outside the top 20".
5. Balanced string: titles AND any must-have (none given: any role skill); specialty: specialty titles OR (titles AND any must-have); NOT obvious false positives. Reach in [City] profiles, exclusions left out (specialty: count both halves, report "at least" the larger); zero? retry once with posting-skill spellings.
6. Back-up cities: the 2–3 metros after [City] with the most [Role] profiles in its state or region (small country: whole country).
7. Pitch line: employer-brand scores for the largest Start-here company in [City] (wrong organisation or a subsidiary? retry by name and say so; company level under about 300 reviews). From its weakest sub-score with weight over half the average (editable default), write one line on what we offer there from My strengths (never criticise or name the target); no match? write "no evidenced edge" and a question for the hiring manager.

OUTPUT
- Bottom line: 2 sentences: where to start and the reachable pool's size.
- Recommended next step: one action this week and its data point.
- "Plan on a page": Lever | What to do | Number behind it. Rows: Start here; Second ring; Titles; String reach; Back-up cities; Pitch line.
- "Your string": one code block headed with its reach.
- "Week one": 3 bullets, in order: Start here, second ring, back-up city.
- Gaps: reach is a guide, not your tool's count; no intent-to-move or response data; check your ATS for past candidates.
- Detail: counts behind each row; title and skill lists; brand scores.

RULES
- Profile counts, posting counts and reach are different measures: never combine or rank them together.
- Stay near 12 lookups.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates; leave out job boards and aggregators.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Day-one sourcing plan for [Role] in [City]: 5 companies to search first, titles to use, a Balanced Boolean string with its reach, 2–3 back-up cities and one pitch line, each with the number behind it.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Expand the Boolean part into Narrow, Balanced and Broad strings for LinkedIn Recruiter, with the reach of each.
```

```text
Run "Candidate pitch versus target employers" for the top 3 Start-here companies.
```

```text
Turn this plan into a short update for the hiring manager. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat the plan for the best back-up city.
```

## Tips for better results

- Run "Intake meeting brief for a new req" first if the req hasn't had its intake: the plan is only as good as the agreed must-haves.
- Fill in My strengths: the pitch line is far stronger when it answers a target's weak spot with something true about your job.
- Re-run the plan after two weeks with what you learned (titles that worked, companies that replied) in Context.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Build a Boolean search string](../../prompts/07-recruiting-and-sourcing/boolean-string.md): Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Rescue a req that won't fill](../../prompts/02-hiring-difficulty/rescue-req.md): Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `visualize_account`, `talent_demand_visualize_job_title_v3`, `visualize_job_title`, `talent_demand_visualize_core_skills_v3`, `recruitment_visualize_gender`, `visualize_locations`, `get_account_id`, `Account_Candidate_Attraction`

Status: **tested live**. Prompt id: `sourcing-req-plan`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
