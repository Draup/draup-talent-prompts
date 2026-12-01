[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Why is this role hard to hire?

> **A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A requisition has stalled, offers are being declined, or a leader asks why candidates are thin. Use "Market problem or our process?" when you have your own funnel numbers and need to know whether the market or your process is the cause, "Intake meeting brief for a new req" for a one-page version to hand the manager, "Rescue a req that won't fill" to size every lever on a stalled req at once, "Easier roles to hire instead" once you suspect the role itself is the problem, and "Is this role getting harder to hire?" when the question is whether the market is getting worse over time. | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, Staffing & RPO Firms | Everyone | 4–6 min | Hiring difficulty, Talent supply, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Cloud Architect |
| `[Place]` | Chicago |
| `[Our situation]` | Optional: open 95 days, two offers declined on pay |
| `[Pay budget]` | Optional: USD 150,000 base |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Cloud Architect]
- Place: [one city or country, e.g. Chicago]
- Our situation (optional): [e.g. "open 95 days, two offers declined on pay"]
- Pay budget (optional): [annual base, e.g. USD 150,000]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull Draup's hiring-difficulty score on the 0–10 scale (×10 if given as 0–1) with its band and driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) (higher = more pressure).
3. Pull the talent pool: size, 95% range, projected supply growth per year.
4. Pull the pool's median experience and median tenure at the current employer.
5. Pull postings for the last 12 full months and the 12 before (all industries, unclassified included); compute growth.
6. Pull the top 8 employers posting there (last 12 months).
7. Pull median base pay, 10th–90th percentile and national median (Low confidence: no pay lever); place my budget, if given.
8. For each driver at 5+ (editable default), give evidence and a lever: demand vs supply → postings per 100 people; competition → top posters; demand growth → posting trend; pool size or growth → pool figures; adjacent-skill supply → trainable nearby roles; pay → budget position, if below median or offers were declined. A settled, senior pool (median experience 15+ or tenure 5+ years, editable default) is a driver too.
9. Flag contradictions (e.g. a high score with falling postings: thin supply, not a demand surge).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the main reason it's hard and what that means for our search.
- Recommended next step: one action (who, what, by when) on the strongest driver, and the number behind it.
- Table "Why it's hard": Driver | Score (0–10) | Evidence (with window) | Lever. Highest first.
- Table "Who you're competing with": Employer | Postings (last 12 months) | Type (in-house, consulting, staffing).
- "Pay check": one line: median, range and confidence, national median, my budget's position.
- Gaps: Draup has no time-to-fill, applicant or offer-decline data; use your own records.
- Detail: both posting windows, experience profile, all drivers.

RULES
- Label postings per 100 people "indicative", never "jobs per candidate".
- No score returned: write "No Draup score"; explain difficulty from pool, postings per 100 people and competitors.
- Mark the score "low confidence" if its pool is under 50, masked, or its 95% range exceeds ±15% (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Why is [Role] hard to hire in [Place]? Draup's 0–10 score with each driver and its evidence: pool and growth, posting trend vs last year, top competing employers, experience profile, pay vs national median. One lever per driver.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which adjacent roles would be easier to hire here, and what skills would they need to learn?
```

```text
Would dropping the minimum experience requirement widen the pool enough to matter?
```

```text
Turn this into a one-page brief for the hiring manager.
```

```text
Compare the same role in [Two other cities] to see whether location is the real problem.
```

```text
How many people in this role here already work in [Our industry], and what share of postings comes from that industry, so I know whether we compete mainly within our industry or outside it?
```

## Tips for better results

- Fill in Our situation: declined offers point you to the pay check, while a thin pipeline points you to pool size and competition.
- A role can stay hard even when postings fall: a small, senior pool doesn't refill quickly.
- Staffing firms in the competitor list often signal that other employers are already outsourcing the search.

## Related prompts

- [Market problem or our process?](../../prompts/02-hiring-difficulty/market-or-process.md): A clear verdict on whether a slow req is held back by the market (difficulty, pool, demand, pay) or by your own hiring process, with the one funnel stage to fix and the number behind it.
- [Rescue a req that won't fill](../../prompts/02-hiring-difficulty/rescue-req.md): Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
