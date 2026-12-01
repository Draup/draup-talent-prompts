[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Client employer-brand diagnostic for a pitch

> **For a client or prospect you recruit for, where its employer brand trails the companies it competes with for talent, whose people it can still win, and the sourcing approach that case supports, ready for a pitch or client review.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are a staffing, RPO or search firm pitching an engagement or preparing a client review, and want a data-backed case for how to source. Use "Employer brand vs three rivals" instead for an in-house comparison of your own company, and "Rivals whose people we can win" for a sourcing target list without the pitch framing. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Employer brand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Client]` | fabrikam.com |
| `[Job family]` | Optional: Software Developers |
| `[Country]` | Optional: United Kingdom |
| `[Context]` | Optional: pitch on 12 March |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my client-insight analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [client or prospect website, e.g. fabrikam.com]
- Job family (optional): [e.g. Software Developers; blank = all]
- Country (optional): [e.g. United Kingdom]
- Context (optional): [e.g. "pitch on 12 March"]

STEPS
1. Resolve the client by website (confirm it is the parent company meant; if not, retry by name, show both, ask me) and match Job family to the client's exact Draup job-family name; say which names were used.
2. Pull the client's talent flow by company (Job family and Country if given; 12 rows), ranked by total moves both ways. Drop its parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, and keep the top 3 talent rivals.
3. Pull brand scores (index, reviews, pillars, 18 themes' scores and weights) for the client and each rival, one per request: company-level, or the Country view if all four have 300+ reviews there; say which.
4. Handicaps: Solid themes where the client trails 2+ rivals by 0.3+. Selling points: Solid themes where it beats 2+ rivals by 0.3+.
5. Label each rival, first match wins: "Directional" = under 300 reviews (label by flow only) or under 30 two-way moves (label by brand only); "Defend against" = net loss to it of 10%+ of two-way moves and the client trails it on 2+ Solid themes; "Source from" = net gain of 10%+, or the client beats it on 2+ Solid themes; else "Neutral".

OUTPUT
- Bottom line: 2 sentences: the client's biggest brand handicap, where candidates are most winnable, and what it means for our proposal.
- Recommended next step: what we take to the client meeting, by when, and the data behind it.
- "Client vs talent rivals": Company | Index (0–10) | Reviews | Moves in / out | Label. Client first, window printed.
- "Handicaps and selling points": Theme | Client | Rivals (lowest–highest) | Read. Up to 6 rows, handicaps first.
- "Proposed sourcing approach": 3 bullets: rivals to source from and the selling point; how to handle the handicap with candidates; what the client could fix or fund.
- Gaps: what Draup lacks (the client's offers, time-to-fill, team culture); ask the client about open roles, offer declines and agency mix.
- Detail: all 18 themes per company (score, weight); flow rows removed and why.

RULES
- Solid = weight 30+ and at least 0.5% of that company's total theme weight. Gaps under 0.3 points are ties. Bulk move = 100+ moves one way, under 10% back (likely an acquisition or outsourcing deal): set aside, say so. All editable defaults.
- Frame handicaps as the market's view; never disparage anyone; keep scores away from candidates.
- The client approves any wider use; check your Draup licence before sharing Draup data outside your firm.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, place and job family I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Diagnose [Client]'s employer brand against its top 3 talent-flow rivals ([Job family], [Country]): handicaps, selling points, which rivals to source from or defend against, and a 3-point sourcing approach for our pitch.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn this into three slides for the client pitch: the field, the handicaps, our approach. Check your Draup licence before publishing Draup data externally.
```

```text
Build a "Recruiter pitch card against a rival" for the client against the top Source-from rival.
```

```text
What base pay does the market show for [Role] in [City], so we can set salary expectations with the client?
```

```text
Run the same diagnostic for [second client] so we can compare where our help matters most.
```

## Tips for better results

- Open the pitch with the selling points, then the handicaps: clients often hear a balanced view as more credible.
- Filtering by the job family you would recruit usually gives sharper rivals than the company-wide flow.
- Agree with the client before quoting any of this to candidates; the brand view is theirs to approve.

## Related prompts

- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Rivals whose people we can win](../../prompts/10-employer-brand/win-rivals.md): A short, ranked list of the companies you already hire from whose employees rate them lowest on the themes you are strongest on, with the theme to pitch and the hiring evidence for each, ready to hand to sourcers.
- [Client market pack for a business review](../../prompts/17-executive-briefings/client-qbr-pack.md): A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
