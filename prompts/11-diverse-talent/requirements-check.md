[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Requirements that narrow the women's pool

> **For one role in one place, women's share (inferred) among profiles that meet each must-have on its own (experience and up to 4 skills) and all of them together, against the whole pool, so you can show a hiring manager which requirement narrows the women's pool, which narrows everyone, and which make no difference.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring manager hands you a long must-have list and you want evidence before the job ad or intake brief is signed off. Use "Specialisms with more women in a role" instead to compare areas of work inside a role (which one to lead the ad with), and "Is a balanced shortlist realistic here?" for slate odds on one requisition. | DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job titles]` | data engineer |
| `[Place]` | Chicago |
| `[Experience must-have]` | 7+ years |
| `[Skill must-haves]` | Apache Spark, Apache Kafka, Snowflake or BigQuery, Python |
| `[Context]` | Optional: the last ad drew few women applicants |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my inclusive-hiring analyst. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Job titles: [up to 2, as written on profiles, e.g. data engineer]
- Place: [city, metro area or country, e.g. Chicago]
- Experience must-have: [total years, e.g. 7+ years; blank = none]
- Skill must-haves: [up to 4 (editable default); write "A or B" where either will do, e.g. Apache Spark, Apache Kafka, Snowflake or BigQuery, Python]
- Context (optional): [e.g. "the last ad drew few women applicants" — skip if you ran the start-here prompt]

STEPS
1. Resolve Place and each skill to Draup's exact names; say which were used. Retry an unrecognised skill once with Draup's closest name, else mark it "Not in Draup". First pass: 4 skill requirements; list any left out.
2. Baseline: count Draup profiles holding the titles in the place by inferred gender (women, men, unknown), no requirements.
3. One count per requirement on its own: the band, then each skill requirement ("A or B" counts profiles listing either).
4. All together: the band plus every skill requirement, each required.
5. Per row: profiles, reach = profiles ÷ baseline profiles, women among known = women ÷ (women + men), unknown share, gap to the baseline in points.
6. Verdict per requirement and for all together, first match wins:
   - "Thin" if under 100 profiles (editable default);
   - "Narrows women's pool" if 3+ points below the baseline (300+ profiles) or 5+ points (100–299) (editable defaults);
   - "Widens women's pool" if the same gaps above;
   - "Neutral" otherwise.
   Separately mark "narrows everyone" where reach is under 30% (editable default).

OUTPUT
- Bottom line: 2 sentences: which requirement (if any) narrows the women's pool most, how far all together shrink the pool, and what it means for the brief.
- Recommended next step: one concrete action (e.g. which requirement the recruiter asks the hiring manager to make nice-to-have, by when) and the number behind it.
- "Requirement check": Requirement | Profiles (reach %) | Women among known % | vs baseline (pts) | Verdict. Baseline first, then each requirement, then "All together".
- "For the hiring manager": up to 3 bullets: the requirement that lowers women's share most, the one that narrows everyone most, and what the all-together pool means for the longlist; each framed as a question.
- Gaps: skills are self-listed, so a skill filter only finds people who list the skill; Draup can't say whether a requirement is truly needed or how applicants self-select. Compare applicant data by gender before and after changing the ad.
- Detail: gender counts per row, skill names used, anything left out.

RULES
- Rows overlap: never add them up or multiply shares to estimate a combined effect; use the all-together count.
- If every requirement is "Neutral" or "Thin", say no single requirement meaningfully changes women's share; the bigger levers are usually reach (pool size) and geography.
- Under 50 women profiles in the all-together row (editable default): say the final pool is thin whatever the share.
- Use this to test requirements, never to steer anyone by gender.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every title, skill and place to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "points vs baseline"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every title, skill and place came back; a missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling, else write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Say which filters each row used.
- People data is aggregate only: counts by skill and title. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables. Offer to continue.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Test [Job titles] in [Place]: women's share (inferred, among known) with each must-have ([Experience must-have], up to 4 [Skill must-haves]) alone and all together, against the whole pool; show which requirement narrows the women's pool or everyone.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite the job ad's requirements, keeping as must-haves only those the hiring manager confirms are needed on day one. Check your Draup licence before publishing Draup data externally.
```

```text
Rerun the check with the experience must-have at [Shorter band] and show how the pool and women's share change.
```

```text
Run "Is a balanced shortlist realistic here?" using the all-together pool as the qualified pool.
```

```text
Run the same check for [Second place] and say whether the pattern holds there.
```

## Tips for better results

- Experience bands often shrink a pool more than any single skill; test the band the job truly needs.
- Write closely related tools as one "A or B" requirement when the team would accept either.
- Requirements often move women's share by only a point or two; the reach column is usually the stronger argument with a hiring manager.

## Related prompts

- [Specialisms with more women in a role](../../prompts/11-diverse-talent/specialisms.md): Women's share (inferred) across up to 5 specialisms inside one role in one place (for example compliance-focused vs testing-focused security analysts), against the role as a whole, so you know which specialism to lead sourcing and job ads with, or that the mix is much the same throughout.
- [Is a balanced shortlist realistic here?](../../prompts/11-diverse-talent/slate-check.md): A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.
- [Are my must-have skills too narrow?](../../prompts/02-hiring-difficulty/must-have-skills.md): How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- [Where people with a skill stack work](../../prompts/07-recruiting-and-sourcing/skill-stack-employers.md): Where people who list your must-have skill combination work today, the job titles they actually use, and (for a country) the cities they live in, so you can search on skills when the job title is too generic to find them.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
