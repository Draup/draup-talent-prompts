[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Map our shift to future roles

> **A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a strategy shift moves work from today's roles to new ones (for example mechanical design to embedded software and functional safety) and you need a portfolio view before a reskilling budget is set. Use "Reskilling path between two roles" for the learning plan of one pair, and "Build, buy or borrow a capability" when one future role also needs a vendor option. Use "Grow, hold or reshape our roles" first if you still need to decide which current roles shrink. | Workforce Planner & People Analytics, L&D & Skills, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Roles & skills, Talent supply, Hiring difficulty, Pay & rewards, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Current roles]` | Mechanical/Machine Design Engineer, Embedded Software Engineer |
| `[Future roles]` | ADAS Engineer, Functional Safety Engineer |
| `[Location]` | Pune |
| `[Future headcount (optional)]` | ADAS Engineer 25, Functional Safety Engineer 15 |
| `[Context (optional)]` | we employ 300 mechanical design engineers and 80 embedded engineers in Pune |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce-transition planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Current roles: [up to 3 you employ, e.g. Embedded Software Engineer]
- Future roles: [up to 3, e.g. ADAS Engineer, Functional Safety Engineer]
- Location: [one city or country, e.g. Pune]
- Future headcount (optional): [e.g. "ADAS Engineer 25, Functional Safety Engineer 15"]
- Context (optional): [e.g. "300 mechanical design and 80 embedded engineers in Pune"]

STEPS
1. Resolve every role and the location; a common title may not be a Draup role: use the nearest and say so. First pass: 4 roles in all; offer the rest.
2. Skills: pull Draup's top-15 skill list for each role (never the role description's); if a role has none, or its list describes different work from the title as my industry uses it (e.g. lab-instrument calibration skills for an engine-calibration role), use the top 15 skills in its postings in the location (country if thin; last 12 months, no job boards), marked "from postings" and indicative if the top skill appears in under 10.
3. For each current → future pair, count shared skills (same name) and adjacent ones (close variants, e.g. "C++" and "Embedded C++"); two adjacent = one shared. Don't count general office tools (e.g. Microsoft Office, Excel, PowerPoint) as shared; list them separately. List the top 3 missing.
4. One lookup per measure for all roles: talent size (95% range, growth per year), base pay (median, 10th–90th percentile, confidence, salaries); difficulty with drivers for future roles.
5. Call each pair (editable defaults, first match wins): no skills for either role = "unknown" (never Hire by default); 7+ shared = Reskill; 4–6 shared and the future role hard to buy (difficulty High+ or my headcount over 5% of its pool) = Reskill with a bridge programme; 4–6 otherwise = Either (hire first, reskill second); 3 or fewer = Hire.
6. For each future role, pick the best-matched current role and split my headcount: half from a Reskill pair, a third from a bridge pair (rounded down), the rest hired (editable); never reskill more people than my Context says we employ.

OUTPUT
- Bottom line: 2 sentences: which future roles to grow from your own people and which to hire.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Transition map": Current → Future | Shared + adjacent (of 15) | Pay gap (future vs current, %) | Future pool (difficulty band) | Call. Best pair per future role first.
- "Plan by future role": Future role | Best source role | Reskill | Hire | Why.
- Gaps: your people's real skills, training capacity, willingness to move.
- Detail: skill lists; size, growth/yr (projected) and pay per role.

RULES
- A negative pay gap means the future role pays less here: flag a retention risk, not an uplift.
- A gap built on indicative or placeholder pay is "indicative" and never changes a call.
- If a current role scores Hire against every future role, suggest a nearer future role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map [Current roles] to [Future roles] in [Location]: shared skills, pay gap and the future role's pool and difficulty for each pair; call reskill or hire, and split [Future headcount] into reskill and hire.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the best Reskill pair, build the learning plan in waves, as in "Reskilling path between two roles".
```

```text
Run the same map for [Second location] and show which future roles are easier to hire there.
```

```text
Cost the plan by future role: reskilled people at their current median plus the pay gap, and hires at the future role's median. Base pay only.
```

```text
Turn the transition map into a one-page note for the CHRO with the reskill and hire numbers per future role.
```

## Tips for better results

- Shared skills from Draup's lists measure what the roles have in common in the market, not what your people know; check a sample of real profiles before you fund a programme.
- List the roles you actually employ in Context with headcounts, so the plan never reskills more people than you have.
- Newer roles often have thin skill lists; the postings fallback is usually closer to what employers want today.

## Related prompts

- [Build, buy or borrow a capability](../../prompts/09-workforce-planning/build-buy-borrow.md): A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- [Grow, hold or reshape our roles](../../prompts/09-workforce-planning/grow-hold-reshape.md): A Grow, Hold, Watch or Reshape call for up to 4 of your current roles in one location, built from 24 months of job postings, projected talent supply, Draup's digitisation label and base pay, with what to do about each role's backfills next year.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Reskilling cost case for one role](../../prompts/08-skills-and-roles/reskill-cost-case.md): A first-year cost per filled seat for reskilling versus hiring into one role, built from your training cost and time to proficiency plus Draup's pay, hiring difficulty, talent pool and posting trend, ready to take to finance.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `get_core_skill_filter_options_v3`, `talent_demand_visualize_core_skills_v3`, `get_talent_size_compare_roles_v3`, `get_base_pay_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`

Status: **tested live**. Prompt id: `planning-role-transition-map`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
