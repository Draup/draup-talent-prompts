[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which job orders to work first

> **Your desk's open job orders ranked by expected fee or contract margin, weighted by Draup's hiring difficulty, the size of the talent pool and whether the order is exclusive or shared, with the two to work first and the ones to renegotiate or park.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At the Monday desk meeting or whenever new orders land and recruiters can't work them all. Use "Rank open roles by hiring difficulty" for an in-house team splitting recruiter time across one site's requisitions, "Triage my stalled reqs" for orders already stuck, and "Price a hard-to-fill search" to argue for exclusive or retained terms on one hard order. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 2–4 min | Hiring difficulty, Talent supply, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Job orders]` | J1 \| Java Developer \| Toronto \| 2 \| contract \| shared with 3 agencies; J2 \| Registered Nurse \| Toronto \| 3 \| perm \| shared with 1 agency |
| `[Perm fee rate]` | 20% of first-year base |
| `[Contract spread]` | CAD 18 per hour, or 25% of base per hour |
| `[Contract length]` | 6 months at 1,950 hours a year |
| `[Context]` | Optional: quarter ends in 3 weeks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my desk manager's analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job orders: [up to 8, in up to 2 places: code | role | place | openings | perm or contract | terms, e.g. "J1 | Java Developer | Toronto | 2 | contract | shared with 3 agencies"]
- Perm fee rate: [e.g. 20% of first-year base]
- Contract spread: [margin per hour, e.g. CAD 18, or % of base, e.g. 25%]
- Contract length: [default 6 months at 1,950 hours a year (editable default)]
- Context (optional): [e.g. "quarter ends in 3 weeks"]

STEPS (first pass: 8 orders, 2 places)
1. Resolve places in one lookup and each role to Draup's exact name (search only unsure titles); for titles Draup lacks, use the nearest role and say so. Stop near 12 lookups.
2. Per place, three lookups for all its roles: difficulty score, band and top driver; talent size, 95% range, growth/yr (projected); median base pay, 10th–90th, confidence, salaries.
3. Order value (editable defaults):
   - Perm: Fee rate × median base × openings.
   - Contract: spread per hour × hours in the contract length × openings (a % spread applies to median base ÷ yearly hours).
   - Indicative pay (under 30 salaries, Low confidence, or 10th = 90th): value "unknown" unless I give a figure.
4. Fill odds factor, first match wins (editable defaults): Very High 0.35; High 0.55; Moderate 0.75; Low 0.9; no score 0.5, marked "unknown". Then ×0.7 if talent size is under 50 × openings (thin pool); a masked or missing pool = thin, "unknown".
5. Terms factor (editable defaults): exclusive or retained 1.0; shared, 1–2 agencies 0.6; 3+ 0.35; not stated 0.5, marked "assumed".
6. Priority score = order value × fill odds × terms. Rank highest first. Unknown-value orders rank after all valued ones, by fill odds.
7. Flag "renegotiate" (first match wins): Very High difficulty on shared terms; thin pool with 2+ openings; a client budget I mention below Draup's median. Then "park": an unflagged order under 25% of the top priority score (editable default). Nothing flagged: say so.

OUTPUT
- Bottom line: 2 sentences: the 2 orders to work first and any to renegotiate or park.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Work these first": Rank | Order (role, place) | Value (local) | Fill odds (band; pool) | Priority score.
- "Renegotiate or park": one line per flagged order: flag, number behind it, ask (exclusivity, wider spec, higher rate).
- Gaps: Draup has no submittal, client-response or interview-to-offer data; tune factors to your desk's fill history.
- Detail: drivers, pools, pay detail, USD, factors.

RULES
- Values and scores are estimates: say so once.
- Never compare difficulty scores across places; a score within 0.3 of a band edge takes the harder band's factor.
- Use the codes only; never output a client's or candidate's name.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries is indicative only.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years); a missing growth figure is "unknown".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its top driver: the highest-scoring of pool size, supply vs demand, employer competition, demand growth, pool growth, adjacent-skill supply. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank my job orders [Job orders] (code | role | place | openings | perm or contract | terms) by fee at [Perm fee rate] or margin at [Contract spread] over [Contract length], weighted by Draup's difficulty, pool and terms; flag what to renegotiate or park.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the order flagged to renegotiate, build the case for exclusive terms with the data.
```

```text
Which employers are posting the top-ranked role in this city, so we can market candidates to them too?
```

```text
Rerun the ranking with a contract spread of 22% instead.
```

```text
Suggest a wider spec for the thin-pool order: adjacent titles and cities to search.
```

## Tips for better results

- Refresh the ranking when terms change: an order going exclusive often jumps several places.
- Tune the fill-odds factors to your own desk's fill rates after a quarter of use.
- Orders with no reliable Draup pay figure are not worthless; get the client's budget and rerun.
- Keep perm and contract orders in one list only if the same recruiters work both.

## Related prompts

- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Price a hard-to-fill search](../../prompts/02-hiring-difficulty/search-pricing.md): A data-backed case for retained, exclusive or contingent terms on one hard search: difficulty score and drivers, pool, postings pressure, rival recruiters already posting, the experience bar, and your fee at three points of the base-pay range.
- [Quote a placement fee from market pay](../../prompts/03-pay-benchmarks/placement-fee.md): Placement-fee estimates for up to 5 roles built from Draup's market base pay and your fee rate, with a low-to-high fee range, a confidence label per role and a check of the client's salary budget against market.
- [Client and candidate map for one role](../../prompts/07-recruiting-and-sourcing/client-candidate-map.md): One page for a staffing or RPO firm: the employers posting most for a role in a city (client leads) next to the employers holding the most people (candidate sources), with overlaps, your own clients and staffing competitors flagged.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
