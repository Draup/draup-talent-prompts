[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Demand across one state or province

> **Postings for one role across the main metros of one state or province, this year vs last, ranked, with the share of demand outside those metros and the top employers in the busiest and fastest-growing metro.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning recruiting for regional or rural sites, deciding where in a state to add recruiters, or spotting metros where demand is growing ahead of the state. Use "Demand for one role, city by city" when you already have a shortlist of cities (in any country) and want momentum and the employers behind each change. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, Location Strategy & GCC | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Respiratory Therapist |
| `[State or province]` | Texas |
| `[Metros]` | Optional: El Paso, McAllen, Lubbock |
| `[Context]` | Optional: we run three rural hospitals in West Texas |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my regional recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Respiratory Therapist]
- State or province: [e.g. Texas, or Ontario]
- Metros (optional): [up to 5, e.g. El Paso, McAllen, Lubbock]
- Context (optional): [e.g. "we run three rural hospitals in West Texas"]

STEPS
1. Resolve [Role] to Draup's exact role name and the state to Draup's state-level location (state plus country, e.g. "Texas, United States", "Ontario, Canada"; if the lookup gives only the country, use this form). If I named no metros, start from the state's 5 most populous metros and say they were chosen by population, not Draup data. Resolve each metro and check it sits in the state: a near-miss can land in another state or country, so drop it, say so and retry once with a fuller name. First pass: 5 metros (about 10 lookups); offer the next 5.
2. State: monthly postings for the role over the 24 most recent complete months, re-sorted by date; last 12, previous 12, growth %.
3. Each metro: the same monthly pull; last 12, previous 12, growth %, latest 3 months vs a year earlier, and share of the state's last-12-month postings.
4. Rest of state = state total minus the metros' sum, per window, with growth. If the metros add up to more than the state, say boundaries overlap and show no rest-of-state figure.
5. For the busiest metro and the fastest-growing metro with 100+ postings (if the same, the next busiest): top 15 employers, last 12 months, job portals excluded. Drop boards and non-company entries, merge named sites and subsidiaries of one group, mark staffing and travel firms, flag employers based in another region, keep the top 5.
6. Label each area (editable defaults; first match wins): Thin = under 100 postings in the last 12 months (growth directional); No base = no prior-year postings (growth "unknown"); Growing = +10% or more; Shrinking = −10% or worse; else Flat. Add "ahead" or "behind" when growth differs from the state's by 5+ points.

OUTPUT
- Bottom line: 2 sentences: where demand sits in the state, where it is moving, and what that means for where we recruit.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Across [State]": Area | Postings (last 12 months) | Share of state | Growth vs prior 12 | Label. Metros by postings, then Rest of state, then State total.
- "Who posts most": Metro | Top 3 employers (postings) | Staffing share of the cleaned top 5.
- Gaps: postings show competition, not where talent lives; pair with pool size and pay. Metro boundaries may not match your catchment, and postings with no city count only in the state total.
- Detail: quarterly postings per area over the 24 months, in date order.

RULES
- Never rank a Thin or No base area above others on growth.
- Never mix a state with metros outside it, or areas from different countries, in one table.
- Area totals include staffing reposts; only the employer lists exclude job boards.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Postings for [Role] across up to 5 metros in [State or province], last 12 months vs prior 12: each metro's share and growth, the rest of the state, and top employers in the busiest and fastest-growing metro.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the next 5 metros in the state and update the table.
```

```text
Add talent pool size and median base pay for the same metros so I can weigh demand against supply.
```

```text
For the rest of the state, which employers post most for this role outside the big metros?
```

```text
Summarise this as a one-slide regional recruiting plan with a recommendation.
```

## Tips for better results

- A large rest-of-state share often means rural and small-town employers compete for the same people; worth its own sourcing plan.
- Name the smaller metros near your sites in the inputs; the default list starts from the biggest metros.
- A metro growing well ahead of the state is often where a new competitor or a large site opening is pulling demand.

## Related prompts

- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [Supply against hiring demand](../../prompts/01-talent-supply/vs-demand.md): For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.
- [Where an industry hires, city by city](../../prompts/14-industry-outlook/cities.md): An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
