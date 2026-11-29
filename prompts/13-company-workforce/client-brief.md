[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Client hiring brief for a staffing pitch

> **An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a pitch, proposal or account plan for a client you don't yet serve. Use "Grow an existing client account" for a client you already recruit for, "A client's hardest roles to fill" for difficulty scores, "Which prospect to pitch first" to choose between several prospects, "Recruiting vendors across my target accounts" to compare vendor benches across targets, and "One-page company talent profile" for a neutral overview of the employer. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Company workforce, Hiring demand, Vendors & contingent, Company directory, Business context, News signals, Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Target client]` | gehealthcare.com |
| `[What we place]` | field service engineers and biomedical technicians |
| `[Pitch type]` | project RPO |
| `[Our delivery countries (optional)]` | United States of America, India |
| `[Our firm (optional)]` | Tailspin Talent Partners |
| `[Context (optional)]` | we have a warm contact in their service operations team |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my business-development researcher at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target client: [website, e.g. gehealthcare.com]
- What we place: [e.g. field service engineers — skip if you ran the start-here prompt]
- Pitch type: [staffing (default), project RPO or full RPO]
- Our delivery countries (optional): [e.g. United States of America, India]
- Our firm (optional): [e.g. Tailspin Talent Partners]
- Context (optional): [e.g. "a warm contact in their service team"]

STEPS (about 10 lookups; RPO 12)
1. Find the company by website (parent if one is named); if it isn't the company I meant, retry by name, show both and ask me.
2. Volume: postings and metros, globally and per delivery country.
3. What they hire: top 6 business functions by postings, with monthly counts; then the top 25 titles in the function closest to What we place (none fits, or under 50 matching postings: titles containing its key words). Merge grade variants (I, II, senior), drop junk, flag temp or contract titles, mark matching roles (full RPO: all hiring).
4. Momentum: matching titles' monthly counts (re-query exact titles if needed); last 3 full months vs their monthly average; note bursts (over half a role's postings in one month).
5. Where: its sites for that function, ranked by postings, with tags (not in the site list? use the closest listed function and say so).
6. Incumbents: talent-acquisition vendors: pull up to 40, sort by engagements yourself; total, top 5, how many have 1–2 engagements, any RPO-scale recruiting partner (10+ recruiting engagements), our firm if listed; do they deliver our roles? Then the directory's estimated contingent workforce and top providers.
7. Why now: up to 8 Human Resources priorities re-sorted by date (date a fiscal quarter by its last month); keep the newest 3 hiring-related; layoff news.
8. RPO only: (a) each top-6 function's peak month and its ratio to its median month (full months); (b) count director-and-above hires, exits and promotions in 12 months with talent-acquisition or recruiting titles.
9. Fit (editable; first match wins): Weak under 50 matching postings; Moderate if an HR priority says the client builds these roles in-house; Strong at 200+ postings and no vendor at 20%+ of engagements; else Moderate.
10. RPO angle (editable; first match wins; for project RPO, test Scalable capacity before Consolidation): RPO-scale partner present → complement it; Consolidation: 8+ vendors, most on 1–2 engagements; Scalable capacity: a peak of 2× the median month or more; In-house support: under 8 vendors (pitch a project); else volume.

OUTPUT
- Bottom line: 2 sentences: the fit and the opening (volume, momentum, vendor bench; RPO: the angle).
- Recommended next step: action, owner, date, supporting data point; name a function and title, never a person.
- "Where we fit": Role | Postings (12 mo) | Last 3 months vs average | Top metros. Up to 8 (full RPO: functions with peak ratio).
- "Who's already there": Vendor | Engagements | Delivery locations | Type. Top 5, plus total.
- "Why now": up to 3 dated bullets (RPO: plus leader moves).
- "Talking points": 3 bullets: fact → our offer.
- Gaps: no supplier lists, rate cards, requisitions or renewal dates.
- Detail: raw titles; site and vendor tables.

RULES
- The client's subsidiaries and in-house recruiting arms aren't vendors.
- Leave out the directory's hiring and attrition percentages.
- Layoffs in functions we place lead the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, function and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once, else write "Not in Draup"; never drop an item silently.
- Window and unit on every number. Empty or odd step: say so, try one fallback; never fill gaps from memory or outside sources, never a blank template.
- Postings cover about 12 months; edge months are partial; postings carry no pay.
- Outsourcing engagements are Draup-derived records, not contracts: use counts and vendor names, not headcount; contingent workforce size is "estimated".
- Leadership moves are counts only: no names or profiles.
- News: last 90 days, company as actor (empty? retry without the company filter), no duplicates or re-dated stories; cuts "as reported".
- Keep to about 450 words (RPO 500), 2 tables up front; top results first, then offer more.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
[Pitch type] brief on [Target client] for [What we place]: matching roles and momentum, top metros, recruiting vendors and fragmentation, contingent workforce, dated why-now, fit rating; for RPO add peak months, talent-acquisition leader changes and the pitch angle.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "A client's hardest roles to fill" for [Target client], limited to the roles that match what we place.
```

```text
Run "When a client's hiring peaks" for the top 3 matching roles so we time the proposal before the busy season.
```

```text
List every recruiting vendor at [Target client] with engagements, delivery locations and relationship type, and show which also supply its three closest competitors.
```

```text
Draft a 150-word pitch email to the client's head of talent acquisition based on the talking points. Check your Draup licence before publishing Draup data externally.
```

```text
Turn this into a three-slide pitch outline: their recruiting model today, the gap, our offer. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A long list of vendors with one or two engagements each usually signals an open, fragmented bench (a consolidation or managed-service opening); one vendor with many engagements means a displacement play.
- Seasonal peaks show clearly in monthly postings for retail, logistics and hospitality; time outreach two to three months before the peak.
- If Draup shows your own firm in the vendor list, open with the existing relationship and its engagement count.
- If the client says it is training its own people into the roles you place, pitch surge or launch capacity rather than a standing replacement for its pipeline.

## Related prompts

- [Grow an existing client account](../../prompts/13-company-workforce/grow-account.md): For a client you already recruit for: the role groups it posts most that your desk doesn't yet fill, ranked by volume, growth and hiring difficulty, the sites behind them, the recruiting vendors already there, your coverage share and an upsell pitch.
- [Which prospect to pitch first](../../prompts/13-company-workforce/prospect-rank.md): A ranked shortlist of 2–3 named prospects for a staffing or RPO desk, scored on postings for the roles you place, recent momentum, how open the recruiting-vendor bench is, in-house build signals and a dated why-now, with the one to call first.
- [A client's hardest roles to fill](../../prompts/02-hiring-difficulty/client-hard-roles.md): For one client or prospect: what it posted most in your territory over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.
- [Recruiting vendors across my target accounts](../../prompts/16-contingent-and-vendors/target-benches.md): For up to 5 target companies, who holds their recruiting work today: recruiting-vendor counts, the largest vendor and its share, any RPO-scale incumbent, whether your firm or named rivals appear, and a Consolidation, In-house, Incumbent or Mixed label, ranked as a pitch list.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `get_account_hiring_summary`, `accounts_hiring_demand_category_v3`, `talent_demand_visualize_job_title_v3`, `get_account_key_locations`, `get_outsourcing_engagement_details`, `get_universe_companies_v3`, `get_account_priorities_v3`, `get_signal_news_v3`, `get_account_executive_movement`

Status: **tested live**. Prompt id: `company-client-brief`.

</details>

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
