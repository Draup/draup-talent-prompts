[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Staff a client's new site launch

> **A launch-hiring plan for a client's announced store, warehouse, plant or office: the roles it posts for that kind of site, who else hires those roles in the metro, local base pay to quote and a dated work-back timeline for your pitch.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a client or prospect announces a new site and you want to pitch launch hiring. Use "Map a company's sites and new locations" to find announced sites first, "Trigger events that create staffing demand" to scan many companies for openings, and "Can this city staff our new centre?" when the centre is your own company's. | Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | News signals, Company workforce, Hiring demand, Pay & rewards, Business context |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Client]` | contosoretail.com |
| `[Site]` | new store near Savannah, Georgia (illustrative) |
| `[Roles we place (optional)]` | store leaders and department leads |
| `[Context (optional)]` | we staffed two store openings for another grocer |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my launch-hiring planner at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. contosoretail.com]
- Site: [type, place and opening date if known, e.g. "new store near Savannah, Georgia (illustrative)"; or "latest announced"]
- Roles we place (optional): [e.g. store leaders and department leads; default: all]
- Context (optional): [e.g. "we staffed two store openings for another grocer"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Announcement: openings news, last 12 months. Keep the story matching my site ("latest announced": the newest with a place and job number): date, place, type, job numbers. No match: use my description.
3. Roles: the client's top 15 titles, last 12 months with monthly counts, in the function running this site type (store: Retail Operations; warehouse: Supply Chain; plant: Manufacturing; office: the function I name). Merge grade and shift variants, drop junk, mark roles we place and note launch bursts (over a third of a title's postings in 1–2 months).
4. Local competition: top 15 employers posting those title key words in the launch metro, last 12 months, minus the client's name variants.
5. Pay to quote: match the top 4 titles to Draup roles, then local base pay for each; if the metro has no data, use the country and say so.
6. HR context: up to 8 Human Resources priorities on talent acquisition, newest first (date a fiscal quarter by its last month). Flag local hiring events, transfers or redeployment filling launch roles in-house.
7. Work-back timeline from the opening date (editable defaults): leaders 16 weeks out, supervisors and specialists 10, hourly roles 6, a final surge 2. No date: weeks before opening.

OUTPUT
- Bottom line: 2 sentences: the launch's size and timing, and our pitch.
- Recommended next step: one action with an owner and a date, and the number behind it. Name a function and title to approach, never a person.
- "Roles to staff": Role | Client postings (12 months) | Burst months | Local base pay (median, 10th–90th) | We place? Up to 8.
- "Local competition": top 5 local employers for these titles, staffing firms flagged.
- "Timeline": 4 dated rows.
- Gaps: Draup shows the client's posting mix across similar sites, not one site's role split.
- Detail: raw titles, employer list, pay sample sizes.

RULES
- If the announcement gives a job number, size the plan to it; never invent a split by role: show the posting mix.
- If an HR priority says launch roles are filled internally, lead the Bottom line with it and pitch surge capacity.
- Pay on under 30 salaries or Low confidence is indicative only; identical medians across roles, or a 10th percentile equal to the 90th, are placeholders, not rates.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, role and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range, how many salaries it rests on and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Job postings cover about the last 12 months and carry no pay. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- News: state the window (12 months here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported".
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables; at most 2 tables up front. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Launch-hiring plan for [Client]'s new [Site]: the announcement, roles it posts for this site type with burst months, top local employers for those roles, local base pay to quote, HR in-house signals and a work-back timeline.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Convert the pay table into hourly equivalents for the frontline roles, using the client's usual weekly hours.
```

```text
Which staffing firms post the same titles in the launch metro? Top 10 with posting counts.
```

```text
Run "When a client's hiring peaks" for the top 3 roles so the launch plan avoids the client's busiest months.
```

```text
Draft a one-page launch-support proposal outline from this plan. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Announcements often come 9–18 months before opening; the earlier you pitch, the more likely you staff leaders, not just the final surge.
- The client's posting mix across similar sites is a better guide to the role split than a guess from the announced job number.
- If local competitors for hourly roles are fuel, convenience and quick-service chains, pitch speed and shift flexibility rather than pay alone.

## Related prompts

- [Map a company's sites and new locations](../../prompts/13-company-workforce/site-map.md): The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- [When a client's hiring peaks](../../prompts/13-company-workforce/hiring-peaks.md): A 24-month posting calendar for up to 4 roles you fill at one client: repeating peak months, one-off bursts with their likely cause, quiet months and a surge factor, so you can time a pitch and plan recruiter capacity.
- [Trigger events that create staffing demand](../../prompts/15-talent-signals/agency-triggers.md): For staffing, RPO and search firms: a scored list of prospect companies in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with the evidence, an opening angle and the rival suppliers already posting for those roles.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `get_signal_news_v3`, `accounts_hiring_demand_category_v3`, `talent_demand_top_companies_v3`, `search_talent_entities_v3`, `get_base_pay_compare_roles_v3`, `get_account_priorities_v3`

Status: **tested live**. Prompt id: `company-site-launch`.

</details>

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
