[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Outreach volume for one req

> **How many people to contact each week to reach a slate of a given size by your date, built from the measured reach of your search, the share of that pool likely to move and your own response and conversion rates, with a warning when the plan would exhaust the market.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| After you have a search string and before you commit to a slate date with the hiring manager. Use "Build a Boolean search string" first if you don't yet have a string and its reach, and "How movable is this talent pool" when you want tenure by target employer rather than a weekly contact plan. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Everyone | 2–4 min | Talent pool profiles, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Machine Learning Engineer |
| `[City]` | Toronto |
| `[Titles to search]` | machine learning engineer, ml engineer |
| `[Slate size and date]` | 5 qualified candidates by 15 January |
| `[My rates]` | Optional: 25% reply, 30% of replies pass screen |
| `[Must-have skills]` | Optional: PyTorch, Kubernetes |
| `[Already contacted]` | Optional: 60 people in the last month |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting operations analyst. Use Draup for Talent for every fact; my own rates are inputs, not Draup data.

INPUTS (edit these)
- Role: [the job, e.g. Machine Learning Engineer]
- City: [metro area, e.g. Toronto]
- Titles to search: [as written on profiles, e.g. machine learning engineer, ml engineer; or paste your Balanced string's reach]
- Must-have skills (optional): [e.g. PyTorch, Kubernetes]
- Slate size and date: [e.g. 5 qualified candidates by 15 January]
- My rates (optional): [reply rate and screen-pass rate; defaults 20% reply and 30% of replies pass screen, editable]
- Already contacted (optional): [e.g. 60 people in the last month]

STEPS
1. Resolve Role and City to Draup's exact names and say which were used. Read today's date and count whole weeks to the slate date.
2. Reach: one total of Draup profiles in the City matching the titles (and, if given, any of the must-have skills); totals only, no gender split. If I pasted a reach figure from "Build a Boolean search string", use it and say so.
3. Movable share: years at current employer for the same people, one distribution with its median. Under 1 year is usually harder to move (editable default): Movable pool = reach × share with 1+ years. Report the share under 1 year.
4. Market pressure: Draup's hiring-difficulty score for the Role in the City, band and strongest driver. High or Very High? Cut the reply rate by a quarter (editable default) and say so.
5. Funnel: contacts needed = slate size ÷ (reply rate × screen-pass rate). Contacts per week = contacts needed ÷ weeks left. Under 1 week left? Say the date is not realistic and give the earliest date at 50 contacts a week (editable default).
6. Market check, first match wins (editable defaults): Exhausts the market = contacts needed (plus Already contacted) above 50% of the Movable pool; Stretch = 25–50%; Workable = under 25%. Movable pool under 100 profiles? Call it thin whatever the label.

OUTPUT
- Bottom line: 2 sentences: contacts per week needed and whether the market can supply them by the date.
- Recommended next step: one action (e.g. "Recruiter sends 35 messages a week from Monday; if replies trail by week 2, widen titles") and the number behind it.
- "The plan": Measure | Value | Source. Rows: weeks left; reach (profiles); share under 1 year; movable pool; reply rate used; screen-pass rate used; contacts needed; contacts per week; market label.
- "If the numbers don't work": up to 3 levers ranked by effect (widen titles or skills, add a back-up city, move the date), each with what it changes in the plan.
- Gaps: Draup has no reply, interest or offer data; the funnel uses your rates; profile counts are a sample of the market, not everyone; track real replies weekly and rerun.
- Detail: the tenure distribution; the difficulty drivers; the arithmetic.

RULES
- Label every rate as mine or a default; never present a rate as Draup data.
- Round contacts per week up to a whole number; show the arithmetic once.
- Never compare reach with Draup's talent-size estimate; profile counts and estimates are different bases.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, title and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "Draup profiles, current"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another, except the stated movable-share step, which uses one distribution. Never infer ethnicity, nationality, age or other protected traits.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [City], size the reachable pool for [Titles to search], set aside people under 1 year in their job, apply my reply and screen rates and give weekly contacts needed for [Slate size and date].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun the plan with a back-up city added to the reach: [City 2].
```

```text
Show the plan at a 15% and a 30% reply rate side by side.
```

```text
Week 3 update: we sent [N] messages and got [N] replies. Recalculate the weekly target from today.
```

```text
Draft a 3-line update for the hiring manager on the slate date and the weekly outreach behind it.
```

## Tips for better results

- Use your own reply and screen-pass rates from the last few reqs if you have them; defaults are only a starting point.
- If the plan exhausts the market, moving the date rarely helps: widening titles or adding a city usually does more.
- Rerun weekly with real replies; the first two weeks usually tell you whether the rates hold.

## Related prompts

- [Build a Boolean search string](../../prompts/07-recruiting-and-sourcing/boolean-string.md): Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- [How movable is this talent pool](../../prompts/07-recruiting-and-sourcing/approachability.md): How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.
- [Rescue a req that won't fill](../../prompts/02-hiring-difficulty/rescue-req.md): Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
