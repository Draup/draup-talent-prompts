[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Trigger events that create staffing demand

> **For staffing, RPO and search firms: a scored list of prospect companies in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with the evidence, an opening angle and the rival suppliers already posting for those roles.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Weekly or monthly for business development planning. Use "What changed this month for my role" instead when you want the market picture for one role rather than prospects, and "A client's hardest roles to fill" once you have a client to pitch. In-house teams watching new local employers should use "Newly funded companies near my hubs". | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, News signals, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Market]` | Toronto |
| `[Roles we place]` | Software Development Engineer, Data Engineer |
| `[Industry focus (optional)]` | Banking & Financial Services |
| `[News window (optional)]` | last 60 days |
| `[Our firm (optional)]` | Tailspin Talent Partners |
| `[Context (optional)]` | we place contract developers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my business-development analyst for a staffing and recruitment firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market: [a metro or country, e.g. Toronto]
- Roles we place: [up to 2 roles on the first pass, e.g. Software Development Engineer, Data Engineer]
- Industry focus (optional): [e.g. Banking & Financial Services]
- News window (optional): [default the last 60 days; up to 365]
- Our firm (optional): [e.g. Tailspin Talent Partners; left out of all lists]
- Context (optional): [e.g. "we place contract developers"]

STEPS
1. Resolve Market and each role to Draup's exact names.
2. Demand triggers: pull the top 25 companies posting for the roles in Market for the last 90 days and the 90 days before. Remove job boards and aggregators; merge units and regional brands of one group (a health system's regional hospital brand counts as the parent). Set staffing, RPO, recruitment, travel-nurse and IT-services vendors and job marketplaces aside as "rival suppliers". From the employers left find (editable defaults): Rising (+25% or more, at least 20 postings now), New entrants (top 15 now, not in the earlier top 25) and Fallers (−30% or more; watch only).
3. News triggers: one search in Market over the News window for funding rounds, centre setups and expansions, and deals (narrowed to Industry focus if given; up to 20 items). Read the headline for who is announcing. Keep only items where a named company announces a new or expanded site, a hiring target or growth funding. Drop grants, charity, commentary and duplicates.
4. Merge both lists into prospects. For the top 5, find each company (if the name returned is not the employer meant, retry once by name, skipping suggested look-alikes) and pull its monthly postings in Market, all roles (last 12 complete months) and compare the last 3 months with the 3 before.
5. Score (editable defaults): Hot = a demand trigger (step 2, or a step-4 rise of 25%+ on 30+ postings) plus news, or Rising by 50% or more; Warm = one trigger confirmed by postings; Watch = news without postings yet, or a Faller.
6. For each Hot or Warm prospect write the opening angle: what changed, the roles needed and why a partner helps now.

OUTPUT
- Bottom line: 2 sentences: where demand for our roles is building and the best prospects to call.
- Recommended next step: one action with an owner, a date and the evidence behind it.
- "Prospects": Company | Trigger | Evidence (postings change or news, with date) | Score | Opening angle. Up to 10, Hot first.
- "Rival suppliers": top 5 by postings, last 90 days; for nursing roles, rank postings titled "travel nurse" or "travel RN" instead, as travel agencies often post untagged to the role.
- Gaps: postings don't show whether a company already uses agencies; check our CRM.
- Detail: both raw top-25 lists, news dropped (counts by reason), windows.

RULES
- Never contact, list or name individuals.
- Multi-year hiring targets make a prospect Watch, not Hot, unless postings have started.
- Rival suppliers are never shown as prospects.
- Check your Draup licence before using Draup figures in client-facing material.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, company and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role; if still missing, write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth comes from two explicit windows.
- News: state the window (60 days by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup prospect list for our staffing firm in [Market] for [Roles we place]: companies with rising postings (last 90 vs previous 90 days) or new funding, sites or deals; scored Hot/Warm/Watch with evidence, opening angle and rival suppliers.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top Hot prospect, run "A client's hardest roles to fill" so we can lead with their toughest roles.
```

```text
Draft a 100-word outreach email to the top prospect's talent acquisition team based on the opening angle. Check your Draup licence before publishing Draup data externally.
```

```text
Repeat this for Data Engineer only in Montreal and compare the prospect lists.
```

```text
Which job titles are the Rising companies posting most in this market?
```

## Tips for better results

- In many markets a large share of postings for technical roles comes from other agencies and IT-services vendors; they are listed separately so you can see who you are up against.
- Run it on the same day each week or month and track which prospects move from Watch to Warm.
- Use Draup's exact role names; a common title that isn't in Draup's list returns nothing, so the prompt retries with the closest role.

## Related prompts

- [What changed this month for my role](../../prompts/15-talent-signals/role-market-monthly.md): A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.
- [Newly funded companies near my hubs](../../prompts/15-talent-signals/funded-near-hubs.md): Companies that raised money or opened or expanded offices in your hub cities in the last 90 days, whether they have started posting jobs in your function there, and which of your teams they are most likely to recruit from.
- [A client's hardest roles to fill](../../prompts/02-hiring-difficulty/client-hard-roles.md): For one client or prospect: what it posted most in your territory over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.
- [Staff a client's new site launch](../../prompts/13-company-workforce/site-launch.md): A launch-hiring plan for a client's announced store, warehouse, plant or office: the roles it posts for that kind of site, who else hires those roles in the metro, local base pay to quote and a dated work-back timeline for your pitch.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_top_companies_v3`, `build_news_filters_v3`, `get_signal_news_v3`, `get_account_id`, `accounts_hiring_timeline_v3`

Status: **tested live**. Prompt id: `signals-agency-triggers`.

</details>

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
