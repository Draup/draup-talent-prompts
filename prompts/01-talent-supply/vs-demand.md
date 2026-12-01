[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Supply against hiring demand

> **For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You need to know where a role is most contested before committing a hiring plan or a site, or why a requisition is stalling. Use "Compare one role across cities" instead when you only need supply, with experience and tenure. | Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC | Everyone | 2–4 min | Talent supply, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Places]` | Warsaw, Kraków, Wrocław, Poland |
| `[Main place]` | Optional: Warsaw |
| `[Context]` | Optional: we need 30 analysts and are choosing a city |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Analyst]
- Places: [1–5 cities or metro areas, plus the country if useful, e.g. Warsaw, Kraków, Wrocław, Poland]
- Main place (optional): [the place to trend, e.g. Warsaw; default: the first place]
- Context (optional): [e.g. "we need 30 analysts and are choosing a city"]

STEPS
1. Resolve the role and each place to Draup's exact names and say which were used.
2. For each place separately, pull Draup's talent-size estimate: estimate, 95% range and projected supply growth (a combined pull adds places together). If a place has no growth figure, write "Not in Draup"; if it is the Main place, say the direction-of-travel line rests on postings only.
3. Pull Draup's postings by place for the role across all places in one lookup. Draup gives average monthly postings over the last 12 months: multiply by 12 for the 12-month figure and show both.
4. For each place, work out postings per 100 people in the pool (12-month postings ÷ estimate × 100) and its ratio to the group average (the simple average of the places' ratios, excluding any country row).
5. For the Main place, pull postings split by industry for two explicit 12-month windows ending last month (the latest 12 and the 12 before). Add up every row, including unclassified, to get each window's total and the change in %.

OUTPUT
- Bottom line: 2 sentences: where the role is most and least contested, and what that means for where and how fast I can hire.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Supply vs demand": Place | Talent (95% range) | Postings, last 12 months | Postings per 100 people | vs group average.
- "Direction of travel": for the Main place, projected supply growth beside the 12-month change in postings (state both windows), and one line on whether demand is outrunning supply or easing, naming the industry whose postings changed most (count in both windows).
- Gaps: postings are not hires (reposts and multi-city ads inflate them; cross-country ratios are rougher as posting habits differ) and there's no time-to-fill or applicant data; check your own applicants per opening and time-to-fill by place.
- Detail: average monthly postings per place and the two window totals (the Main place's annualised figure and window total differ slightly: their windows end on different dates).

RULES
- Tighter than the group: at least 1.25× the group average postings per 100 people; looser: 0.8× or less (editable defaults). Judge places against each other, not on the ratio alone.
- Never combine supply growth and demand change into one ratio: their windows differ.
- No postings row for a place means its name wasn't recognised: retry once; never show zero.
- A country row is a benchmark line, not ranked. With only one place, compare it with its country instead of a group average.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "people, Draup estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Places], set Draup's talent pool against job postings in the last 12 months: postings per 100 people, tighter or looser than the group, and demand change versus supply growth in [Main place].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which companies post the most jobs for this role in [Main place], with IT services and consultancies separated?
```

```text
Show monthly postings for the last 24 months in [Main place] so I can see the trend.
```

```text
For the tightest place, which industries hold the talent but are hiring least?
```

```text
Add Draup's hiring-difficulty score for each place, one place at a time.
```

## Tips for better results

- Postings are a demand signal, not hires; compare places with each other rather than reading the ratio as an absolute.
- A city with a big pool but even more postings can be harder to hire in than a smaller, quieter one.
- Rerun this each quarter for your hardest roles; a widening gap between supply growth and demand is an early warning.

## Related prompts

- [Compare one role across cities](../../prompts/01-talent-supply/compare-cities.md): A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- [Which industries hold the talent](../../prompts/01-talent-supply/industries.md): The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- [Demand for one role, city by city](../../prompts/06-hiring-demand/by-city.md): A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.

*Tested live with Draup for Talent.*

---

[Back to Talent supply](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
