[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Vet a backfill or new-hire request

> **A Backfill as is, Reshape, Move, Borrow or Hold recommendation for one vacancy or new headcount request, comparing the requested role with up to two alternative roles and one lower-cost site on demand trend, hiring difficulty, talent pool and base pay, plus three questions to put to the manager.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Weekly, when a manager asks to backfill a leaver or add a head and you want to challenge or support the request before approval. Use "Grow, hold or reshape our roles" for the annual call across several roles, "Contract or full-time for this role?" when the only question is the contract/permanent split, and "Recommend an offer range for a req" once the request is approved. | HR Business Partner, Workforce Planner & People Analytics, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Hiring demand, Hiring difficulty, Talent supply, Pay & rewards, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Requested role]` | Powertrain Design Engineer |
| `[Location]` | Detroit |
| `[Request type]` | backfill of a leaver |
| `[Alternative roles (optional)]` | Electric Vehicle Engineer, Vehicle Integration Engineer |
| `[Alternative site (optional)]` | Pune |
| `[Context (optional)]` | leaver had 9 years; programme runs to 2028; team of 5 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my HR analyst for one headcount request. Use Draup for Talent for every fact.

INPUTS (edit these)
- Requested role: [as the manager wrote it, e.g. Powertrain Design Engineer]
- Location: [city of the vacancy, e.g. Detroit]
- Request type: [backfill of a leaver, or new headcount]
- Alternative roles (optional): [up to 2 the work could shift to, e.g. Electric Vehicle Engineer, Vehicle Integration Engineer]
- Alternative site (optional): [one lower-cost site where we have a team, e.g. Pune]
- Context (optional): [e.g. "programme runs to 2028"]

STEPS
1. Resolve the role, alternatives and places; a manager's title may not be a Draup role: use the nearest and say so.
2. Pull Draup's role record for the requested role: automation label and peer roles. No alternatives given: pick up to 2 same-level peers where the work is heading, one line on why.
3. One lookup each, all roles together, in the location: talent pool (95% range, projected growth per year); hiring difficulty with the two drivers that push it up most, in plain words (e.g. strong competition from other employers, fast demand growth); median base pay.
4. Thin-role check: if the requested role's pool is under 200 (editable default), has no growth figure, or its pay rests on under 30 salaries, add Draup's closest broader role (e.g. Automotive Engineer) as a reference row (the requested role is a narrow slice of it).
5. Demand trend, requested role and first alternative: monthly postings in the location, last 24 full months; latest 12 vs previous 12 (%). Under 30 postings in either window = "thin".
6. Contract signal: the requested role's postings by work type, last 12 months: "at least X% explicitly contract or temporary" = contract plus temporary ÷ ALL postings including untyped (a floor); also show the share of typed postings and the untyped count.
7. Alternative site (if given): difficulty and median base pay for the requested role; pay gap as % of the location's median.
8. Recommend, first match wins (editable defaults):
   a. Requested role's postings fell over 20% while an alternative's rose or held → Reshape to that alternative.
   b. Requested role Very High (7+) or pool under 200, and the site is 2+ points easier with usable pay 30%+ lower → Move to the site.
   c. At least 30% explicitly contract or temporary (the floor over all postings) and Context says the need is time-limited → Borrow (contract). If only the typed share passes 30%, say "contract common, unconfirmed" and go to the next rule.
   d. New headcount, trend thin or down over 10% → Hold: ask for the work volume.
   e. Otherwise → Backfill as is, with the expected pay and difficulty.
   Missing, thin or placeholder measures can't trigger a rule: say so. If b fails only on site pay, add "Move worth checking: pay unverified".

OUTPUT
- Bottom line: 2 sentences: the recommendation and the number that decides it.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Options": Option | Talent pool (growth/yr, projected) | Difficulty (0–10, band) | Median base pay (USD) | Postings trend (12 vs 12). Rows: requested role, alternatives, site, reference role.
- "Questions for the manager": 3 questions the data raises.
- Gaps: the leaver's real scope, internal candidates, time-to-fill, offer declines.
- Detail: monthly postings; work-type counts; pay ranges.

RULES
- Difficulty scores within 0.3 points are equal.
- "Reshape" is about the work, never the leaver; never name individuals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base in local currency with USD at Draup's rate, 10th–90th percentile, confidence and salary count (under 30 = indicative; Low confidence or 10th = 90th = placeholder, never ranked). Base pay only: not bonus, equity or total compensation.
- Job postings: leave out job boards and aggregators.
- Keep to about 500 words including tables; top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For a [backfill or new] [Role] request in [Location], compare it with [alternative roles] and [alternative site] on postings trend, difficulty, talent pool and base pay, and recommend Backfill, Reshape, Move, Borrow or Hold.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write the three manager questions as a short email I can send before our approval meeting.
```

```text
Run the same check for the second open request in this team and tell me if the answers conflict.
```

```text
If we reshape to the alternative role, which skills does the current team already have? Use "Reskilling path between two roles".
```

```text
Show the pay and difficulty for the alternative site at 8-12 years of experience only.
```

```text
Turn this into a one-slide approval note for the division head.
```

## Tips for better results

- Niche titles often come back with small pools and thin pay; the broader reference role usually gives a steadier read on cost.
- A rising postings trend for both the old and the new role often means the market is short of both, so backfilling now can be cheaper than waiting.
- Contract share in postings is a market signal, not a policy: check your own contractor rules before choosing Borrow.
- Run it before the req is opened; once a candidate is in process, the conversation shifts to offer range.

## Related prompts

- [Grow, hold or reshape our roles](../../prompts/09-workforce-planning/grow-hold-reshape.md): A Grow, Hold, Watch or Reshape call for up to 4 of your current roles in one location, built from 24 months of job postings, projected talent supply, Draup's digitisation label and base pay, with what to do about each role's backfills next year.
- [Contract or full-time for this role?](../../prompts/09-workforce-planning/contract-or-fulltime.md): A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Which roles to move offshore first](../../prompts/04-location-strategy/transition-waves.md): A wave plan for up to 6 roles you plan to move to a new centre: how much more (or less) often your industry already hires each role in the destination country than its overall norm, whether the city's pool can take your hires, the base-pay saving per head, and Wave 1, 2, 3 or Hold for each.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `get_talent_size_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `talent_demand_visualize_job_post_ym`, `talent_demand_visualize_work_type`

Status: **tested live**. Prompt id: `planning-vet-headcount-request`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
