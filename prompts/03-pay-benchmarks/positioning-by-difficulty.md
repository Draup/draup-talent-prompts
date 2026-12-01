[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Set pay positioning by hiring difficulty

> **For up to 8 roles in one place, a lead, match or lag recommendation per role from Draup's hiring difficulty, the target pay point it implies, the uplift versus the market median, and which premium to drop first if budget is tight.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Setting pay policy for a site or job family, or deciding where paying above market is worth it. Use "Recommend an offer range for a req" for one candidate, and "Which of these roles pays more" to compare pay without a policy view. | Total Rewards & Compensation, Talent Acquisition Leader, Workforce Planner & People Analytics | Everyone | 2–4 min | Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Analyst, Data Engineer, Supply Chain Analyst, Demand Planner, Merchandise Planner, Category Manager |
| `[Place]` | Chicago |
| `[Pay policy]` | Optional: Lead = estimated 75th percentile, Match = median, Lag = 5% below median |
| `[Critical roles]` | Optional: Data Engineer |
| `[Context]` | Optional: budget allows premium pay for at most two roles |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my total-rewards strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 8 roles, e.g. Data Analyst, Data Engineer, Demand Planner, Category Manager]
- Place: [one city or country, e.g. Chicago]
- Pay policy (optional): [default: Lead = estimated 75th percentile, Match = median, Lag = 5% below median]
- Critical roles (optional): [roles the business can't leave open, e.g. Data Engineer]
- Context (optional): [e.g. "budget allows premium pay for at most two roles"]

STEPS
1. Resolve every role and Place to Draup's exact names; say which were used.
2. One lookup for all Roles in Place: median, 10th and 90th percentiles, confidence, salaries and exchange rate.
3. One lookup for all Roles in Place: hiring difficulty score, band and two strongest drivers.
4. Position (in this order, first match wins; editable defaults): no difficulty score, or placeholder pay, or under 30 salaries = "decide internally"; High or Very High = "Lead"; Moderate = "Match" ("Lead" if Critical); Low = "Lag" ("Match" if Critical).
5. A score within 0.3 of a band cut-off (3, 5, 7) is "borderline": name the position it would take on the other side.
6. Target from Pay policy; estimated 75th ≈ median + 0.53 × (90th − median), never above the 90th. Uplift vs median in % and per head.
7. If a role's 90th is under 1.3 times its median (editable default), say Lead buys little above Match.
8. Rank Lead roles by score; the lowest is the first premium to drop. If Lead roles tie, drop first the non-Critical one with the smallest uplift.

OUTPUT
- Bottom line: 2 sentences: which roles to lead, match or lag, and the premium per head.
- Recommended next step: one action with an owner and a date (e.g. "reward lead takes Lead roles to pay committee on the 15th"), and the score behind it.
- "Positioning" table: Role | Difficulty (0–10, band) | Position | Target (local) | vs median (%). Lead first.
- "Why" table: Role | Top drivers | Salaries | Note (borderline, tie, narrow spread).
- Budget view: 2 bullets: Lead uplift per head, and the first premium to drop.
- Gaps: no time-to-fill or acceptance data; check your vacancy ages and decline reasons.
- Detail: medians and 10th–90th, confidence, exchange rate.

RULES
- Label estimated percentiles "estimated", never as Draup figures.
- If every role sits in one band, say difficulty doesn't separate them; lean on spread and Critical roles.
- One place per answer.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Scores within 0.3 points are a tie: say "no meaningful difference" rather than ranking them.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Place], recommend lead, match or lag pay per role from Draup's hiring difficulty and pay spread, with the target pay point, uplift vs median and the first premium to drop. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same positioning for [Second place] and show where a role changes position.
```

```text
For the Lead roles, run "Recommend an offer range for a req" at [6] years of experience.
```

```text
Re-run with Data Engineer and [Role] as Critical roles and show the extra cost.
```

```text
Turn this into a one-paragraph pay-policy statement for the hiring managers.
```

## Tips for better results

- Name only the roles that truly can't stay open as critical; if everything is critical, nothing is.
- A narrow spread between median and 90th percentile means leading the market buys little; a sign-on or faster process may do more.
- Re-check positioning each pay cycle: difficulty moves as demand shifts.

## Related prompts

- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- [Which of these roles pays more](../../prompts/03-pay-benchmarks/compare-roles.md): Up to 10 roles ranked by median base pay in one city or country, with ranges, confidence, salaries behind each and the gap to a reference role, ready for levelling, internal moves or reskilling pay jumps.
- [Compare hiring difficulty across cities](../../prompts/02-hiring-difficulty/compare-places.md): One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
