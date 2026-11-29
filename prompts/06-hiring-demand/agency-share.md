[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# How much hiring runs through agencies

> **The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Contingent-spend or supplier reviews, deciding whether to go direct for a role, or (for agencies) sizing rival desks and how agency-dependent a market is. Use "Which roles should our desk specialise in?" to choose a niche, "Who is hiring this role most" for employers hiring directly, and "Contract, part-time and remote mix" for work types. | Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Registered Nurse, Licensed Practical Nurse, Respiratory Therapist |
| `[Markets]` | Houston |
| `[Our firm or our agencies (optional)]` | Tailspin Talent Partners |
| `[Rival detail (optional)]` | yes |
| `[Context (optional)]` | finance wants a market view of our agency spend |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my contingent-workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4, e.g. Registered Nurse, Licensed Practical Nurse, Respiratory Therapist]
- Markets: [one, or up to 4 for one role, e.g. Houston]
- Our firm or our agencies (optional): [e.g. Tailspin Talent Partners]
- Rival detail (optional): [yes/no; default no]
- Context (optional): [e.g. "finance wants a market view"]

STEPS
1. Resolve each role and market (a metro such as "Houston, Texas Area, United States", or a full country name). First pass: 4 role-market pairs (13–15 lookups). Print both windows: 12 complete months and the 12 before.
2. Per pair, latest window, job portals excluded: total = the industry breakdown summed (unassigned included); agency = the same pull limited to Draup's "Recruitment & Staffing Services" sub-industry. Tagged share = agency ÷ total.
3. Earlier window: both pulls once for all pairs (overall trend).
4. The top 15 firms in that sub-industry, latest window, all pairs together. Merge group brands; list marketplaces and matching apps separately with the share points they add.
5. Untagged check, largest pair: top 20 employers outside that sub-industry; names reading like staffing, travel or recruitment agencies are "possible agency" (second share, largest pair only; other pairs "not checked").
6. Verdict per pair, first match wins (editable defaults): Not rated = under 100 postings in the latest window; Agency-heavy = tagged share 20%+; Mixed = 8–19.9%; Mostly direct = under 8%.
7. Our firm or agencies: rank and postings from step 4; any not listed: count their postings by name (one lookup for all).
8. Rival detail only (4–7 more lookups): the step 4 list for the earlier window, with each firm's change; for the top 3 agencies (found by name), Draup's active clients, engagements and top 3 clients; flag clients that are its parent, sister, another staffing firm or a name-alike; no records: next agency.

OUTPUT
- Bottom line: 2 sentences: how much hiring runs through agencies, which way it is moving, and what it means for us.
- Recommended next step: one action, owner and date, and the share behind it.
- "Agency share": Pair | Postings (latest 12 months) | Tagged share | With possible agencies | Verdict; then an "All pairs" row: earlier-window share and change in points.
- "Agencies behind it": Firm | Postings (latest 12 months) | Agency or marketplace | Change and key clients (Rival detail). Top 10.
- Gaps: postings, not placements, spend or bill rates; managed-service hiring may not show. Check vendor invoices.
- Detail: firms 11–15, possible agencies, window totals.

RULES
- The tagged share is the headline; "with possible agencies" is an upper bound, never shown alone.
- Change in points only when both windows have 100+ postings; flag 5+ point moves. A firm's change only at 20+ postings in either window.
- Never guess a posting's client; key clients are the agency's vendor work overall.
- Use the "All pairs" row, never summed pair shares.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "agency share of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Agency share of postings for [Roles] in [Markets] (up to 4 pairs), last 12 months vs prior 12: tagged and upper-bound shares, a verdict per pair, the top agencies and, optionally, their trend and key clients.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same agency share for postings asking 0–2 years of experience: are agencies filling the junior end or the senior end?
```

```text
For the most agency-heavy pair, which in-house employers hire mostly direct, and how many postings do they run?
```

```text
Re-run with Rival detail on, for the single most agency-heavy pair only.
```

```text
Draft a one-page note for finance on our agency dependence versus the market, using only these figures.
```

```text
Agencies: turn the most agency-heavy pairs into a list of markets where clients rely on staffing firms.
```

## Tips for better results

- Agency share often falls fastest when the market cools; a falling share can mean employers can fill directly again.
- Untagged posters with staffing, travel or consulting in their name are worth a quick look; some large staffing firms aren't tagged as staffing, and the upper-bound share shows how much they could matter.
- Read a high agency share next to hiring difficulty: hard-to-fill roles often need agencies even in a quiet market.
- Agencies: a falling count for a big rival can signal a lost client or a desk cut back; check its key clients before assuming the market shrank.

## Related prompts

- [Which roles should our desk specialise in?](../../prompts/06-hiring-demand/desk-niche.md): An Enter / Defend / Avoid call for up to 4 candidate roles in one territory, scored on posting volume and growth, how much of the market already runs through agencies, hiring difficulty (fee potential) and median base pay (fee size), with the rival agencies already working each Enter role.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Agency or direct for this role?](../../prompts/16-contingent-and-vendors/agency-or-direct.md): A Direct, Agency or Retained call for up to 3 open reqs in one place, each backed by Draup's 0–10 difficulty score, talent pool, the share of postings placed by staffing firms and market base pay, with the fee cost at your own fee rate.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your territory, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`, `get_account_id`, `accounts_customers_summary_v3`

Status: **tested live**. Prompt id: `demand-agency-share`.

</details>

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
