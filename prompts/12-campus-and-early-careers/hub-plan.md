[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Campus plan for a new hub

> **A one-page early-careers plan for a new or growing site: junior talent pool, target universities, entry-level competition, junior pay and a 90-day campus plan, with a realism check on your graduate hiring target.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are opening or scaling a site and need a graduate and junior hiring plan for it. Use "Compare cities for graduate hiring" instead while you are still choosing between cities, and "Top universities for a field" or "Junior pay benchmark" when you only need one of those pieces. | Location Strategy & GCC, Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Talent supply, Universities & graduates, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Hub city]` | Kraków |
| `[Role]` | Software Development Engineer |
| `[Graduate hires per year]` | 40 |
| `[Context (optional)]` | Northwind Health is opening an engineering centre here next spring |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers strategy lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hub city: [metro area, e.g. Kraków]
- Role: [the main graduate role, e.g. Software Development Engineer]
- Graduate hires per year: [your target, e.g. 40]
- Context (optional): [e.g. "Northwind Health opens an engineering centre here"]

STEPS
1. Resolve Hub city and Role to Draup's exact names; look up the role's job family.
2. Talent pool: Draup's estimate for the role (95% range, projected supply growth), then for 0–2 years' experience (report a band as shown).
3. Universities: the top 5 in the city by graduates in the closest degree major (the field if none fits or it returns under 3 universities), with STEM graduates and research index ("No index" if not in the research-index ranking). Outside the US, technical roles also check "Engineering"; name the count used.
4. Entry-level competition: share of the role's postings asking for 0–2 years (sum the industry breakdown incl. no industry), and the top 8 entry-level hirers (no job portals; label services, outsourcing and staffing firms). Top one under 5 postings: use all-level hirers and say so.
5. Junior pay: modelled 0–2-year median beside the all-experience median, 10th–90th range, confidence and reported salaries (under 30 = indicative). Missing or equal to the all-experience median = "No junior estimate" (show the 10th percentile as "rough floor"); within 5% of the 10th percentile = "at the floor".
6. Realism check: target as a share of annual field graduates.

OUTPUT
- Bottom line: 2 sentences: can the city support the target, and the main constraint.
- Recommended next step: one action (who, what, by when) and its number.
- "Hub scorecard": Measure | Value | Unit and window | Read. Rows: talent pool; 0–2-year pool; growth/yr (projected); field graduates per year; entry-level share; top entry-level hirer; junior median pay (local, USD); target as % of field graduates.
- "Target campuses": University | Field graduates | STEM graduates | Research index (0–10).
- "90-day plan": 3 dated bullets (campuses, offer band, pitch against top hirers).
- Gaps: no graduate migration, offer-acceptance or academic-calendar data; check other sites' graduate conversion and local campus timing.
- Detail: pay range, entry-level hirers, merged variants.

RULES
- Call the target "stretch" above 5% of annual field graduates (editable default) and suggest a second city or adjacent majors. A small 0–2-year pool limits lateral junior hires, not the graduate target.
- Entry-level share counts only postings stating 0–2 years: call it "at least X%". Ratios are "indicative", never forecasts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). The 0–2-year filter shrinks the pool and removes the growth figure: say so.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- Job postings cover about the last 12 months; merge duplicate employer names.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Campus plan for [Role] in [Hub city], [Graduate hires per year] graduates a year: junior talent pool, top 5 universities by field graduates, entry-level postings and top junior hirers, junior pay, a realism check and a 90-day plan.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same plan for a second candidate city and compare the two scorecards side by side.
```

```text
Show where early-career people in this role in the city studied, to test the target campus list.
```

```text
Which skills do junior postings here ask for, so we can shape the graduate academy?
```

```text
Run "Language-skill demand across hub cities" for this city with the languages our graduates would need.
```

```text
Turn this into a one-slide summary for the site steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A graduate target above a few percent of a city's annual field graduates often needs a second city or adjacent majors from day one.
- The top entry-level hirers are your real competition for graduates; a sharper pitch against them often matters more than pay.
- Lead with ranges and labels rather than single numbers when you present this to site leadership.

## Related prompts

- [Compare cities for graduate hiring](../../prompts/12-campus-and-early-careers/compare-cities.md): A side-by-side scorecard for 2–4 candidate cities, in any countries, on field graduates, entry-level postings, junior base pay in USD and the clearest trade-off between them.
- [Top universities for a field](../../prompts/12-campus-and-early-careers/top-universities.md): A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Junior vs senior demand for my roles](../../prompts/06-hiring-demand/junior-senior.md): For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `role_description_v3`, `get_talent_size_compare_roles_v3`, `get_academia_visualize_top_universities`, `university_hiring_universities`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_base_pay_compare_roles_v3`

Status: **tested live**. Prompt id: `campus-hub-plan`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
