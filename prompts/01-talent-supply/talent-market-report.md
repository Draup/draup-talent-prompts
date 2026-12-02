[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Talent market report for one role

> **One shareable report on a role in one place: talent pool and projected growth, experience mix, hiring demand and its trend, base pay with range and confidence, hiring difficulty with its drivers, and the top employers hiring.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A leader, client or hiring manager asks for "supply, demand and median base pay" for a role and you want one document rather than three answers. Use "How big is the talent pool?" when you only need supply, "Hiring demand snapshot for one role" for demand alone, "Pay range for one role and city" for a pay benchmark to file, and "Supply against hiring demand" to compare the balance across several places. | Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner, Location Strategy & GCC, Staffing & RPO Firms | Everyone | 4–6 min | Talent supply, Hiring demand, Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Place]` | Toronto |
| `[Context]` | Optional: for our VP Engineering; we plan 25 hires here next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Engineer]
- Place: [one city, metro area or country, e.g. Toronto]
- Context (optional): [reader and purpose, e.g. "for our VP Engineering; we plan 25 hires here next year"]

STEPS (about 9 lookups)
1. Resolve Role and Place to Draup's exact names. If my title is not a Draup role, show the 2–3 closest and use the best match.
2. Supply: the talent pool for Role in Place: estimate, 95% range, projected supply growth, precision and refresh month. If Place is a city, pull its country in a separate lookup and work out the city's share of the national pool.
3. Experience mix: % of Draup profiles (not of the pool) by years of experience, grouped 0–2, 3–5, 6–10, 11–15 and 16+, with median experience and median tenure.
4. Pay, one lookup: Role's base pay in Place and in its country: median, 10th and 90th percentiles, confidence, salaries behind it and exchange rate.
5. Hiring difficulty for Role in Place: score, band and driver scores.
6. Demand: monthly job postings for Role in Place over the last 24 months, put in date order. Demand = the latest 12 months; trend = that total ÷ the 12 months before − 1: Rising above +10%, Falling below −10%, otherwise Flat (editable defaults).
7. Who is hiring: the 15 employers with the most postings for Role in Place, last 12 months. Leave out job boards, merge duplicate names, tag each as hiring for itself, IT services or staffing.

OUTPUT (a report I can forward; keep these headings)
- Bottom line: 2 sentences: how deep, how contested and how costly this market is.
- Recommended next step: who does what, by when, and the number behind it.
- Executive summary: 4 bullets (supply, demand, pay, difficulty), each with its number.
- "Market at a glance" table: Measure | Value | Unit, window or basis. Rows: talent pool (95% range); growth/yr (projected); share of national pool; postings, latest 12 months; demand trend; median base pay (local and USD); 10th–90th percentile; confidence and salaries; city vs national pay; hiring difficulty (band).
- "Who is hiring" table: Employer | Postings (12 months) | Type. Top 8.
- Experience and difficulty: one line each: the five bands with median experience and tenure; the top 2 difficulty drivers in plain words.
- Gaps: no time-to-fill, offer or pay-history data; growth is a forecast; postings are not hires; check your own applicant and offer data.
- Detail: monthly postings, driver scores, employers set aside.

RULES
- Pool range more than 25% either side of the estimate (editable default) = "low precision": lead with the range.
- Staffing and IT-services firms above half of the top 8: say demand is partly indirect.
- Latest month under half the monthly average: incomplete; leave it out of the trend.
- No city-level pay or difficulty: use the country's, labelled "country"; never blend the two.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Job postings cover about the last 12 months. Leave out job boards, flag staffing firms, and separate IT-services employers from companies hiring for themselves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup talent market report for [Role] in [Place]: talent pool with 95% range and projected growth, experience mix, job postings in the last 12 months against the 12 before, median base pay with 10th–90th percentile, confidence and salaries behind it, hiring difficulty with top drivers, and the top 8 employers hiring. Start with a four-bullet executive summary. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same report for [Role] in [Second place] and put the two markets side by side.
```

```text
Split the pay section by experience: run "Pay by years of experience" for this role and place.
```

```text
Which skills do the top employers' postings ask for most? Add a short skills section.
```

```text
Turn this into a one-page brief for my leadership team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Use the title your hiring managers use; the report says which Draup role it landed on, and a near-miss title is the most common reason a section comes back thin.
- Read demand and difficulty together: falling postings with a High score often means a small pool, not a hot market.
- For a country, expect national figures throughout; add a city when the decision is about one site.

## Related prompts

- [How big is the talent pool?](../../prompts/01-talent-supply/pool-size.md): Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- [Hiring demand snapshot for one role](../../prompts/06-hiring-demand/snapshot.md): A one-page read on demand for one role in one market: postings and growth, who is hiring, the skills and experience asked for, and the contract and remote mix.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Supply against hiring demand](../../prompts/01-talent-supply/vs-demand.md): For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
