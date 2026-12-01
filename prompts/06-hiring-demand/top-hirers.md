[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Who is hiring this role most

> **A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Building a target-company list, sizing the competition for a role, or (for agencies) choosing which employers to approach; run it on the last 90 days vs the 90 before for a monthly sweep of new and ramping hirers. Use "Hiring demand snapshot for one role" for the wider picture, "Which industries hire for a skill" when you start from a skill, "What a company is hiring for now" when you start from one company, "How much hiring runs through agencies" for the agency share and the agencies behind it, and "Target companies to source from" for where the talent works now rather than who is posting; use "Rival hiring for my roles" to track named competitors across your roles. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, Staffing & RPO Firms | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Market]` | Kraków |
| `[Windows]` | Optional: last 90 days vs the 90 before |
| `[My company]` | Optional: Northwind Health |
| `[Context]` | Optional: we lose data engineers to consultancies |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Market: [one city, metro or country, e.g. Kraków]
- Windows (optional): [default: 12 complete months vs the 12 before; or 90 days vs 90, for new and ramping hirers]
- My company (optional): [website or name, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we lose data engineers to consultancies"]

STEPS
1. Resolve [Role], [Market] (a metro such as "Krakow, Poland", or a full country name) and my company (by website; reject similar-sounding companies Draup suggests; a subsidiary or other organisation: retry once by name, show both, ask me). Name what you used; print both windows.
2. Current window, job portals excluded: the top 25 employers; the top 10 whose main industry is IT Services, Professional Services or Product Engineering Services; the top 15 excluding those industries. If job boards or staffing firms lead with huge counts, recheck names and rerun once.
3. Industry breakdown, both windows: sum every row (unassigned included) for total postings and growth.
4. The previous window's top 25: match across windows, merging name variants; an absent employer shows "below N" (the 25th employer's count).
5. Clean: merge duplicates (legal entities, named sites, spellings), drop job boards still listed, mark staffing firms (if unsure, "possible staffing"). Employers with no Draup record go on a separate "untagged, check" line, never ranked first in-house. Move employers with wrong-looking industry tags to the right list and say so.
6. Label each employer, first match wins (editable defaults): New = not in the previous top 25 and now at or above its 25th count; Ramping = up 50%+ with 20+ postings now (5+ in windows of 90 days or less); Slowing = down 30%+; Steady = the rest.

OUTPUT
- Bottom line: 2 sentences: who dominates, who is new or ramping, and what it means for me (rivals, or for agencies, client leads).
- Recommended next step: one action (who, by when) and the data point behind it.
- "Companies hiring for themselves": Rank | Employer | Postings (current window) | Share of all postings | Change and label. Top 10.
- "IT services, consulting and staffing": Employer | Type | Postings (current window) | Change and label. Top 8.
- "How concentrated": total postings in both windows and growth; top-5 and top-10 in-house share; supplier share; my company's rank (or "not in the top 25").
- Gaps: no hires, open headcount or pay in postings; check your offer-decline reasons.
- Detail: the cleaned top 25 with tags, labels and merges.

RULES
- A % change only at 20+ postings in the previous window (5+ for short windows; editable default), else both counts. If the top in-house employer has under 20 postings in a short window, call the sweep thin and offer 6 months vs 6.
- Postings are not openings: gaps under 10% between neighbours are a tie.
- Staffing firms post for unnamed clients: never name one as the real competitor behind a role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this window vs the previous one, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank the employers posting most for [Role] in [Market] (default: last 12 months vs prior 12): in-house vs IT-services and staffing firms, each with postings, share, change and a New/Ramping/Steady/Slowing label; show where [My company] ranks.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Read the newest job description from the top 3 in-house employers with "What top employers' job ads ask for".
```

```text
Re-run with the last 90 days versus the 90 days before and list only the New and Ramping employers, in-house and staffing separately.
```

```text
Which of these employers also post most for this role in two other cities I'm considering?
```

```text
Show the same ranking for postings that ask for 0–2 years of experience only.
```

```text
Draft a one-paragraph note for my hiring manager on who we compete with for this role and why it matters.
```

## Tips for better results

- Give your company's website rather than its name; it is the surest way to land on the right company record.
- In markets dominated by IT-services firms, the in-house list is often the more useful target list: those teams hire for themselves and tend to keep people longer.
- Keep the same windows when you re-run, so changes and labels stay comparable from month to month.
- Agencies: ramping in-house employers that also appear next to staffing firms are often warm client leads.

## Related prompts

- [Hiring demand snapshot for one role](../../prompts/06-hiring-demand/snapshot.md): A one-page read on demand for one role in one market: postings and growth, who is hiring, the skills and experience asked for, and the contract and remote mix.
- [Which industries hire for a skill](../../prompts/06-hiring-demand/industries.md): Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.
- [What a company is hiring for now](../../prompts/13-company-workforce/hiring-now.md): The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.
- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
