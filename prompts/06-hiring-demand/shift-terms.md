[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Shift and sign-on terms in job ads

> **For one shift-based role in one market: the share of postings mentioning nights, weekends, as-needed (per diem) or on-call work and sign-on, retention or relocation incentives, this year vs last, with the employers using each most.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before opening a requisition for a shift-based role (nursing, allied health, warehouse, plant, contact centre), or when candidates keep choosing rivals' rotas or bonuses. Use "Benefits rivals advertise for a role" for the full benefits line-up with named rivals, and "Contract, part-time and remote mix" for full-time, part-time and contract shares. | Talent Acquisition Leader, Recruiter & Sourcer, Total Rewards & Compensation | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Registered Nurse |
| `[Market]` | Houston |
| `[Extra terms]` | Optional: self-scheduling, 12-hour shifts |
| `[Our terms]` | Optional: 12-hour nights, every third weekend, no sign-on bonus |
| `[Context]` | Optional: our night-shift requisitions stay open longest |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one shift-based role, e.g. Registered Nurse]
- Market: [one metro or country, e.g. Houston]
- Extra terms (optional): [up to 2, e.g. "self-scheduling"]
- Our terms (optional): [e.g. "12-hour nights, every third weekend, no sign-on bonus"]
- Context (optional): [e.g. "night-shift reqs stay open longest"]

STEPS
1. Resolve [Role] and [Market] to Draup's exact names (a metro such as "Houston, Texas Area, United States", or a full country name); say which you used. Set two explicit windows, the 12 most recent complete months and the 12 before, and print them.
2. Total postings per window: the industry breakdown for the role and market, job portals excluded, adding every row including the unassigned one.
3. Schedule terms, searched in posting text, latest window, one pull per group: Nights ("night shift", "nights", "overnight"); Weekends ("weekend", "weekends"); As-needed ("PRN", "per diem"); On-call ("on-call", "on call"); plus my extra terms. Share = postings mentioning the group ÷ that window's total. Repeat the 2 largest groups for the earlier window.
4. Incentives, from Draup's benefit tags (not text search): the benefits named in postings, once per window; keep Sign-On Bonus, Retention Bonus and Relocation Assistance. Share = tagged postings ÷ that window's total.
5. Employers, latest window, job portals excluded, top 10 for (a) the largest schedule group and (b) the most common incentive. Merge sites, legal entities and subsidiaries of one group (ask if a name could be another organisation), drop non-company entries, and mark staffing and travel firms.

OUTPUT
- Bottom line: 2 sentences: which terms this market treats as normal, which are rising or fading, and what that means for our requisition or offer.
- Recommended next step: one action with an owner and a date (e.g. "the nursing recruiter adds the weekend rota to the ad") and the share behind it.
- "Terms in postings": Term | Postings (latest 12 months) | Share | Change vs prior 12 (points) | Level. Schedule groups, then incentives. If I gave Our terms, add a column: Match, We don't offer or Unclear.
- "Who uses them" (the 2 terms from step 5): Term | Top 3 employers (postings) | Staffing share of the top 10.
- Gaps: mentions, not amounts: no bonus values, shift differentials or rota detail; a mention can be negative ("no weekends"). Text search and benefit tags count differently: compare a term with itself over time.
- Detail: search terms, both totals, employers 4–10.

RULES
- Level (editable defaults; first match wins): Not rated = under 100 postings in the window; Standard = 25%+; Common = 10–24.9%; Selective = 2–9.9%; Rare = under 2%.
- Change only when both windows have 100+ postings: Rising = up 3+ points, Fading = down 3+, else Steady; groups not re-pulled show "not pulled", never zero.
- If staffing firms hold over half of an incentive's postings, call it an agency tactic, not an employer norm.
- Never add terms together: one posting can mention several.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings mentioning nights, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Benefit lists are raw text: use benefit names only and merge near-duplicates.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Market], last 12 months vs prior 12: share of postings mentioning nights, weekends, per diem, on-call, sign-on, retention and relocation incentives, with the top employers using each and staffing firms flagged.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same terms for a second market and tell me where our rota would stand out most.
```

```text
Which in-house employers (not staffing firms) mention sign-on or retention bonuses most, and has that grown this year?
```

```text
Draft three job-ad lines that lead with the schedule terms we offer that the market mentions least. Check your Draup licence before publishing Draup data externally.
```

```text
Compare these terms for the same role in postings asking 0–2 years of experience versus all postings.
```

## Tips for better results

- Sign-on bonuses are often an agency tactic in some markets; check the staffing share before matching one.
- A schedule term that most postings mention is table stakes; a rare one you can offer is often a stronger pitch than a bonus.
- Text mentions include negatives such as "no weekends"; open two or three real job ads before acting on a borderline share.

## Related prompts

- [Contract, part-time and remote mix](../../prompts/06-hiring-demand/work-mix.md): How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles.
- [How much hiring runs through agencies](../../prompts/06-hiring-demand/agency-share.md): The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- [Benefits rivals advertise for a role](../../prompts/03-pay-benchmarks/benefits-advertised.md): The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- [Which benefits should we lead with?](../../prompts/10-employer-brand/benefits.md): A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
