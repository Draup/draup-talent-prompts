[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Price a hard-to-fill search

> **A data-backed case for retained, exclusive or contingent terms on one hard search: difficulty score and drivers, pool, postings pressure, rival recruiters already posting, the experience bar, and your fee at three points of the base-pay range.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you quote terms to a client for a hard role, or when a client pushes back on a retainer. Use "A client's hardest roles to fill" to find which of a client's roles to pitch, and "Why is this role hard to hire?" for an employer-side diagnosis of one role. Use "How much hiring runs through agencies" to size the rival agency desks in depth. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring difficulty, Talent supply, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Actuarial Manager |
| `[Place]` | Chicago |
| `[Client]` | Optional: a mid-size insurer |
| `[Our fee rate]` | Optional: 25% of first-year base |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my search-firm commercial lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Actuarial Manager]
- Place: [one city or country, e.g. Chicago]
- Client (optional): [e.g. "a mid-size insurer"]
- Our fee rate (optional): [e.g. 25% of first-year base]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull Draup's hiring-difficulty score on the 0–10 scale (×10 if given as 0–1) with its band and top 2 drivers.
3. Pull the talent pool: size, 95% range, projected supply growth per year.
4. Pull median annual base pay with its range, confidence and salary count. With a fee rate, compute the fee (rate × base) at the 10th percentile, median and 90th; with under 50 salaries, Low confidence or an implausible percentile, show only the median fee, labelled indicative.
5. Pull total postings (last 12 months; total across all industries, unclassified included) and postings per 100 people (indicative).
6. Pull the minimum years those postings ask: median and spread (under 100 stating years: directional).
7. Pull the top 15 posting employers (last 12 months); drop boards and non-employers. Mark recruitment and search firms (judged from the name) and their share.
8. Recommend terms (editable defaults; first match wins; no score: judge on pool and postings):
   - Retained or exclusive: Very High; or High or no score, with a pool under 500 or over 100 postings per 100 people.
   - Exclusive contingent (set period): other High; no score with a pool under 2,000.
   - Contingent: anything else.
   Say which test decided it; go one level up if three or more recruitment firms already post.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the terms to propose and the strongest number behind them.
- Recommended next step: one action (who, what, by when), and the number to lead with.
- Table "The difficulty case": Measure | Value | Why it matters. Rows: score and band; top 2 drivers; talent pool (95% range); postings per 100 people; median years asked; recruitment firms already posting.
- Table "Fee basis" (only if I gave a fee rate): Base point | Annual base (local, USD) | Fee. Rows: the price points from step 4.
- "Client talking points": 3 bullets, each with one number and its window.
- Gaps: no fee or placement data in Draup; your history sets final terms.
- Detail: driver scores; top 15 employers; minimum-years spread.

RULES
- Never invent a fee rate or promise a time to fill.
- Use sector words, not company names, in client talking points.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Should a search for [Role] in [Place] be retained, exclusive or contingent? Use Draup's 0–10 difficulty score, pool, postings per 100 people, rival recruiters posting and the base-pay range, and show our fee at [Our fee rate].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write a 150-word proposal paragraph for the client making the case for these terms. Check your Draup licence before publishing Draup data externally.
```

```text
Which adjacent roles could we present if the client won't move on the profile?
```

```text
Run the same case for [Second city] so we can offer a wider search.
```

```text
Draft answers to the three objections clients most often raise about a retainer, each backed by one number from this case.
```

## Tips for better results

- Lead the conversation with the pool and postings-per-100 figures: clients usually accept scarcity faster than a score.
- Rival recruiters already posting for the role are a signal the client may be shopping the search; exclusivity protects your effort.
- Fill in the fee rate: when the pay figure is solid, showing the fee at the median and the 90th percentile often settles the budget question before it is asked.
- Some flagship clinical and specialist roles have no Draup difficulty score; the pool and postings figures then carry the case, and they are often enough.

## Related prompts

- [A client's hardest roles to fill](../../prompts/02-hiring-difficulty/client-hard-roles.md): For one client or prospect: what it posted most in your market over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
