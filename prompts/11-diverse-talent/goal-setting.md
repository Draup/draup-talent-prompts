[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Set a realistic representation goal

> **For a whole hiring plan (roles × places × hires), the number and share of women hires you can expect if hiring mirrors each market, an 80% range around it, and whether a proposed goal is within the market, a stretch or beyond it, with the sourcing effort a stretch needs.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are setting or defending a representation goal for a team's hiring plan over the next year, before it goes to leadership. Use "Is a balanced shortlist realistic here?" instead for one requisition and its slate, and "Gender mix of a talent pool" for a single market baseline. Use "Gender goal for our graduate intake" for a graduate or early-career intake: it uses the early-career pool and campus mix, which can change the verdict. | DEI & Early Careers, Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent supply, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Hiring plan]` | 20 Software Development Engineer in Toronto; 15 Software Development Engineer in Austin |
| `[Proposed goal]` | Optional: 30% of these hires are women |
| `[Context]` | Optional: engineering is 18% women today; leadership wants a 2027 goal |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce planner for diversity. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Hiring plan: [up to 4 lines of role × place × hires, e.g. "20 Software Development Engineer in Toronto; 15 in Austin"]
- Proposed goal (optional): [women's share of these hires, e.g. 30%]
- Context (optional): [e.g. "engineering is 18% women" — skip if you ran the start-here prompt]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. First pass: up to 4 lines (editable default); list any left out.
2. For each line (one role, one place per pull), get Draup's gender split: % women, men, unknown. Pull each role worldwide once; a place split identical to it means the place wasn't applied: retry once.
3. For each place, pull Draup's talent estimate for its roles to get each line's profile count.
4. Per line: p = women among known = women ÷ (women + men); expected women hires = hires × p.
5. Whole plan: expected women hires and share, and an 80% range (10th–90th percentile, one binomial per line, combined; without code, use expected ± 1.28 × √(sum of hires × p × (1 − p)) and say so).
6. If a goal is given: goal hires (rounded up), the chance of reaching them, and the sourcing multiple = goal hires ÷ expected women hires.
7. Verdict, first match wins: "Within market" if goal hires are at or below expected women hires; "Realistic stretch" if the multiple is up to 1.25; "Stretch: needs a sourcing plan" if up to 1.5; "Beyond the market" above 1.5 (editable defaults). No goal: propose the expected share to 1.25× it.

OUTPUT
- Bottom line: 2 sentences: what a market-mirroring plan delivers (women hires, share, 80% range) and whether the goal is realistic.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Plan by line": Line | Hires | Women among known % | Expected women hires | Unknown %. Plus Total.
- "Goal check": Measure | Value. Rows: goal hires; expected women hires (80% range); chance of reaching the goal; sourcing multiple; verdict.
- "Where the gap closes": 2 bullets: where extra sourcing moves the total most (hires × points short of the goal share), and the line nearest it.
- Gaps: Draup can't see applicants, offers or exits: check those rates by gender, and local law and policy on goals.
- Detail: worldwide references, profile counts, formulas.

RULES
- A line under 200 profiles or above 15% unknown (editable defaults) is directional: mark it.
- A missing split is "Not in Draup": leave its hires out of the expected share and say how many.
- Word this as a planning range for sourcing effort, never a promise, quota or selection rule.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of Draup profiles, current"; "women hires, expected"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never multiply the talent estimate by a gender share.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For my hiring plan [Hiring plan], show expected women hires if hiring mirrors each market in Draup (inferred gender), an 80% range, and whether [Proposed goal] is within the market, a stretch or beyond it.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which line is cheapest to move? For the line with the biggest gap, run "Cities with more women in a role" and "Adjacent roles with more women".
```

```text
Re-run the plan with the same hires split 60/40 between the two places and show how the expected share changes.
```

```text
Turn the goal check into a one-page note for leadership explaining the range and the sourcing plan behind the goal. Check your Draup licence before publishing Draup data externally.
```

```text
For each line, run "Is a balanced shortlist realistic here?" with a final slate of 5 so recruiters know the longlist they need.
```

## Tips for better results

- Set the goal as a range, not a point: hiring in small numbers swings a lot even when the process is fair.
- A goal well above the market usually needs new channels (other cities, adjacent roles, returners), not just more effort in the same pool.
- Track exits by gender alongside hires; representation often stalls because of attrition, not hiring.

## Related prompts

- [Is a balanced shortlist realistic here?](../../prompts/11-diverse-talent/slate-check.md): A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.
- [Gender mix of a talent pool](../../prompts/11-diverse-talent/gender-mix.md): The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale.
- [Gender balance brief for the board](../../prompts/17-executive-briefings/gender-balance-brief.md): A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
