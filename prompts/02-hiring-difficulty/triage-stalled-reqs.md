[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Triage my stalled reqs

> **Up to four stalled reqs across up to three places, each classed as pay-blocked, spec-blocked, market-hard or likely process, ranked by how fast one change would unblock it, with an owner and a check-back date for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At a weekly stand-up or pipeline review when several reqs are stuck and you need to know which single change unblocks which. Use "Rank open roles by hiring difficulty" to rank roles by difficulty before they stall, "Rescue a req that won't fill" to size every lever on the one req this flags as market-hard, and "Market problem or our process?" when you have funnel data for one req. | Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 4–6 min | Hiring difficulty, Talent supply, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Stalled reqs]` | Data Engineer, Toronto, 10 yrs, CAD 125,000, 80 days; Product Manager, Toronto, 6 yrs, CAD 140,000, 65 days; Cyber Security Engineer, London, 5 yrs, GBP 70,000, 95 days |
| `[Context]` | Optional: budget approvals take 2 weeks here |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-operations lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Stalled reqs: [up to 4, in up to 3 places; each: role, place, years asked, budget, days open, e.g. "Data Engineer, Toronto, 10 yrs, CAD 125,000, 80 days; Product Manager, Toronto, 6 yrs, CAD 140,000, 65 days"]
- Context (optional): [e.g. "budget approvals take 2 weeks here"]

STEPS
1. Resolve roles and places; say which names were used. Over 4 reqs: take the 4 open longest; offer to continue.
2. Per place, one lookup each for all its roles: hiring-difficulty score (0–10; band, top driver); talent pool (size, 95% range); median base pay with 10th–90th percentile, salary count and confidence; then Draup's modelled median for each years-asked band ±1 (roles sharing a band share a lookup; empty = overall median, labelled).
3. Per req, one lookup: the pool's experience profile; compute the share of profiles with at least the years asked.
4. Classify each req, first match wins (editable defaults):
   - "Pay-blocked": budget more than 5% under the modelled median for the years asked (editable default), or no budget given and I said offers were declined on pay.
   - "Spec-blocked": under 30% of profiles have the years asked.
   - "Market-hard": score 7+, or score 5+ with a pool under 500 or masked.
   - "Likely process": none of the above.
   Pay on under 30 salaries, Low confidence or a 10th percentile equal to the 90th can't make a req Pay-blocked: write "pay unclear".
5. Single change per class: Pay-blocked = raise the budget to that modelled median; Spec-blocked = lower the years asked to the level where 50%+ of profiles qualify (editable default); Market-hard = a rescue plan (place or role); Likely process = audit the funnel.
6. Rank by how fast one change can unblock it: Pay-blocked, Spec-blocked, Likely process, Market-hard; within a class, longest open first.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: which req one change unblocks fastest, and which needs a bigger plan.
- Recommended next step: who, what, by when on the top-ranked req, with its number.
- Table "Triage": Rank | Req (place, days open) | Class | The one change | Number behind it.
- Table "Market facts": Req | Score and band | Pool (95% range) | Median base pay (currency, USD) | Share with years asked.
- "This week": one line per req: owner (recruiter, hiring manager or reward), the change, a check-back date.
- Gaps: no applicant, interview or offer data in Draup.
- Detail: drivers, pay ranges, experience profiles.

RULES
- Scores within 0.3 tie. No score = "No Draup score", never easy: classify that req on pay and spec only, then "Likely process", flagged.
- Never multiply an experience share by the pool size.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Seniority mix is a share of Draup profiles, not of the estimated talent pool.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Triage my stalled reqs: [Stalled reqs] (role, place, years asked, budget, days open; up to 4). Class each as pay-blocked, spec-blocked, market-hard or likely process, and rank by which one change unblocks fastest.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the full rescue check on [Market-hard req]: must-haves [Must-haves], lowest experience [Years].
```

```text
Draft the budget request for the pay-blocked req with the median, range and confidence behind it.
```

```text
Triage the next four stalled reqs on my list: [Reqs].
```

```text
For the likely-process reqs, check my funnel: [Funnel numbers].
```

## Tips for better results

- List the reqs that matter most first if you have more than four; the first pass takes the longest-open ones by default.
- Pay-blocked reqs often move fastest, but only if budget approval is quick where you are: add that in Context so the ranking reflects it.
- A spec-blocked req is often a conversation, not a data problem: bring the experience share to the hiring manager as one number.
- Re-run the triage every two weeks; a req that stays 'likely process' twice needs a funnel review, not more sourcing.

## Related prompts

- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Rescue a req that won't fill](../../prompts/02-hiring-difficulty/rescue-req.md): Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Agency or direct for this role?](../../prompts/16-contingent-and-vendors/agency-or-direct.md): A Direct, Agency or Retained call for up to 3 open reqs in one place, each backed by Draup's 0–10 difficulty score, talent pool, the share of postings placed by staffing firms and market base pay, with the fee cost at your own fee rate.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
