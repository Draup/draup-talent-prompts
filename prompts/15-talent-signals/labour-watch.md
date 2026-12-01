[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Strike and contract talks to watch

> **A dated watch-list of strike votes, strike notices, lockouts and new contracts at employers in your market for a unionised role you place, each with its status, the employer's recent postings and an opening, plus any new contract that limits agency or travel staff and so puts your volume at risk.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Weekly or monthly on a nursing, allied-health or other unionised desk, and before a client review at a unionised employer. Use "Trigger events that create staffing demand" for growth triggers such as funding and new sites, and "Which of my clients are slowing?" for a postings-based health check of your book. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | News signals, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Market (states, provinces or country)]` | California, Massachusetts, Ontario |
| `[Role]` | Registered Nurse |
| `[Industry]` | hospitals and health systems |
| `[News window]` | Optional: 90 days (up to 365) |
| `[Our clients]` | Optional: northwindhealth.com |
| `[Context]` | Optional: we supply travel and per-diem nurses |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my business-development analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market (states, provinces or country): [states, provinces or a country, e.g. California, Massachusetts, Ontario]
- Role: [the unionised role we place, e.g. Registered Nurse]
- Industry: [e.g. hospitals and health systems]
- News window (optional): [default 90 days; up to 365, as bargaining often runs for a year]
- Our clients (optional): [up to 5 websites, e.g. northwindhealth.com]
- Context (optional): [e.g. "we supply travel and per-diem nurses"]

STEPS (about 12 lookups)
1. Resolve Role to Draup's exact role name and say which was used. For news, use each state, province or country in Market as its plain full name (e.g. "New York", "Oregon", "British Columbia", "United States of America"). Don't swap a state for its largest metro or widen it to the whole country. For postings, use the employer's metro area or country. Say which place names were used.
2. News, two searches over the window, each up to 20 items, limited to the Market places from step 1: (a) strike votes, strike notices, walkouts and lockouts at Industry employers involving Role; (b) tentative agreements and ratified contracts at the same employers, including limits on temporary, agency or travel staff. If both together return fewer than 3 relevant items, run search (a) once more across the whole country and keep only the Market items.
3. Read each item. Keep it only if a named employer in Market is a party. Judge the place from the headline and text, not the location tags, which can be wrong; drop other countries. News categories are unreliable here (a strike can be tagged as a deal or a layoff): classify from the text. Merge items about one employer, or its hospitals, into one timeline.
4. Status per employer from its latest dated item, first match wins: Live = strike or lockout under way, or notice served with a start date still ahead; Notice passed = notice served, start date passed, outcome not reported; Building = strike vote, authorisation, pickets, stalled talks without notice, or a strike that has ended with no agreement reported; Settled = tentative or ratified agreement in the window; Background = anything else (commentary, staffing-law disputes, union drives).
5. Agency-limit flag: any Settled item that mentions limits on temporary, agency or travel staff, or targets to reduce them = "Agency-limit clause".
6. For up to 3 employers (Our clients first), from Live, Notice passed or Building, or Settled with an Agency-limit clause if it is one of Our clients: find each by website or name. If the name returned is a different organisation, a sister hospital or a loose name match, retry once the other way. If it is still not the employer meant, show both names, ask me which to use, and meanwhile write "Not in Draup" for its postings; never use a sister hospital's postings or the parent's postings across all sites. If only the parent system matches, use the parent's postings for Role limited to the employer's metro area and say so. Count postings for Role in the last 90 days and the 90 before.
7. Opening per employer, first match wins: Agency-limit clause and one of Our clients = "Protect volume"; Live or Notice passed = "Contingency talk, existing clients only, after a legal check"; Building = "Offer a contingency plan"; Agency-limit clause, not one of Our clients = "Watch: less agency demand here; target nearby employers"; Settled without a clause = "Watch: wage rises can lift local pay"; Background = "No action".

OUTPUT
- Bottom line: 2 sentences: where labour action could change staffing demand in the window, and the one client risk to act on.
- Recommended next step: one action, owner and date, and the item or figure behind it.
- "Labour watch": Employer | Status (date of latest item) | What happened, one line | Postings for Role, last 90 days vs 90 before | Opening. Up to 10 rows, Live first.
- "Agency-limit clauses": employer, date, and the clause in plain words (no quotes from articles).
- Gaps: Draup news is a sample of public reporting, not a full list of bargaining units or contract expiry dates; check union and employer notices and your own client agreements.
- Detail: items kept and dropped (with reason), windows.

RULES
- Never name individuals, union officials or employees; employers and unions only.
- Strike staffing raises legal and reputational questions; some jurisdictions restrict replacement workers. Every Live or Notice passed opening says "check local labour law and client terms first".
- Use neutral, respectful language about workers and unions.
- Wage figures in news are "as reported"; never treat them as Draup pay data.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window. The employer must be a party; drop duplicates, re-dated stories and mis-tagged items. If sources conflict, say so.
- Job postings: growth comes from two explicit windows; merge a group's hospital brands with the parent.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
In [Market (states, provinces or country)], list strike votes, notices, lockouts and new contracts for [Role] at [Industry] employers in the last [90] days: status, recent postings, an opening for each, and any contract that limits agency staff.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Re-run with a 365-day window so we see contracts that settled earlier this year.
```

```text
For the Protect volume client, run "Which of my clients are slowing?" and show its postings trend for our roles.
```

```text
Draft an internal note for account managers on the agency-limit clauses, without naming any individual.
```

```text
Run "Contract rates for a role" for this role in the Live employer's metro so a contingency quote is ready.
```

## Tips for better results

- New contracts often include wage rises that lift local pay; recheck your rate cards in those metros after a settlement.
- A contract that limits agency staff usually phases in, so the volume risk may show in postings a quarter or two later.
- Keep strike conversations to clients you already serve and involve legal early; reputation with candidates matters as much as the order.
- Union and employer bargaining pages often post dates before the news does; add them to your own watch.

## Related prompts

- [Trigger events that create staffing demand](../../prompts/15-talent-signals/agency-triggers.md): For staffing, RPO and search firms: a scored list of prospect companies in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with the evidence, an opening angle and the rival suppliers already posting for those roles.
- [Which of my clients are slowing?](../../prompts/13-company-workforce/client-book-health.md): A monthly health check of up to 6 clients you already serve: their postings for the roles you place against the prior quarter, a year ago and the whole market, dated news that explains the moves, and an At risk, Slowing, Steady or Growing call for each.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Contract rates for a role](../../prompts/03-pay-benchmarks/contract-rates.md): Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
