[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Recruiter capacity for our hiring plan

> **The number of recruiters your hiring plan needs each quarter, with every plan line weighted by Draup's hiring difficulty, pool pressure and competing employers, the gap against your team today, and where to add sourcing or agency support.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At annual or quarterly planning once the hiring plan is set, or when TA leadership has to justify more recruiters or contract support. Use "Stress-test our hiring plan" first to check whether each line is achievable at all, and "When to time our hiring waves" to shift hires into quieter months and flatten the peak. | Talent Acquisition Leader, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Hiring difficulty, Talent supply, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Hiring plan]` | Registered Nurse, Phoenix, 10/10/10/10; Pharmacy Technician, Tucson, 12/6/6/0; Data Analyst, Phoenix, 2/2/2/2 |
| `[Recruiters today]` | Optional: Phoenix: 3 at 80%; Tucson: 1 at 50% |
| `[Hires per recruiter per quarter]` | Low 18, Moderate 12, High 8, Very High 5 (editable defaults) |
| `[Line overrides]` | Optional: Pharmacy Technician: 15 per quarter |
| `[Context]` | Optional: plan starts in January; one sourcer shared with another region |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-capacity planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring plan: [up to 6 lines in up to 2 locations: role, location, hires per quarter, e.g. "Registered Nurse, Phoenix, 10/10/10/10; Pharmacy Technician, Tucson, 12/6/6/0"]
- Recruiters today (optional): [per location, e.g. "Phoenix: 3 at 80%; Tucson: 1 at 50%"]
- Hires per recruiter per quarter: [Low 18, Moderate 12, High 8, Very High 5 by difficulty band (editable defaults)]
- Line overrides (optional): [e.g. "Pharmacy Technician: 15"]
- Context (optional): [e.g. "one shared sourcer"]

STEPS
1. Resolve every role and location (nearest specific role if needed). Spread a total evenly by quarter. Over 6 lines: take the 6 largest.
2. Per location, one lookup for all its roles: hiring difficulty with drivers; then one for talent size.
3. For up to 4 lines (High or Very High difficulty or pool pressure first, then the largest), the top 15 employers posting for the role in the location, last 12 months; others: competition "not checked". Drop job boards, merge duplicates and same-group units (firms since split apart stay separate); tag the rest in-house, IT-services or staffing (flag untagged names that look like agencies). Competing postings = in-house plus IT-services postings among the 15; staffing share = staffing postings ÷ all postings left.
4. Adjusted throughput = band default (or my override), then (editable defaults):
   - Heavy competition, competing postings at 20%+ of talent size: ×0.8.
   - Pool pressure, the line's yearly hires above 2% of talent size: ×0.8.
   - No difficulty score: use the High default, marked "assumed". No size or postings: skip that factor, marked "not checked".
5. Load per line per quarter = hires ÷ adjusted throughput. Sum per location per quarter, rounding up to the nearest 0.5 FTE. Available = that location's recruiters × share of time; gap = load − available. A surplus in one location never covers another's gap.
6. Support route per line, first match wins:
   a. Very High difficulty and talent size under 50× yearly hires → search or agency partner.
   b. Staffing share 15%+ on 30+ postings left → agency bench (the market already uses agencies here).
   c. High difficulty, heavy competition or pool pressure → add sourcing support.
   d. Otherwise → recruiter only.

OUTPUT
- Bottom line: 2 sentences: recruiters needed per location in the peak quarter vs today; the lines driving it.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Load by quarter": Location | Quarter | Hires | Recruiters needed (FTE) | Gap (vs available).
- "Lines driving the load": Role (location) | Difficulty (0–10, band) | Adjusted hires per recruiter | Peak-quarter FTE | Support route. Highest load first.
- Gaps: your hires per recruiter and time-to-fill (not in Draup).
- Detail: Line | Talent size (95% range) | Growth/yr (projected) | Competing postings (% of size) | Staffing share | Top 3 in-house employers.

RULES
- Throughput figures are assumptions, not Draup data: label each "(editable default)" or "(your figure)".
- Competing postings cover the top 15 employers only: a floor, not the whole market.
- No in-house employer left after filtering = "competition not checked", never "none".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country, labelled "country"), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings: also leave out aggregators; count consulting firms with IT-services firms.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How many recruiters does [Hiring plan] need each quarter? Weight each line by hiring difficulty, pool pressure and competing employers, compare with [Recruiters today], and say where to add sourcing or agency support.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run it with our own hires per recruiter from last year by role family: [paste figures].
```

```text
For the agency-bench lines, list the staffing firms posting most for each role in [Location] over the last 12 months.
```

```text
Move [Role]'s hires one quarter later and show how the peak-quarter gap changes.
```

```text
Turn this into a one-page request for contract recruiters: the quarterly gap, the three lines behind it and the cost of waiting.
```

## Tips for better results

- Your own hires per recruiter from last year usually beat any default; paste them by role family and the plan becomes far easier to defend.
- High-volume frontline roles often run at two to three times the professional defaults; set a line override rather than changing the band defaults for everyone.
- A one-quarter peak is often cheaper to cover with contract recruiters or a short RPO burst than with a permanent hire.

## Related prompts

- [Stress-test our hiring plan](../../prompts/09-workforce-planning/plan-stress-test.md): A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- [When to time our hiring waves](../../prompts/09-workforce-planning/hiring-wave-timing.md): A quarter-by-quarter phasing of your hiring plan for one role in one location, based on 24 months of job postings (busy and quiet quarters that repeat in both years) and when up to 3 named peers post most.
- [Agency or direct for this role?](../../prompts/16-contingent-and-vendors/agency-or-direct.md): A Direct, Agency or Retained call for up to 3 open reqs in one place, each backed by Draup's 0–10 difficulty score, talent pool, the share of postings placed by staffing firms and market base pay, with the fee cost at your own fee rate.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
