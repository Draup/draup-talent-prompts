[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Rival hiring for my roles

> **For up to 3 named competitors and up to 3 of your roles in one market: each rival's postings per role this year vs last, a New / Ramping / Steady / Slowing / Not posting label per cell, a recent-quarter turn flag and where your company ranks among them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your monthly or quarterly read on whether named rivals are hiring for the same people you are. Use "Is a rival targeting our team?" to dig into one rival with job moves and cities, "Who is hiring this role most" for every employer posting one role, "What a company is hiring for now" for all of one rival's roles, and "Quarterly talent report on rivals" for a leadership one-pager. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rivals]` | fabrikamgoods.com, wingtiptoys.com, litwaregoods.com |
| `[Roles]` | Data Engineer, Data Analyst, Software Development Engineer |
| `[Market]` | United States of America |
| `[My company]` | Optional: Contoso Retail |
| `[Context]` | Optional: our data team keeps losing finalists to big-box retailers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive-hiring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 3 websites or names, e.g. fabrikamgoods.com, wingtiptoys.com, litwaregoods.com]
- Roles: [up to 3, e.g. Data Engineer, Data Analyst, Software Development Engineer]
- Market: [one metro or full country name, e.g. United States of America]
- My company (optional): [website or name, e.g. Contoso Retail — skip if you ran the start-here prompt]
- Context (optional): [e.g. "losing data finalists to retailers"]

STEPS
1. Resolve the roles, [Market] and each company. Find companies by website and check the name returned: if it is a suggested near match, a subsidiary or a different organisation, retry once by name, show both and ask me. Add a rival's separately listed tech or digital arm, reported inside the parent. First pass: 3 rivals × 3 roles (10–13 lookups); say what was left out.
2. Per role: postings by employer for all rivals (and my company) together, filtered to that role and market, for the 12 most recent complete months and the 12 before (two lookups per role).
3. Recent read, all my roles together: the same companies, last 3 complete months vs the same 3 a year earlier (two lookups).
4. Label each rival × role cell, first match wins (editable defaults): Not posting = 0 in the latest 12 months; Thin = under 20 in both windows (counts only); New = under 5 before and 10+ now; Ramping = up 50%+ with 20+ now; Slowing = down 30%+; Steady = the rest.
5. Recent turn: flag a rival "turning up" or "turning down" when its last-3-months change has the opposite sign to its 12-month change (all my roles) and differs by 20+ points, at 20+ postings in either quarter.
6. My company (if given): counts from the same pulls; rank per role.

OUTPUT
- Bottom line: 2 sentences: which rival competes hardest for my roles and which way it is moving, and what that means for my hiring.
- Recommended next step: one action (who, by when) and the cell behind it.
- "Rival hiring grid": rows = rivals (and us), columns = roles; each cell "postings, last 12 months · change vs prior 12 · label".
- "Recent turn": Rival | Last 3 months vs a year earlier (all my roles) | 12-month change (all my roles) | Flag.
- "Where we rank": one line per role, or "my company not given".
- Gaps: postings, not hires; staffing-firm postings don't name the client; no cities (use "Is a rival targeting our team?"). Check offer declines and exit interviews.
- Detail: counts per window per entity, with merged units.

RULES
- A % change only at 20+ postings in the previous window (editable default); otherwise show both counts.
- Gaps under 10% between rivals in a cell are a tie.
- A missing rival row means no matching postings or an unrecognised name: recheck the name once before writing 0. Rival posting in [Market] but not this role? Check one broader role (e.g. Software Development Engineer), labelled.
- Inside the grid, never sum a rival's roles into one figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Merge duplicate company names and a company's separately listed units before comparing. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company job postings carry no pay.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Rivals] (up to 3) × [Roles] (up to 3) in [Market]: postings last 12 months vs prior 12, a New/Ramping/Steady/Slowing/Not posting label per cell, a last-quarter turn flag and where [My company] ranks.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the rival that is ramping fastest, run "Is a rival targeting our team?" for our key metros.
```

```text
Add a 4th role to the grid and update the labels.
```

```text
Show the same grid for postings asking 0–2 years of experience only: who competes for our juniors?
```

```text
Draft a 100-word monthly note for our hiring managers on rival hiring for their roles, using only these figures.
```

```text
Re-run next month with the same windows and list only the cells whose label changed.
```

## Tips for better results

- Give websites rather than names; large rivals often have several Draup records, and the website lands on the right one more often.
- A rival's tech or digital arm can post under its own name; check whether Draup lists one before concluding the rival has stopped hiring.
- Keep the same roles and windows every month, so labels stay comparable and the turn flag means something.
- Small cells are common for specialist roles at one company; read Thin cells as a presence check, not a trend.

## Related prompts

- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Compare demand across several roles](../../prompts/06-hiring-demand/compare-roles.md): Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.
- [Is a rival targeting our team?](../../prompts/05-talent-competitors/targeting-our-team.md): An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict.
- [What a company is hiring for now](../../prompts/13-company-workforce/hiring-now.md): The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
