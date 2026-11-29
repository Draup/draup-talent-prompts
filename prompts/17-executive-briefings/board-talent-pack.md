[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Assemble the quarterly board talent pack

> **A two-page quarterly board pack on fixed windows: a scorecard of you against 2 peers (hiring, exits, growth, postings), a market call, three rated talent risks, the quarter's events and three asks, under a single Bottom line.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Each quarter, when the board or people committee wants one pack rather than separate pages. Use "Board workforce scorecard against peers" for the full scorecard with brand scores and a third peer, "Monthly talent market pulse for the CHRO" for the monthly market read, and "Enterprise talent risk register" for all six risks with owners. | CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner | In-house HR & TA | 6–10 min | Talent flow, Company workforce, Hiring demand, Hiring difficulty, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Peers]` | cvshealth.com, elevancehealth.com |
| `[Industry]` | Healthcare Insurance |
| `[Main country]` | United States of America |
| `[Critical roles]` | Actuarial Analyst, Data Scientist |
| `[Previous pack (optional)]` | last quarter's two tables |
| `[Context (optional)]` | our HR system shows 10% voluntary attrition |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as the CHRO's chief of staff assembling the quarterly board talent pack. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [2 websites, e.g. cvshealth.com, elevancehealth.com — skip if you saved talent competitors]
- Industry: [e.g. Healthcare Insurance]
- Main country: [full name, e.g. United States of America]
- Critical roles: [up to 3, e.g. Actuarial Analyst, Data Scientist]
- Previous pack (optional): [last quarter's tables]
- Context (optional): [e.g. "HR system: 10% voluntary attrition"]

STEPS
1. Find each company by website; if a match is a subsidiary or different organisation, retry once by name, show both and ask me; drop any peer that is us.
2. One set of windows for every page: flow, the 12 months ending about 3 months ago; postings, the last 12 complete months and the 12 before; news, 90 days.
3. Per company: reported headcount and monthly talent flow (ours 24 months, peers 12). Base = average of starting and ending tracked workforce; hiring rate = hires ÷ base; exit rate = exits ÷ base; growth = ending ÷ starting − 1; coverage = ending ÷ reported headcount. If one month's exits are more than 3 times that company's median month (editable default), check where those people went: a one-way move to one organisation (a sale, transfer or outsourcing deal) is shown separately, and exit rate, exit trend and growth are given with and without it; rate on the "without" figures.
4. Postings for all three companies, both windows.
5. Top 10 companies we lost people to, without our own units and one-way bulk flows.
6. Hiring difficulty for the critical roles in the country.
7. Monthly postings for the critical roles together, last 15 complete months: latest 3 months vs the same 3 a year ago.
8. News, 90 days: one lookup for the industry in the country (layoffs, centre setups and expansions) and one for us and the peers by name (any category: cuts, acquisitions, leadership changes, openings). Stories from other parts of the industry (e.g. health insurers when we are a property insurer) go after ours and count towards the market rating only if I say they compete with us for talent.
9. Ratings (editable defaults; first match wins; missing = Unknown, never Low):
   - Scarcity: any critical role High or Very High = High; Moderate = Medium; else Low.
   - Exit trend: our exit rate up 10%+ on the prior year (relative) = High; down 10%+ = Low; else Medium.
   - Drain: one peer or rival takes a net 2%+ of our exits (30+ moves) = High; 1–2% = Medium; else Low.
   - Market: cuts plus postings down 10%+ = Loosening; openings outnumber cuts, or postings up 10%+ = Tightening; else Mixed.

OUTPUT
- Bottom line: 2 sentences for the whole pack: where we stand against peers, and the one thing to act on.
- Recommended next step: one action (owner, what, by when) and its number.
- "Page 1: Scorecard": Measure | Us | Peer 1 | Peer 2. Rows: hiring rate %; exit rate %; growth %; postings, last 12 months (change %). Arrows if given a previous pack.
- "Page 2: Market and risks": Item | Rating | Evidence (number, window). Rows: market; scarcity; exit trend; drain.
- "This quarter's events": up to 5 news rows (date, company, what, size as reported).
- "Three asks of the board", each tied to a row.
- Gaps: tracked rates don't replace HR-system attrition; brand and pay sit in "Board workforce scorecard against peers" and "Pay brief for the remuneration committee".
- Detail: per-company flow and coverage, exit destinations, difficulty, monthly postings.

RULES
- Keep rows, peers and windows fixed; flag any change.
- Ties (editable defaults): rates within 10% (relative) or growth within 1 point = "in line".
- Latest month's hires under half the five-month average: say it is still filling in.
- HR-system figures (Context) stay out of the tables.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, industry, place and company to Draup's exact name first and say which name was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name or role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Talent flow counts job moves, not people: print the window. Coverage uses the whole company; under 30%, rates are "directional". No percentages on under 30 moves.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Postings: no job boards; merge duplicate names.
- News: the company must be the actor; drop duplicates and mis-tags; cuts "as reported". Never output individuals' names.
- Keep to about 650 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Quarterly board talent pack for [Our company] vs [Peers] in [Main country]: one scorecard (hiring, exit rate, growth, postings), a market call, scarcity, exit-trend and talent-drain ratings for [Critical roles], the quarter's events and three asks.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add employer-brand scores and a third peer by running "Board workforce scorecard against peers" on the same windows.
```

```text
For the highest-rated risk, give me the evidence in more detail and a mitigation with an owner.
```

```text
Turn the pack into two slides with action titles and a source line. Check your Draup licence before publishing Draup data externally.
```

```text
Prepare the 5 questions directors are most likely to ask about this pack, with a one-line answer each.
```

## Tips for better results

- Agree the peers, roles and windows with the board secretary once a year; a pack that changes shape every quarter hides movement.
- Paste last quarter's tables each time so the arrows show change rather than a fresh snapshot.
- Your own HR-system attrition usually belongs beside the pack, not inside it; Draup's rates are for comparing companies on a like-for-like basis.
- If the latest month looks unusually quiet for every company, it is often still filling in; check before calling a slowdown.

## Related prompts

- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [Monthly talent market pulse for the CHRO](../../prompts/17-executive-briefings/monthly-pulse.md): A one-page monthly pulse for your industry and main country: layoffs and site openings at peers (deduplicated, as reported), demand for your key roles this month vs a year ago, a Loosening / Tightening / Mixed call, and three implications for hiring, retention and pay.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.
- [Industry talent outlook for the board](../../prompts/14-industry-outlook/board-outlook.md): A board-ready industry talent outlook on one page: where the industry sits in the hiring league, its pulse against the whole market, who is growing and shrinking (and why), what peers prioritise for people, three headline messages, the risks to your plan and a slide version.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `search_talent_entities_v3`, `extract_entities`, `get_account_details_v3`, `accounts_talent_flow_workforce_trends_v3`, `accounts_talent_flow_insights_companies_v3`, `talent_demand_visualize_verticals_v3`, `talent_dashboard_talent_hdi_analyze_roles`, `talent_demand_visualize_job_post_ym`, `build_news_filters_v3`, `get_signal_news_v3`

Status: **tested live**. Prompt id: `exec-board-talent-pack`.

</details>

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
