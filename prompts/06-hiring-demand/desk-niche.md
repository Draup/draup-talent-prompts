[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Which roles should our desk specialise in?

> **An Enter / Defend / Avoid call for up to 4 candidate roles in one territory, scored on posting volume and growth, how much of the market already runs through agencies, hiring difficulty (fee potential) and median base pay (fee size), with the rival agencies already working each Enter role.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Choosing a niche for a new desk, deciding where to add recruiters, or checking whether a desk you run is still worth defending. Use "Most in-demand roles in a market" when you don't have candidate roles yet, "How much hiring runs through agencies" for agency share and rival agencies in depth, and "Who is hiring this role most" to turn the winning role into a client list. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, Hiring difficulty, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Candidate roles]` | Business Analyst, Data Engineer, Financial Analyst, Cyber Security Analyst |
| `[Territory]` | Charlotte |
| `[Roles we place now (optional)]` | Business Analyst |
| `[Our fee (optional)]` | 20% of first-year base |
| `[Context (optional)]` | Tailspin Talent Partners has two recruiters free for a new desk next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my staffing-market strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Candidate roles: [up to 4, e.g. Business Analyst, Data Engineer, Cyber Security Analyst]
- Territory: [one metro or country, e.g. Charlotte]
- Roles we place now (optional): [e.g. Business Analyst]
- Our fee (optional): [e.g. 20% of base]
- Context (optional): [e.g. "two free recruiters"]

STEPS
1. Resolve the roles and territory (a metro or a country). First pass: 4 roles. Windows: 12 complete months vs the 12 before.
2. Per role: monthly postings for those 24 months, re-sorted by date (both 12-month totals, growth %), and latest-window postings from Draup's "Recruitment & Staffing Services" sub-industry ÷ the latest-12 total = agency share. For healthcare roles, also check the top 25 posters: travel-nurse firms and job marketplaces may be tagged as software or left untagged; add clearly agency names to the agency count and say so.
3. One lookup each, all roles: hiring difficulty (band, top two drivers) and pay (median base, 10th–90th percentile, confidence, salary count). Fee = fee % × median base (estimate).
4. Score each measure +1 / 0 / −1 (editable defaults): Volume 1.25× the roles' average or more / under half; Growth +5% or more / −5% or worse; Agency share 15%+ / under 5%; Difficulty 0.5+ above / below average; Fee size: median base 10%+ above / below average. Missing = 0, shown "unknown"; 2+ unknowns rule out Enter.
5. Crowding (the 2 top-scoring Enter roles new to us): top 10 staffing firms, latest window, group brands merged, marketplaces dropped; crowded = top 3 hold 50%+ (editable default).
6. Verdict, first match wins: Not rated = under 150 latest-window postings (editable default); Avoid = score −1 or lower, or agency share under 5%; Enter = score +2 or higher, unless crowded and new to us (one we place now: "Defend and grow"); Defend = the rest (hold if ours; enter only on client request). Ties: growth, then fee. No Enter: name the top scorer as runner-up.

OUTPUT
- Bottom line: 2 sentences: the role to build the desk around, and which to avoid.
- Recommended next step: one action (owner, date) and the figure behind it.
- "Desk scorecard": Role | Postings, latest 12 months (growth) | Agency share | Difficulty (0–10, band); median base (fee) | Verdict. Sort: verdict, then score.
- "Why": the deciding measure per role; flag any Enter with falling postings.
- "Rival agencies" (Enter roles): Firm | Postings, latest 12 months | Share of agency postings. Top 5.
- Gaps: postings, not placements, fees or bill rates. Check placement history and margins.
- Detail: score grid, window totals, pay ranges, salary counts.

RULES
- Agency share is a market signal, never a revenue forecast.
- Difficulty within 0.3 points: a tie.
- Pay on under 30 salaries, Low confidence, or 10th percentile = 90th: indicative only; Fee size "unknown".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards, merge duplicate company names, and compute growth from two explicit 12-month windows.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base pay in local currency with its USD equivalent (Draup's exchange rate), 10th–90th percentile range and confidence level. Base pay only: not bonus, equity or total compensation.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Score [Candidate roles] (up to 4) in [Territory] on postings and growth, agency share, hiring difficulty and median base pay, then call each Enter, Defend or Avoid, naming the rival agencies in each Enter role.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Enter role, run "Who is hiring this role most" and list the in-house employers that also appear next to staffing firms.
```

```text
Score three more candidate roles in the same territory and merge them into one scorecard.
```

```text
Run the same four roles in a second territory: is the best niche the same in both?
```

```text
Show the agency share for the Enter role for postings asking 0–2 years versus 5+ years: which end do agencies fill?
```

```text
Draft a one-page desk proposal for our leadership using only these figures. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A role with high difficulty but almost no agency share often means employers have stopped paying fees for it, not that the market is open.
- A Defend call on a role you already place is often worth more than an Enter on a crowded one: you already have the candidates and the clients.
- Re-run the scorecard each quarter with the same roles and windows; a role sliding from Enter to Defend is an early sign to rebalance recruiters.
- For contract desks, leave the fee blank and read Fee size as a rough guide to bill-rate headroom.

## Related prompts

- [Most in-demand roles in a market](../../prompts/06-hiring-demand/hot-roles.md): What a city, country or industry is hiring for: departments ranked by postings with change on last year, the top roles inside the biggest and fastest-growing departments, and the largest employers posting there.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your territory, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- [Where to open our next recruiting office](../../prompts/04-location-strategy/agency-office.md): A ranked shortlist of up to 5 cities for a new office or desk, scored on postings for the role you place, growth, how much of that demand already runs through agencies, hiring difficulty and pay (your fee size), with an Open, Watch or Skip call for each.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_job_post_ym`, `talent_demand_visualize_verticals_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `demand-desk-niche`.

</details>

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
