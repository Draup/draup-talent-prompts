[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Junior vs senior demand for my roles

> **For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Setting graduate or apprentice intake, deciding whether to open junior roles, or explaining to leaders why junior candidates struggle. Use "Who is hiring entry-level talent" for one role's entry-level employers and titles, "How much experience postings ask for" to test one hiring manager's ask, and "Hire junior and train, or experienced?" for a build-or-buy call with pool size and pay. | Talent Acquisition Leader, Workforce Planner & People Analytics, DEI & Early Careers | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Software Development Engineer, Data Analyst, DevOps Engineer, Cloud Engineer |
| `[Market]` | Bengaluru |
| `[Context]` | Optional: we are setting our 2027 graduate intake |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my early-careers and workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4, e.g. Software Development Engineer, Data Analyst, DevOps Engineer, Cloud Engineer]
- Market: [one city, metro or country, e.g. Bengaluru]
- Context (optional): [e.g. "setting our 2027 graduate intake"]

STEPS
1. Resolve each role and [Market] to Draup's exact names (a metro such as "Bengaluru Area, India", or a full country name), using the nearest role where a title isn't a Draup role. Say which names you used. First pass: 4 roles (9–13 lookups).
2. Per role: the distribution of minimum years of experience required in postings for the 12 most recent complete months and for the 12 before (two lookups). Ignore values above 20 years as parsing noise. The base is postings stating a minimum.
3. Per role and window: junior share (0–2 years), mid share (3–4), senior share (5+) and Draup's median. Then junior postings' own growth % next to the growth of all postings stating a minimum.
4. Signal per role, first match wins (editable defaults): Thin = under 300 postings stating a minimum in either window; Junior squeeze = junior share down 2+ points; Junior opening = junior share up 2+ points; Senior shift = senior share up 3+ points; Stable = the rest.
5. Market read: if 3 or more roles share a signal, call it market-wide; otherwise name the role that differs most.

OUTPUT
- Bottom line: 2 sentences: whether junior demand for my roles is shrinking or holding, and what that means for our graduate intake.
- Recommended next step: one action (who, by when) and the figure behind it.
- "Junior and senior shares": Role | Open to 0–2 yrs, last 12 vs prior 12 (points) | Asking 5+ yrs, last 12 vs prior 12 (points) | Median years | Signal.
- "Junior volume": one line per role: junior postings, last 12 months, growth vs prior 12, against all postings stating a minimum.
- Gaps: years required is what employers write, not what hires have; many postings state no minimum. Check your own graduate conversion and junior hires.
- Detail: Years | Postings per role and window, in year order.

RULES
- Report shares in percentage points, never as % changes of a share.
- Shares are of postings stating a minimum; say so under the table.
- Never compare these shares with talent-pool figures.
- Missing window: signal "unknown"; never drop the role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings stating a minimum, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] (up to 4) in [Market]: share of postings open to 0–2 years and asking 5+ years, last 12 months vs prior 12, junior postings' growth, median years asked and a signal per role.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the role with a junior squeeze, run "Who is hiring entry-level talent" and tell me who still hires juniors.
```

```text
Show the same shares for two more markets for our biggest role.
```

```text
Add Draup's modelled pay for 0–2 years for each role.
```

```text
Draft a 120-word note for our early-careers budget meeting using only these figures.
```

```text
Show which job titles the 0–2-year postings use for the top role.
```

## Tips for better results

- A falling junior share with steady junior volume usually means senior hiring grew, not that junior roles vanished; read both lines together.
- Engineering junior shares are often low in postings because graduate schemes recruit outside job boards; treat the share as a trend signal, not a size.
- Run the same roles every six months; a Junior squeeze two runs in a row is a stronger case for changing intake than one.

## Related prompts

- [How much experience postings ask for](../../prompts/06-hiring-demand/experience-bar.md): The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.
- [Compare demand across several roles](../../prompts/06-hiring-demand/compare-roles.md): Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.
- [Who is hiring entry-level talent](../../prompts/12-campus-and-early-careers/entry-level-demand.md): How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
