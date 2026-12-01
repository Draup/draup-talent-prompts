[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How a company's job mix is shifting

> **Which job families at a company gained or lost share of its workforce over 24 months, measured against the company's own growth, with a check against what its postings say now, so you can see (for example) operations shrinking while technology and data grow.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A leader asks how AI or a strategy shift is changing a company's workforce, or before planning your own shift in job mix. Use "How fast are peers growing this function?" to compare one job family across several companies, "What's on a company's HR agenda" for what the company says it is doing, and "Map our shift to future roles" to plan your own reskill-or-hire moves. | Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership, L&D & Skills | In-house HR & TA | 4–6 min | Talent flow, Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | fabrikambank.com |
| `[Job families to include]` | Optional: AI and data, operations |
| `[Why I'm looking]` | leadership wants to know how AI is changing a peer's workforce |
| `[Context]` | Optional: we are planning our own operations-to-technology shift |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikambank.com]
- Job families to include (optional): [e.g. "AI and data", "operations"; default: 8 from Draup's list]
- Why I'm looking: [e.g. "how AI is changing a peer"]
- Context (optional): [e.g. "planning our own operations-to-technology shift"]

STEPS (about 12 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Company-wide: reported headcount, and change in people Draup tracks over the 24 months ending about 3 months ago (start, end, % change). Coverage = tracked at the end ÷ reported headcount. If people tracked fall or rise 10%+ in a single month, treat it as a likely spin-off, divestiture or acquisition: name the month, check where that month's leavers went (a one-way flow of hundreds), and measure the company and every family from the month after, saying so.
3. Job families: the first 10 families Draup lists for the company (listed by job moves in the latest year, not by size, so check each family's tracked count before calling it large), plus any I named, matched to Draup's family names; for a named theme (e.g. technology), search Draup's family names and keep the matches the company actually has. Keep up to 8.
4. Per family, same window: tracked at start and end, change and % change.
5. Mix shift = family % change minus company % change, in points. Label (first match wins; editable defaults):
   - "Small base": under 100 tracked at start; no other label.
   - "Growing share": 5 points or more above the company.
   - "Losing share": 5 points or more below the company.
   - "In line": everything else.
   Add "shrinking" if its own change is negative.
6. Postings by work area, last 12 months (top 10), monthly. Direction = last 3 vs first 3 complete months: Rising at +15% or more, Falling at -15% or less, else Flat (editable defaults).
7. Match each family to its closest work area (e.g. software developers ↔ application development) and say if postings confirm the shift: "confirmed" (growing share with Rising or Flat postings, or losing share with Falling), "slowing" (growing share, Falling postings), "reversing" (losing share, Rising postings) or "no posting match".

OUTPUT
- Bottom line: 2 sentences: families gaining and losing share, and what it means for my reason.
- Recommended next step: one action, owner, date, and the number behind it.
- "Job mix shift": Job family | Tracked start → end | Change % | vs company (points) | Label. Up to 8, sorted by points.
- "Postings check": one line per family: work area, postings (12 months), direction, verdict.
- Gaps: families come from profiles, not the company's job architecture; postings are intent, not hires. Check your HRIS for your own mix.
- Detail: company figures and coverage; families not shown; monthly work-area counts.

RULES
- Compare each family with the company's % change, not raw counts.
- Shares use tracked people for both numbers, same month; never reported headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and job family to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Label headcount as reported or people Draup tracks; use the pair only for coverage.
- Company postings cover about the last 12 months (first and last months partial) and carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How is [Company]'s job mix shifting? For 8 main job families: tracked people 24 months ago vs now, change vs company growth, a gaining or losing label, and whether postings by work area (12 months) confirm it, for [Why I'm looking].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same view for [Peer company] and show which families move the same way at both.
```

```text
For the family losing the most share, where did its leavers go? Top 10 destinations, own subsidiaries removed.
```

```text
Which job titles is [Company] posting for the family gaining the most share? Top 10, last 12 months.
```

```text
Turn this into a one-slide summary on how the company's workforce is changing. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A family can grow in headcount and still lose share if the whole company grows faster; the points column shows the real shift.
- "Slowing" is worth a closer look: the family grew over two years but the company is now posting less for that kind of work.
- Name the families you care about (for example AI and data, or operations); Draup's default family list is ranked by job moves, not size, and can hide a small but fast-growing one.

## Related prompts

- [What's on a company's HR agenda](../../prompts/13-company-workforce/hr-agenda.md): A company's HR priorities from earnings calls and news, tagged by theme and dated, checked against its hiring, and compared with the HR priorities typical of its industry.
- [Workforce moves at two peer companies](../../prompts/13-company-workforce/peer-moves.md): A side-by-side brief on two (optionally three) peer companies: net talent flow and data coverage, which functions' postings are rising or falling, the newest HR priority and reported cuts or openings, a verdict for each and what it means for you.
- [How fast are peers growing this function?](../../prompts/09-workforce-planning/peer-function-growth.md): A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
