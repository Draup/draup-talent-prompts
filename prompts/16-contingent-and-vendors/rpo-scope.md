[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Scope an RPO deal for a prospect

> **An evidence-based scope for an RPO bid: the prospect's postings by function, monthly peaks, main hiring metros and hiring difficulty, turned into estimated hires, average and peak recruiter headcount and, if you give a price, a low, expected and high annual value.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a prospect invites an RPO proposal or you are sizing a full or project RPO pitch before pricing it. Use "Client hiring brief for a staffing pitch" first to judge fit, incumbents and the pitch angle, "When a client's hiring peaks" for a 24-month calendar of a few roles, and "Recruiter capacity for our hiring plan" when the client has given you its own hiring plan. | Talent Acquisition Leader, Workforce Planner & People Analytics, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Company workforce, Hiring demand, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Prospect]` | novanthealth.org |
| `[Scope]` | full RPO, or project RPO for Healthcare Operations and IT |
| `[Territory (optional)]` | United States of America |
| `[Hires per posting]` | 0.8 (editable default) |
| `[Hires per recruiter per year]` | Low 150, Moderate 100, High 70, Very High 40 |
| `[Pricing model (optional)]` | USD 4,000 per hire |
| `[Context (optional)]` | RFP due in 3 weeks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my RPO solutions analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Prospect: [website, e.g. novanthealth.org]
- Scope: [full RPO (all hiring) or project RPO for named functions, e.g. "Healthcare Operations and IT"]
- Territory (optional): [a country or metro, e.g. United States of America; default all; states are not supported]
- Hires per posting: [default 0.8 (editable default), or your own ratio]
- Hires per recruiter per year: [Low 150, Moderate 100, High 70, Very High 40 by difficulty band (editable defaults)]
- Pricing model (optional): [e.g. "USD 4,000 per hire"]
- Context (optional): [e.g. "RFP due in 3 weeks"]

STEPS (about 12 lookups)
1. Find the prospect by website. If it returns a subsidiary, another organisation or a fuzzy match, retry once by name, show both and ask me.
2. Volume: postings, last 12 months, and metro count in my territory.
3. Monthly postings, the complete months Draup returns (usually 11) in date order (drop partial edge months): average, busiest and quietest month, peak-to-average ratio.
4. Mix: postings by business function, top 6, with shares and monthly counts. Postings outside the top 6 (smaller functions or no tag) are one remainder; never spread them across functions. Project RPO: keep my named functions only.
5. In the largest in-scope function, the 12 most-posted titles: merge grade variants (I, II, senior), map each to the nearest Draup role; say which had none.
6. Where: the prospect's key locations, all functions, up to 80 rows; keep that function's rows in my territory and re-rank them by postings (the list sorts by site workforce, so busy New Site metros come last); top 5 with tags.
7. Difficulty: in the top 2 metros, one lookup per metro for up to 5 mapped roles: score and band; no score = "unknown".
8. Estimated hires per function = postings × Hires per posting.
9. Recruiters per function = estimated hires ÷ the yearly throughput for the band of its most-posted mapped role in its top metro (no score: High, marked "assumed"). Peak recruiters = recruiters × peak-to-average ratio. Round up to the nearest 0.5.
10. If I gave a Pricing model: annual value at the estimated hires, with low and high cases at 0.75x and 1.25x my Hires per posting (editable defaults).

OUTPUT
- Bottom line: 2 sentences: estimated hires and recruiters (average and peak) and what that means for the bid.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Scope at a glance" (up to 6 rows): Function | Postings, last 12 months (share) | Estimated hires | Band (role used) | Recruiters (average; peak).
- Table "Where the work is": Metro | Postings, last 12 months | Site tag.
- "Delivery notes": 3 bullets: peak months; the hardest role and its top driver; the remainder share.
- "Price check" (if given): low, expected and high annual value.
- Gaps: postings are ads, not hires; Draup has no requisitions, internal moves, agency spend, time-to-fill or client recruiter headcount. Confirm volumes before pricing.
- Detail: monthly series, mapped titles, scores per metro, formulas.

RULES
- Label every hires, recruiter and value figure "estimate" and show the inputs beside it.
- A month above twice the average is a burst: rule out a repost wave before it sets the peak.
- Never compare difficulty across metros; name functions and titles, never people.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number; never fill gaps from memory or outside sources.
- Site figures are Draup-tracked site workforce, not official headcount; company postings carry no pay.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time; scores within 0.3 points are a tie.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Scope an RPO bid for [prospect website], [full or project RPO]: postings by function, monthly peak, top metros and difficulty, turned into estimated hires and recruiters (average and peak) at [hires per posting], priced at [pricing model].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun the scope for project RPO covering only the two largest functions.
```

```text
Show the peak months for the three most-posted titles so we can plan a ramp-up team.
```

```text
Which recruiting vendors does this prospect already use, and how fragmented is the bench?
```

```text
Turn this scope into a one-page proposal section with the assumptions stated. Check your Draup licence before publishing Draup data externally.
```

```text
Price the same volume at a management fee plus a lower per-hire fee and compare the totals.
```

## Tips for better results

- Agree the hires-per-posting ratio with the client early: evergreen and multi-opening postings in high-volume care and retail roles can push it above 1.
- Large health systems and retailers often post under many legal entities; check the parent and its units before sizing.
- Bid the peak, staff the average: the peak-to-average ratio often decides the size of the flex team.
- Treat the remainder share (smaller functions and untagged postings) as volume to clarify in discovery, not free upside.

## Related prompts

- [Recruiting vendors across my target accounts](../../prompts/16-contingent-and-vendors/target-benches.md): For up to 5 target companies, who holds their recruiting work today: recruiting-vendor counts, the largest vendor and its share, any RPO-scale incumbent, whether your firm or named rivals appear, and a Consolidation, In-house, Incumbent or Mixed label, ranked as a pitch list.
- [Find clients for my staffing desk](../../prompts/16-contingent-and-vendors/agency-prospects.md): A ranked prospect list for a staffing or search desk: employers posting most for the roles you place in your territory, their demand growth, how hard the roles are to fill, and which rival agencies already supply them.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [When a client's hiring peaks](../../prompts/13-company-workforce/hiring-peaks.md): A 24-month posting calendar for up to 4 roles you fill at one client: repeating peak months, one-off bursts with their likely cause, quiet months and a surge factor, so you can time a pitch and plan recruiter capacity.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_hiring_summary`, `accounts_hiring_timeline_v3`, `accounts_hiring_demand_category_v3`, `get_account_key_locations`, `search_talent_entities_v3`, `talent_dashboard_talent_hdi_analyze_roles`

Status: **tested live**. Prompt id: `vendors-rpo-scope`.

</details>

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
