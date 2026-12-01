[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which of these roles pays more

> **Up to 10 roles ranked by median base pay in one city or country, with ranges, confidence, salaries behind each and the gap to a reference role, ready for levelling, internal moves or reskilling pay jumps.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You're levelling roles in a job architecture, pricing an internal move or reskilling path, or deciding whether a new role sits above or below an existing one. Use "Pay range for one role and city" for a single role, "Pay by years of experience" when seniority is the real question, and "Pay quote sheet for my hubs" for the same roles across up to 3 cities. | Total Rewards & Compensation, HR Business Partner, L&D & Skills, Talent Acquisition Leader | Everyone | 1–2 min | Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Human Resources Business Partner, Talent Acquisition Specialist, Talent Acquisition Manager, Payroll Analyst, Compensation & Benefits Associate |
| `[Place]` | Chicago |
| `[Reference role]` | Optional: Talent Acquisition Specialist |
| `[Context]` | Optional: we are moving 6 TA specialists into HRBP roles next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture and pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–8 roles, e.g. Talent Acquisition Specialist, Human Resources Business Partner, Payroll Analyst]
- Place: [one city or country, e.g. Chicago]
- Reference role (optional): [the role every gap is measured against; default: the first role listed, e.g. Talent Acquisition Specialist]
- Context (optional): [e.g. "we are moving 6 TA specialists into HRBP roles next quarter"]

STEPS
1. Resolve every role and Place to Draup's exact names; say which were used. If a title is not a Draup role, show the 2–3 closest, pick the best match and say so; never compare a role Draup did not return.
2. In one lookup, pull Draup's base pay for all Roles in Place: median, 10th and 90th percentiles, confidence, reported salaries, refresh date and exchange rate.
3. Gap vs Reference role = role median ÷ reference median − 1.
4. Step test (uses ranges, not just medians): a role whose median sits above the reference role's 90th percentile is "a clear step up"; below its 10th, "a clear step down"; otherwise "within normal spread". If a role's 10th and 90th equal its median, write "not usable" instead.
5. If Context describes moves between roles, price each move at median: the pay change in local currency and %, and whether it is a clear step or within spread.

OUTPUT
- Bottom line: 2 sentences: the pay order and the one gap that matters most for my decision.
- Recommended next step: one action with an owner and a date (e.g. "HRBP lead sets the move-up increase at the median gap before the reorg memo goes out"), and the number behind it.
- "Roles ranked by median base pay" table: Rank | Role | Median (local) | vs Reference (%) | Confidence. Up to 8 rows.
- "Spread and evidence" table: Role | 10th–90th percentile (local) | Salaries | Refreshed | Step vs reference.
- "Moves priced" (only if Context describes moves): one line per move.
- What it means: 3 bullets: levelling, roles that are effectively the same price, figures too thin to use.
- Gaps: Draup roles are market roles, not your grades, so map them to your job codes; no internal equity view, so check your incumbents.
- Detail: USD equivalents and exchange rate.

RULES
- Medians within 5% of each other (editable default) are "about the same": say so instead of ranking one above the other.
- Under 100 reported salaries (editable default) or LOW confidence: mark the row "thin" and keep it out of the Bottom line.
- One place per answer. For a second place, run again; never mix places in one ranking.
- Lead with the gap %: "within normal spread" can still hide a large median gap, so never call a move "no change" on the step test alone.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Roles] (up to 8) by Draup median base pay in [Place]: range, confidence, salaries behind each and the gap to [Reference role], in local currency and USD. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same comparison in [Second place] and tell me whether the pay order changes.
```

```text
For the two roles in the biggest move, run "Pay by years of experience" so I can price the move by seniority.
```

```text
Which of these roles is hardest to hire in [Place]? Show Draup's hiring difficulty for each.
```

```text
Turn the ranking into a one-paragraph levelling recommendation for the job-architecture review.
```

## Tips for better results

- Put the role people are moving from first; every gap then reads as the raise a move implies.
- Two roles within a few percent of each other are effectively the same market price, even if one ranks higher.
- Draup roles are market roles; map them to your own job codes before using the order for grading.

## Related prompts

- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Pay by years of experience](../../prompts/03-pay-benchmarks/experience-ladder.md): A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.
- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Career ladder for a job family](../../prompts/08-skills-and-roles/career-ladder.md): A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
