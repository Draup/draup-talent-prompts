[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Rescue a req that won't fill

> **Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A req has been open 60+ days and you need one plan rather than five separate checks. Use "Triage my stalled reqs" to rank several stalled reqs first, and "Market problem or our process?" when the funnel, not the market, may be the cause. Use "Are my must-have skills too narrow?" or "Will lowering the experience bar help?" to go deep on a single lever, "Why is this role hard to hire?" for a driver-by-driver diagnosis without levers, and "Intake meeting brief for a new req" to set expectations before a req opens. Staffing and search firms can run it on a client's stalled req; the script then goes to the client. | Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 4–6 min | Hiring difficulty, Talent supply, Pay & rewards, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Place]` | Toronto |
| `[Experience asked]` | 7 years |
| `[Lowest experience acceptable]` | Optional: 4 years |
| `[Must-have skills]` | Python, PyTorch, Natural Language Processing |
| `[Budget]` | Optional: CAD 130,000 base |
| `[Days open]` | 75 |
| `[Can hire elsewhere?]` | Optional: yes, anywhere in Canada |
| `[Context]` | Optional: two offers declined on pay |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Scientist]
- Place: [one city, e.g. Toronto]
- Experience asked: [minimum years, e.g. 7]
- Lowest experience acceptable (optional): [e.g. 4; default 3 years less]
- Must-have skills: [2–4 skills, most important first, e.g. Python, PyTorch, Natural Language Processing]
- Budget (optional): [maximum annual base, e.g. CAD 130,000]
- Days open: [e.g. 75]
- Can hire elsewhere? (optional): [default yes]
- Context (optional): [e.g. "two offers declined on pay"]

STEPS
1. Resolve names; check each skill's meaning.
2. For the role in the place, one lookup each: the pool as written ([Experience asked]–20 years AND all must-haves); the experience lever ([Lowest]–20 years); the skills lever (last must-have dropped).
3. Pay lever: median base, 10th–90th percentile, salary count; modelled median for [Experience asked]–20 years.
4. Role lever: up to 5 same-level peers doing the same core work, from Draup's role record (no managers). With my role as baseline: scores (band, top 2 drivers) in one lookup, unfiltered pools in another.
5. Place lever (skip if I said no): Draup's top 6 metros in the country; score the 2 largest others, one per lookup; ignore the list's difficulty figure.
6. Rate each lever, first match wins, else None (editable defaults):
   - Skills, experience: Strong if the pool grows 50%+; Some at 20–49%.
   - Pay (no budget: Not assessed), in order: budget under the all-experience median = Strong; band median above the 90th percentile and budget below it = Some (flag); 10%+ under the band median = Strong; 0–10% under = Some.
   - Place, role: Strong if 1.0+ lower with half (place) or all (role) of my role's unfiltered pool; Some if 0.5+ lower with 25% or half.
7. Pick two: Strong before Some; ties go skills, experience, pay, place, role. Size two pool levers together.

OUTPUT (phone-first)
- Bottom line: 2 sentences: why it's stuck; the two levers.
- Recommended next step: who, what, by when, with the number. At 90+ days open (editable default) pull both now; else one now, one in two weeks.
- Table "Levers sized": Lever | Change tested | Effect | Rating. Rows: As written (pool; score and band), Skills, Experience, Pay, Place, Role.
- "Pull these two": the number behind each; the pool with both.
- "Hiring-manager script": 5–6 neutral lines: facts, the two asks with numbers, my commitment, a report-back date.
- Gaps: no time-to-fill, applicant or offer data in Draup; with no Strong or Some lever, check your funnel.
- Detail: drivers, peers dropped, metros, pay.

RULES
- Compare band pools only with each other. A masked pool is "fewer than 50": no percentage; lifting it to 50+ is Strong.
- Scores within 0.3 tie. No score = "No Draup score", never easy. Pools under 50 never count as a lever.
- Other metros are unfiltered: say so. Pay on under 30 salaries, Low confidence or a 10th percentile equal to the 90th can't rate Strong.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check every role, skill and place came back: a missing row means no match or no data, not zero; say which, retry once, else "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years); filters remove growth: say which applied.
- Pay is annual base pay, local currency, with USD at Draup's exchange rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Experience-band pay is a modelled median with no range of its own.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
My [Role] req in [Place] has been open [Days open] days: [Experience asked]+ years, must-haves [Must-have skills], budget [Budget]. Size each lever (skills, experience, pay, place, role), pick the two to pull, and write a hiring-manager script.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite the job ad with the must-haves we kept and the rest as nice-to-haves. Check your Draup licence before publishing Draup data externally.
```

```text
Turn the hiring-manager script into a short email I can send today.
```

```text
Run the place lever for [Second city] as a remote or second-site option.
```

```text
Which employers post most for this role here, and what experience do they ask for?
```

```text
Re-run the check with both levers pulled and tell me whether a third is still needed.
```

## Tips for better results

- List must-haves most important first: the skills lever drops the last one, so the order you give is the trade you are offering.
- Open the manager conversation with the 'as written' pool; one concrete number often moves the discussion faster than any argument.
- If no lever rates Strong, look at your own funnel (time to first interview, offer declines) before redesigning the role.
- Experience-band pay is a modelled figure: useful for budgeting a change, but check it against your own recent offers.

## Related prompts

- [Triage my stalled reqs](../../prompts/02-hiring-difficulty/triage-stalled-reqs.md): Up to four stalled reqs across up to three places, each classed as pay-blocked, spec-blocked, market-hard or likely process, ranked by how fast one change would unblock it, with an owner and a check-back date for each.
- [Market problem or our process?](../../prompts/02-hiring-difficulty/market-or-process.md): A clear verdict on whether a slow req is held back by the market (difficulty, pool, demand, pay) or by your own hiring process, with the one funnel stage to fix and the number behind it.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.
- [Outreach volume for one req](../../prompts/07-recruiting-and-sourcing/outreach-volume.md): How many people to contact each week to reach a slate of a given size by your date, built from the measured reach of your search, the share of that pool likely to move and your own response and conversion rates, with a warning when the plan would exhaust the market.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
