[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How fast are peers growing this function?

> **A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A leader asks "are we growing our AI and data team as fast as our peers?", or you need an outside benchmark for a function's growth target or a shift in workforce mix. Use "What a company's strategy means for talent" to read one company's stated priorities and hiring mix, "Talent flow for one function" to see where one function's people come from and go, and "Hiring and attrition rates vs rivals" for exit rates to set an attrition assumption. | Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership | Everyone | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company website]` | northwindhealth.com |
| `[Peers]` | tailspinbio.com, lamnapharma.com, relebio.com |
| `[Function (job family)]` | Artificial Intelligence & Data Science |
| `[Country]` | Optional: United States of America |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics benchmarker. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company website: [e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [up to 3 websites, e.g. tailspinbio.com, lamnapharma.com, relebio.com]
- Function (job family): [e.g. Artificial Intelligence & Data Science]
- Country (optional): [e.g. United States of America; default: global]

STEPS
1. Find each company by website and check it is the company I meant; if it is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent. If our company isn't in Draup, say so and benchmark the peers only.
2. Resolve the function to Draup's exact job-family names: list the job families Draup tracks at the first peer and pick the closest one, or up to three that together make up the function (e.g. Cyber Security and IT Security), and use the same set for every company; if none fits, search Draup's job-family list by keyword. Say which families were used.
3. For each company, pull the monthly talent-flow table for that job family (and country, if given) over the default window, the 12 months ending about 3 months ago. Add up hires and exits; net = hires − exits; starting workforce = the first month's tracked workforce minus that month's net; growth % = net ÷ starting workforce.
4. For each company, pull the same monthly table with no job-family filter, for the same window and country: company-wide growth % (same method), and the function's share of the tracked workforce at the start and end of the window.
5. Rank companies by function growth and compare ours with the peer median; say how many peers it rests on.

OUTPUT
- Bottom line: 2 sentences: where we rank and the gap to the peer median (percentage points).
- Recommended next step: one action (who, what, by when) and its justification.
- "Function growth benchmark": Company | Hires | Exits | Net (growth %) | Company-wide growth %. Our company first, then peers by growth.
- "Mix shift": Company | Function share of tracked workforce, start → end | Change (points).
- "What it means": 3 bullets: fact → implication → action (e.g. growing the function while shrinking overall = a deliberate shift).
- Gaps: what talent flow can't show (open roles, contractors, people Draup doesn't track); offer to check the function's job postings.
- Detail: tracked function and company workforce, start and end, per company; the full window.

RULES
- If a company's hires plus exits for the function are under 30, show the counts only, with no growth %.
- Treat a growth gap under 3 percentage points, or a share change under 0.5 points, as "in line with peers" (editable defaults).
- If one month's function hires or exits are several times a normal month, or people tracked move 10%+ in one month (likely an acquisition, spin-off or transfer), say so and show growth with and without that month.
- If a company's function base looks small for a company of its size, say so and offer to run its main subsidiaries. Without a country filter, also show what share of reported headcount Draup tracks; never set a country figure against global headcount.
- Don't report months after the window end; recent months are still filling in. If the last two months show zero or near-zero exits while hires continue, say exits are likely still being recorded and that growth may be overstated.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and the job family came back in each answer. A missing row means Draup didn't match the name or has no data there, not zero growth: say which, retry once with Draup's closest name, and if it is still missing write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people Draup tracks at the whole company ÷ reported headcount; warn if it is under 30%. No percentages on fewer than 30 moves.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Benchmark how fast [Our company website] and [Peers] grew [Function (job family)] over the latest 12 months of job moves: hires, exits, net and growth %, versus overall growth and the function's share of staff. Ahead or behind?
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which companies did the fastest-growing peer hire this function from, and where did its leavers go?
```

```text
Show the same benchmark for [Second job family] so we can compare where peers are investing.
```

```text
Repeat it for [Country] only, so the comparison matches our footprint.
```

```text
Show these peers' exit rates for this job family, as in "Hiring and attrition rates vs rivals", so we can set the attrition line in our plan.
```

```text
Turn the benchmark into a three-bullet note for the function head.
```

## Tips for better results

- Benchmark growth rates, not raw counts: a large peer will always hire more people in absolute terms.
- Use the same country filter for every company, otherwise a peer's offshore build-out can look like overall growth.
- Job-family names are Draup's own taxonomy; if your function spans two families, run both and add them up.

## Related prompts

- [What a company's strategy means for talent](../../prompts/09-workforce-planning/strategy-talent-impact.md): One company's stated priorities (yours, a client's or a rival's) turned into workforce implications: the functions and workloads each priority needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
- [Industry shifts that change our plan](../../prompts/09-workforce-planning/industry-shifts.md): The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.
- [Talent flow for one function](../../prompts/05-talent-competitors/function-flow.md): Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
