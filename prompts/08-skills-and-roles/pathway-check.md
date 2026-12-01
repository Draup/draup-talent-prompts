[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Quarterly check on our reskilling pathways

> **A quarterly health check on up to three reskilling pathways in one place: the pay step-up, how hard the destination role is to hire and whether its demand is holding against the whole market, with a Keep investing, Hold steady or Rethink verdict for each and a retention flag where graduates will be in demand.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every quarter before the L&D or reskilling steering committee, or when a cohort is about to start and you want to confirm the destination role still makes sense. Use "Reskilling path between two roles" to design one pathway's skills bridge, "Map our shift to future roles" for the annual portfolio decision, and "Keep the people we reskill" for a cohort's retention risk. | L&D & Skills, HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Pay & rewards, Hiring difficulty, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Pathways]` | Network Operations Engineer → Site Reliability Engineer (SRE); Telecom Field Technician → Network Engineer |
| `[Location]` | India |
| `[Last quarter's table]` | Optional: paste last quarter's Pathway health table |
| `[Context]` | Optional: 40 people in the SRE cohort |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reskilling-programme analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Pathways: [up to 3 "from role → to role" pairs, at most 5 distinct roles, e.g. Network Operations Engineer → Site Reliability Engineer (SRE); Telecom Field Technician → Network Engineer]
- Location: [one country or city where the people sit, e.g. India]
- Last quarter's table (optional): [paste it]
- Context (optional): [e.g. "40 people in the SRE cohort"]

STEPS
1. Resolve every role (brackets included) and the location; say which names were used. If a title isn't a Draup role, use the nearest role and say so.
2. Pay: pull base pay for all distinct roles in one request: median, 10th–90th percentile, currency, confidence, salaries. Placeholder = two or more roles with the identical median, 10th percentile equal to the 90th, or Low confidence; under 30 salaries = "indicative only". City placeholder: retry once at country level.
3. Step-up = destination median ÷ source median − 1, as a %; "unknown" (say why) if either side is a placeholder or indicative only.
4. Difficulty: pull hiring difficulty for all distinct roles (one request), 0–10 with band.
5. Demand: per role (one request each, never combined), pull monthly postings for the last 24 complete months and re-sort by month. The monthly view can't exclude job boards; keep the baseline on that basis. Momentum = last 12 months ÷ previous 12 − 1.
6. Market baseline: monthly postings in the location, no role filter, same 24 months (one request), split into the two windows. Relative momentum = role momentum − market momentum, in points.
7. Verdict per pathway, first match wins (editable defaults):
   a. Not enough data: destination under 100 postings in the last 12 months, or no difficulty score.
   b. Rethink: destination relative momentum −15 points or lower.
   c. Keep investing: destination relative momentum 0 or higher, or 10+ points better than the source's.
   d. Hold steady: the rest.
   Separately, flag "Watch retention" where step-up is 40%+ and destination difficulty 5+ (graduates will be sought). An "unknown" step-up never gets the flag; never drop a pathway.
8. If I pasted last quarter's table, flag verdict changes and moves of 5+ points.

OUTPUT
- Bottom line: 2 sentences: which pathways still make sense, which need a rethink, and what it means for next cohorts.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Pathway health": Pathway | Pay step-up | Destination difficulty (band) | Destination vs source relative momentum | Verdict (+ retention flag). One row per pathway, Rethink first.
- "Role signals": Role | Median base pay (salaries, confidence) | Difficulty | Postings, last 12 months | Momentum vs market.
- What changed since last quarter (if pasted): one line per change.
- Gaps: no data on your cohorts, internal moves or retention; postings show external demand, not internal openings. Check placement rate and graduate leavers. Save this table each quarter.
- Detail: monthly postings per role, the market baseline and both windows.

RULES
- A whole-market fall is not a pathway problem: always judge momentum against the market baseline.
- Difficulty scores within 0.3 are a tie.
- Higher destination difficulty raises value and retention risk: say both.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 complete months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Check my reskilling pathways [Pathways] in [Location]: pay step-up, destination hiring difficulty, postings momentum of each role against the whole market, and a Keep investing / Hold steady / Rethink verdict per pathway, plus a retention flag.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For any pathway flagged Watch retention, run "Keep the people we reskill" with our cohort size.
```

```text
For the pathway marked Rethink, run "Destination roles for an exposed role" for its source role to find a better destination.
```

```text
Run "Rising and fading skills for a role" for each destination role so the curriculum keeps up.
```

```text
Turn the Pathway health table into one slide for the steering committee.
```

## Tips for better results

- Use the country rather than a city unless the city has plenty of postings for every role; pay for hybrid telecom roles is often thin at city level.
- Keep the same pathways and location every quarter and paste the last table in: the change is usually more useful than the level.
- A destination cooling with the whole market rarely justifies cancelling a cohort; a destination cooling faster than the market often does.

## Related prompts

- [Reskilling path between two roles](../../prompts/08-skills-and-roles/reskilling-path.md): The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- [Keep the people we reskill](../../prompts/08-skills-and-roles/reskilled-retention.md): A retention-pressure call for a cohort you are reskilling into a better-paid role: the pay step-up, how hard the role is to hire, which local employers post for it and whether they already recruit from you, with three levers to keep your graduates.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Is demand rising or falling?](../../prompts/06-hiring-demand/trend.md): A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
