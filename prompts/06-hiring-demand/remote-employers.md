[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Remote employers competing for a role

> **The employers posting explicitly remote roles for one role across a country, this year vs last, with a New / Ramping / Steady / Slowing label each, and the explicitly remote share of all postings, so you know who competes with every local market for your candidates.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Losing candidates to remote offers, setting remote policy for a role, or (for agencies) finding clients that hire remotely. Use "Contract, part-time and remote mix" for the remote share next to work types in up to 3 markets, "Who is hiring this role most" for employers in one city, and "Remote and relocation pay zones" for pay by location. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Country]` | United States of America |
| `[My company]` | Optional: Northwind Health |
| `[Context]` | Optional: two of our last five analyst offers were declined for remote roles |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Analyst]
- Country: [full country name, e.g. United States of America]
- My company (optional): [website or name, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [e.g. "two of our last five analyst offers went to remote roles"]

STEPS
1. Resolve [Role] and [Country] to Draup's exact names (full country names such as "United States of America"; short forms can return nothing), using the nearest role where a title isn't a Draup role; resolve my company by website (reject similar-sounding companies Draup suggests; a subsidiary or other organisation: retry once by name, show both, ask me). Say which names you used. First pass: 6–8 lookups.
2. Remote share: the location-type split for the 12 most recent complete months and the 12 before. Explicitly remote ÷ all postings in each window, written "at least X%", with the change in points.
3. Remote employers: the top 30 employers posting explicitly remote roles for [Role] in [Country], both windows, job portals excluded. (Remote lists carry many boards.)
4. Clean: drop job boards, aggregators and remote-job sites still listed; merge group brands (a parent and its units) and name variants; tag in-house, IT services or consulting, or staffing. Match across windows; an employer absent before shows "below N" (the previous list's 30th count).
5. Label each cleaned employer, first match wins (editable defaults): New = below N before and now in the cleaned top 10; Ramping = up 50%+ with 20+ now; Slowing = down 30%+; Steady = the rest.
6. Pattern: the main industries in the cleaned top 15, one line.
7. My company: its remote postings, latest 12 months (one lookup), or "not posting remote".

OUTPUT
- Bottom line: 2 sentences: how much of this role's market is explicitly remote and who leads it, and what that means for our offer or remote policy.
- Recommended next step: one action (who, by when) and the figure behind it.
- "Remote share": one line: at least X% of postings explicitly remote, latest 12 months, vs Y% the year before.
- "Remote employers": Rank | Employer | Remote postings (last 12 months) | Change vs prior 12 | Label and type. Top 10, in-house first.
- "Pattern" and "Where we stand": one line each.
- Gaps: remote is a floor (many postings state no location type); no remote pay or hybrid policy. Check offer-decline reasons.
- Detail: cleaned ranks 11–20, merges and dropped boards.

RULES
- Never write "X% are remote" or quote a hybrid or on-site share.
- Remote share under 2% (editable default): say remote isn't a real factor here and show the top 5 only.
- A % change only at 20+ remote postings in the previous window; otherwise both counts. Gaps under 10% are a tie.
- Staffing firms post for unnamed clients: never name one as the competitor.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, country and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "explicitly remote postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Treat remote and hybrid shares as "at least X% explicitly remote"; don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Employers posting explicitly remote [Role] roles in [Country], last 12 months vs prior 12: cleaned top 10 with change and a New/Ramping/Steady/Slowing label, plus the explicitly remote share of postings and where [My company] stands.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same remote employer list for postings asking 5+ years of experience only.
```

```text
For the top 3 in-house remote employers, read their newest job ads with "What top employers' job ads ask for".
```

```text
Run the remote share for two related roles: is remote hiring specific to this role?
```

```text
Draft a short note for our leadership on remote competition for this role, using only these figures.
```

```text
Agencies: turn the ramping in-house remote employers into a client-lead list with their volumes.
```

## Tips for better results

- Remote lists attract job boards and remote-job sites; expect to drop several names before the real employers show.
- Large groups often post under several units (a parent and its health-plan or tech brands); merged, they can move up the list a lot.
- A falling remote share with steady remote employers usually means local hiring grew, not that remote offers disappeared.
- Remote is under-reported in postings, so the real share of roles open to remote work is usually higher than the floor shown.

## Related prompts

- [Contract, part-time and remote mix](../../prompts/06-hiring-demand/work-mix.md): How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Remote and relocation pay zones](../../prompts/03-pay-benchmarks/remote-zones.md): A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.
- [Hybrid and remote evidence for leadership](../../prompts/17-executive-briefings/flex-policy-evidence.md): An evidence page for a hybrid or remote policy decision: the explicitly remote share of job ads at you and up to 3 peers, the market floor for your key roles, and Draup's Work Design & Flexibility employee score for each company, with a read-out and three implications.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
