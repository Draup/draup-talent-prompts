[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Set fill-time targets by role difficulty

> **Tiered days-to-fill targets for up to 10 roles in one place, built from your own history and Draup's hiring difficulty, pool pressure and posting momentum, with the roles that are slower than the market explains flagged for a process review.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Once a year when you agree recruiting targets with service-line or business leaders, or when a hiring manager disputes a target. Use "Rank open roles by hiring difficulty" to split recruiter time across open reqs without targets, "Market problem or our process?" to diagnose one slow req with its funnel, and "Recruiter capacity for our hiring plan" to turn the same tiers into recruiter headcount. | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner | In-house HR & TA | 4–6 min | Hiring difficulty, Talent supply, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Place]` | Milwaukee, Wisconsin |
| `[Roles]` | Registered Nurse 46 days, 180 hires; Phlebotomist 38 days, 40 hires; Business Analyst 52 days, 12 hires |
| `[Planned hires next year]` | Optional: Registered Nurse 200 |
| `[Target policy]` | Optional: no target more than 15% looser than today |
| `[Context]` | Optional: corporate roles share one recruiter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-operations lead setting days-to-fill targets with hiring managers. Use Draup for Talent for every market fact; days-to-fill history is mine.

INPUTS (edit these)
- Place: [one metro or country, e.g. Milwaukee, Wisconsin]
- Roles: [up to 10, each with our median days to fill and hires, last 12 months, e.g. "Registered Nurse 46 days, 180 hires; Phlebotomist 38 days, 40 hires"]
- Planned hires next year (optional): [per role, e.g. "Registered Nurse 200"]
- Target policy (optional): [e.g. "no target more than 15% looser than today"]
- Context (optional): [e.g. "corporate roles share one recruiter"]

STEPS
1. Resolve the place and roles (search only titles you are unsure of); use the nearest Draup role for internal titles, flagged approximate. Over 10 roles: take the 10 with most hires. Retry missing roles together; stop near 12 lookups.
2. Hiring difficulty for all roles in one lookup (0–10; ×10 if given as 0–1), with band and top driver.
3. Talent pool for all roles in one lookup: size, 95% range, growth/yr (projected). Pool pressure = planned hires (else last 12 months' hires) ÷ talent size, %; say which.
4. For the 3 hardest roles only (tie for third: more hires wins): monthly postings, last 24 complete months, re-sorted by month. Momentum = last 3 months vs a year earlier.
5. Tier per role (first match wins; editable defaults):
   - Tier 1 (specialist): Very High difficulty, pool pressure 5%+, or a pool under 100 or masked.
   - Tier 2 (hard): High difficulty or pool pressure 2–4.9%.
   - Tier 3 (standard): Moderate or Low difficulty; or no score but a known pool with pressure under 2% ("score unknown").
   - Unknown: no score, no pool: keep the row, no market target.
6. Tier baseline = median of OUR days across that tier's roles (under 2 roles: our median across all roles, say so). Roles under 5 hires a year (editable default) stay out of baselines. A harder tier's baseline must exceed the easier tier's; else use the easier one's +10% (editable default) and say so.
7. Target = tier baseline; Heating (+10% or more) adds 10%, Cooling (−10% or less) takes off 10%; apply my policy; round to 5 days, never breaking my policy.
8. Flag: our days 25%+ above target = "behind the market" (fix intake, interviews or approvals first); 25%+ below = "ahead" (don't loosen).

OUTPUT
- Bottom line: 2 sentences: roles per tier, and which are slower than the market explains.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Fill-time targets": Role | Tier (difficulty, band) | Our days now | Target days | Flag. Tier 1 first.
- Table "Why this tier": Role | Talent pool (95% range) | Pool pressure | Momentum | Main driver.
- "Talking points for hiring managers": up to 3 bullets, one number each.
- Gaps: Draup has no time-to-fill, applicant or offer data; targets rest on your history.
- Detail: drivers, monthly postings, tier baselines.

RULES
- Scores within 0.3 are a tie: take the harder tier.
- A role with no days-to-fill history gets its tier baseline, marked "provisional".
- Momentum on under 50 postings in either window is "thin" and changes nothing.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. Check every role came back in each answer: a missing row means Draup didn't recognise the name or has no data, not zero; retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Monthly postings include job boards: use them for momentum only, never as demand totals.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Place], with our days to fill and hires: tier each role by hiring difficulty, pool pressure and posting momentum, set days-to-fill targets per tier from our history, and flag roles slower than the market explains.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For each role flagged "behind the market", list the three process questions to ask its hiring manager and the Draup figure that rules out the market.
```

```text
Turn these targets into a one-page agreement for service-line leaders, one row per role, with the reason for each tier in plain words.
```

```text
Rerun the targets using next year's planned hires instead of last year's, and show which roles change tier.
```

```text
Use these tiers to work out how many recruiters our hiring plan needs each quarter.
```

```text
Add our other site and show where the same role lands in a different tier.
```

## Tips for better results

- Agree the tiers before the numbers: hiring managers usually accept a longer target for a specialist role once they see the pool and the competition behind it.
- Licensing, credentialing and background checks often add days that no market data explains; track them as a separate stage so they don't hide inside days to fill.
- Rerun mid-year for roles whose momentum changed: a cooling market is a fair reason to tighten a target.

## Related prompts

- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Market problem or our process?](../../prompts/02-hiring-difficulty/market-or-process.md): A clear verdict on whether a slow req is held back by the market (difficulty, pool, demand, pay) or by your own hiring process, with the one funnel stage to fix and the number behind it.
- [Recruiter capacity for our hiring plan](../../prompts/09-workforce-planning/recruiter-capacity.md): The number of recruiters your hiring plan needs each quarter, with every plan line weighted by Draup's hiring difficulty, pool pressure and competing employers, the gap against your team today, and where to add sourcing or agency support.
- [Monthly scorecard for my critical roles](../../prompts/06-hiring-demand/critical-roles-scorecard.md): One monthly page for up to 4 critical roles in one market: posting momentum against a year ago, hiring difficulty, your pay against the median, who is hiring now and an Act now / Watch / Hold priority for each role.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
