[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Desks a rival agency is growing

> **For one rival staffing firm in one country, which desks (finance, technology, nursing, office and more) and which of up to 3 metros its postings are growing or shrinking in over a year, whether it is hiring its own recruiters and sales staff, and where that collides with your desks.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Quarterly desk reviews, budget season, or when a rival seems to be moving into your market. Use "Clients of a rival staffing firm" for the rival's client base, "How much hiring runs through agencies" to rank every agency in one job market, and "Which roles should our desk specialise in?" to choose your own niche. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rival firm]` | litwarestaffing.com |
| `[Country]` | Canada |
| `[Metros to check]` | Toronto, Calgary, Vancouver |
| `[Our desks]` | Optional: finance and accounting, IT contract, nursing |
| `[Our firm]` | Optional: Tailspin Talent Partners |
| `[Context]` | Optional: budget planning |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive-intelligence analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival firm: [website, e.g. litwarestaffing.com]
- Country: [one, e.g. Canada]
- Metros to check: [up to 3 in that country, e.g. Toronto, Calgary, Vancouver]
- Our desks (optional): [e.g. finance and accounting, IT contract, nursing — skip if you ran the start-here prompt]
- Our firm (optional): [e.g. Tailspin Talent Partners]
- Context (optional): [e.g. "budget planning"]

STEPS (about 14 lookups with 3 metros)
1. Find the rival by website: the operating staffing firm, not its parent group or a sister brand (if Draup holds only the group, use it and say so). If it is not the firm I meant, retry once by name, show both and ask me. Resolve the country and metros to Draup's exact names; say which names you used.
2. Windows: Recent = the latest 6 complete months; Year-ago = the same 6 months a year earlier. Print both.
3. Size: the rival's postings in Country in each window (sum the industry breakdown, unassigned included). Growth % = Recent ÷ Year-ago − 1.
4. Desk mix: the rival's top 25 posting titles in Country, each window; merge variants. Group them into desks: finance and accounting; technology; nursing and healthcare; office; industrial; other. Per desk: postings in the top 25 (a floor) and the change. A title in only one window's list is below that list's cut-off in the other, not zero; a desk whose change rests mostly on such titles is Unclear. Leave out own-staff titles (step 6).
5. Metros: for each metro, the rival's postings in each window (one lookup per metro per window). Show each metro's share of the country total and the change in share, in points.
6. Own-team build: in the Recent window, the rival's titles containing recruiting manager, talent solutions, account executive, business development, branch or division manager, or the rival's or its sister brands' names. Count only clearly internal titles; plain "recruiter" or "HR recruiter" may be client orders: list them separately as "ambiguous".
7. Verdicts, first match wins (editable defaults). Desks and metros: Too small = under 30 postings in both windows; Unclear (desks, step 4); Growing = +15% or more; Shrinking = −15% or worse; Steady = the rest. Metro "Expanding here" = Growing and growth at least 10 points above the country's growth.
8. Compare with Our desks (if given): where a Growing rival desk overlaps one of ours, flag "Head-on"; where the rival is Shrinking, flag "Opening".

OUTPUT
- Bottom line: 2 sentences: where the rival is pushing hardest (desk and metro) and what it means for our desks.
- Recommended next step: one action (who, what, by when) and the figure behind it.
- "Desk moves": Desk | Postings in top 25, Year-ago | Recent | Change | Verdict (Head-on / Opening). Sort: Growing first.
- "Metro moves": Metro | Postings Year-ago | Recent | Share of country (change, points) | Verdict.
- Own-team build: counts of clearly internal titles, plus the ambiguous count and one line of meaning.
- Gaps: postings mix client orders and the rival's own hiring; Draup has no placements, revenue or fill rates.
- Detail: both top-25 title lists with desk labels, totals, windows.

RULES
- Never name or contact individuals at the rival; functions only.
- Desk figures are top-25 floors: never call them totals or divide them by the country total.
- Check your Draup licence before using Draup figures in client-facing material.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings: growth comes from two explicit windows; leave out the partial current month; merge duplicate titles before ranking.
- Keep to about 450 words including tables, with at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For rival agency [Rival firm] in [Country], compare postings (last 6 months vs a year earlier) by desk and in [Metros to check], flag its own recruiter hiring, and mark Head-on or Opening against our [Our desks].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same review for a second rival in the same country and show both side by side.
```

```text
For the Head-on desk in the Expanding metro, run "Who is hiring this role most" so we can call those employers first.
```

```text
Run "Clients of a rival staffing firm" for this rival and mark which clients sit in its Expanding metro.
```

```text
Turn this into three talking points for our desk leads' next meeting.
```

## Tips for better results

- A staffing firm's postings are mostly client orders, so a growing desk usually means growing client demand, not just marketing.
- Hiring of recruiting managers or account executives in a metro often comes before a push for clients there.
- Compare rivals over the same windows each quarter; one quarter of change is a signal, two is a trend.
- Group brands can post under several names; check sister brands separately if the totals look small.

## Related prompts

- [Clients of a rival staffing firm](../../prompts/16-contingent-and-vendors/rival-clients.md): A displacement list built from one rival staffing or RPO firm: its client base and engagements, the companies in your industry that use it, how deep it sits at the top 4 (engagements, workloads, tier) and the opening at each.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your market, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Which roles should our desk specialise in?](../../prompts/06-hiring-demand/desk-niche.md): An Enter / Defend / Avoid call for up to 4 candidate roles in one market, scored on posting volume and growth, how much of the market already runs through agencies, hiring difficulty (fee potential) and median base pay (fee size), with the rival agencies already working each Enter role.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
