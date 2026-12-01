[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Market problem or our process?

> **A clear verdict on whether a slow req is held back by the market (difficulty, pool, demand, pay) or by your own hiring process, with the one funnel stage to fix and the number behind it.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A req is slow and you have your own funnel numbers (applicants, screens, interviews, offers, declines, days per stage). Use "Why is this role hard to hire?" when you have no funnel data and want the market drivers, "Rescue a req that won't fill" once you know the market is the problem and need levers sized, "Triage my stalled reqs" for several reqs at once, and "Quarterly TA review with market context" to read a whole quarter's results for several roles against the market. | Talent Acquisition Leader, Recruiter & Sourcer | Everyone | 2–4 min | Hiring difficulty, Talent supply, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Place]` | Toronto |
| `[Days open]` | 70 |
| `[Funnel]` | 140 applicants, 22 screened, 9 manager interviews, 3 final rounds, 2 offers, 0 accepted |
| `[Days per stage]` | Optional: screen 6, manager review 19, final 12 |
| `[Decline reasons]` | Optional: both on pay |
| `[Budget]` | Optional: CAD 120,000 base |
| `[My usual rates]` | Optional: screen to interview 35% |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-operations analyst. Use Draup for Talent for every market fact; the funnel is mine.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Place: [one city or country, e.g. Toronto]
- Days open: [e.g. 70]
- Funnel: [count per stage, e.g. 140 applicants, 22 screened, 9 manager interviews, 3 final rounds, 2 offers, 0 accepted]
- Days per stage (optional): [e.g. screen 6, manager review 19, final 12]
- Decline reasons (optional): [e.g. "both on pay"]
- Budget (optional): [maximum annual base, e.g. CAD 120,000]
- My usual rates (optional): [past stage conversions]

STEPS
1. Resolve the role and place; say which names were used.
2. Pull Draup's hiring-difficulty score (0–10) with band and top 2 drivers.
3. Pull the talent pool: size, 95% range, growth/yr (projected).
4. Pull postings, last 12 months and the 12 before; growth.
5. Pull median base pay, 10th–90th percentile, salary count, confidence.
6. Market signals (editable defaults), each true, false or unknown: score 5+; pool under 500 or masked; postings up 10%+; budget under the median (at or under the 10th percentile counts twice).
7. Funnel: each conversion against my rates, else editable defaults: applicant to screen 15%, screen to interview 40%, interview to final 40%, final to offer 50%, offer accepted 70%. Flag "Below rate", and "Slow" over 10 days (editable default).
8. Verdict, first match wins:
   - 3+ signals = "Mostly market".
   - A decline reason matching a true signal, or 2 signals with a flagged stage = "Both".
   - 2 signals = "Mostly market".
   - 0–1 signals with a flagged stage = "Mostly process".
   - Otherwise = "Neither stands out": re-check in 30 days.
9. Stage to fix: furthest below its rate; if none, the slowest flagged stage.

OUTPUT (phone-first)
- Bottom line: 2 sentences: market or process; the biggest cause.
- Recommended next step: who, what, by when, with the number behind it.
- Table "Market check": Signal | Draup figure (with window) | Result.
- Table "Your funnel": Stage | Count | Conversion | Rate used | Flag.
- "What this means": up to 3 bullets; a market cause names its lever (pay, place, role, must-haves).
- Gaps: no applicant, interview or offer data in Draup.
- Detail: drivers, posting windows, pay range.

RULES
- Defaults are starting points, never market benchmarks; with my rates given, use only those.
- Under 10 at a stage: "small sample", never flagged on rate alone.
- Unknown signals never count as true; say how many. No score = "No Draup score".
- Pay on under 30 salaries, Low confidence or a 10th percentile equal to the 90th: pay signal unknown.
- Pay declines with budget at or above the median point to the offer made, not the budget.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check the role and place came back in each answer: a missing row means no match or no data, not zero; say which, retry once with the nearest spelling or role, else "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
My [Role] req in [Place] has been open [Days open] days. Funnel: [Funnel]; days per stage [Days per stage]; budget [Budget]. Check Draup's market signals against my funnel and tell me: market, process or both, and which stage to fix.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft a short note to the hiring manager with the slow stage, the number and the fix we agreed. Keep it neutral.
```

```text
If the market is the cause, size the levers: run the rescue check with my must-haves [Must-haves] and lowest experience [Years].
```

```text
Re-run the market check for [Second city] to see whether moving the req would change the verdict.
```

```text
Turn the funnel table into a weekly tracker I can update for this req.
```

## Tips for better results

- Use your own past conversion rates where you have them: the defaults are only a starting point and vary a lot by role and level.
- Days per stage often tell more than conversion rates on a small req; a long manager review is one of the most common fixable delays.
- If offers are declined on pay while your budget sits above the market median, look at the offers actually made before asking for more budget.
- Run it again after 30 days: a verdict that moves from market to process usually means a lever has worked.

## Related prompts

- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- [Rescue a req that won't fill](../../prompts/02-hiring-difficulty/rescue-req.md): Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.
- [Adjacent titles to widen the search](../../prompts/07-recruiting-and-sourcing/adjacent-titles.md): The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.

*Tested live with Draup for Talent.*

---

[Back to Hiring difficulty](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
