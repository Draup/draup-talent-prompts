[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What a company's strategy means for talent

> **One company's stated priorities (yours, a client's or a rival's) turned into workforce implications: the functions and workloads each priority needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| After a strategy announcement or earnings call, or before a planning session with a business unit; staffing and search firms can use it to anticipate a client's needs. Use "How fast are peers growing this function?" instead to benchmark one function's growth across several companies. | HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics | Everyone | 4–6 min | Business context, Company workforce, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company website]` | cohoindustrial.com |
| `[Function focus]` | Optional: ER&D |
| `[Context]` | Optional: we support the industrial software business unit |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR business partner for strategy. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company website: [a talent competitor, a client or your own company, e.g. cohoindustrial.com]
- Function focus (optional): [e.g. ER&D, IT, Human Resources; default: all functions]
- Context (optional): [e.g. "we support the industrial software business unit"]

STEPS
1. Find the company by website and check it is the company I meant; if it is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent and Draup's exact name.
2. Pull its stated priorities, up to 8, newest first (filtered to the function focus if I gave one): name, function, workloads involved, source (earnings call or news) and quarter or month. Use the priority names, functions and workloads; ignore the use cases, tech products and vendors attached to them.
3. Pull the company's job postings in the last 12 months by workload (top 10). Then pull postings for the workloads named in the priorities in one lookup; read only the rows for those workloads (other rows are co-tagged on the same postings). Trend: compare the latest 3 full months with the 3 before, ignoring the partial first and last months.
4. Pull the company's talent-flow headline for the 12 months ending about 3 months ago: hires, exits and net workforce change, to show whether it is growing or shrinking overall.
5. For each priority, decide: Backed by hiring (its workloads have 100+ postings and aren't down more than 15%), Partly, or No visible hiring yet (editable thresholds). Then label the workforce move: Grow, Hold, Retrain (when the priority promises output "without proportional headcount growth" or leans on automation), or Watch.

OUTPUT
- Bottom line: 2 sentences: the company's direction and the biggest talent implication.
- Recommended next step: one action (who, what, by when), e.g. "HRBP adds an AI-skills reskilling line to next year's plan", and the data point behind it.
- "Priority → workforce map": Priority (source, quarter) | Function / workloads | Postings, last 12 months (3-month trend) | Move. Up to 8.
- "Roles to plan for": 3–5 workloads or roles to grow, retrain or watch, each with its evidence.
- Gaps: what Draup can't show (the internal plan, budgets, internal moves); priorities are Draup's summaries of earnings calls and news.
- Detail: top 10 workloads by postings with trend; talent-flow headline with its window.

RULES
- Under 30 postings for a priority's workloads means "no visible hiring yet", not "not a priority".
- A priority with heavy hiring while the company shrinks overall signals redeployment: say so.
- If I focus on one function, still list any Human Resources priority, since it shapes how the plan will be delivered.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that the company came back in every answer; a missing row means no data there, not zero.
- Company priority labels follow the company's fiscal calendar; say so when the quarter runs ahead of the calendar year.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Company job postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Show coverage (people Draup tracks at the whole company ÷ reported headcount) and warn if it is under 30%. No percentages on fewer than 30 moves.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Read [Company website]'s stated priorities (focus: [Function focus]) and tell me what they mean for talent: workloads each needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top "Grow" workload, which roles does the company post most, and what skills do those postings ask for?
```

```text
Compare these priorities with [Peer website]'s and show where their talent bets differ.
```

```text
Draft talking points for my planning session with the [Business unit] leader based on this map.
```

```text
Turn this into a short client briefing on likely hiring needs. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Earnings-call priorities usually carry more weight than news-based ones; check the source column before acting on a priority.
- Watch for priorities that promise growth without more headcount: they usually mean reskilling and redeployment, not hiring.
- Run it on your own company before a planning cycle; it's a quick way to show leaders that the hiring plan matches the strategy.

## Related prompts

- [How fast are peers growing this function?](../../prompts/09-workforce-planning/peer-function-growth.md): A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.
- [Industry shifts that change our plan](../../prompts/09-workforce-planning/industry-shifts.md): The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.
- [What's on a company's HR agenda](../../prompts/13-company-workforce/hr-agenda.md): A company's HR priorities from earnings calls and news, tagged by theme and dated, checked against its hiring, and compared with the HR priorities typical of its industry.
- [Industry priorities and workforce impact](../../prompts/14-industry-outlook/priorities.md): What companies in an industry are focused on, filtered to HR and the functions you choose, turned into workforce implications (roles, skills, capacity) and checked against whether the industry's hiring by department actually backs them.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
