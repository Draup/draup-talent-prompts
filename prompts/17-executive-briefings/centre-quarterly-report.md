[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Quarterly centre report for leadership

> **A fixed one-page quarterly report on a centre you already run: our tracked hires, exits and postings there against the same quarter last year, local market demand for the centre's roles, hiring difficulty and pay, new centres opening nearby, and a Green, Amber or Red call.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Every quarter for a centre or hub you already operate, as the standing page for its steering committee or the CHRO. Use "Is our current site getting harder?" for a one-off diagnostic of the local market, and "Quarterly talent report on rivals" when the subject is rivals rather than your own centre. | CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Talent flow, Company workforce, Hiring demand, Hiring difficulty, Pay & rewards, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Centre city]` | Bengaluru |
| `[Centre roles]` | Data Engineer, Software Development Engineer, Business Analyst, Cyber Security Analyst |
| `[Last quarter's page (optional)]` | paste last quarter's scorecard |
| `[Context (optional)]` | 2,400 staff; target 3,000 by June |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my centre-performance analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Centre city: [e.g. Bengaluru]
- Centre roles: [up to 4, e.g. Data Engineer, Software Development Engineer, Business Analyst]
- Last quarter's page (optional): [paste it to show movement]
- Context (optional): [e.g. "2,400 staff; target 3,000 by June"]

STEPS
1. Find our company by website; if the name returned is a subsidiary, brand, fuzzy match or different organisation, retry once by name, show both and ask me. Resolve the city and roles.
2. Our monthly talent flow in the city, default window: hires, exits, net, tracked workforce. Sum the window's last 3 months and the same months a year earlier. Then our Draup-tracked site workforce there (centre's main function).
3. Our postings for the centre roles in the city: last 3 complete months and the same months a year ago.
4. Market postings for those roles there, same windows, job boards excluded, with the IT-services and professional-services share.
5. Centre roles in the city, one lookup each: hiring difficulty with drivers; base pay (median, 10th–90th percentile, confidence, salaries).
6. Centre openings and expansions in the city, last 90 days: keep technology, capability, delivery and shared-services centres; drop factories, investor offices, duplicates and stories whose tagged company isn't the headline's.
7. Call the quarter (editable defaults), first match wins: Red if the hardest role is Very High, or our net tracked change is negative with the hardest role High; Amber if net is negative, our postings grew over 10 points faster than the market's, or 3+ centres opened nearby; otherwise Green. Under 30 tracked moves in the quarter: judge on postings, difficulty and openings; say so.

OUTPUT
- Bottom line: 2 sentences: the call and what to act on.
- Recommended next step: one action (owner, what, by when) and its number.
- "Centre scorecard": Measure | This quarter | Same quarter last year (or last page) | Change. Fixed rows: our tracked hires; tracked exits; net; our postings; market postings for centre roles; hardest role (0–10, band); median base pay, largest role (local; USD).
- "Around us": up to 5 rows: Company | Centre event | Date | Jobs or investment as reported.
- "Watch next quarter": 2 bullets, each with a number.
- Gaps: HR-system headcount, attrition, time-to-fill and offer declines aren't in Draup; tracked moves are a sample.
- Detail: monthly flow, postings, difficulty drivers, pay ranges, stories dropped.

RULES
- Keep rows, roles and windows fixed each quarter; flag changes above the table.
- Flow and postings cover different months: name both windows in headers.
- If the step 2 tracked workforce is under a third of the site workforce, mark flow rows "directional" and never call Red on them alone.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Site figures are Draup-tracked site workforce, not official headcount.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base pay in local currency, with USD at Draup's own exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence or 10th = 90th percentile = placeholder: say so.
- News: state the window; the company must be the actor; numbers "as reported". Never output individuals' names from news.
- Keep to about 500 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Quarterly page for our [Centre city] centre: our tracked hires, exits and postings vs a year ago, market demand for [Centre roles], hiring difficulty, pay, nearby centre openings (90 days) and a Green/Amber/Red call.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which employers posted most for our centre roles in [Centre city] this quarter, and which are IT-services or staffing firms?
```

```text
Where did the people who left our [Centre city] centre go? Show the top destination companies by moves, our own units removed.
```

```text
Compare this quarter's scorecard with [City], our second centre, on the same rows.
```

```text
Turn this page into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Paste last quarter's page each time; the movement column is what the committee usually reads first.
- Keep the same four roles every quarter, even if hiring shifts; change them once a year and say so.
- If tracked moves look small next to your real headcount, lean on postings and difficulty and treat the flow rows as a sample.
- A wave of new centres nearby often shows up in your exits a quarter or two later; note it even when the call is Green.

## Related prompts

- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Monthly talent market pulse for the CHRO](../../prompts/17-executive-briefings/monthly-pulse.md): A one-page monthly pulse for your industry and main country: layoffs and site openings at peers (deduplicated, as reported), demand for your key roles this month vs a year ago, a Loosening / Tightening / Mixed call, and three implications for hiring, retention and pay.
- [Is our current site getting harder?](../../prompts/04-location-strategy/site-health.md): A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `search_talent_entities_v3`, `accounts_talent_flow_workforce_trends_v3`, `get_account_key_locations`, `talent_demand_visualize_verticals_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `get_base_pay_compare_roles_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `exec-centre-quarterly-report`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
