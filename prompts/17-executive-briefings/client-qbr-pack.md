[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Client market pack for a business review

> **A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a quarterly business review with a client you already serve. Use "Client hiring brief for a staffing pitch" before you win the account, and "A client's hardest roles to fill" when the client wants difficulty scores across many roles. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Company workforce, Hiring demand, Talent flow, Pay & rewards, Hiring difficulty |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Client]` | fabrikam.com |
| `[Roles we place]` | Maintenance Technician, Quality Engineer, Supply Chain Analyst |
| `[Client's main location]` | Cleveland |
| `[Our delivery data (optional)]` | 62 placements last quarter; average 41 days to fill |
| `[Context (optional)]` | client wants to cut agency spend 10% next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my account strategist at a staffing and RPO firm preparing a quarterly business review. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Client: [website, e.g. fabrikam.com]
- Roles we place: [up to 4, e.g. Maintenance Technician, Quality Engineer, Supply Chain Analyst]
- Client's main location: [city or country, e.g. Cleveland]
- Our delivery data (optional): [e.g. "62 placements last quarter; average 41 days to fill"]
- Context (optional): [e.g. "client wants to cut agency spend 10% next year"]

STEPS
1. Find the client by website; if the match is a subsidiary, brand or different organisation, retry by name, show both and ask me. Resolve roles and location.
2. The client's monthly job postings (exact Draup name; list subsidiaries posting separately), last 15 complete months, re-sorted by date: this quarter, last quarter and the same quarter a year ago, both changes, peak month.
3. Client postings per role we place, last 12 months, by 2–3 title key words (role names undercount at one employer), and their combined share of the client's total.
4. Top 8 companies the client loses people to (default talent-flow window), without its subsidiaries and parent; flag one-way flows (many exits, almost none back) as likely transfers or outsourcing, not competition.
5. In the main location, one lookup each for all placed roles: base pay (median, 10th–90th percentile, confidence, salaries) and hiring difficulty with its top driver.
6. Momentum (editable defaults), in this order, first match wins: "Slowing" if this quarter is more than 20% below both last quarter and a year ago; "Growing" if more than 20% above both; otherwise "Mixed".

OUTPUT
- Bottom line: 2 sentences: the client's hiring momentum and what it means for our account.
- Recommended next step: one proposal for the review (what, which role, why now) and the number behind it.
- "Client hiring at a glance": 4 bullets: postings this quarter (vs last quarter; vs a year ago); momentum; peak month; placed roles' share.
- "Our roles in the client's market": Role | Client postings, last 12 months | Median base pay (local; USD) | Difficulty (0–10, band; top driver).
- "Three talking points": fact → what it means for the client → what we offer.
- "Who they compete with for talent": one line, top 5 after removals, exits and net moves (window).
- Gaps: the client's vacancies, time-to-fill, offer declines and pay ranges aren't in Draup.
- Detail: monthly postings; removed or flagged flow rows with reasons; pay ranges with confidence and salaries.

RULES
- Client-ready: plain words, no internal terms.
- Keep our delivery data separate; never present it as Draup's.
- Postings are the client's advertised jobs, not hires.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Job postings: state the window on every count; compare equal windows. Company postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time; scores within 0.3 are a tie.
- Check your Draup licence before sharing Draup data with the client.
- Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
QBR pack for [Client]: postings this quarter vs last and a year ago, postings for [Roles we place], who it loses talent to, pay and difficulty in [Client's main location], three talking points and one proposal.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which other employers post most for [Role] in [Client's main location], so we can show the client who it competes with for candidates?
```

```text
Show the client's postings by month for [Role] over the last 15 months to time our capacity plan.
```

```text
Draft the QBR slide text for the three talking points. Check your Draup licence before publishing Draup data externally.
```

```text
Compare our average days to fill with each role's hiring difficulty and suggest which roles to reprice.
```

## Tips for better results

- Bring your own fill rates and time-to-fill; the pack is strongest when your delivery data sits next to the market view.
- A slowing client is often a chance to propose a smaller, harder-to-fill niche rather than to defend volume.
- Lead with the client's own numbers; they usually get more attention than market averages.
- Check your licence terms before leaving Draup figures with the client.

## Related prompts

- [Turn any answer into a slide](../../prompts/17-executive-briefings/answer-to-slide.md): One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.
- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [A client's hardest roles to fill](../../prompts/02-hiring-difficulty/client-hard-roles.md): For one client or prospect: what it posted most in your territory over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `search_talent_entities_v3`, `talent_demand_visualize_job_post_ym`, `talent_demand_top_companies_v3`, `accounts_talent_flow_insights_companies_v3`, `get_base_pay_compare_roles_v3`, `talent_dashboard_talent_hdi_analyze_roles`

Status: **tested live**. Prompt id: `exec-client-qbr-pack`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
