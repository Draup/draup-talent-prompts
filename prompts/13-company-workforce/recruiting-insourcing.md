[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Is a client bringing recruiting in-house?

> **A renewal-risk read for an RPO or staffing account: whether the client's own recruiting team is growing (recruiter postings, HR team movement, HR sites), what its HR priorities say about internal hiring, how many recruiting vendors it still uses, and a verdict with the evidence.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a renewal or business review, when an account's volume drops, or before bidding to replace a client's recruiting partner. Use "Client hiring brief for a staffing pitch" to win a new account, "Grow an existing client account" to expand a healthy one, "Compare HR teams across peers" for an employer's HR benchmark, and "Leader moves in my function at rivals" to track leadership changes. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Company workforce, Hiring demand, Talent flow, Vendors & contingent, Business context, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Client]` | contosoretail.com |
| `[Roles we recruit for them (optional)]` | store leaders and supply-chain supervisors (illustrative) |
| `[Context (optional)]` | their renewal is due next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my account-risk analyst at an RPO firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. contosoretail.com]
- Roles we recruit for them (optional): [e.g. store leaders and supply-chain supervisors (illustrative)]
- Context (optional): [e.g. "their renewal is due next quarter"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Recruiter postings: titles containing recruiter, recruiting, talent acquisition or sourcer, last 12 complete months vs the 12 before, with the top 5 titles. Under 20 postings in both windows: "too few to read".
3. HR team: people Draup tracks in the client's human-resources job families (Draup's names for the company): net change and net % over the flow window, beside the whole company's net %.
4. HR footprint: Human Resources headcount, site count and top 5 HR sites with tags (a capability centre may host shared recruiting).
5. Priorities: up to 10 Human Resources priorities on talent acquisition, newest first (date a fiscal quarter by its last month). Flag "insourcing" for building internal recruiting, filling roles mainly by internal mobility, or cutting agency or contractor use.
6. Vendors: recruiting vendors with active talent-acquisition engagements: count, total engagements, top 5 (listed alphabetically: pull up to 40 and sort) and relationship type.
7. News, last 12 months: recruiting centres, recruiting or staffing contracts, hiring-process changes, HR cuts.
8. Verdict (editable defaults; first match wins). Growth signal: recruiter postings up 25%+, or HR net % 2+ points above the company's. Shrink signal: postings down 25%+, or HR net % 2+ points below.
   - "Insourcing": an insourcing priority and a growth signal.
   - "Insourcing intent": an insourcing priority, no growth signal.
   - "Building alongside vendors": a growth signal, no insourcing priority.
   - "Leaning on vendors": a shrink signal and 10+ active recruiting vendors.
   - "Too thin to call": postings "too few to read" and HR movement under 30 moves.
   - "No clear shift": everything else.
   A missing measure counts as "not met": name it. Flag mixed signals.

OUTPUT
- Bottom line: 2 sentences: the verdict and what it means for our account.
- Recommended next step: one action with an owner and a date, and the number behind it. Name a role to approach, never a person.
- "Signals": Signal | Value (window) | Points to. Rows: recruiter postings; HR net % vs company; HR sites; insourcing priority (date); recruiting vendors; news (date).
- "What to say at the review": 3 bullets tied to signals.
- Gaps: Draup shows only current vendor engagements, not past ones.
- Detail: recruiter titles, HR sites, vendors, priorities, news.

RULES
- HR team and company: same window, both people Draup tracks; never divide by reported headcount.
- If Roles we recruit for them is given, say if any insourcing signal touches them.
- Don't count the client's own subsidiaries or in-house recruiting units as vendors.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, job family and function to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Headcount comes as reported or as people Draup tracks: say which; never compare across them. Site figures are Draup-tracked, not official headcount.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- News: state the window (12 months here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items.
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables; at most 2 tables up front. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Client] bringing recruiting in-house? Recruiter postings (12 months vs prior 12), HR team movement vs the company, HR sites, insourcing priorities, active recruiting vendors, 12-month news, and a first-match verdict with evidence.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the client's recruiter and talent-acquisition postings by month for the last 24 months.
```

```text
Which metros hold the client's recruiter postings, and is any of them a capability centre?
```

```text
Run "Leader moves in my function at rivals" for [Client], with the function set to talent acquisition.
```

```text
Draft three talking points for our renewal meeting that answer the strongest insourcing signal. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A growing internal team doesn't always mean less vendor work: many clients build a core team and keep partners for volume peaks and hard roles.
- Recruiter postings are a small base at most companies; read the direction together with the HR team's movement rather than alone.
- Priorities about internal mobility or redeployment usually hit high-volume, entry-level roles first; specialist searches tend to stay external longer.

## Related prompts

- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [Grow an existing client account](../../prompts/13-company-workforce/grow-account.md): For a client you already recruit for: the role groups it posts most that your desk doesn't yet fill, ranked by volume, growth and hiring difficulty, the sites behind them, the recruiting vendors already there, your coverage share and an upsell pitch.
- [Leader moves in my function at rivals](../../prompts/05-talent-competitors/function-leader-moves.md): Counts of leadership hires, exits and promotions in one function (HR and talent acquisition, engineering, product or any other) at up to 3 rivals over the last year, where departing leaders went, whether their teams followed, and what the pattern may signal. No names.
- [Client market pack for a business review](../../prompts/17-executive-briefings/client-qbr-pack.md): A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `talent_demand_top_companies_v3`, `talent_demand_visualize_job_title_v3`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_top_metrics_v3`, `get_globalization_summary`, `get_account_key_locations`, `get_account_priorities_v3`, `get_outsourcing_engagement_details`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `company-recruiting-insourcing`.

</details>

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
