[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Draft a job description from postings

> **An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need a fresh job description: a new role, a new location, or an old ad not worth saving. Use "Audit our job description against the market" to redline an existing one instead. Use "Compare our role with rivals' postings" first to benchmark against named companies, "Define a role from market data" when you need a role profile rather than an ad, and "Write a graduate job advert" for entry-level roles. | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Human Resources Business Partner |
| `[Location]` | Singapore |
| `[Company and team]` | Northwind Health, HRBP for the Asia operations team |
| `[Must-haves (optional)]` | Mandarin; experience with unionised workforces |
| `[Tone (optional)]` | warm, plain English |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my recruiting content partner. Use Draup for Talent for every fact about the market, and write the job description in your own words.

INPUTS (edit these)
- Role: [e.g. Human Resources Business Partner]
- Location: [e.g. Singapore]
- Company and team: [e.g. Northwind Health, HRBP for the Asia operations team — company part can be skipped if you ran the start-here prompt]
- Must-haves (optional): [e.g. Mandarin; experience with unionised workforces]
- Tone (optional): [e.g. warm, plain English; default: clear and inclusive]

STEPS
1. Resolve the role and location to Draup's exact names. If the role appears only as a suggested match, confirm it returns a Draup description before using it. Say which names were used.
2. Pull Draup's role description and responsibilities.
3. Pull postings for the role in the location (last 12 months, job boards left out): top 15 skills, top 8 soft skills, top 8 job titles, total postings (the sum of every industry bucket), and the distribution of minimum experience asked, with its median.
4. Read the 2–3 most recent full postings for the role in the location, for structure and common sections only. Prefer in-house employers; skip recruitment-agency ads if others exist. Never copy sentences, names or contact details from them.
5. Write the job description: title (the most common market title unless I gave one); a 2–3 sentence summary; 6–8 responsibilities; Must have (the top 3–5 skills in 20%+ of postings, leaving out the skill that repeats the role's name, plus my must-haves); Nice to have (the next skills, down to 10%); experience as a range around the market median (median minus 2 to median plus 2 years), never a hard floor; and a short "About the team" placeholder. Thresholds are editable defaults.
6. Run an inclusion check: remove gender-coded and age-coded words, unnecessary degree requirements and jargon; keep Must have to 8 items or fewer.

OUTPUT
- Bottom line: 2 sentences: how this draft compares with the market and the one choice the hiring manager must make (e.g. how much experience to require).
- Recommended next step: one action (who does what, by when) and the data point behind it.
- The job description draft, ready to edit (about 350 words).
- "Why each requirement is there": Requirement | Share of postings (last 12 months) | Must or Nice. Up to 10 rows.
- "Market notes": the most common title, the median minimum experience asked (and how many postings state one), and total postings in the window.
- Gaps: postings carry no pay, so benchmark pay before advertising; Draup doesn't show which requirements predict success.
- Detail: full skill, soft-skill and title lists with counts.

RULES
- Share of postings = postings naming the skill ÷ total postings for the role in the location and window. Under 50 postings, use the country and say so (editable default).
- Never put Draup figures, other companies' names or market statistics in the job description text.
- Check your Draup licence before publishing Draup data externally.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Soft-skill lists are raw extractions: drop items that aren't real soft skills (e.g. language wording). Don't report education requirements from postings.
- Keep to about 700 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draft a [Role] job description for [Company and team] in [Location], grounded in Draup job postings from the last 12 months: skills by share of postings, typical experience asked, common titles, and recent example postings for structure.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Shorten the job description to 150 words for a social post. Check your Draup licence before publishing Draup data externally.
```

```text
Write 6 structured interview questions that test the Must-have skills.
```

```text
What base pay range should we advertise for this role in [Location]? Base pay only: not bonus, equity or total compensation.
```

```text
Rewrite the draft for [Second location] using that market's postings. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give the real team context in Company and team; it is what makes the draft read like your job, not the market average.
- If the hiring manager wants more experience than the market median, ask what the extra years buy: it is often the single biggest cause of thin shortlists.
- Keep Must have short; long must-have lists often discourage qualified applicants who don't tick every box.

## Related prompts

- [Audit our job description against the market](../../prompts/08-skills-and-roles/jd-audit.md): A redline of an existing job description against what employers in your market post for the role: the title, the experience asked, how common each requirement is, the in-demand skills it leaves out, and wording to fix.
- [Compare our role with rivals' postings](../../prompts/08-skills-and-roles/rival-role-compare.md): A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.
- [Write a graduate job advert](../../prompts/12-campus-and-early-careers/graduate-advert.md): A ready-to-edit graduate or intern advert grounded in entry-level postings for the role: the title students search for, must-have and nice-to-have skills with their market shares, and an eligibility line that names adjacent degrees.
- [Decode a company's job ads](../../prompts/13-company-workforce/job-ads.md): How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_soft_skills_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_min_experience`, `get_job_descriptions`

Status: **tested live**. Prompt id: `skills-jd-draft`.

</details>

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
