[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Intake meeting brief for a new req

> **A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| The day before an intake meeting for a new or reopened req, or straight after it when a manager expects a fast fill or an unusual profile. Use "Why is this role hard to hire?" for a driver-by-driver diagnosis, "Sourcing plan for one req" afterwards to plan where to search, and "Who is hiring this role most" for a deeper look at competing employers. | Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner | Everyone | 6–10 min | Roles & skills, Talent supply, Hiring difficulty, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cloud Architect |
| `[City]` | Dallas |
| `[Experience asked]` | 8–12 years |
| `[Budget (optional)]` | USD 150,000–175,000 annual base |
| `[Must-have skills (optional)]` | AWS, Terraform |
| `[Other asks (optional)]` | financial-services background, filled in 45 days |
| `[Version (optional)]` | to forward to the hiring manager |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my recruiting partner for a hiring-manager intake. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Cloud Architect]
- City: [metro area, e.g. Dallas]
- Experience asked: [total years, e.g. 8–12]
- Budget (optional): [annual base range, e.g. USD 150,000–175,000]
- Must-have skills (optional): [e.g. AWS, Terraform]
- Other asks (optional): [e.g. "financial-services background, filled in 45 days"]
- Version (optional): [for me (default) or to forward to the manager]

STEPS
1. Resolve Role, City and skills; say which names were used.
2. Definition: 2 sentences from Draup's role definition.
3. Pool: talent size (95% range, projected supply growth), then the Experience asked band and its share.
4. Experience check: where the ask sits against Draup's one-third and two-thirds experience cut-offs here and the median minimum years in postings (last 12 months).
5. Difficulty: score, band, two strongest drivers. No score? Say so; set expectations from pool, postings and pay.
6. Pay: place the Budget in the base-pay range (below 10th percentile, 10th–median, median–90th, above) and against the experience band's modelled median (one try; if empty or equal to the overall median, the band adds nothing).
7. Competition: top 15 posting employers, last 12 months; total postings; IT and professional-services share.
8. Skills: top 10 posting skills; mark each must-have's rank.
9. Asks vs market: each ask against steps 3–8. An industry background or a timeline can't be sized in Draup: say so.
10. Three trade-offs: "If we keep X, expect Y; if we move to Z, we gain W", each grounded in one number.

OUTPUT
- Bottom line: 2 sentences: is this req realistic as written, and the biggest lever.
- Recommended next step: the one change to agree, who agrees it, and the number behind it.
- "The req in numbers": Measure | Value | Window and unit. Rows: talent pool; experience-band pool (share); hiring difficulty; median base (10th–90th); postings, last 12 months; median experience asked.
- "Asks vs market": Ask | Market | Gap (skip if no asks).
- "Three trade-offs to agree".
- "Who you're up against": top 5 employers, postings and type.
- "Five questions for the hiring manager", each tied to one number (version for me only).
- Gaps: no time-to-fill, applicant or offer-acceptance data in Draup; use your own history for the timeline.
- Detail: posting skills vs must-haves; competitors 6–15; driver scores.

RULES
- Budget under the 10th percentile or its top under the band median, or a band under 15% of the pool (editable defaults) = question 1 and trade-off 1.
- Forward version: neutral facts and options, no judgements of the manager; no questions or Detail.
- Difficulty is "low confidence" if its pool is under 50 or the 95% range is wider than ±15% (editable defaults).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 600 words, at most 2 tables before Gaps; top results first, then offer to continue.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and Draup's confidence, plus the salary count (under 30 or Low confidence = indicative only, never question 1). Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). An experience filter removes the growth figure: say so.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers.
- Job postings cover about the last 12 months. Leave out job boards, aggregators, staffing firms and freelance or AI-training marketplaces; merge group units.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Intake brief for [Role] in [City], [Experience asked] years, budget [Budget], asks [Other asks]: pool and band share, difficulty, pay band, competitors, skills, asks vs market, three trade-offs and five questions. Optional forwardable version.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite this as the forward version for the hiring manager, with the asks-vs-market table and the three trade-offs only.
```

```text
Rerun with the experience band at [range] and show how the pool and pay change.
```

```text
Run "Target companies to source from" for this role and city.
```

```text
Compare the pool, difficulty and pay for this role in [Other city].
```

```text
Run "Are my must-have skills too narrow?" for the must-have skills and show which one shrinks the pool most.
```

## Tips for better results

- Fill in the manager's asks: the asks-vs-market table is usually the most persuasive part of the brief.
- Bring the trade-offs and questions, not the tables: they keep the intake focused on decisions.
- Give the budget as annual base so it can be placed against Draup's pay band.
- Bring your own time-to-fill for similar roles; Draup gives difficulty, your history gives days.

## Related prompts

- [Sourcing plan for one req](../../prompts/07-recruiting-and-sourcing/req-plan.md): A one-page day-one sourcing plan for a single req: five companies to search first, the titles to use, a ready-to-paste Boolean string with its reach, two or three back-up cities, and one pitch line, each tied to the number behind it.
- [Build a Boolean search string](../../prompts/07-recruiting-and-sourcing/boolean-string.md): Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `get_talent_size_compare_roles_v3`, `get_yoe_filter_options_v3`, `talent_demand_visualize_min_experience`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `get_base_pay_by_role_locations`, `talent_demand_top_companies_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_core_skills_v3`

Status: **tested live**. Prompt id: `sourcing-intake-brief`.

</details>

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
