[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Audit our job description against the market

> **A redline of an existing job description against what employers in your market post for the role: the title, the experience asked, how common each requirement is, the in-demand skills it leaves out, and wording to fix.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You have an existing job description (yours, a hiring manager's or a client's) and want to know what to keep, cut or add before reposting it. Use "Draft a job description from postings" to write one from scratch, "Compare our role with rivals' postings" to benchmark against named companies, and "Are my must-have skills too narrow?" when the only question is whether the must-haves shrink the talent pool. | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | UI/UX Designer |
| `[Location]` | London |
| `[Our job description]` | the full text, pasted |
| `[Context (optional)]` | the hiring manager says the shortlist is thin |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my job-description reviewer. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Role: [the Draup role closest to the job, e.g. UI/UX Designer]
- Location: [city or country, e.g. London]
- Our job description: [paste the full text]
- Context (optional): [e.g. "the hiring manager says the shortlist is thin"]

STEPS
1. Resolve the role and location.
2. List from our job description: the title, years of experience asked, and every requirement as written, keeping its required/preferred split.
3. Pull postings for the role in the location (last 12 months, job boards left out): the top 25 skills, the top 10 job titles, the minimum experience asked (distribution, median, and how many postings state one) and total postings (the sum of every industry bucket). Under 50 postings, use the country and say so.
4. Map each requirement to the closest Draup skill. Mark items with no close match "no Draup equivalent" and requirements that repeat the role's name "role name". Share = postings naming the skill ÷ total postings.
5. Verdict per requirement, first match wins (editable defaults): Role name; No Draup equivalent (keep only if the hiring manager can say why); Keep = 20%+ of postings; Make preferred = a required item at 5–19.9%; Question = a required item under 5% or below the market top 25 (show "under X%", X = the 25th skill's share); Fine as preferred = the rest.
6. List up to 5 market skills in 20%+ of postings that we never mention. An alternative to a tool we already name is not a gap.
7. Title: is our title among the market's top 10? If not, suggest the closest common title, keeping our seniority word.
8. Experience: compare the years we ask with the market median. Above = more than 2 years over; In line = within 2 years; Below = more than 2 years under (editable defaults).
9. Wording: flag gender- or age-coded words, "native speaker", degree requirements the work doesn't need, internal jargon, and a required list longer than 8 items. Quote only our own text.

OUTPUT
- Bottom line: 2 sentences: how far our job description sits from the market and the one change that matters most.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Redline": Our requirement (as written) | Draup skill | Share of postings (last 12 months) | Verdict. Up to 12 rows, Question first, then Make preferred.
- "Add or rethink": the missing skills with their shares; the title suggestion; the experience verdict with the market median and how many postings it rests on.
- "Wording fixes": up to 6, our phrase → suggested replacement.
- Gaps: postings show what employers ask for, not what predicts success, and carry no pay; check your applicant and interview data.
- Detail: market top 25 skills with shares, top 10 titles, experience distribution.

RULES
- Return a redline, not a rewrite, unless I ask. Never put Draup figures or other companies' names into job description text.
- Question does not mean cut: ask the hiring manager what the item buys first.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Audit our [Role] job description for [Location] against Draup job postings from the last 12 months: title, experience asked, each requirement's share of postings, missing in-demand skills and wording fixes, as a redline.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Apply the redline and give me the clean job description. Check your Draup licence before publishing Draup data externally.
```

```text
Which of the Question items shrink the talent pool most in [Location]?
```

```text
What base pay range should we advertise for this role in [Location]? Base pay only: not bonus, equity or total compensation.
```

```text
Run the same audit for [Second location] and show what changes.
```

```text
Write a one-paragraph note to the hiring manager explaining the three biggest changes.
```

## Tips for better results

- Paste the job description exactly as posted, including the requirements list; summaries hide the items that most often put candidates off.
- A required item that few postings mention is often a team-specific preference: moving it to preferred usually widens the shortlist without lowering the bar.
- If the market's common title differs from yours, consider using it in the advert title and keeping your internal title in the body.

## Related prompts

- [Draft a job description from postings](../../prompts/08-skills-and-roles/jd-draft.md): An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for.
- [Compare our role with rivals' postings](../../prompts/08-skills-and-roles/rival-role-compare.md): A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.
- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Decode a company's job ads](../../prompts/13-company-workforce/job-ads.md): How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_core_skills_v3`, `talent_demand_visualize_job_title_v3`, `talent_demand_visualize_min_experience`, `talent_demand_visualize_verticals_v3`

Status: **tested live**. Prompt id: `skills-jd-audit`.

</details>

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
