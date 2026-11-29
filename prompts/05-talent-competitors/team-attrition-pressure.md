[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Rank our teams by attrition pressure

> **Your 3–5 teams ranked by external pull: each team's exits and attrition rate against your local or company-wide baseline, the company taking the biggest share of its leavers, whether the market for its main role is heating up, and a High / Elevated / Normal pressure call.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| For a quarterly retention review across the teams you support, when you need to decide where stay conversations and retention budget go first. Use "Talent flow for one function" to go deep on a single function, "Who we lose to and hire from" for the whole company, "Is a rival targeting our team?" when one named rival is the worry, "Is it rivals or the whole market?" when a team's leavers are spread thinly, and "Where we lose people, site by site" to rank your sites instead of teams. | HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership | In-house HR & TA | 6–10 min | Talent flow, Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Teams]` | Platform engineering: Software Development Engineer; Data science: Data Scientist; Inside sales: Sales Development Representative |
| `[Location (optional)]` | India |
| `[Job families (optional)]` | Software Developers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Teams: [3–5, each as team: main role, e.g. Platform engineering: Software Development Engineer]
- Location (optional): [one country or metro where these teams mostly sit, e.g. India; default: all]
- Job families (optional): [Draup's family per team, e.g. Software Developers]
- Context (optional): [e.g. "Q3 retention review"]

STEPS
1. Find our company by website; if the match is a subsidiary or another organisation, retry by name, show both and ask me. Resolve any location and each main role (nearest Draup role).
2. Latest tracked 12 months, unfiltered: reported headcount, whole-company exits and attrition rate. Coverage = (exits ÷ rate × 100) ÷ reported headcount. Then exits and rate for my location: the baseline (none: whole company). A place filter keeps only located moves: say what share of all exits it keeps.
3. Unless I gave families, list our top 10 job families in my location and match each team to 1–2; ask if ambiguous.
4. First 3 teams (offer the rest): exits and rate with the team's families and my location, then its top 10 destinations by exits.
5. Drop our parent, subsidiaries and own-brand rows, "Self Employed", unnamed rows and universities. Flag a one-way flow of hundreds (almost none back) as a possible transfer or divestiture and ask me; until I confirm, give that team's call both ways. Compute each team's ratio (team rate ÷ baseline) and its top destination's share of team exits.
6. Top 2 teams by ratio (others "not checked"): main-role postings in my location (none: worldwide), latest 12 months vs the 12 before. "Heating" at +10% or more, "Cooling" at −10% or less, else "Flat" (editable defaults).
7. Top team: the 20 biggest employers posting its main role there (job boards out; flag staffing and IT-services firms); mark its destinations among them.

OUTPUT
- Bottom line: 2 sentences: which team faces the most external pull, from whom, and what it means for retention this quarter.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Attrition pressure by team": Team | Exits, rate (ratio) | Top destination (share) | Market for main role | Pressure. Sorted by pressure, then ratio.
- "Who pulls from [top team]": Company | Exits to them | Hires from them | Their postings, 12 months. Top 5.
- Gaps: Draup can't see exit reasons, regretted leavers or offers.
- Detail: window, families, baseline, coverage, rows removed, postings.

RULES
- Pressure, first match wins (editable defaults): "Too thin to rank" under 30 team exits (counts only, ranked last; if all teams are, rerun without the location and say so); "High" at a ratio of 1.5+, or 1.25+ with one destination taking 25%+ of exits (10+); "Elevated" at 1.25+, or one destination taking 25%+ (10+); else "Normal". "Heating" moves a team up one level: say so.
- Ratios within 0.1 tie: order by exits. A team with no family match is "unknown": keep it, never rank it first.
- Never divide a team's or location's exits by whole-company headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, job family, place and company to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every team, role, place and company came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if coverage is under 30% ("about full" above 100%). No percentages on fewer than 30 moves.
- Postings: last 12 months unless I give dates; flag staffing firms and merge duplicate names.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Rank [Teams] at [Our company] (optional [Location]) by attrition pressure from Draup: each team's exits and rate vs our baseline, its biggest destination, demand trend for its main role, and a High / Elevated / Normal call.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the next two teams on the same baseline and add them to the table.
```

```text
For the team under most pressure, split its exits by experience bands of 0–4, 5–10 and 11+ years.
```

```text
Run "Head-to-head with one rival" for the company taking the biggest share of our top team's leavers.
```

```text
Compare our employer-brand scores with the company taking most of our top team's leavers, and list up to 3 themes where it scores 0.5 or more higher.
```

```text
Turn this into a one-page retention brief for the business-unit leadership team, with one action per team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Name each team by the role most of its people hold; the prompt maps that role to Draup's job families, so check the families it picked before you share the ranking.
- A team can show high attrition while the market for its role is cooling; that often points to internal causes such as managers, workload or career paths rather than outside pull.
- The company taking most of a team's leavers is not always a big poster of jobs; many moves happen through referrals and direct approaches, so watch the flow, not just the ads.
- Run it each quarter with the same teams and location so the pressure calls can be compared over time.

## Related prompts

- [Talent flow for one function](../../prompts/05-talent-competitors/function-flow.md): Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.
- [Quarterly talent review for my business unit](../../prompts/17-executive-briefings/bu-quarterly-review.md): A fixed-layout quarterly talent pack for one business unit: the function's hires, exits and net by quarter and year, where its leavers went, external difficulty and pay for its 3 critical roles, who else is hiring them, a status per section and three asks for the BU leader.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `extract_entities`, `search_talent_entities_v3`, `get_account_details_v3`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_top_metrics_v3`, `accounts_talent_flow_insights_companies_v3`, `talent_demand_visualize_verticals_v3`, `talent_demand_top_companies_v3`

Status: **tested live**. Prompt id: `rivals-team-attrition-pressure`.

</details>

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
