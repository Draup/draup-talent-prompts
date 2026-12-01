[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Check Draup's coverage of your markets

> **A Strong / Usable / Thin rating of Draup's pay, talent size, hiring difficulty and job-posting data for each of your roles in each place, with a fallback for every weak spot.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you build a hiring plan, location case or pay review on Draup data, to see which roles and places have solid data and which need a fallback; its Detail table also gives a first one-screen view of pay, talent size and difficulty. Run "Match your watch-list to Draup's names" first if your names aren't matched yet; use "Ask how Draup calculates a number" to explain one metric's method. | Workforce Planner & People Analytics, Location Strategy & GCC, Total Rewards & Compensation, Talent Acquisition Leader | Everyone | 4–6 min | Pay & rewards, Talent supply, Hiring difficulty, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Java Developer, DevOps Engineer, Data Analyst |
| `[Places]` | Dublin, Guadalajara, Pune |
| `[Decision it supports]` | Optional: choosing a second engineering hub for 2027 |
| `[Context]` | Optional: we already have 40 engineers in Pune |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-data analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles (up to 3): [e.g. Java Developer, DevOps Engineer, Data Analyst — skip if you ran "Tell your AI your hiring context"]
- Places (up to 3 cities or countries): [e.g. Dublin, Guadalajara, Pune — skip if you ran "Tell your AI your hiring context"]
- Decision it supports (optional): [e.g. choosing a second engineering hub for 2027]
- Context (optional): [e.g. "we already have 40 engineers in Pune"]

STEPS
1. Resolve inputs to Draup's exact names and say which names were used.
2. For each place, pull all roles at once: base pay (median, 10th–90th percentile, confidence, salary count); talent size (estimate, 95% range, growth); hiring difficulty. Any role missing hiring difficulty in a city: pull the country once; still missing: Not in Draup.
3. For each role, pull job postings for all places from one source, last 12 months. Draup gives this figure as the average per month: multiply by 12 before rating it.
4. Rate every role-place cell on each layer (editable defaults; no figure = Not in Draup; else check Thin, then Strong, then Usable; first match wins):
   - Pay: Strong = High confidence; Usable = Medium; Thin = Low or no confidence, under 50 or no reported salaries, or median = 10th percentile.
   - Talent size: Strong = 95% range within ±15% of the estimate, growth shown; Usable = ±15–30%, or growth missing; Thin = wider than ±30% or "under 50". A one-sided range (starting at the estimate): Usable at best.
   - Hiring difficulty: Strong = city score; Usable = country score only.
   - Postings (last 12 months): Strong = 100 or more; Usable = 20–99; Thin = under 20.
5. Overall for each role-place: the weaker of Pay and Talent size (editable default).

OUTPUT
- Bottom line: 2 sentences: where Draup is solid enough to decide on and where it's thin, for [Decision it supports].
- Recommended next step: one action, owner and date, and the cell that justifies it.
- "Coverage map" (up to 9 rows): Role · Place (overall) | Pay | Talent size | Difficulty | Postings, each Strong / Usable / Thin / Not in Draup.
- "Where it's thin": Role · Place | Weak spot | Fallback (country figure, related role, nearby metro, internal data).
- Gaps: what Draup doesn't cover for this decision (e.g. time-to-fill, total compensation) and what to check internally.
- Detail: Role · Place | Median base pay (local, USD, confidence, salaries) | Talent size (range, growth/yr, projected) | Difficulty (0–10, band) | Postings (last 12 months).

RULES
- Ratings describe the evidence, not the market: "Thin" doesn't mean scarce talent.
- A role missing from one pull but present in others is recognised: mark that layer "Not in Draup", not zero.
- Never fill a thin cell with another place's or role's figure without labelling it.
- First pass: 3 roles × 3 places (about 16 lookups); offer to continue.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and city to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Check that every role and place I asked about came back. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time.
- Postings can include staffing-firm and job-board copies of one job: read them as depth of evidence, not demand.
- Keep to about 650 words including tables. Show the top results first.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Places], rate Draup's base pay, talent size, hiring difficulty and job-postings data as Strong, Usable, Thin or Not in Draup for each role and place, with a fallback for every thin cell.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For each Thin cell, try the country level and the closest related role, and show whether either is stronger.
```

```text
Add [Place] and rerun the coverage map for the same roles.
```

```text
Turn the coverage map into a three-line data caveat for our location-strategy deck. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Ask how Draup calculates a number" on the 95% range for talent size so I can explain it to our CFO.
```

## Tips for better results

- Run it before a big decision: a Thin pay cell is a cue to add survey or local recruiter data, not a reason to drop the city.
- When a city is thin, the country level is often solid; the map shows when switching is worth it.
- For smaller cities, hiring difficulty may exist only at country level; the map labels which one you got so a country score isn't presented as a city one.

## Related prompts

- [Match your watch-list to Draup's names](../../prompts/00-start-here/watch-list.md): Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- [Ask how Draup calculates a number](../../prompts/00-start-here/how-draup-measures.md): A plain-English, shareable explanation of how Draup builds a metric such as hiring difficulty, talent size, supply growth, base pay or the employer-brand score, how far to trust it, a slide footnote and the help-centre link.
- [Difficulty heatmap: roles by places](../../prompts/02-hiring-difficulty/heatmap.md): A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells.
- [Size several roles across several places](../../prompts/01-talent-supply/role-city-grid.md): One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
