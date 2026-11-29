[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Enterprise talent risk register

> **A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| For the annual enterprise-risk review, an audit or risk committee, or the CHRO's quarterly risk update. Use "Critical-role risk register" for a role-by-role score in one location, and "Quarterly talent report on rivals" for a deeper look at named competitors. | CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 6–10 min | Hiring difficulty, Talent flow, Hiring demand, News signals, Location ecosystem, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Critical roles]` | Biostatistician, Clinical Research Associate, Data Scientist |
| `[Main country]` | Switzerland |
| `[Industry]` | Life Sciences |
| `[Talent competitors (optional)]` | Roche, Sanofi, Amgen |
| `[Internal data (optional)]` | voluntary attrition 11%; 40 open critical reqs; 3 roles with no successor |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my head of workforce risk drafting the enterprise risk register's talent risks. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Critical roles: [up to 4, e.g. Biostatistician, Clinical Research Associate, Data Scientist]
- Main country: [e.g. Switzerland]
- Industry: [e.g. Life Sciences]
- Talent competitors (optional): [e.g. Roche, Sanofi, Amgen]
- Internal data (optional): [e.g. "voluntary attrition 11%"]

STEPS
1. Find our company by website; if the match isn't the parent I meant, retry by name, show both and ask me.
2. Reported headcount (if none, use mine or say "coverage unknown"); one 24-month monthly talent-flow lookup ending with the default window: exits and exit rate (exits ÷ average tracked workforce × 100) for each 12 months; latest tracked workforce for coverage.
3. Top 10 companies we lose people to, without our subsidiaries, parent or former units; mark competitors.
4. Hiring difficulty for the critical roles in the main country, with top drivers.
5. Top 10 employers posting for the two hardest critical roles in the country, 20 rows each, last 12 months, without job boards, staffing firms, outsourcers or us; merge duplicates and subsidiaries into parents.
6. Country unemployment (with trend) and inflation, with their periods.
7. Industry news in the main country, last 90 days: layoffs, centre setups and expansions. Under 3 usable stories: widen to 180 days.
8. Rate each risk (editable defaults; not High or Medium = Low), plus a trend arrow:
   - Scarcity: any critical role High or Very High = High; Moderate = Medium.
   - Talent drain: one competitor or peer takes a net 2%+ of our 12-month exits (30+ moves) = High; 1–2% = Medium.
   - Exit trend: exit rate up 10%+ on the year before (relative) = High; within 10% = Medium; down 30%+ = "Low (verify)".
   - Competing demand (higher of the two roles): competitors or same-segment peers hold over half of the in-house top 10's postings = High; a quarter to a half = Medium.
   - Labour-market exposure: unemployment under 4% and inflation over 3% = High; one = Medium.
   - Market shocks: peer centre openings or new entrants = Medium; layoffs only = Low.

OUTPUT
- Bottom line: 2 sentences: how many risks are High and the one to escalate.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Talent risk register": Risk | Likelihood and trend | Evidence (one number, window) | Mitigation | Owner. Six rows, highest first.
- "Two risks to escalate", each with the decision needed; then "Opportunities" from layoffs.
- Gaps: impact needs internal data (cost of vacancy, succession cover, regretted attrition).
- Detail: the figures behind each rating, with windows.

RULES
- Without internal data, label ratings "market evidence" and leave impact to me; with it, add an Impact column and re-sort.
- Exit rates come from Draup-tracked profiles, never "our attrition rate".
- One-way bulk flows usually mean a transfer, divestiture or layoff wave: flag them, outside the drain rating.
- A measure Draup can't supply: rate "Unknown", never Low.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people tracked at the whole company ÷ reported headcount; warn under 30%. No percentages on fewer than 30 moves.
- News: state the window; the company must be the actor; drop duplicates, re-dated and mis-tagged stories; cuts "as reported", noting conflicts.
- Keep to about 550 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Talent risk register for [Our company]: rate scarcity of [Critical roles] in [Main country], talent drain to rivals, exit trend, competing demand, labour-market exposure and [Industry] shocks by likelihood and trend, with evidence, mitigation and owner.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the highest-rated risk, run "Critical-role risk register" for the critical roles with our bench and attrition added.
```

```text
Which locations account for most of our exits to [Competitor] over the last 12 months?
```

```text
Re-run the register for [Second country] and show which risks change.
```

```text
Turn the register into one slide for the risk committee, with the two escalations as the ask.
```

## Tips for better results

- Add your own attrition and succession data; the market view shows likelihood, but only your data shows impact.
- Keep the six risk rows fixed from year to year so the committee can see movement, not a new list each time.
- Layoffs at peers usually belong in Opportunities rather than Risks; they often loosen the market for your critical roles.
- Name your real talent competitors; the drain and demand rows are sharper when they track the employers you actually lose people to.

## Related prompts

- [Quarterly talent report on rivals](../../prompts/17-executive-briefings/quarterly-rival-report.md): A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.
- [Hardest roles to hire in my industry](../../prompts/14-industry-outlook/hard-roles.md): Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `search_talent_entities_v3`, `extract_entities`, `get_account_details_v3`, `accounts_talent_flow_workforce_trends_v3`, `accounts_talent_flow_insights_companies_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `talent_demand_top_companies_v3`, `get_location_ecosystem_analyze_locations_v3`, `build_news_filters_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `exec-talent-risk-register`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
