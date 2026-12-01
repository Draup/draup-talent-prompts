[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Critical-role risk register

> **A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| For annual workforce planning, a board or audit question on talent risk, or a succession review. Use "Build, buy or borrow a capability" to decide how to source one role this register flags, "External bench for a succession plan" when the question is whether the outside market could cover a leader's successor, and "Enterprise talent risk register" for a board-level view across the company. | Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Hiring difficulty, Talent supply, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Critical roles]` | Cloud Architect, Data Scientist, Actuarial Analyst |
| `[Location]` | London |
| `[Talent competitors]` | Optional: Amazon Web Services, Contoso Services |
| `[Internal data]` | Optional: Cloud Architect: 6 in role, 18% attrition; Data Scientist: 22 in role, 9% attrition |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Critical roles: [up to 6, e.g. Cloud Architect, Data Scientist, Actuarial Analyst]
- Location: [one city or country, e.g. London]
- Talent competitors (optional): [e.g. Amazon Web Services, Contoso Services — skip if you ran the start-here prompt]
- Internal data (optional): [incumbents and attrition per role, e.g. "Cloud Architect: 6 in role, 18% attrition"]

STEPS
1. Resolve every role (closest specific role if needed; say so) and the location. Match my talent competitors by name in step 3's lists (no lookup).
2. One lookup per measure for all roles: difficulty with drivers, talent size, base pay.
3. For the 4 roles with the highest difficulty (missing scores and ties: smallest pool first), pull the top 15 employers posting for each in the location, last 12 months; drop job boards, merge duplicates and same-group units, mark my talent competitors, staffing and IT-services or consulting firms, flag out-of-place employers "check postings" (the role may be defined differently here), and read the first 8 left.
4. Score each role (editable defaults):
   - Scarcity: difficulty Low 0, Moderate 1, High 2, Very High 3.
   - Pool depth: talent size under 500 = 2, 500–1,500 = 1, over 1,500 = 0 (city cut-offs; for a country, use 10×). A pool that comes back without a Draup profile count, or with a 95% range wider than ±15% of the size, has little profile support: score it at least 1 and say so.
   - Supply momentum: projected growth per year under 3% (including negative) = 2, 3–5% = 1, over 5% = 0.
   - Rival pull, within the 8: 2+ of my talent competitors with 3+ postings each, or 3+ in-house employers with 10+ postings = 2; one such competitor or 1–2 such employers = 1; none = 0; not pulled or no in-house employer left = "not checked", never 0.
   - Internal exposure (only if I gave data): 3 or fewer incumbents = 1; attrition above 15% = 1.
   Total: Red 6+, Amber 3–5, Green 0–2. Show an incomplete total as a range (adding its missing measures' maximum, e.g. "4–6"): rank by the top, colour by the bottom, marked "at least"; with pool depth 2 it is at least Amber.
5. One mitigation per Red or Amber role: build (reskill), buy (recruit from step 3's employers), borrow (contract), retain (pay at or above median) or relocate.

OUTPUT
- Bottom line: 2 sentences: count of Red roles; the biggest risk.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Risk register": Role | Difficulty (0–10, band) | Talent size | Growth/yr (projected) | Market score | Total (R/A/G). Highest risk first.
- "Mitigations": Role | Action | Why (one number).
- Gaps: succession cover, retirement eligibility, time-to-fill.
- Detail: Role | Score by measure | Median base pay (10th–90th percentile, confidence, salaries) | Top 3 posting employers (last 12 months).

RULES
- Rank and rate on the market score (first four measures) unless internal data covers every role.
- Never treat a missing figure as low risk: score that measure "Not in Draup" and mark the total "incomplete".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country, labelled "country"), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low confidence or a 10th percentile equal to the 90th means placeholder pay: say so; never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Risk register for [Critical roles] in [Location]: hiring difficulty, pool size, projected supply growth, pay and rival posting employers (flag [Talent competitors]); add [Internal data]; score Red/Amber/Green with one mitigation per role.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the highest-risk role, run "Build, buy or borrow a capability" with our current bench as context.
```

```text
Check the same roles in [Second location] and show which ones are easier there.
```

```text
Which employers are hiring my Red roles fastest, and what base pay do they face in this location?
```

```text
Turn the register into a board-ready slide: one table, three mitigations, one ask.
```

## Tips for better results

- Paste incumbents and attrition per role: market data shows how hard a role is to replace, your data shows how exposed you are.
- Name your real talent competitors; the rival-pull score is far more useful when it tracks the employers you actually lose people to.
- Give internal data for every role, or none, so the totals compare like with like.
- Re-run it every quarter with the same roles; a role moving from Amber to Red is often the earliest warning you'll get.

## Related prompts

- [Build, buy or borrow a capability](../../prompts/09-workforce-planning/build-buy-borrow.md): A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- [Industry shifts that change our plan](../../prompts/09-workforce-planning/industry-shifts.md): The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.
- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- [Hardest roles to hire in my industry](../../prompts/14-industry-outlook/hard-roles.md): Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
