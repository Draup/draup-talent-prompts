[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Are my must-have skills too narrow?

> **How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before an intake call, or when a manager's skills list reads like a unicorn. Use "Will lowering the experience bar help?" for years-of-experience requirements, "Rescue a req that won't fill" when a stalled req needs every lever sized at once, "Easier roles to hire instead" if the role itself is too scarce, "Score a niche role Draup doesn't name" when the title itself is a niche that Draup doesn't list, and "How hard is this skill to hire?" for one emerging skill across the roles that hold it. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 4–6 min | Talent supply, Hiring demand, Roles & skills, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Place]` | Warsaw |
| `[Must-have skills]` | Snowflake, dbt, Apache Airflow, Python |
| `[Context]` | Optional: the hiring manager calls all four non-negotiable |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Place: [one city or country, e.g. Warsaw]
- Must-have skills: [2–4 for the first pass, e.g. Snowflake, dbt, Apache Airflow, Python]
- Context (optional): [e.g. "the hiring manager calls all four non-negotiable"]

STEPS
1. Resolve the role, place and each skill to Draup's exact names. Check each skill means what the manager means: short names can match unrelated skills. If a match looks wrong, retry once with the fuller name (e.g. "Apache Airflow", not "Airflow").
2. Pull Draup's hiring-difficulty score for the role in the place. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band. Skill filters don't change it; the pools below show what each skill costs.
3. Pull the baseline talent pool: size, 95% range, projected supply growth per year.
4. Pull the pool for each skill alone (one lookup each), then for all of them together, each as a share of the baseline.
5. Pull the top 30 skills in postings for the role in the place (last 12 months) and total postings (total across all industries, unclassified included). Give each must-have's share of postings; outside the top 30, write "under X%" from the 30th skill's count.
6. Verdict (editable defaults): Keep if in 25%+ of postings and it keeps 40%+ of the pool; Nice-to-have if in under 15% of postings; otherwise Discuss.
7. Suggest the must-have set: Keep skills, then Discuss skills (most-asked first) while the pool stays at 20%+ of the baseline (editable default); confirm with one more pool lookup.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how much the full list shrinks the pool, and which skills to move to nice-to-have.
- Recommended next step: one action (who, what, by when), e.g. "Agree a two-skill must-have set with the manager before sourcing", and the pool figure behind it.
- Table "Pool by skill": Filter | Talent pool (95% range) | % of baseline | Share of postings | Verdict. Rows: baseline, each skill, all, suggested set.
- "Suggested must-have set": the skills, the pool left, what moves to nice-to-have.
- Gaps: pools reflect skills listed on profiles and postings, not proven proficiency; Draup has no assessment or applicant data.
- Detail: top 10 posting skills with counts; the score's drivers.

RULES
- A pool shown only as a masked small number is "fewer than 50": no percentage from it. Never show profile counts beside these pools.
- If a skill's resolved name means something else, say it wasn't found; don't use it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Place], how much does each of [Must-have skills] shrink the talent pool, alone and all together? How often do local postings ask for each? Recommend the largest must-have set that keeps a workable pool.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which adjacent roles already carry most of these skills?
```

```text
Rewrite the job ad with the suggested must-haves and the rest as nice-to-haves. Check your Draup licence before publishing Draup data externally.
```

```text
Run the same test for [Second city] to see whether the skills are easier to find there.
```

```text
Draft three interview questions to check the skills we moved to nice-to-have.
```

## Tips for better results

- Spell skills the way vendors do ("Apache Airflow", "Data Build Tool"): short names can land on an unrelated skill.
- A skill that few local postings ask for is often learnable on the job; a skill most postings ask for is the market's real must-have.
- Show the hiring manager the "all of them" row first: it usually ends the debate faster than any argument.
- Four must-have skills cost about 18 lookups once name checks are counted; start with the two or three the manager cares most about.

## Related prompts

- [Will lowering the experience bar help?](../../prompts/02-hiring-difficulty/experience-bar.md): How much the talent pool grows if you lower the minimum experience for a role (e.g. 8+ to 5+ years), what local postings typically ask, the modelled pay difference, and a lower, consider or keep verdict.
- [Rescue a req that won't fill](../../prompts/02-hiring-difficulty/rescue-req.md): Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.
- [Requirements that narrow the women's pool](../../prompts/11-diverse-talent/requirements-check.md): For one role in one place, women's share (inferred) among profiles that meet each must-have on its own (experience and up to 4 skills) and all of them together, against the whole pool, so you can show a hiring manager which requirement narrows the women's pool, which narrows everyone, and which make no difference.
- [Size a niche skill combination](../../prompts/01-talent-supply/skill-combo.md): How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
