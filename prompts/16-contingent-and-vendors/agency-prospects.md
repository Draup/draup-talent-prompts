[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Find clients for my staffing desk

> **A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your market, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning business development for a desk, entering a new market or refreshing a target-account list. Use "How much hiring runs through agencies" to size rival agencies first, "Trigger events that create staffing demand" for prospects with fresh news, and "Client hiring brief for a staffing pitch" once you have picked one prospect. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, Hiring difficulty, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles I place]` | Electrical Engineer, Controls Engineer |
| `[Market]` | Dallas–Fort Worth |
| `[Our firm]` | Optional: Tailspin Talent Partners |
| `[Rival agencies]` | Optional: Actalent, Jobot |
| `[Context]` | Optional: we place contract and permanent engineers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my staffing-desk business-development analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles I place: [1–3 roles, e.g. Electrical Engineer, Controls Engineer]
- Market: [one metro or country, e.g. Dallas–Fort Worth]
- Our firm (optional): [e.g. Tailspin Talent Partners]
- Rival agencies (optional): [e.g. Actalent, Jobot; default: top staffing firms posting for these roles]
- Context (optional): [e.g. "we place contract and permanent engineers"]

STEPS
1. Resolve each role and the market to Draup's names; say which you used.
2. Difficulty: pull Draup's hiring-difficulty score for all roles in the market in one lookup, with its band and top driver.
3. Demand: pull the top 20 employers posting for the roles in the market over the last 12 complete months, excluding job portals and Draup's "Recruitment & Staffing Services" sub-industry, then the same for the 12 months before. Merge legal-entity variants, drop leftover job boards and mark services firms and contract research organisations (they buy differently and may compete with agencies; rank them below equal-priority in-house employers).
4. Rivals: if I named none, take the top 6 staffing firms posting for the same roles and market (staffing sub-industry, minus marketplaces and our firm).
5. Incumbents (check 3 prospects; if you have already made about 12 lookups, check 2): for the top 3 prospects, find each in Draup and check its vendor list filtered to the rival names (one lookup each): rival, engagements, workloads, tier. If none, note its other Talent Acquisition vendors.

OUTPUT
- Bottom line: 2 sentences: the best 2–3 prospects and why now.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Prospect list": Employer | Postings (12 months) | Change vs prior 12 months | Rival agencies supplying them | Priority. Top 10, Hot first.
- "Why these roles sell": one line per role: difficulty score and band, top driver.
- Gaps: no budgets, preferred-supplier lists or rates in Draup.
- Detail: prior-year list, rivals used, prospects 11–20.

RULES (editable defaults)
- Priority, checked in this order, first match wins: Hot = meets all three tests: 20+ postings (or 5%+ of the top-20 total); a change of −5% or better; and High or Very High difficulty for the role it posts most (with 2+ roles this test is "unknown"). Warm = two of the three. Watch = the rest. Missing data, including employers absent from the prior-year list, counts as not met (write "unknown").
- A rival already supplying a prospect means it buys agency help: note "displace or add"; none seen: "possible greenfield: confirm they use agencies".
- Show change only when the employer had 20 or more postings in at least one window; else "too few postings".
- Drop any staffing firm that slipped through and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Prospect list for [Roles I place] in [Market]: top 10 direct employers by postings with growth, Draup difficulty per role, and for the top 3 which of [Rival agencies] already supply them; rank Hot, Warm or Watch.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Client hiring brief for a staffing pitch" for the top Hot prospect.
```

```text
Extend the incumbent check to prospects 4–8.
```

```text
Which of these prospects grew postings fastest for the hardest role? Show their month-by-month postings.
```

```text
Draft a 90-word first-touch email to the top prospect's hiring leader using the difficulty and demand figures. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Rival agencies already supplying a prospect are often a better sign than a blank: the company has budget and process for agency hiring.
- Use Draup's role names for the roles you place; postings with many title variants are grouped under one role, so you don't need to list every title.
- Run it for one market at a time; difficulty scores and rival activity change a lot from city to city.
- Run one role at a time when you want Hot ratings: with several roles, an employer's difficulty can't be tied to one role and shows as unknown.

## Related prompts

- [Recruiting vendors across my target accounts](../../prompts/16-contingent-and-vendors/target-benches.md): For up to 5 target companies, who holds their recruiting work today: recruiting-vendor counts, the largest vendor and its share, any RPO-scale incumbent, whether your firm or named rivals appear, and a Consolidation, In-house, Incumbent or Mixed label, ranked as a pitch list.
- [Outsourcing landscape in an industry](../../prompts/16-contingent-and-vendors/industry-landscape.md): What an industry outsources most, which vendors deliver it (grouped by type, including the leading staffing and RPO firms), which companies outsource most, and who handles one workload you care about at the biggest outsourcers.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
