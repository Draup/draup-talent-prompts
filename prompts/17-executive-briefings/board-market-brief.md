[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Board brief on a talent market

> **A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a board, people-committee or ExCo meeting that asks "can we get the talent this strategy needs?". Use "Location decision memo" instead when leadership must pick one site, "Quarterly talent report on rivals" when the question is about competitors rather than markets, and "Board Q&A prep for a talent paper" once the brief is drafted. | CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 6–10 min | Talent supply, Hiring difficulty, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, Cloud Architect |
| `[Markets]` | Hyderabad, Warsaw, Dallas |
| `[Strategic context]` | we plan to add 120 data and cloud roles over the next 2 years |
| `[Audience]` | Optional: board people committee |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst preparing a board paper. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 roles in one family, e.g. Data Engineer, Cloud Architect]
- Markets: [up to 3 cities or countries, e.g. Hyderabad, Warsaw, Dallas]
- Strategic context: [the plan, e.g. "add 120 data and cloud roles over the next 2 years"]
- Audience (optional): [e.g. board people committee; default: non-HR directors]

STEPS
1. Resolve roles and markets to Draup's exact names.
2. Per market, one lookup each for all roles: talent size (95% range, growth/yr, projected); hiring difficulty with drivers; base pay (median, 10th–90th percentile, confidence, salaries, USD). Roles shown as "fewer than 50" or missing: label "thin data", leave out of the pool and the rating.
3. Per market, monthly postings for the roles together (each posting counted once), last 24 complete months, re-sorted by date: last 12 months vs the 12 before (growth %) and peak month.
4. Show any planned hiring number as a share of each market's combined pool (sum of role estimates); if hires are split by market, use each market's share.
5. Rate each market (editable defaults), in this order, first match wins: Constrained if the hardest role is Very High or planned hires exceed 5% of the pool (or of one role's pool, if hires are split by role); Attractive if every role is Moderate or easier and more than half show projected supply growth of 3%+ a year (with two roles, both; no growth figure = not growing); otherwise Workable. No scored role: "Not rated".

OUTPUT
- Bottom line: 2 sentences: can we get this talent, where, and how hard it will be.
- Recommended next step: one action (who, what, by when), then the ask as one sentence starting "We ask the board to…".
- "Three things the board should know": 3 bullets, message → number → so what.
- "Exhibit: markets at a glance": Market (rating) | Combined talent pool (95% range) | Hardest role (0–10, band) | Median base pay, main role (USD) | Postings, last 12 vs previous 12 months.
- "Risks and how we'd manage them": 2–3 bullets, each tied to a number.
- Gaps: what directors may ask that Draup can't answer (time-to-fill, offer acceptance, total pay).
- Detail: Role | Market | Talent size (95% range; growth) | Difficulty (band, top driver) | Median base pay (local, USD; 10th–90th; confidence).

RULES
- Never rank markets on pay alone: a cheap Constrained market is not the recommendation.
- Overlapping 95% ranges mean the supply gap isn't proven: say "similar".
- Under 100 postings in a window: counts only, no growth %.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years). Skill or experience filters shrink the pool and drop the growth figure: say which applied.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time; scores within 0.3 are a tie.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Job postings: state the window on every count; growth compares two equal windows.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Board brief on [Roles] in [Markets] for [Strategic context]: talent pool, projected growth, hiring difficulty, base pay and 24-month demand trend per market; three board messages, one exhibit, risks and one decision to ask for.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a fourth market, [Market], and re-rate all four on the same thresholds.
```

```text
For the Constrained market, which employers post most for these roles in the last 12 months, with staffing firms flagged?
```

```text
Turn the exhibit and the three messages into a single slide with speaker notes.
```

```text
Write a 150-word cover note for the board pack summarising this brief. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Put the real hiring number in Strategic context; the share-of-pool test is often what turns a vague 'talent is tight' into a decision.
- Keep the role list to one family; mixing very different roles makes the combined pool hard to interpret.
- Boards remember three messages, not twelve numbers; edit the messages before you edit the tables.
- Re-run it before each board cycle with the same inputs so directors see the trend, not just a snapshot.

## Related prompts

- [Location decision memo](../../prompts/17-executive-briefings/location-decision-memo.md): A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Industry talent outlook for the board](../../prompts/14-industry-outlook/board-outlook.md): A board-ready industry talent outlook on one page: where the industry sits in the hiring league, its pulse against the whole market, who is growing and shrinking (and why), what peers prioritise for people, three headline messages, the risks to your plan and a slide version.
- [Early-careers brief for leadership](../../prompts/12-campus-and-early-careers/leadership-brief.md): A one-page brief for a budget or planning meeting: whether entry-level demand for a role is gaining or losing ground, who competes for juniors, what juniors cost and where the pipeline comes from, with keep, grow or cut options.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
