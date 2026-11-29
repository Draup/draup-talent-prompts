[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Market assumptions for our workforce model

> **A paste-ready assumptions sheet for up to 4 role-location lines: talent pool and projected supply growth, two-window posting trend, base-pay median and range with a data-strength flag, plus Draup's exit rate for your function and company against one peer.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Once a year when you refresh the external drivers in your workforce-plan model or spreadsheet, or when finance asks where your supply, demand, pay and attrition assumptions come from. Use "Track our critical pools quarter on quarter" to check whether pools moved since last quarter, "Hiring and attrition rates vs rivals" for a deeper attrition benchmark across several rivals, and "Three-year talent gap for critical roles" to test the plan itself against these numbers. | Workforce Planner & People Analytics, HR Business Partner, Total Rewards & Compensation | In-house HR & TA | 4–6 min | Talent supply, Hiring demand, Pay & rewards, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role-location lines]` | Data Engineer \| London; Cyber Security Analyst \| Krakow |
| `[Our company website]` | woodgrovebank.com — skip if you ran the start-here prompt |
| `[Peer website (optional)]` | natwestgroup.com |
| `[Function for exit rates (optional)]` | Cyber Security, IT Security |
| `[Context (optional)]` | feeds our 2027–2029 plan model |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role-location lines: [up to 3 in the first pass, Role | Location, e.g. "Data Engineer | London; Cyber Security Analyst | Krakow"]
- Our company website: [e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peer website (optional): [one, e.g. natwestgroup.com]
- Function for exit rates (optional): [job families that make up the function, e.g. "Cyber Security, IT Security"; default: company-wide only]
- Context (optional): [e.g. "feeds our 2027–2029 model"]

STEPS
1. Resolve roles and locations to Draup's names (nearest role for a common title; say so). First pass: up to 3 lines in up to 2 locations; offer the rest.
2. Find each company by website; if the match is another organisation, a subsidiary or fuzzy, retry once by name, show both and ask me.
3. Per location, one lookup for all its roles: talent size (95% range, projected growth per year). Per location, one lookup for all its roles: base pay (median, 10th–90th percentile, confidence, salaries).
4. Per line, monthly postings in its location for the 24 most recent complete months; re-sort by date; a missing month is zero. Window A = latest 12 months, B = the 12 before; change in %.
5. Exit rates: if I named a function, list the job families Draup tracks at our company and pick the matching ones; say which. For our company, pull Draup's exit rate over the 12 months ending about 3 months ago, once for the function (all its families together) and once company-wide; for the peer, pull the company-wide rate and offer its function rate as a follow-up. Tracked base = exits ÷ exit rate × 100.
6. Demand trend (editable defaults; first match wins): Unknown = under 30 postings in either window; Rising = up 10%+; Cooling = down 10%+; Flat = the rest.

OUTPUT
- Bottom line: 2 sentences: the assumption most likely to move the plan and what to change.
- Recommended next step: one action (who, what, by when) and its number.
- "Assumptions sheet": Line | Talent pool (95% range) · growth/yr (projected) | Postings, window A (change vs B) · trend | Median base (10th–90th percentile, local) | Data strength.
- "Exit-rate benchmarks": Company | Scope (function or company-wide) | Exits, tracked 12 months | Exit rate | Tracked base.
- Model flags: up to 3 weak assumptions and the safer value to use.
- Gaps: Draup gives today's pay, not last year's: take pay inflation from your surveys; no time-to-fill or internal mobility.
- Detail: one paste-ready comma-separated block: Role, Location, Pool, Pool low, Pool high, Growth % per year, Postings A, Postings B, Change %, Trend, Median base, P10, P90, Currency, USD median, Confidence, Salaries, Window A, Window B.

RULES
- Compare like with like: never a function rate against a company-wide rate.
- Under 30 moves: counts only. A company-wide rate above 25% a year, or a function tracked base under 300 people (editable defaults), is flagged, not offered as a planning value.
- No growth figure: write "not given" and suggest 0% as the stress case; never guess.
- Data strength (first match wins): Placeholder = Low pay confidence, a 10th percentile equal to the median or the 90th, or identical medians across places; Thin = pool under 300 or no growth figure; Indicative = under 30 salaries; OK = the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Check every role, place and company came back in each answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile, confidence and salary count. Base pay only: not bonus, equity or total compensation.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window.
- Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role | Location lines], give model-ready assumptions: talent pool and projected growth, postings this 12 months vs last, median base pay with range, and exit rates at [our company] (for [Function] and company-wide) and [peer].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a stress-case column: growth 0%, postings at the latest 6 months' run rate and our exit rate plus 2 points.
```

```text
Add hiring difficulty for each line so the model can weight time-to-fill.
```

```text
Repeat the exit-rate benchmark for our company and the peer in each plan country.
```

```text
Turn the assumptions sheet into a one-page appendix for the finance review.
```

## Tips for better results

- Save the paste-ready block with its windows each year: next year's refresh then shows how your assumptions moved.
- Exit rates from Draup are a proxy built from public profiles; they often run below HR-system attrition for frontline roles, so use them for direction and peer gaps.
- Where a line is flagged thin or placeholder, put your own data in the model and note Draup as a sense-check only.

## Related prompts

- [Track our critical pools quarter on quarter](../../prompts/01-talent-supply/quarterly-tracker.md): A quarter-on-quarter read of 4–6 critical role and place pools: each pool's movement with a "real change or noise" call against last quarter's 95% range, growth-forecast revisions, Draup's refresh dates, and ready-to-paste lines for next quarter.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- [Turn a headcount target into hires](../../prompts/09-workforce-planning/headcount-to-hires.md): From today's and target headcount per role, the hires you actually need (growth plus backfill for attrition), a first Green/Amber/Red check of each line against its talent pool and hiring difficulty, the base-pay cost at market median, and plan lines ready to paste into a stress test.
- [Three-year talent gap for critical roles](../../prompts/09-workforce-planning/three-year-gap.md): For up to 8 role-location lines of a multi-year plan, each line's planned hires against today's talent pool and against the new talent Draup projects the pool will add each year, with hiring difficulty, a Red/Amber/Green gap rating and one lever per stretched line.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_account_id`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`, `talent_demand_visualize_job_post_ym`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_top_metrics_v3`

Status: **tested live**. Prompt id: `planning-model-assumptions`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
