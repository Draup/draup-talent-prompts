# Executive briefings

Board packs, quarterly talent reports, decision memos and slide versions of any answer.

## Board brief on a talent market

- **id:** `exec-board-market-brief`
- **What you get:** A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- **Use it when:** Before a board, people-committee or ExCo meeting that asks "can we get the talent this strategy needs?". Use "Location decision memo" instead when leadership must pick one site, "Quarterly talent report on rivals" when the question is about competitors rather than markets, and "Board Q&A prep for a talent paper" once the brief is drafted.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 6–10 min
- **Inputs:** Roles (e.g. Data Engineer, Cloud Architect); Markets (e.g. Hyderabad, Warsaw, Dallas); Strategic context (e.g. we plan to add 120 data and cloud roles over the next 2 years); Audience (optional) (e.g. board people committee)

### Detailed prompt

```text
Act as my talent-market analyst preparing a board paper. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 roles in one family, e.g. Data Engineer, Cloud Architect]
- Markets: [up to 3 cities or countries, e.g. Hyderabad, Warsaw, Dallas]
- Strategic context: [the plan, e.g. "add 120 data and cloud roles over the next 2 years"]
- Audience (optional): [e.g. board people committee; default: non-HR directors]

STEPS
1. Resolve roles and markets to Draup's exact names.
2. Per market, one lookup each for all roles: talent size (95% range, growth/yr, projected); hiring difficulty with drivers; base pay (median, 10th–90th percentile, confidence, salaries, USD). Roles shown as "fewer than 50" or missing: label "thin data", leave out of the pool and the rating.
3. Per market, monthly postings for the roles together (each posting counted once), last 24 complete months, re-sorted by date: last 12 months vs the 12 before (growth %) and peak month.
4. Show any planned hiring number as a share of each market's combined pool (sum of role estimates); if hires are split by market, use each market's share.
5. Rate each market (editable defaults), in this order, first match wins: Constrained if the hardest role is Very High or planned hires exceed 5% of the pool (or of one role's pool, if hires are split by role); Attractive if every role is Moderate or easier and more than half show projected supply growth of 3%+ a year (with two roles, both; no growth figure = not growing); otherwise Workable. No scored role: "Not rated".

OUTPUT
- Bottom line: 2 sentences: can we get this talent, where, and how hard it will be.
- Recommended next step: one action (who, what, by when), then the ask as one sentence starting "We ask the board to…".
- "Three things the board should know": 3 bullets, message → number → so what.
- "Exhibit: markets at a glance": Market (rating) | Combined talent pool (95% range) | Hardest role (0–10, band) | Median base pay, main role (USD) | Postings, last 12 vs previous 12 months.
- "Risks and how we'd manage them": 2–3 bullets, each tied to a number.
- Gaps: what directors may ask that Draup can't answer (time-to-fill, offer acceptance, total pay).
- Detail: Role | Market | Talent size (95% range; growth) | Difficulty (band, top driver) | Median base pay (local, USD; 10th–90th; confidence).

RULES
- Never rank markets on pay alone: a cheap Constrained market is not the recommendation.
- Overlapping 95% ranges mean the supply gap isn't proven: say "similar".
- Under 100 postings in a window: counts only, no growth %.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years). Skill or experience filters shrink the pool and drop the growth figure: say which applied.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time; scores within 0.3 are a tie.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Job postings: state the window on every count; growth compares two equal windows.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Board brief on [Roles] in [Markets] for [Strategic context]: talent pool, projected growth, hiring difficulty, base pay and 24-month demand trend per market; three board messages, one exhibit, risks and one decision to ask for.
```

### Follow-ups

- Add a fourth market, [Market], and re-rate all four on the same thresholds.
- For the Constrained market, which employers post most for these roles in the last 12 months, with staffing firms flagged?
- Turn the exhibit and the three messages into a single slide with speaker notes.
- Write a 150-word cover note for the board pack summarising this brief. Check your Draup licence before publishing Draup data externally.

### Tips

- Put the real hiring number in Strategic context; the share-of-pool test is often what turns a vague 'talent is tight' into a decision.
- Keep the role list to one family; mixing very different roles makes the combined pool hard to interpret.
- Boards remember three messages, not twelve numbers; edit the messages before you edit the tables.
- Re-run it before each board cycle with the same inputs so directors see the trend, not just a snapshot.

## Quarterly talent report on rivals

- **id:** `exec-quarterly-rival-report`
- **What you get:** A quarterly one-pager on up to 3 talent competitors: job postings this quarter vs last quarter and a year ago, tracked hires, exits and net change, the 12-month talent flow between each rival and you, and the quarter's layoffs, site openings and leadership changes, each with a "so what".
- **Use it when:** At each quarter close, for the ExCo or people committee. Use "Board workforce scorecard against peers" for the standing KPI page with rates and brand scores, "Hiring and attrition rates vs rivals" for a one-off 12-month benchmark, and "Enterprise talent risk register" when you need to turn rival moves into owned risks. For a centre you run, use "Quarterly centre report for leadership".
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. fabrikam.com); Rivals (e.g. contosobeauty.com, adatumgoods.com, bestforyouorganics.com); Quarter (optional) (e.g. last 3 complete months); Context (optional) (e.g. we are opening a second R&D site in Cincinnati next year)

### Detailed prompt

```text
Act as my talent-intelligence lead writing the quarterly rivals report. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Rivals: [up to 3 websites, e.g. contosobeauty.com, adatumgoods.com, bestforyouorganics.com — skip if you saved talent competitors]
- Quarter (optional): [default: the last 3 complete months for postings]
- Context (optional): [e.g. "we open a second R&D site next year"]

STEPS
1. Find each company by website and check the name returned is the one I meant; if it is a subsidiary, fund, brand or different organisation, retry by name, show both and use the parent's exact Draup name. More than 3 rivals: do 3 and offer the rest.
2. Rivals and us: monthly postings, last 15 complete months, re-sorted by date: this quarter, last quarter and the same quarter a year ago, with both changes.
3. Each rival: reported headcount; monthly talent flow for the 6 months ending about 3 months ago: hires, exits and net per 3-month block, and coverage.
4. Our talent flow for the default 12 months, filtered to the rivals: moves each way and net; keep only the named rivals.
5. News for the rivals, last 90 days: layoffs, centre setups and expansions, leadership changes, acquisitions. If 20 come back or a rival has none, run one lookup per missing rival.
6. Signal per rival (editable defaults), in this order, first match wins: Accelerating if postings rose more than 10% on last quarter and net tracked change is positive; Pulling back if postings fell more than 10% or it announced job cuts; otherwise Steady. No flow data: judge on postings and news; say so. Add "below last year" if over 25% under a year ago.

OUTPUT
- Bottom line: 2 sentences: which rival moved most this quarter and what it means for our hiring or retention.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Rival scorecard": Rival (signal) | Postings this quarter (vs last quarter; vs a year ago) | Tracked hires – exits = net | Net moves with us, 12 months | Biggest event. Our company last, for reference (postings and moves only).
- "What changed this quarter": one line per rival: event (date, numbers as reported) → what it means for us.
- "Watch next quarter": 2 bullets.
- Gaps: what to check internally (exits to these rivals, offers lost to them, pay gaps).
- Detail: monthly postings, hires and exits per company; coverage.

RULES
- Postings and talent flow cover different months: name them in every column header.
- Set aside the latest month if its hires are under half the five-month average (incomplete), and treat a month with over twice the average hires as a seasonal graduate or intern intake: say so and judge net change without its excess.
- A flow of hundreds one way and almost none back is usually a transfer, deal or layoff wave: flag it, not competition.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people tracked at the whole company ÷ reported headcount; warn under 30%. No percentages on fewer than 30 moves.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- People data is aggregate only: report leadership changes as counts, roles and levels. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Quarterly report on [Rivals] vs [Our company]: postings this quarter vs last quarter and a year ago, tracked hires and exits, 12-month talent flow with us, layoffs, openings and leadership changes; scorecard plus what changed.
```

### Follow-ups

- For the Accelerating rival, which functions and locations are behind the jump in postings this quarter?
- Show the same scorecard for the previous quarter so I can see the direction of travel.
- Which of our locations lose most people to [Rival] over the last 12 months of talent flow?
- Draft the ExCo summary paragraph for this report. Check your Draup licence before publishing Draup data externally.

### Tips

- Keep the same 3 rivals every quarter; the report earns its value when people can compare quarter to quarter.
- Postings move within weeks of a decision while talent flow lags by about a quarter; read them together, not as the same signal.
- A rival cutting jobs while still posting heavily is often reshaping, not shrinking; check which functions the postings sit in.
- Add your own exit-interview counts to Context so the 'net moves with us' column can be checked against your HR data.

## Quarterly centre report for leadership

- **id:** `exec-centre-quarterly-report`
- **What you get:** A fixed one-page quarterly report on a centre you already run: our tracked hires, exits and postings there against the same quarter last year, local market demand for the centre's roles, hiring difficulty and pay, new centres opening nearby, and a Green, Amber or Red call.
- **Use it when:** Every quarter for a centre or hub you already operate, as the standing page for its steering committee or the CHRO. Use "Is our current site getting harder?" for a one-off diagnostic of the local market, and "Quarterly talent report on rivals" when the subject is rivals rather than your own centre.
- **Best for:** CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. northwindhealth.com); Centre city (e.g. Bengaluru); Centre roles (e.g. Data Engineer, Software Development Engineer, Business Analyst, Cyber Security Analyst); Last quarter's page (optional) (e.g. paste last quarter's scorecard); Context (optional) (e.g. 2,400 staff; target 3,000 by June)

### Detailed prompt

```text
Act as my centre-performance analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Centre city: [e.g. Bengaluru]
- Centre roles: [up to 4, e.g. Data Engineer, Software Development Engineer, Business Analyst]
- Last quarter's page (optional): [paste it to show movement]
- Context (optional): [e.g. "2,400 staff; target 3,000 by June"]

STEPS
1. Find our company by website; if the name returned is a subsidiary, brand, loose name match or different organisation, retry once by name, show both and ask me. Resolve the city and roles.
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
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Site figures are Draup-tracked site workforce, not official headcount.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base pay in local currency, with USD at Draup's own exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence or 10th = 90th percentile = placeholder: say so.
- News: state the window; the company must be the actor; numbers "as reported". Never output individuals' names from news.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Quarterly page for our [Centre city] centre: our tracked hires, exits and postings vs a year ago, market demand for [Centre roles], hiring difficulty, pay, nearby centre openings (90 days) and a Green/Amber/Red call.
```

### Follow-ups

- Which employers posted most for our centre roles in [Centre city] this quarter, and which are IT-services or staffing firms?
- Where did the people who left our [Centre city] centre go? Show the top destination companies by moves, our own units removed.
- Compare this quarter's scorecard with [City], our second centre, on the same rows.
- Turn this page into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Paste last quarter's page each time; the movement column is what the committee usually reads first.
- Keep the same four roles every quarter, even if hiring shifts; change them once a year and say so.
- If tracked moves look small next to your real headcount, lean on postings and difficulty and treat the flow rows as a sample.
- A wave of new centres nearby often shows up in your exits a quarter or two later; note it even when the call is Green.

## Location decision memo

- **id:** `exec-location-decision-memo`
- **What you get:** A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for.
- **Use it when:** Leadership must sign off a site for a new team or centre and wants one page, not a deck. Use "Two cities head to head" or "Shortlist cities for a new hub" first if you are still finding candidates, and "Own centre or partner: decision memo" once the city is set and the question is build or outsource.
- **Best for:** CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Candidate cities (e.g. Guadalajara, Bogotá, Kuala Lumpur); Team (e.g. 25 Financial Analysts, 15 Accountants); Timeline (e.g. fully staffed within 12 months); Comparison location (optional) (e.g. Dallas, where the work sits today); Must-haves (optional) (e.g. Spanish-speaking, overlap with US Central time)

### Detailed prompt

```text
Act as my location-strategy adviser writing a decision memo. Use Draup for Talent for every fact.

INPUTS (edit these)
- Candidate cities: [2–3 cities, e.g. Guadalajara, Bogotá, Kuala Lumpur]
- Team: [up to 3 roles with headcount, e.g. 25 Financial Analysts, 15 Accountants]
- Timeline: [e.g. fully staffed within 12 months]
- Comparison location (optional): [where the work sits today, e.g. Dallas]
- Must-haves (optional): [e.g. Spanish-speaking, overlap with US Central time]

STEPS
1. Resolve cities and roles to Draup's exact names.
2. Per city, one lookup each for all roles: talent size (95% range, growth/yr, projected) and hiring difficulty with drivers. If a role shows no size or only "fewer than 50", use the country figure and label it.
3. Base pay: one lookup per role across all cities and the comparison location (median, 10th–90th percentile, confidence, USD; no salary counts here: say so). No city row, or a placeholder: use the country and label it.
4. Team cost per city: headcount × median base pay, summed, in USD; show the saving or premium versus the comparison location.
5. Competition: postings for these roles in each city, last 12 months (sum across industries), and the share from IT-services and professional-services employers.
6. One side-by-side lookup for the cities and their countries: unemployment, cost-of-living index, corporate tax, crime index.
7. Score each city (editable defaults) on its tightest role (that role's headcount ÷ its pool): under 2% Green, 2–5% Amber, over 5% Red; hardest role Very High = Red, High = Amber. Recommend the cheapest city with no Red, never on placeholder or missing pay; if all have a Red, the least risky, with a mitigation.

OUTPUT
- Bottom line: 2 sentences: the recommended city and why; name any must-have it may fail.
- Recommended next step: the decision to request ("Approve [city] for [team] by [date]") and one action with owner.
- "Options compared": City | Tightest role, share of its pool (R/A/G) | Hardest role (0–10, band) | Annual base cost (USD; vs comparison) | Postings, last 12 months.
- "Why [city]": 3 bullets, fact → implication.
- "Risks and mitigations": up to 3 bullets.
- Gaps: rents, incentives, visas, labour law and language skills are not in Draup.
- Detail: Role | City | Talent size (range; growth) | Difficulty (drivers) | Median base pay (local, USD, 10th–90th, confidence); then country basics.

RULES
- Must-haves Draup can't measure go in the memo as assumptions, never as scores.
- Write "annual base pay only" next to every cost figure.
- Call a band good or bad only when the direction is clear (lower crime is better).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Postings: last 12 months; separate IT-services and consulting employers from in-house hirers.
- Label every location figure city or country; tax and inflation are country figures. No city-level data: use the country and say so.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Decision memo: put [Team] in one of [Candidate cities] within [Timeline]. Compare talent pool, hiring difficulty, annual base-pay cost vs [Comparison location], local competition and country basics; recommend one, list risks and the decision to take.
```

### Follow-ups

- Add [City] as a fourth option and re-score all four.
- For the recommended city, which employers post most for these roles, and which of them are IT-services or staffing firms?
- Show junior, mid and senior availability for [Role] in the recommended city.
- Turn this memo into one slide for the executive committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Give real headcount per role; the tightest role's share of its own pool often does most of the work in this memo.
- A large share of postings from IT-services and consulting firms usually means you compete with vendors for the same people; that is worth a sentence in the risks.
- Keep must-haves that Draup can't measure in the memo as explicit assumptions so the committee sees them.
- If a city falls back to country figures for several roles, treat its scores as provisional and say so in the recommendation.

## Own centre or partner: decision memo

- **id:** `exec-captive-or-partner-memo`
- **What you get:** A one-page memo on whether to staff a block of work in one city with your own centre or an outsourcing partner: talent pool and difficulty per role, your own annual base-pay cost, how strongly service providers already hire these roles there, what peers do, a lean with the reasons, risks and the decision to take.
- **Use it when:** Leadership has picked (or nearly picked) a city and must choose between building its own centre and handing the work to an IT-services or outsourcing partner. Use "Location decision memo" when the open question is which city, and "Who could build our centre for us?" to shortlist partner firms once the lean is partner.
- **Best for:** CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Work to place (e.g. accounts payable and general ledger); Team (e.g. 40 Accounts Payable Administrators, 15 General Ledger Accountants); City (e.g. Krakow); Timeline (e.g. live within 9 months); Peers (optional) (e.g. proseware-bank.com, litwarepay.com); Context (optional) (e.g. a partner already runs our payroll)

### Detailed prompt

```text
Act as my location-strategy adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- Work to place: [function or workload, e.g. accounts payable and general ledger]
- Team: [up to 3 roles with headcount, e.g. 40 Accounts Payable Administrators, 15 General Ledger Accountants]
- City: [e.g. Krakow]
- Timeline: [e.g. live within 9 months]
- Peers (optional): [up to 2 websites, e.g. proseware-bank.com, litwarepay.com]
- Context (optional): [e.g. "a partner already runs our payroll"]

STEPS
1. Resolve the workload, city and roles. A role showing only "fewer than 50" or no pay: use the country figure or the closest established role, labelled. Find each peer by website; if the name returned is a subsidiary, loose name match or different organisation, retry once by name, show both and ask me.
2. Own-centre case, one lookup each for all roles in the city: talent size (95% range, growth/yr, projected), hiring difficulty with drivers, base pay (median, 10th–90th percentile, confidence, salaries). Team cost = headcount × median, local and USD.
3. Partner bench: these roles' postings in the city, last 12 months, with the IT-services, professional-services and outsourcing share; then the top 15 posting employers, job boards and aggregators removed, duplicates merged, service providers and staffing firms marked.
4. Per peer: vendors with active engagements in this workload delivered from the city (names, counts); and any Draup-tagged capability centre it runs there for this function (check up to 25 sites), with tracked site workforce.
5. Lean (editable defaults), first match wins: "Partner first" if any role's hires exceed 5% of its own pool, any role is Very High, or the timeline is under 6 months; "Own centre" if headcount is 50+, every role is under 2% of its pool and none is above High; otherwise "Partner builds, we take over later". A role with no pool or pay is unknown: never "Own centre".

OUTPUT
- Bottom line: 2 sentences: the lean, why, and its biggest assumption.
- Recommended next step: the decision to request, plus one action (owner, date).
- "Own centre vs partner": Factor | What Draup shows | Favours. Rows: tightest role's share of its pool; hardest role (0–10, band); own-team annual base cost (USD); partner bench; peer practice; timeline fit.
- "Why this lean": 3 bullets: fact → implication.
- "Risks and mitigations": up to 3.
- Gaps: vendor rates, transition costs, contracts, rents, incentives and labour law aren't in Draup; get two partner quotes.
- Detail: per-role size, difficulty drivers and pay (range, confidence, salaries); employer list; peer engagement rows.

RULES
- Draup has no vendor prices: never call the partner route cheaper or dearer.
- If service providers post over half these roles' local postings, say an own centre competes with them for people.
- A vendor's workload and delivery-city lists cover all its work for that company: say so where it matters.
- Peers' choices are context, not proof.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base pay in local currency, with USD at Draup's own exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence or 10th = 90th percentile = placeholder: use the country figure, labelled.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount. Site figures are Draup-tracked, not official headcount.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Own centre or partner for [Work to place] in [City]: pool and difficulty for [Team], our annual base-pay cost, service providers' share of local postings, what [Peers] do, a lean with reasons, risks and the decision.
```

### Follow-ups

- Shortlist the outsourcing partners most active for [Work to place] in [City], with their local workforce and delivery cities.
- Re-run the lean with [Headcount] instead, and show which factor changes.
- Compare the same team in [Second city] on the same table.
- Turn this memo into one slide for the executive committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Bring two partner quotes to the meeting; the memo deliberately leaves vendor prices to them.
- If service providers dominate local postings, an own centre often pays a premium to attract the same people; plan for it in the business case.
- "Partner builds, we take over later" is often the safer answer when one role is tight but the rest of the team is easy.
- Re-check the lean if the timeline moves; a short timeline usually tips it towards a partner.

## Workforce plan memo for a new capability

- **id:** `exec-new-capability-memo`
- **What you get:** A leadership memo for standing up a new capability in one location: the role mix, how big and how contested each pool is, a build-buy-borrow route per role, the annual base-pay budget (median and a 90th-percentile case for contested roles), a quarter-by-quarter hiring plan and the headcount ask.
- **Use it when:** The business wants a new capability (generative AI, cyber, data, a new product line) and HR must say what it takes before budgets are set. Use "Build, buy or borrow a capability" for the deeper sourcing decision on a single role, and "Location decision memo" when the open question is where, not what.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 6–10 min
- **Inputs:** Capability (e.g. generative AI engineering); Team (optional) (e.g. 30 people: 10 Machine Learning Engineers, 8 Data Engineers, 6 Data Scientists, 6 AI engineers); Location (e.g. Lisbon); Timeline (e.g. 12 months); Current bench (optional) (e.g. 12 data engineers in Porto we could reskill)

### Detailed prompt

```text
Act as my strategic workforce planner writing a capability memo for the executive team. Use Draup for Talent for every fact.

INPUTS (edit these)
- Capability: [e.g. generative AI engineering]
- Team (optional): [up to 5 roles with headcount, e.g. 10 Machine Learning Engineers, 8 Data Engineers, 6 Data Scientists, 6 AI engineers]
- Location: [one city or country, e.g. Lisbon]
- Timeline: [e.g. 12 months]
- Current bench (optional): [people we could reskill, e.g. 12 data engineers in Porto]

STEPS
1. No team given: propose up to 5 Draup roles and headcounts, mark them "assumed" in every table and continue.
2. Resolve roles and location. If an emerging title shows only "fewer than 50" or no pay, use the closest established role and say so.
3. One lookup each, all roles, in the location: talent size (95% range, growth/yr, projected), hiring difficulty with drivers, base pay (median, 10th–90th percentile, confidence, reported salaries; under 30 salaries = indicative only).
4. Competition: postings for the roles in the location, last 12 months (sum across industries) with the IT-services and consulting share; then the top 8 posting employers.
5. Feasibility per role (editable defaults), in this order, first match wins: Hard if planned hires exceed 5% of the pool, difficulty is Very High, or there is no pool figure; Stretch at 2–5% or High difficulty; otherwise Comfortable.
6. Route per role: Buy for Comfortable; Build where my bench holds an adjacent role (my judgement: say so); Borrow (contractors or IT-services partners already hiring these roles locally) for Hard roles or anything needed within 6 months.
7. Budget: headcount × median base pay, summed (local and USD), plus a 90th-percentile case for Hard and Stretch roles. Placeholder or under-30-salary city pay: use the country figure if it rests on more salaries, labelled; if both are thin, keep it marked indicative. Phase hires by quarter: leads and Comfortable roles first.

OUTPUT
- Bottom line: 2 sentences: is the capability buildable here in time, and the biggest constraint.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "The ask": headcount, annual base-pay budget (median and 90th-percentile case), timeline, contractor share.
- "Team plan": Role | Headcount | Feasibility (share of pool) | Route | Median base pay (local; USD).
- "Where it is tight": up to 3 bullets, one number each.
- "Phasing": one line per quarter.
- Gaps: internal data that would sharpen this (bench skills, time-to-fill, offer acceptance).
- Detail: Role | Talent size (range; growth) | Difficulty (band, top driver) | Pay range (confidence; salaries); then the top posting employers with type.

RULES
- The budget is annual base pay only: no bonus, equity, benefits or on-costs.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Employer lists: leave out job boards and aggregators, flag staffing firms, mark IT-services and consulting firms, and merge duplicate names.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Memo to stand up [Capability] in [Location] within [Timeline]: role mix, pool size and difficulty per role, build-buy-borrow route, annual base-pay budget (median and 90th-percentile case), quarterly hiring plan and the headcount ask.
```

### Follow-ups

- Run the same plan in [Second location] and compare budget and feasibility side by side.
- For the Hard roles, which adjacent roles could we reskill from, using Draup's skill lists?
- Show junior, mid and senior availability for [Role] in [Location] so we can set the seniority mix.
- Turn "The ask" and "Team plan" into one slide for the budget meeting.

### Tips

- Give the team you actually want; when you leave it blank the memo proposes one, and leaders tend to anchor on whatever appears first.
- Brand-new job titles often have thin data; mapping them to an established role keeps the budget grounded.
- Watch the IT-services share of postings: when vendors dominate local demand, Borrow is often faster than Buy.
- Put your reskilling bench in the inputs; it is usually the cheapest route and the one leaders forget to count.

## AI impact one-pager for leadership

- **id:** `exec-ai-impact-onepager`
- **What you get:** A one-page leadership view of how AI is reshaping hiring in your industry: AI-related job postings, their growth and share of all postings, which functions and peers lead, Draup's automation label for your key roles with reskilling options, and three moves to make.
- **Use it when:** The board or CEO asks "what does AI mean for our workforce?" and wants one page. Use "Automation exposure for a role mix" for a role-by-role skills view, "AI hiring in my industry or company" for the hiring detail behind this page, and "Redeployment memo for roles at risk" once a role is earmarked for automation.
- **Best for:** CHRO & HR Leadership, L&D & Skills, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Industry (e.g. Insurance); Key roles (e.g. Underwriter, Claims Adjuster, Actuarial Analyst, Customer Service Representative); Our company (optional) (e.g. northwindhealth.com); Peers (optional) (e.g. contosoinsurance.com, fabrikaminsurance.com, adatuminsurance.com); AI terms (optional) (e.g. default list in the prompt); Context (optional) (e.g. we employ 2,000 claims staff)

### Detailed prompt

```text
Act as my workforce-strategy adviser preparing a one-page AI briefing for leadership. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Key roles: [up to 4 roles that matter most to us, e.g. Underwriter, Claims Adjuster, Actuarial Analyst, Customer Service Representative]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers (optional): [up to 3 websites, e.g. contosoinsurance.com, fabrikaminsurance.com, adatuminsurance.com — skip if you saved talent competitors]
- AI terms (optional): [default: Artificial Intelligence, Generative AI, GenAI, Machine Learning, Large Language Model, LLM, Agentic AI, AI Agent]
- Context (optional): [e.g. "we employ 2,000 claims staff"]

STEPS
1. Resolve the industry and roles to Draup's exact names; say which were used.
2. AI-related postings: postings in the industry (by primary industry) mentioning any AI term, for the last 12 complete months and the 12 before, plus all industry postings for the latest 12 months. Compute growth and the AI share. Exclude job boards in steps 2 and 3.
3. For the latest 12 months of AI-related postings: the top 6 business functions and the top 8 posting companies.
4. If I gave our company or peers: one lookup for their AI-related postings and one for all their postings, same window; AI share = AI-related ÷ all postings × 100 per company. Outside the top 8, show our count beside the 8th company's. Compare shares only for companies with 300+ postings in the window (editable default); fewer = small base, unranked.
5. For each key role, one lookup: Draup's automation label, job family, and 2 peer roles at a similar level (laterals, not promotions) as reskilling destinations. No automation label: write "Not in Draup".
6. Write three moves, each tied to one number: hiring, reskilling, and role or organisation design.

OUTPUT
- Bottom line: 2 sentences: how fast AI is entering hiring in this industry and what it means for our workforce.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "AI in [Industry] hiring at a glance": AI-related postings (last 12 months); growth vs the 12 before; share of all industry postings; share in the top function.
- "Who is leading": Company | AI-related postings (last 12 months) | Type (in-house, IT services, staffing). Top 8, plus our company if given.
- "Us and peers" (if given): Company | AI-related postings | All postings | AI share %. Us first.
- "Our key roles": Role | Automation label | Job family | Reskilling options.
- "Three moves": move → number → owner.
- Gaps: what AI changes inside each job, productivity effects and our own AI adoption are not in Draup; say what to check internally.
- Detail: top 6 functions with counts; AI terms used.

RULES
- Call them "AI-related postings": a posting counts if it mentions any AI term anywhere, including "experience with AI tools". Use the same terms in both windows.
- Never turn an automation label into a job-loss forecast or a ranking; describe it as Draup's label for how digital the role already is.
- Companies are grouped by primary industry, so neighbouring sectors can appear (health insurers under insurance): say so if they dominate.
- If our company isn't in the top 8, say "not among the top 8", not "no AI hiring".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Employer lists come from job postings in the last 12 months unless I give dates: leave out job boards and aggregators, flag staffing firms and merge duplicate company names. Separate IT-services and consulting employers from companies hiring for themselves.
- Job postings: state the window on every count; growth compares two equal windows.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
One-page AI impact view for [Industry]: AI-related postings last 12 months vs the 12 before and as a share of all postings, top functions and hiring companies, automation label and reskilling options for [Key roles], three moves.
```

### Follow-ups

- Which skills appear most in AI-related postings in [Industry] over the last 12 months, and which are new compared with the 12 before?
- For [Key role], show how many of its postings mention AI terms this year versus last year.
- Build a reskilling path from [Key role] to [Peer role] using Draup's skill lists.
- Turn this one-pager into a single slide for the board. Check your Draup licence before publishing Draup data externally.

### Tips

- Keep the AI term list stable from one briefing to the next; changing it changes the trend.
- Leadership often reads the share of postings more easily than raw counts; lead with the share and the growth.
- Pick roles where you employ the most people, not the most technical ones; that is where the workforce question really sits.
- Pair the automation labels with your own headcount per role to show leaders where the exposure sits.

## Enterprise talent risk register

- **id:** `exec-talent-risk-register`
- **What you get:** A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- **Use it when:** For the annual enterprise-risk review, an audit or risk committee, or the CHRO's quarterly risk update. Use "Critical-role risk register" for a role-by-role score in one location, and "Quarterly talent report on rivals" for a deeper look at named competitors.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. northwindhealth.com); Critical roles (e.g. Biostatistician, Clinical Research Associate, Data Scientist); Main country (e.g. Switzerland); Industry (e.g. Life Sciences); Talent competitors (optional) (e.g. Roche, Lamna Pharma, Amgen); Internal data (optional) (e.g. voluntary attrition 11%; 40 open critical reqs; 3 roles with no successor)

### Detailed prompt

```text
Act as my head of workforce risk drafting the enterprise risk register's talent risks. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Critical roles: [up to 4, e.g. Biostatistician, Clinical Research Associate, Data Scientist]
- Main country: [e.g. Switzerland]
- Industry: [e.g. Life Sciences]
- Talent competitors (optional): [e.g. Roche, Lamna Pharma, Amgen]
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
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people tracked at the whole company ÷ reported headcount; warn under 30%. No percentages on fewer than 30 moves.
- News: state the window; the company must be the actor; drop duplicates, re-dated and mis-tagged stories; cuts "as reported", noting conflicts.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Talent risk register for [Our company]: rate scarcity of [Critical roles] in [Main country], talent drain to rivals, exit trend, competing demand, labour-market exposure and [Industry] shocks by likelihood and trend, with evidence, mitigation and owner.
```

### Follow-ups

- For the highest-rated risk, run "Critical-role risk register" for the critical roles with our bench and attrition added.
- Which locations account for most of our exits to [Competitor] over the last 12 months?
- Re-run the register for [Second country] and show which risks change.
- Turn the register into one slide for the risk committee, with the two escalations as the ask.

### Tips

- Add your own attrition and succession data; the market view shows likelihood, but only your data shows impact.
- Keep the six risk rows fixed from year to year so the committee can see movement, not a new list each time.
- Layoffs at peers usually belong in Opportunities rather than Risks; they often loosen the market for your critical roles.
- Name your real talent competitors; the drain and demand rows are sharper when they track the employers you actually lose people to.

## Turn any answer into a slide

- **id:** `exec-answer-to-slide`
- **What you get:** One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.
- **Use it when:** After any prompt in this library, when you need to present the result to leaders. Use "Board brief on a talent market" when you need a full one-page brief rather than a single slide, "Answer a leader's talent question" when you don't have an answer yet, and "Board Q&A prep for a talent paper" to prepare for the questions the slide will draw.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Source answer (e.g. the answer above, or paste it); Audience (e.g. executive committee); Message (optional) (e.g. we should staff the new data team in Lisbon); Format (optional) (e.g. 16:9 slide text for PowerPoint)

### Detailed prompt

```text
Act as my executive communications partner. Turn an analysis into one slide a leader can read in 30 seconds. Use Draup for Talent only to re-check numbers.

INPUTS (edit these)
- Source answer: [the answer above, or paste it]
- Audience: [e.g. executive committee; default: senior leaders outside HR]
- Message (optional): [the one point the slide must land, e.g. "we should staff the new data team in Lisbon"; default: you choose from the answer]
- Format (optional): [e.g. 16:9 slide text for PowerPoint; default: plain text with clear sections]

STEPS
1. Read the source answer and list every number that could go on the slide (up to 8), each with its unit, window and place.
2. Re-check the 5 numbers that carry the message: one Draup lookup each, for the same measure, role, place and window; for a figure built from several (e.g. a team cost), re-check its inputs with one lookup per place. Mark each Confirmed (same, or inside the stated range), Updated (show the new value and use it) or Not re-checked (say why). Resolve names to Draup's exact names before re-checking.
3. Choose the message: mine if given, otherwise the strongest conclusion the numbers support.
4. Write the action title: one sentence of 12 words or fewer that states the conclusion and its key number.
5. Write five bullets, each under 15 words, each with one number and its unit and window.
6. Build one table that proves the title: up to 5 rows and 4 columns, best option first.
7. Add a source line: "Source: Draup for Talent ([data used]), pulled [today's date]; [windows]."
8. Write speaker notes of 80–120 words: what to say, the one caveat that matters, and the ask.

OUTPUT
- Bottom line: 2 sentences: the slide's message and whether every key number held up on re-check.
- Recommended next step: where to use the slide and the one question leaders are likely to ask, with the number that answers it.
- "Slide": title, five bullets, table, footnote (caveats such as "annual base pay only" or "modelled estimate"), source line.
- "Speaker notes".
- Gaps: anything on the slide that rests on internal data or that Draup could not re-check.
- Detail: "Number check": Number | In the answer | Re-checked value | Status.

RULES
- Add no new analysis beyond the re-checks; if the answer can't support the message, say so and suggest the message it does support.
- Plain words on the slide: "hiring difficulty score (0–10)", "middle 80% of pay", "estimated talent pool"; keep technical terms out of the title and bullets.
- Never round in a way that changes a ranking or turns "similar" into "bigger".
- Keep the caveats on the slide footnote, not only in the notes.
- If the slide will leave the company, check your Draup licence before publishing Draup data externally.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay resting on under 30 salaries is indicative only: say so in the footnote.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years). Skill or experience filters shrink the pool and drop the growth figure: say which applied.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Turn [Source answer] into one slide for [Audience]: action title with the key number, 5 bullets, one table (max 5 rows), source line, 100-word speaker notes; re-check up to 5 key numbers in Draup first.
```

### Follow-ups

- Make a second slide with the detail table for the appendix.
- Shorten the title to 8 words and give me two alternatives with a different emphasis.
- Rewrite the speaker notes for a two-minute verbal update without slides.
- Draft the email that sends this slide to the executive committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Give the message yourself when you know the decision you want; the slide gets sharper and the re-checks focus on the numbers that matter.
- An 'Updated' number in the check is normal when data refreshes; it is better caught here than in the meeting.
- Leaders read the title and the table; if those two agree, the slide works.
- Paste answers from other tools too; the re-check only covers numbers Draup holds and marks the rest.

## Answer a leader's talent question

- **id:** `exec-leader-question`
- **What you get:** A decision-ready answer to an ad-hoc question from your CEO or board ("why can't we hire X?", "should we move Y?"), using only the Draup lookups the question needs: a direct answer, the three numbers behind it, two or three options and a reply you can send.
- **Use it when:** A senior leader asks a talent question by email or in a meeting and you need a sound answer in minutes. Use "Turn any answer into a slide" afterwards to present it, and "Why is this role hard to hire?" when you want the full diagnosis of one role.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Question (e.g. Why is it taking us so long to hire cyber security analysts in Dallas, and should we look elsewhere?); Who asked (e.g. CEO); Our facts (optional) (e.g. 6 open reqs for 5 months; we offer USD 95K base); Reply format (optional) (e.g. short email)

### Detailed prompt

```text
Act as my chief of staff for talent questions, giving a senior leader a straight, evidence-based answer fast. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Question: [verbatim, e.g. "Why is it taking us so long to hire cyber security analysts in Dallas, and should we look elsewhere?"]
- Who asked: [e.g. CEO]
- Our facts (optional): [e.g. "6 open reqs for 5 months; we offer USD 95K base"]
- Reply format (optional): [default: email of up to 120 words]

STEPS
1. Restate the question as the decision behind it, in one line. Resolve the roles, places and companies it names; check any company match is the one meant.
2. Choose the 2–4 measures that answer it and say why (one lookup each, 8 at most): hiring difficulty with drivers (one place per lookup); talent size and projected growth; base pay range; other cities in the country with the talent and their median pay; who posts for the role locally; monthly postings trend; a company's talent flow.
3. Pull them. Set my internal facts against the market (e.g. our offer against the 10th, median and 90th percentile).
4. Answer directly: Yes, No or It depends, plus the main reason in plain words.
5. Give 2–3 options, each with one trade-off number (e.g. pay to the median, add a second city, adjust the role).

OUTPUT
- Bottom line: 2 sentences that answer the question as asked.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "The three numbers behind it": 3 bullets: number (window, unit) and what it shows.
- "Options": Option | What changes | Trade-off (one number).
- "Reply you can send": ready to send, plain words, no jargon.
- Gaps: what the answer assumes about our side (time-to-fill, offer declines, manager requirements).
- Detail: the figures used, with windows.

RULES
- Answer the question asked; don't add measures the decision doesn't need.
- If the data contradicts the premise (the role isn't hard, our pay is above median), say so tactfully in the first sentence.
- Keep market facts and our internal facts visibly separate.
- Gaps under 5% between cities are a tie (editable default).
- Use the city ranking for size and pay only (no range, growth or confidence: say so); its difficulty figure is a different measure from the hiring difficulty score.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time; scores within 0.3 are a tie.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years). Skill or experience filters shrink the pool and drop the growth figure: say which applied.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Employer lists: drop job boards and aggregators, flag staffing firms, merge duplicates. Talent flow: drop the company's own subsidiaries and parent; no percentages under 30 moves.
- Job postings and talent flow: state the window on every count (postings: last 12 months; talent flow: 12 months ending about 3 months ago, counted as moves).
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Answer [Who asked]'s question "[Question]" with Draup: pick the 2–4 measures it needs, give a direct answer, the three numbers behind it, 2–3 options and a 120-word reply. Compare with [Our facts].
```

### Follow-ups

- Turn this answer into one slide for the next leadership meeting.
- Run the full diagnosis for [Role] in [Place]: drivers, competition and easier alternatives.
- Which employers posting for [Role] in [Place] are most likely to win our candidates, and what do they pay at the median?
- Draft a 3-sentence update for the hiring manager on what we will change.

### Tips

- Paste the question exactly as the leader wrote it; the restated decision often shows what they really want to know.
- Add your internal facts (offer, time open, number of reqs); market data explains the 'why', your data shows the gap.
- If the data says the premise is wrong, lead with it; leaders usually value being corrected early.
- Keep the reply short; send the detail only if they ask.

## Monthly talent market pulse for the CHRO

- **id:** `exec-monthly-pulse`
- **What you get:** A one-page monthly pulse for your industry and main country: layoffs and site openings at peers (deduplicated, as reported), demand for your key roles this month vs a year ago, a Loosening / Tightening / Mixed call, and three implications for hiring, retention and pay.
- **Use it when:** At the start of each month as a pre-read for the CHRO, HR leadership team or people committee. Use "Quarterly talent report on rivals" for a deeper look at named competitors, "Layoff tracker for an industry or region" for layoffs alone, and "Enterprise talent risk register" when the pulse shows a risk that needs an owner.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Industry (e.g. Automotive); Main country (e.g. Germany); Key roles (e.g. Embedded Software Engineer, Electrical Engineer, Supply Chain Analyst); Peers to watch (optional) (e.g. Litware Industrial, Continental, ZF); Window (optional) (e.g. last 30 days); Context (optional) (e.g. we are opening a plant in Saxony)

### Detailed prompt

```text
Act as my talent-market editor writing the CHRO's monthly pulse. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Automotive]
- Main country: [e.g. Germany]
- Key roles: [up to 3, e.g. Embedded Software Engineer, Electrical Engineer, Supply Chain Analyst]
- Peers to watch (optional): [e.g. Litware Industrial, Continental, ZF — skip if you saved talent competitors]
- Window (optional): [default: last 30 days for news; up to 90]
- Context (optional): [e.g. "we are opening a plant in Saxony"]

STEPS
1. Resolve the industry, country and roles to Draup's exact names and say which were used.
2. News in the window for the industry and country: layoffs, and centre setups or expansions (add both categories yourself). Merge stories about the same company and event into one row, keeping the earliest date and the most specific number; drop rows where the tagged company is not the actor (e.g. a dealer or supplier story tagged to a carmaker).
3. For each key role: monthly job postings in the country for the last 15 complete months (re-sort by date). Compare the latest month with the same month a year ago, and the latest 3 months with the same 3 months a year ago.
4. If I named peers to watch, add one news lookup for them by name (any category, same window) and mark their rows; put stories from other parts of the industry (e.g. dealer or parts-supplier stories when we are a carmaker) after the peer rows, and leave them out of the month's call unless I say they compete with us for talent.
5. Call the month (editable defaults), checking in this order: Loosening if industry companies announced cuts and demand for most key roles is down more than 10% on the 3-month comparison; Tightening if centre openings outnumber cuts or demand for most key roles is up more than 10%; otherwise Mixed. A role with no postings in either window doesn't count towards "most".
6. Write three implications: hiring (where freed-up talent may come from), retention (who is opening sites near our people), pay (pressure up or down).

OUTPUT
- Bottom line: 2 sentences: the month's call and the one thing the CHRO should act on.
- Recommended next step: one action (who, what, by when) and the item that justifies it.
- "This month in [Industry], [Main country]": Company | Event (cut or opening) | Size as reported | Date | Why it matters to us. Up to 10 rows after merging, peers first.
- "Demand for our key roles": Role | Latest month (vs a year ago) | Latest 3 months (vs a year ago, %) | Direction.
- "Three implications": hiring, retention, pay: one bullet each, with one number.
- Gaps: what Draup doesn't cover (unannounced cuts, works-council outcomes, our own exits) and what to check internally.
- Detail: monthly postings per role, and stories merged or dropped, with the reason.

RULES
- Count a cut once even if it appears in several stories; if sources give different numbers, show the range "as reported".
- Strikes, investment freezes and pay disputes are context, not cuts: list them under the table in one line, without a size.
- Use the 3-month comparison for the call; one month alone is noisy.
- Leave out the current month: it is incomplete.
- Draup returns up to 20 stories per lookup: if 20 come back, run layoffs and openings as separate lookups and say the list may still be incomplete.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Job postings: monthly counts for the windows stated; growth compares equal windows a year apart.
- Name companies only: never output individuals' names from news stories.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Monthly pulse for [Industry] in [Main country]: deduplicated layoffs and site openings at peers in the last 30 days, demand for [Key roles] last month and last 3 months vs a year ago, a Loosening/Tightening/Mixed call and three implications.
```

### Follow-ups

- For the biggest cut this month, which roles and locations are affected, and how many of them match our key roles?
- Add a fourth key role, [Role], to next month's pulse.
- Compare this month's pulse with the last three months and show the trend in the call.
- Turn the pulse into a 5-bullet update for the HR leadership team. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it on the same day each month with the same roles so the call means something over time.
- One big employer can dominate the news; the merge step stops a single announcement looking like a wave.
- Layoffs at a peer are often the best sourcing window of the quarter; tell your recruiters the same week.
- Add your watch-list peers; their rows go first and the pulse reads like it was written for your company.

## Board workforce scorecard against peers

- **id:** `exec-peer-scorecard`
- **What you get:** A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- **Use it when:** Every quarter, as the standing people-KPI page in a board or people-committee pack, with the same peers and layout each time. Use "Quarterly talent report on rivals" for the quarter's events and the talent flow between you and named rivals, "Hiring and attrition rates vs rivals" for a deeper rates analysis corrected for internal and acquisition moves, and "Assemble the quarterly board talent pack" to combine a shorter scorecard with the market call and risk ratings in one pack.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. northwindhealth.com); Peers (e.g. litwarehealth.com, cityhospitalgroup.org, adatumhealth.org); Previous scorecard (optional) (e.g. paste last quarter's table); Context (optional) (e.g. our HR system shows 9% voluntary attrition)

### Detailed prompt

```text
Act as my people-analytics lead building the board's standing workforce scorecard. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [2–3 websites, e.g. litwarehealth.com, cityhospitalgroup.org, adatumhealth.org — skip if you saved talent competitors]
- Previous scorecard (optional): [paste last quarter's table to show movement]
- Context (optional): [e.g. "our HR system shows 9% voluntary attrition"]

STEPS
1. Find each company by website; if a match is a subsidiary, fund, brand or different organisation, retry by name, show both and use the parent. First pass: us and 2 peers; then offer the third.
2. Per company: reported headcount, then the month-by-month talent flow for the default window. Sum hires and exits. Starting workforce = first month's tracked workforce minus that month's net change; ending = last month's. If one month's exits are more than 3 times that company's median month (editable default), check where those people went: a one-way move to one organisation (a sale, transfer or outsourcing deal) is shown below the table, and exit rate and growth are given with and without it; rank on the "without" figures.
3. Per company: hiring rate = hires ÷ average of starting and ending workforce × 100; exit rate = exits ÷ the same base × 100; workforce growth = (ending − starting) ÷ starting × 100; coverage = ending ÷ reported headcount.
4. Postings for all companies together, last 12 complete months and the 12 before (two lookups). Keep only rows exactly matching a Draup name; list similar names dropped (regional units, agents).
5. Employer-brand score per company: keep only the 0–10 index, the review count and the lowest-scoring pillar.
6. Rank exit rate (lowest = 1), brand score (highest = 1) and postings change (highest = 1); show hiring rate and growth unranked, as context.
7. With a previous scorecard, add an arrow per cell (up, down, or flat within the tie rules).

OUTPUT
- Bottom line: 2 sentences: where we lead and lag these peers (an unranked measure may lead), and the one measure the board should watch.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Scorecard": Measure | Us (rank) | Peer 1 | Peer 2 | Peer 3. Fixed rows: hiring rate %; exit rate %; workforce growth %; postings, last 12 months (change %); employer-brand score (reviews).
- "So what": 3 bullets, one per biggest gap: fact → implication.
- Gaps: tracked rates are for comparing companies; they don't replace our HR-system attrition (voluntary, regretted), aren't corrected for acquisitions or internal transfers, postings aren't hires, and brand scores can include reviews of agents or similarly named organisations.
- Detail: per company hires, exits, starting and ending tracked workforce, reported headcount, coverage; postings in both windows; names dropped; windows.

RULES
- Keep measures, order and peers fixed each quarter; flag any change above the table.
- Ties (editable defaults), each company against the leader: rates within 10% (relative), growth within 1 point, brand scores within 0.3, postings changes within 5 points: same rank, "in line".
- Coverage under 30%: show that company's rates as "directional", unranked.
- Latest month's hires under half the five-month average: say recent months are still filling in. A month with hires over twice that company's median month is usually a graduate or intern intake: name it under the table and keep it in the rate.
- A missing measure: "Not in Draup", unranked; never rank it first.
- Keep our HR-system figure (from Context) out of the table; mention it once with the Gaps caveat.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name first and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Show coverage (people tracked at the whole company ÷ reported headcount); warn under 30%. No percentages on fewer than 30 moves.
- Company headcount comes in two forms (reported vs people Draup tracks): label each figure and use the pair only for coverage.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Board scorecard for [Our company] vs [Peers]: tracked hiring rate, exit rate, workforce growth, postings (12 months, year-on-year change) and employer-brand score with reviews; same layout every quarter, ranks, movement and three so-whats.
```

### Follow-ups

- Add [Peer] as the third peer and re-rank every measure on the same rules.
- For the measure where we lag most, show the month-by-month hires and exits behind it for us and the best peer.
- Correct the hiring and exit rates for internal and acquisition moves using the companies we gain from and lose to.
- Turn the scorecard into one board slide with a 60-word commentary. Check your Draup licence before publishing Draup data externally.

### Tips

- Pick peers you actually compete with for people, not only industry rivals; the exit-rate comparison is sharper that way.
- Paste last quarter's table each time; directors often care more about the arrows than the levels.
- Tracked rates and your HR-system attrition measure different things; show both, but never in the same column.
- If a peer's coverage is low, keep it on the page for continuity but don't let it drive the message.

## Gender balance brief for the board

- **id:** `exec-gender-balance-brief`
- **What you get:** A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.
- **Use it when:** Before a board, people-committee or ESG review asks how our gender balance compares with the market. Use "Benchmark gender mix against rivals" for one role against several named peers in depth, "Women's share by career stage" for a full stage-by-stage view, and "Set a realistic representation goal" to size a goal for a hiring plan.
- **Best for:** CHRO & HR Leadership, DEI & Early Careers, HR Business Partner
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. fabrikam.com); Job titles (e.g. software engineer, data analyst, finance manager); Place (e.g. United Kingdom); Peers (optional) (e.g. adatumgoods.com, fabrikamlabs.com); Goal (optional) (e.g. 40% women in these roles by 2028); Context (optional) (e.g. our HR system shows 31% women in engineering)

### Detailed prompt

```text
Act as my people-analytics partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Job titles: [up to 3, as people write them on profiles, e.g. software engineer, data analyst, finance manager; the first is the headline role]
- Place: [country or city, e.g. United Kingdom]
- Peers (optional): [up to 2 websites, e.g. adatumgoods.com, fabrikamlabs.com — skip if you saved talent competitors]
- Goal (optional): [e.g. 40% women in these roles by 2028]
- Context (optional): [e.g. "our HR system shows 31% women in engineering"]

STEPS
1. Resolve the place. Find each company by website; if the name returned is a subsidiary, loose name match or different organisation, retry once by name, show both and ask me; drop any peer that is us. Use Draup's exact company names from then on.
2. Market: per title, Draup profiles in the place by inferred gender (women, men, unknown).
3. Us: the same counts for each title, for people currently at our company.
4. Peers: the same counts for the headline role only; offer the other titles afterwards.
5. Senior pipeline: for the headline role, the market and us at 10 or more years' experience.
6. For every row with 30+ profiles: women among known = women ÷ (women + men); the unknown share; our gap to the market in points.
7. Read-out per title (editable defaults), first match wins: "Too few to call" if we have under 30 profiles (show the count only); "Below market" if we are 3 or more points under the market; "Above market" if 3 or more points over; otherwise "In line". With a goal, per title: "Met" if we reach it; "Within the market" if the goal is at or below the market share; "Stretch" if up to 1.25 times it; otherwise "Beyond the market".

OUTPUT
- Bottom line: 2 sentences: where we sit against the market and peers for these roles, and the board's takeaway.
- Recommended next step: one action (owner, what, by when) and its number.
- "Where we stand": Title | Market, women among known % (profiles) | Us, women among known % (profiles) | Gap (pts) | Read-out.
- "Headline role: peers and senior pipeline": Row | Women among known % | Profiles. Rows: us; each peer; market at 10+ years; us at 10+ years.
- "What it means": 3 bullets: fact → implication for sourcing, retention or senior hiring; add the goal check if I gave one.
- Gaps: Draup profiles aren't HR headcount: our HR system is the source of truth; pay equity, promotion and exit rates by gender aren't in Draup; check local law before setting targets.
- Detail: raw counts (women, men, unknown) per row; names used.

RULES
- Use snapshot language: "a lower share among senior profiles", never "women leave" or "women aren't promoted".
- Use the same titles, place and experience filter for every compared row; say titles match loosely.
- Word peer gaps as internal benchmarking, never as a public claim about named companies.
- Goals are planning ranges for sourcing effort, never quotas or selection rules.
- Keep our HR-system figure (from Context) out of the tables; mention it once, in Gaps.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve the place and every company to Draup's exact name first and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A title, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with Draup's closest spelling, else write "Not in Draup".
- People data is aggregate only: counts by employer, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Gender figures are shares of Draup profiles, not of the estimated talent pool; never divide a count from one list by a count from another.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Board page on gender balance for [Job titles] in [Place]: women's share of the market vs our profiles, a read-out per role, peers and the 10+ years pipeline for the headline role, and a check of [Goal].
```

### Follow-ups

- Show women's share by career stage for [Job title] in [Place], market and us side by side.
- Which cities in [Place] have the highest women's share for [Job title], with profile counts?
- Add [Peer] to the headline-role table on the same rules.
- Turn this page into one slide for the board. Check your Draup licence before publishing Draup data externally.

### Tips

- Put your HR-system figure next to Draup's view of you once; the difference tells the board how far to trust the peer figures.
- Choose titles as people write them on profiles; a title that is too narrow can leave us under the 30-profile floor.
- A rising share among senior profiles is worth saying plainly; the weakest point may be entry hiring, not seniority.
- Keep the same titles and place each year so the board sees a trend, not a new cut.

## Pay brief for the remuneration committee

- **id:** `exec-remco-pay-brief`
- **What you get:** A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.
- **Use it when:** Before a remuneration or people committee that must approve pay moves for critical roles. Use "Audit our pay ranges against market" for the full working review of up to 10 ranges, and "Check staff pay against market" when the question is individual employees' pay rather than roles.
- **Best for:** CHRO & HR Leadership, Total Rewards & Compensation, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Critical roles (e.g. Actuarial Analyst, Underwriter, Cyber Security Analyst, Data Scientist, Claims Adjuster); Locations (e.g. Toronto, Montreal); Our pay (e.g. Actuarial Analyst, Toronto: CAD 78,000 range midpoint, 40 staff); Context (optional) (e.g. market-adjustment budget is 1.5% of base payroll)

### Detailed prompt

```text
Act as my total-rewards adviser writing a paper for the remuneration committee. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Critical roles: [up to 5, e.g. Actuarial Analyst, Underwriter, Cyber Security Analyst, Data Scientist, Claims Adjuster]
- Locations: [1–2 cities or countries, e.g. Toronto, Montreal]
- Our pay: [per role and location: range midpoint or median base pay, and headcount, e.g. "Actuarial Analyst, Toronto: CAD 78,000 range midpoint, 40 staff"]
- Context (optional): [e.g. "market-adjustment budget is 1.5% of base payroll"]

STEPS
1. Resolve roles and locations to Draup's exact names. If a role is broad (its Draup description spans sectors, e.g. underwriting for both insurance and mortgage lending), use the specialised Draup role that matches ours (e.g. Property Underwriter, Commercial Underwriter) and say so, provided it rests on 30+ salaries; keep the broad role in Detail for reference.
2. Per location, one lookup for all roles: median base pay, 10th and 90th percentile, confidence, reported salaries, date updated, exchange rate.
3. Per location, one lookup for all roles: hiring difficulty with its top driver.
4. For each role and location: our pay as a percentage of the market median, and where it sits against the 10th and 90th percentile.
5. Position (editable defaults), in this order, first match wins: "Market unclear" if the market figure is indicative, a placeholder, or far out of line with the role's other location or more senior roles; "Not given" if I gave no pay; "Below range" if under the 10th percentile; "Lag" if under 95% of the median; "Lead" if over 105%; otherwise "Match".
6. Priority, in this order: "Fix first" if Below range (any difficulty) or Lag at High or Very High difficulty; "Watch" if Lag at Moderate or Low; otherwise "No action".
7. Cost to close for Fix-first roles: (market median − our pay) × headcount, per year, local and USD; total it, and as a share of any budget I gave.

OUTPUT
- Bottom line: 2 sentences: how our pay for critical roles sits against market and what the recommended fix costs.
- Recommended next step: the decision to request, as one sentence starting "We ask the committee to…", with the annual cost.
- "Position against market": Role (location) | Our pay as % of median | Position | Difficulty (0–10, band) | Priority. Fix-first rows first.
- "Cost to close": Role | Headcount | Annual cost (local; USD), with a total row.
- "What the committee should know": 3 bullets: fact → implication.
- Gaps: bonus, equity, benefits, allowances, pay compression and internal equity are not in Draup; check them internally.
- Detail: Role | Location | Market median (local; USD) | 10th–90th percentile | Confidence (salaries; date updated).

RULES
- Say whether I gave range midpoints or actual median pay; both are compared with the market median.
- Never recommend moving above the market's 90th percentile; if closing a gap needs that, say the role needs a non-pay answer (scope, location, sourcing).
- Cost is annual base pay only: no on-costs, bonus or equity.
- Percentage gaps, not currency gaps, decide positions, so roles and locations compare fairly.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition from other employers, demand growth, pool growth, adjacent-skill supply). Check one location at a time; scores within 0.3 are a tie.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Remuneration-committee brief: our base pay for [Critical roles] in [Locations] against Draup's median and 10th–90th percentile, Lag/Match/Lead, hiring difficulty, annual cost to fix hard-to-hire laggards, and the decision to request.
```

### Follow-ups

- Show the cost if we moved every Lag role to 100% of the median, not only the Fix-first roles.
- For the Fix-first roles, compare the cost of moving to the median with moving halfway between the median and the 90th percentile.
- Add [Location] and show whether any role would be cheaper to grow there instead of paying up here.
- Draft the one-page committee paper text from this brief. Check your Draup licence before publishing Draup data externally.

### Tips

- Give range midpoints and actual median pay separately if you have both; committees often ask which one lags.
- Hard-to-hire roles that lag the market are usually where a modest fix buys the most; lead with them.
- Bring your own offer-decline and regretted-attrition data for the Fix-first roles; it turns a market gap into a business case.
- Base pay only: not bonus, equity or total compensation. Say so on the paper so no director reads it as total reward.

## Board Q&A prep for a talent paper

- **id:** `exec-board-qa-prep`
- **What you get:** The 8 questions directors are most likely to ask about your talent paper, each with a one-line answer backed by a re-checked Draup number (window and unit) or a clear "internal data needed" marker, plus the 2 questions the paper should answer before it goes out.
- **Use it when:** The week before a board or committee meeting, once the paper is drafted. Use "Turn any answer into a slide" to build the slide itself, and "Answer a leader's talent question" for one question a leader has already asked.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Paper (e.g. paste the paper, or "the answer above"); Audience (e.g. board people and risk committee); Known director concerns (optional) (e.g. one director keeps asking about AI and job cuts); Context (optional) (e.g. first talent paper since the new CEO joined)

### Detailed prompt

```text
Act as my challenger preparing me for directors' questions on a talent paper. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Paper: [paste the paper, or "the answer above"]
- Audience: [e.g. board people and risk committee; default: non-executive directors without an HR background]
- Known director concerns (optional): [e.g. "one director keeps asking about AI and job cuts"]
- Context (optional): [e.g. "first talent paper since the new CEO joined"]

STEPS
1. List the paper's claims: every number, comparison, recommendation and ask, each with its unit, window and place.
2. Draft the 8 questions directors are most likely to ask, covering: the weakest number (small base, thin data, wide range); "compared with what?"; cost; the risk if we're wrong; timing; what competitors are doing; the option we didn't recommend; my known concerns. Phrase them as a director would.
3. If Draup can answer a question, choose the one lookup that does (6 at most in total): e.g. hiring difficulty with drivers, talent size and projected growth, base pay range, postings over two equal windows, top posting employers, a company's talent flow.
4. Pull them, matching the paper's windows. Where a question re-tests a number in the paper, mark it Confirmed (same, or inside the stated range), Updated (new value) or Not re-checked (why, e.g. undated window).
5. Write a one-line answer per question: the answer, then the number (window, unit). If only internal data can answer (time-to-fill, offer acceptance, cost of vacancy, our attrition, budget), write "Internal: [what to bring]" instead of guessing.
6. Pick the 2 questions the paper should answer before it goes out, and draft one sentence to add for each.

OUTPUT
- Bottom line: 2 sentences: how well the paper will stand up to questioning and the one weak point to fix first.
- Recommended next step: the edit to make (what, where, by when) and the number that supports it.
- "Likely questions": # | Question | One-line answer (number, window) | Source (Draup or Internal). 8 rows, hardest first.
- "Fix before it goes out": 2 bullets: question → sentence to add.
- Gaps: questions only internal data can answer, and what to bring to the meeting.
- Detail: "Number check": Number in the paper | Re-checked value | Status.

RULES
- Answer only what Draup or the paper supports; never invent a figure to make an answer sound complete.
- If a re-check changes a number that drives the recommendation (e.g. a market's rating flips), say so in the Bottom line.
- Phrase questions neutrally: tough but fair, no "gotcha" framing.
- Never round in a way that changes a ranking or turns "similar" into "bigger".
- Fewer than 100 postings or 30 moves behind a figure: say the base is small.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; scores within 0.3 are a tie.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Job postings: state the window; growth compares two equal windows. Talent flow counts job moves, not people, over the 12 months ending about 3 months ago.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Prepare me for directors' questions on [Paper] for [Audience]: the 8 likeliest questions, a one-line answer each with a re-checked Draup number or an internal-data marker, and 2 fixes to make before it goes out.
```

### Follow-ups

- Draft the two sentences to add to the paper and show where each goes.
- Give me a 30-second spoken answer for the hardest question, with the one number to quote.
- Which of these questions would a director with a finance background push hardest on, and what extra number would settle it?
- Turn the questions and answers into a one-page appendix for the board pack. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it on the final draft, not an early one; the re-checks matter most just before the paper is locked.
- Add the questions a particular director always asks; preparing for the known concern often matters more than the clever one.
- An "Updated" number a week before the meeting is a gift; it is far worse to hear it from a director.
- Keep the internal-data markers honest; bringing your own time-to-fill or attrition figure usually closes the question faster than market data.

## Redeployment memo for roles at risk

- **id:** `exec-redeployment-memo`
- **What you get:** A leadership memo backing a redeploy-first decision for a role being automated or cut: Draup's automation label for it, 2–3 lateral destination roles with their labels, demand trend and the employers hiring them, peer layoffs in your industry, and a recommendation with the next step.
- **Use it when:** The business plans to automate, offshore or cut a role (branch tellers, claims processing, data entry) and HR wants leadership to back redeployment before exits. Use "Destination roles for an exposed role" to rank destinations by shared skills, and "Reskilling path between two roles" for the learning plan once a destination is chosen; use "Workforce reduction brief for the board" when the board must approve the reduction itself.
- **Best for:** CHRO & HR Leadership, HR Business Partner, L&D & Skills, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Role at risk (e.g. Bank Teller); Headcount affected (e.g. 180 across 40 branches); Country (e.g. United States of America); Industry (e.g. Banking & Financial Services); Candidate destinations (optional) (e.g. Banking Associate, Retail Banking Specialist); Context (optional) (e.g. branch automation completes in 9 months)

### Detailed prompt

```text
Act as my workforce-transition adviser writing a redeploy-first memo for the executive team. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role at risk: [e.g. Bank Teller]
- Headcount affected: [e.g. 180 across 40 branches]
- Country: [e.g. United States of America]
- Industry: [e.g. Banking & Financial Services]
- Candidate destinations (optional): [up to 3 roles, e.g. Banking Associate, Retail Banking Specialist; default: chosen from Draup's peer roles]
- Context (optional): [e.g. "branch automation completes in 9 months"]

STEPS
1. Resolve roles, country and industry to Draup's exact names.
2. The role at risk: Draup's automation label, job family, job classification (O*NET) and peer roles. No label: say so; step 7's label test then can't apply.
3. Destinations: mine if given; otherwise 3 peer roles at a similar level (laterals, not promotions such as Manager, Director, Head or Vice President roles). Pull each one's automation label and job classification (O*NET).
4. For each destination: monthly job postings in the country, last 24 complete months, re-sorted by date: last 12 months vs the 12 before, change %.
5. Top 10 employers posting for the destinations together in the country, last 12 months, job boards excluded.
6. Industry news in the country, last 90 days: layoffs, especially any naming the role at risk or its function. Under 3 usable stories, widen to 180 days and say so.
7. Rate each destination (editable defaults), in this order, first match wins: "Weak" if it carries the same automation label as the role at risk, or postings fell more than 10%; "Strong" if postings rose more than 5% and it shares the role at risk's job classification (O*NET); otherwise "Possible". A missing label on either role = "unknown": rate on demand alone, say so, never Strong.

OUTPUT
- Bottom line: 2 sentences: can a meaningful share of the affected people be redeployed, and into what.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Where they could go": Destination | Automation label | Postings, last 12 months (vs previous 12) | Rating. Below it: the top 5 employers across all destinations, staffing firms flagged.
- "Why redeploy first": 3 bullets: fact → implication.
- "Peer moves": up to 5 rows: Company | Event (as reported) | Date.
- Gaps: our people's skills, performance, willingness to move, internal vacancies and retraining cost aren't in Draup; check them internally.
- Detail: the role at risk's label, family and peer list; monthly postings per destination; the employer list with flags.

RULES
- Describe the automation label as Draup's label for how digital a role already is, never as a job-loss forecast.
- Postings show where the market hires, not our internal vacancies; say so where it matters.
- Under 100 postings in a window: counts only, no change %.
- Peer layoffs are context, not proof that our role will go.
- If no destination rates Strong or Possible, say so plainly and suggest looking beyond the job family.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Show the automation label as a label, never as a ranking number.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Redeploy-first memo for [Headcount affected] [Role at risk] in [Country]: automation label, 2–3 lateral destination roles with labels, 24-month demand trend and top employers, recent [Industry] layoffs, a rating per destination and the recommendation.
```

### Follow-ups

- For the Strong destination, build a reskilling path from [Role at risk] using Draup's skill lists for both roles.
- Which cities in [Country] post most for the Strong destination over the last 12 months?
- Add one destination outside the job family, [Role], and rate it on the same rules.
- Draft the two-paragraph note to affected employees' managers explaining the redeploy-first approach. Check your Draup licence before publishing Draup data externally.

### Tips

- Name destinations you already have vacancies for; the memo is far stronger when market demand and internal openings point the same way.
- Laterals in the same job classification are often the easiest moves; if they rate Weak, look at an adjacent family.
- Bring a rough retraining cost per person; leaders usually compare it with severance and rehiring cost straight away.
- Run it early in the automation programme, not at the end; redeployment needs lead time for training.

## Client market pack for a business review

- **id:** `exec-client-qbr-pack`
- **What you get:** A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.
- **Use it when:** Before a quarterly business review with a client you already serve. Use "Client hiring brief for a staffing pitch" before you win the account, and "A client's hardest roles to fill" when the client wants difficulty scores across many roles.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Client (e.g. fabrikam.com); Roles we place (e.g. Maintenance Technician, Quality Engineer, Supply Chain Analyst); Client's main location (e.g. Cleveland); Our delivery data (optional) (e.g. 62 placements last quarter; average 41 days to fill); Context (optional) (e.g. client wants to cut agency spend 10% next year)

### Detailed prompt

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
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which name was used; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Job postings: state the window on every count; compare equal windows. Company postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Pay is annual base pay in local currency: show the currency, USD at Draup's own exchange rate, the 10th–90th percentile and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Under 30 salaries = indicative only, never the basis for advice; Low confidence, 10th = 90th percentile or identical medians across places = placeholder: say so, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time; scores within 0.3 are a tie.
- Check your Draup licence before sharing Draup data with the client.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
QBR pack for [Client]: postings this quarter vs last and a year ago, postings for [Roles we place], who it loses talent to, pay and difficulty in [Client's main location], three talking points and one proposal.
```

### Follow-ups

- Which other employers post most for [Role] in [Client's main location], so we can show the client who it competes with for candidates?
- Show the client's postings by month for [Role] over the last 15 months to time our capacity plan.
- Draft the QBR slide text for the three talking points. Check your Draup licence before publishing Draup data externally.
- Compare our average days to fill with each role's hiring difficulty and suggest which roles to reprice.

### Tips

- Bring your own fill rates and time-to-fill; the pack is strongest when your delivery data sits next to the market view.
- A slowing client is often a chance to propose a smaller, harder-to-fill niche rather than to defend volume.
- Lead with the client's own numbers; they usually get more attention than market averages.
- Check your licence terms before leaving Draup figures with the client.

## Quarterly talent review for my business unit

- **id:** `exec-bu-quarterly-review`
- **What you get:** A fixed-layout quarterly talent pack for one business unit: the function's hires, exits and net by quarter and year, where its leavers went, external difficulty and pay for its 3 critical roles, who else is hiring them, a status per section and three asks for the BU leader.
- **Use it when:** Every quarter, before the HRBP's review with a business-unit or function leader. Use "Enterprise talent risk register" for the company-wide view for an audit or risk committee, "Quarterly centre report for leadership" when the unit is a site rather than a function, and "Talent flow for one function" for a one-off deep dive into a function's flows without the market and pay sections.
- **Best for:** HR Business Partner, CHRO & HR Leadership
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. northwindhealth.com); Business unit (e.g. Quality and Regulatory); Critical roles (e.g. Quality Engineer, Regulatory Affairs Specialist, Validation Engineer); Main country (e.g. United States of America); Industry peers (optional) (e.g. Boston Scientific, Stryker, Abbott Laboratories); Our pay (optional) (e.g. Quality Engineer USD 101,000); Context (optional) (e.g. reorganised in March)

### Detailed prompt

```text
Act as my HR business partner preparing a business unit's quarterly talent review. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Business unit: [our name for the function, e.g. Quality and Regulatory]
- Critical roles: [up to 3, e.g. Quality Engineer, Regulatory Affairs Specialist, Validation Engineer]
- Main country: [e.g. United States of America]
- Industry peers (optional): [e.g. Boston Scientific, Stryker, Abbott Laboratories]
- Our pay (optional): [median base pay per role, e.g. Quality Engineer USD 101,000]
- Context (optional): [e.g. "reorganised in March"]

STEPS
1. Find our company by website; if the match isn't the company I meant, retry by name, show both and ask me.
2. List our 10 most common job families and search Draup's job-family names for the business unit's words; pick the 1–5 that match (an engineering unit usually spans several, e.g. software, embedded, systems, mechanical design), using Draup's exact family names (a misspelt or invented name returns zeros; none fits: ask me).
3. Monthly talent flow for those families, 24 months to the latest complete month (one lookup; main country unless global): hires, exits, net, tracked workforce. Sum by quarter (latest, previous, same quarter last year) and by 12 months (latest vs prior). Exit rate = 12-month exits ÷ average tracked workforce × 100.
4. Coverage: whole-company tracked people ÷ reported headcount.
5. Top 10 companies the function lost people to, latest 12 months. "Adjusted" exits leave out our subsidiaries, parent, former units and one-way bulk flows (a spike out, almost none back: usually a spin-off or transfer).
6. Resolve the roles; hiring difficulty (with drivers) and base pay for all in the country.
7. Top 15 employers posting for the roles in the country, last 12 months, job boards excluded, staffing, IT-services and outsourcing firms flagged; then ours, subsidiaries separate.
8. Status (editable defaults; first match wins):
   - Flow: under 30 exits in both 12-month windows = "Too few to rate"; adjusted net negative and exit rate up 10%+ (relative) = Red; either, or 12-month hires down 25%+ = Amber; else Green.
   - Each role: Very High difficulty or our pay 10%+ below market median = Red; High or 3–10% below = Amber; else Green. No pay: difficulty only; no difficulty: pay only; neither: Unknown, never Green.
   - Competition: largest named peer or in-house employer posts over twice our count = Red; more = Amber; else Green.

OUTPUT
- Bottom line: 2 sentences: the function's net talent position and the one worry for the BU leader.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Function scorecard": Measure | Latest quarter | Previous | Same quarter last year | 12 months vs prior. Rows: hires, exits, net; adjusted exits, adjusted net and exit rate (12 months only); status.
- "Critical roles": Role | Difficulty (0–10, band, driver) | Median base pay (local, USD, 10th–90th) | Our gap | Status.
- "Where our people went" (top 5, peers marked); "Who else is hiring" (top 5 in-house, then us).
- "Three asks": each tied to a Red or Amber line and the decision needed.
- Gaps: open reqs, time-to-fill, regretted attrition and real pay come from our systems.
- Detail: monthly flow, destinations, employers, coverage.

RULES
- Label quarters by months ("Jun–Aug 2026"); flow data lags about 3 months.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Pay is annual base pay in local currency with USD at Draup's rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence or 10th = 90th = placeholder, never rated on.
- Postings: last 12 months; merge duplicate names.
- Talent flow counts job moves, not people: print the window. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Quarterly talent review for [Business unit] at [Our company]: hires, exits and net by quarter, where leavers went, difficulty and base pay for [Critical roles] in [Main country], who else is hiring, statuses and three asks.
```

### Follow-ups

- Which locations account for most of the function's exits over the last 12 months?
- For the Red critical role, show the employers posting most for it in [Main country] this year and last, and which are growing.
- Compare the function's hires and exits with the same job families at [Peer company] over the same 12 months.
- Turn the scorecard and the three asks into one slide for the BU leader's quarterly review.

### Tips

- Agree the job families with the BU leader once and keep them fixed; changing them between quarters breaks the comparison.
- Add your own pay medians for the critical roles; without them the pay column shows only the market, not your position.
- A sudden spike of exits to one company in one month is often a spin-off or transfer, and a very quiet latest month may just be incomplete data; check both before they become an ask.
- Quarterly counts for one function are often small, so lead with the 12-month trend and use the quarter for colour.

## Talent brief for entering a new country

- **id:** `exec-country-entry-brief`
- **What you get:** A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict.
- **Use it when:** Leadership asks "we're entering [country], can we staff it?" and wants one page before any city is chosen. Use "Location decision memo" once you are choosing between 2–3 cities, "Board brief on a talent market" to compare up to 3 countries for one role family, and "Country risk screen" when the question is political, economic or regulatory risk rather than talent.
- **Best for:** CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Country (e.g. Mexico); Roles and headcount (e.g. 60 Software Development Engineers, 40 Customer Service Representatives, 15 Accountants, 10 Mechanical Engineers); Timeline (e.g. fully staffed within 18 months); Comparison location (optional) (e.g. United States of America); Must-haves (optional) (e.g. English-speaking support staff)

### Detailed prompt

```text
Act as my location-strategy adviser writing a one-page country entry brief. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [full name, e.g. Mexico]
- Roles and headcount: [up to 4, e.g. 60 Software Development Engineers, 40 Customer Service Representatives, 15 Accountants]
- Timeline: [e.g. fully staffed within 18 months]
- Comparison location (optional): [e.g. United States of America]
- Must-haves (optional): [e.g. English-speaking support staff]

STEPS
1. Resolve the country (in full) and roles.
2. Talent pool for all roles in the country (one lookup); each role's headcount as a share of its pool.
3. Hiring difficulty for all roles in the country (one lookup), with top two drivers.
4. Base pay for all roles in the country (one lookup): median, 10th–90th, confidence, salary count. Same for any comparison location: saving per role in %, and the team's annual base cost (headcount × median, USD) in both.
5. Top 5 metros for the two largest-headcount roles (one lookup each): pool and median base pay (not its difficulty figure).
6. Top 15 employers by postings for these roles, last 12 months, job boards excluded; if one role fills it, one more lookup for the rest. Drop anonymous rows; merge only clear name variants; separate staffing, IT-services and outsourcing firms.
7. Country basics (latest): population, labour force, unemployment, female labour-force share, median age, cost of living, corporate tax.
8. News, last 90 days: layoffs and centre setups or expansions in the country; drop duplicates, mis-tags and stories that only mention the country. Under 3 usable: widen to 180 days.
9. Rate each role (editable defaults; first match wins): no pool = Unknown; headcount over 5% of pool or Very High difficulty = Red; 2–5% or High = Amber; else Green. Overall: 2+ Reds = "Rethink the role mix or timeline"; one Red = "Staffable with a mitigation"; else "Staffable in the timeline", Amber and Unknown roles as watch items.

OUTPUT
- Bottom line: 2 sentences: verdict and tightest constraint; name any must-have Draup can't check.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Can we staff it?": Role | Headcount, share of pool | Difficulty (0–10, band) | Median base pay (local, USD; vs comparison) | Rating.
- "Where the people are": Metro or region | Pool, role 1 | Pool, role 2 | Median base pay, role 1 | Role 2. Top 5.
- "Who we'd compete with": top 8 in-house employers (postings, last 12 months); one line on staffing, IT-services and outsourcing firms. Under 3 in-house: say so.
- "Country basics"; "Last 90 days": up to 5 events (date, company, what, jobs), layoffs first.
- Gaps: entity set-up, labour law, on-costs, incentives, visas and language skills are not in Draup.
- Detail: pool ranges, difficulty drivers, salary counts, full employer list.

RULES
- Write "annual base pay only" next to every cost.
- Must-haves Draup can't measure go in as assumptions, never as ratings.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name or role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Pay is annual base pay in local currency with USD at Draup's rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries = indicative only; Low confidence, 10th = 90th, a median repeated exactly for another role or place, or one out of line with its metros or seniority = placeholder, kept out of cost totals.
- Label every figure metro or country and never compare the two; country basics describe the place, not the talent pool.
- News: state the window; the company must be the actor; job numbers "as reported".
- Keep to about 600 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Can we staff [Roles and headcount] in [Country] within [Timeline]? One page: pool, difficulty and base pay per role vs [Comparison location], top metros, competing employers, labour-market basics, 90 days of layoff and centre news, verdict.
```

### Follow-ups

- Run "Location decision memo" for the top 3 metros in this brief with the same team.
- For the tightest role, show junior, mid and senior availability in the country and which adjacent roles could fill it.
- Which universities in [Country] produce the most graduates in the fields behind these roles?
- Turn this brief into one slide for the executive committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Give real headcount per role; a role's share of its own pool often decides the verdict more than the difficulty score.
- IT-services and outsourcing firms that hire heavily for your roles are rivals for talent, and also a possible build-operate-transfer route in.
- Recent layoffs in the country often mean experienced people available now; centre openings mean more competition for the same pools.
- Run it again with a second country to give leadership a side-by-side; keep the roles and headcount identical.

## Assemble the quarterly board talent pack

- **id:** `exec-board-talent-pack`
- **What you get:** A two-page quarterly board pack on fixed windows: a scorecard of you against 2 peers (hiring, exits, growth, postings), a market call, three rated talent risks, the quarter's events and three asks, under a single Bottom line.
- **Use it when:** Each quarter, when the board or people committee wants one pack rather than separate pages. Use "Board workforce scorecard against peers" for the full scorecard with brand scores and a third peer, "Monthly talent market pulse for the CHRO" for the monthly market read, and "Enterprise talent risk register" for all six risks with owners.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. northwindhealth.com); Peers (e.g. litwarehealth.com, cityhospitalgroup.org); Industry (e.g. Healthcare Insurance); Main country (e.g. United States of America); Critical roles (e.g. Actuarial Analyst, Data Scientist); Previous pack (optional) (e.g. last quarter's two tables); Context (optional) (e.g. our HR system shows 10% voluntary attrition)

### Detailed prompt

```text
Act as the CHRO's chief of staff assembling the quarterly board talent pack. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [2 websites, e.g. litwarehealth.com, cityhospitalgroup.org — skip if you saved talent competitors]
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
8. News, 90 days: one lookup for the industry in the country (layoffs, centre setups and expansions) and one for us and the peers by name (any category: cuts, acquisitions, leadership changes, openings). Stories from other parts of the industry (e.g. property insurers when we are a health insurer) go after ours and count towards the market rating only if I say they compete with us for talent.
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
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, industry, place and company to Draup's exact name first and say which name was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name or role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Talent flow counts job moves, not people: print the window. Coverage uses the whole company; under 30%, rates are "directional". No percentages on under 30 moves.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Postings: no job boards; merge duplicate names.
- News: the company must be the actor; drop duplicates and mis-tags; cuts "as reported". Never output individuals' names.
- Keep to about 650 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Quarterly board talent pack for [Our company] vs [Peers] in [Main country]: one scorecard (hiring, exit rate, growth, postings), a market call, scarcity, exit-trend and talent-drain ratings for [Critical roles], the quarter's events and three asks.
```

### Follow-ups

- Add employer-brand scores and a third peer by running "Board workforce scorecard against peers" on the same windows.
- For the highest-rated risk, give me the evidence in more detail and a mitigation with an owner.
- Turn the pack into two slides with action titles and a source line. Check your Draup licence before publishing Draup data externally.
- Prepare the 5 questions directors are most likely to ask about this pack, with a one-line answer each.

### Tips

- Agree the peers, roles and windows with the board secretary once a year; a pack that changes shape every quarter hides movement.
- Paste last quarter's tables each time so the arrows show change rather than a fresh snapshot.
- Your own HR-system attrition usually belongs beside the pack, not inside it; Draup's rates are for comparing companies on a like-for-like basis.
- If the latest month looks unusually quiet for every company, it is often still filling in; check before calling a slowdown.

## Workforce reduction brief for the board

- **id:** `exec-reduction-board-brief`
- **What you get:** A board brief for a planned reduction: how easily the local job market can absorb each affected role (postings, share, employers hiring, pay), how peers handled recent reductions as reported, your employer-brand exposure, and the conditions the board should set.
- **Use it when:** The board or ExCo must approve a planned reduction or site closure and wants the external picture first. Use "Where can our affected staff find work?" for the detailed outplacement map with adjacent roles, "Redeployment memo for roles at risk" to make the case for moving people internally first, and "Layoff tracker for an industry or region" for layoffs across a market.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. woodgrovebank.com); Affected roles and places (e.g. 120 Customer Service Representatives in Manchester, 40 Accountants in Leeds); Industry and country (e.g. Banking & Financial Services, United Kingdom); Peers for precedent (optional) (e.g. Contoso Bank, Lloyds Banking Group, NatWest Group); News window (optional) (e.g. 180 days); Context (optional) (e.g. voluntary scheme first; consultation starts in February)

### Detailed prompt

```text
Act as my HR strategy lead writing a board brief on a planned workforce reduction. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Affected roles and places: [up to 3 pairs with numbers, e.g. 120 Customer Service Representatives in Manchester, 40 Accountants in Leeds]
- Industry and country: [e.g. Banking & Financial Services, United Kingdom]
- Peers for precedent (optional): [up to 3, e.g. Contoso Bank, Lloyds Banking Group, NatWest Group]
- News window (optional): [default 180 days, since reductions are planned over quarters]
- Context (optional): [e.g. "voluntary scheme first; consultation starts in February"]

STEPS
1. Find our company by website; if it returns a subsidiary or different organisation, retry once by name, show both and ask me. Resolve each role, place (metro) and peer.
2. Precedents: layoff news in the window for our industry in the country, plus the peers and us (one or two lookups). One row per company and event: date, size as reported, stated reason and approach (voluntary, phased, site closure) where stated.
3. Per pair: job postings for the role in the place, last 12 months, all industries summed (one lookup); share = affected people ÷ postings × 100.
4. Per pair: top 15 employers posting for the role there, last 12 months. Drop us, keep the top 5 in-house; staffing firms are temporary routes.
5. Per place: median base pay for the affected roles (one lookup per place).
6. Our employer-brand score: the 0–10 index, review count, and the Leadership & Management, Career Advancement and Work Environment & Safety sub-scores.
7. Outlook per pair (editable defaults; first match wins): under 30 postings = "Thin"; share 10%+ = "Tight"; 3–10% = "Workable with support"; else "Absorbable".
8. Overall: 2+ Tight or Thin pairs = "High local impact: phase it and fund outplacement"; one = "Mixed: targeted support for that pair"; else "The local market can absorb it".

OUTPUT
- Bottom line: 2 sentences: how hard the local markets will be for the people affected, and what the board should require before approving.
- Recommended next step: one action (owner, what, by when) and its number.
- "Local absorption": Role, place | Affected | Postings, last 12 months (share %) | Median base pay | Outlook.
- "Who else is hiring them": top 5 in-house employers per pair (postings); staffing firms in one line.
- "Peer precedents": Company | Date | Size as reported | Stated reason | Approach. Up to 6 rows, peers first.
- "Brand exposure": index (reviews) and the three sub-scores, with the lowest named.
- "Board considerations": 3 bullets: phasing, outplacement and redeployment, reputation.
- Gaps: severance cost, consultation and notice law, union positions, internal redeployment options and our own exit data aren't in Draup.
- Detail: employer lists, pay ranges and confidence, merged or dropped stories.

RULES
- Postings show demand, not guaranteed jobs: never forecast how many people will find work or how fast.
- A peer's approach is precedent, not a recommendation.
- Use neutral language: "roles affected", "colleagues leaving".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name first and say which name was used. A missing row means Draup didn't recognise it or has no data, not zero: retry once with the nearest name or role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Pay is annual base pay in local currency: show the currency, the USD equivalent at Draup's rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries, Low confidence or 10th = 90th: indicative only.
- Postings: leave out job boards, flag staffing firms, merge duplicate names before ranking.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews, call it directional. Use scores only; never quote or paraphrase individual reviews.
- News: state the window; the company must be the actor; drop duplicates, re-dated and mis-tagged stories; cuts "as reported", noting conflicts. Never output individuals' names.
- Keep to about 600 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Board brief on reducing [Affected roles and places] at [Our company]: local postings and share per role, who else hires them, base pay, peer reductions in [Industry and country] as reported, our brand exposure, and an overall local-impact call.
```

### Follow-ups

- For the tightest pair, run "Where can our affected staff find work?" with adjacent roles and pay.
- Draft a one-page outplacement briefing for the affected colleagues using the employer lists. Check your Draup licence before publishing Draup data externally.
- Which of our own open roles could take some of these people? Compare their difficulty and pay with the affected roles.
- Turn the brief into one slide with the board's conditions as the ask.

### Tips

- Boards often ask how peers did it; precedent on phasing and voluntary schemes is usually more persuasive than the headline number.
- Run it before consultation starts, so outplacement support is budgeted rather than improvised.
- A role with plenty of postings can still be hard for long-tenured staff to move into; pair this with your own skills data.
- Re-run the brand section six months later to see whether the reduction moved employee sentiment.

## Hybrid and remote evidence for leadership

- **id:** `exec-flex-policy-evidence`
- **What you get:** An evidence page for a hybrid or remote policy decision: the explicitly remote share of job ads at you and up to 3 peers, the market floor for your key roles, and Draup's Work Design & Flexibility employee score for each company, with a read-out and three implications.
- **Use it when:** ExCo debates an office-attendance or remote policy and asks what peers offer. Use "Contract, part-time and remote mix" for the work mix of one role across markets, "Remote employers competing for a role" to see who advertises remote roles nationally, and "Employer brand vs three rivals" for the full brand comparison.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. fabrikam.com); Peers (e.g. cohoindustrial.com, adventure-works.com, wingtipindustrial.com); Country (e.g. Germany); Key roles (e.g. Software Development Engineer, Data Analyst, Project Manager); Policy under discussion (optional) (e.g. four office days a week from January); Context (optional) (e.g. engineering exits rose after the last office mandate)

### Detailed prompt

```text
Act as my people-analytics partner preparing evidence for a leadership discussion on hybrid and remote work. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Peers: [up to 3 websites, e.g. cohoindustrial.com, adventure-works.com, wingtipindustrial.com — skip if you saved talent competitors]
- Country: [full name, e.g. Germany]
- Key roles: [up to 3, e.g. Software Development Engineer, Data Analyst, Project Manager]
- Policy under discussion (optional): [e.g. "four office days a week from January"]
- Context (optional): [e.g. "engineering exits rose after the last office mandate"]

STEPS
1. Find each company by website; if the name returned is a subsidiary, brand or different organisation, retry once by name, show both and ask me; drop any peer that is us. Resolve the country and roles. First pass: us and 2 peers; then offer the third.
2. Per company: its job postings in the country by location type, last 12 months (one lookup each). Explicitly remote share = remote postings ÷ all postings in that answer × 100, reported as "at least X%".
3. Per key role: the same split for all employers in the country (one lookup each), as the market floor.
4. Per company: Draup's employer-brand score, review count and the Work Design & Flexibility sub-score; keep nothing else.
5. Read-out for us (editable defaults; first match wins): under 100 postings = "Too few to call"; our share under half the peer average and at least 2 points lower = "Behind peers in ads"; over double and at least 2 points higher = "Ahead of peers in ads"; else "In line".
6. Flexibility score: within 0.3 of a peer = tie; otherwise say which companies score higher or lower than us.

OUTPUT
- Bottom line: 2 sentences: how our explicit remote offer and employees' flexibility score compare with peers, and what that means for the policy under discussion.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Remote in job ads": Company | Postings, last 12 months | Explicitly remote, at least % | Read-out.
- "Employee view": Company | Brand index (reviews) | Work Design & Flexibility (0–10) | vs us.
- "Key roles in the market": Role | Postings, last 12 months | Explicitly remote, at least %.
- "What it means": 3 bullets: fact → implication for attraction, retention or the policy wording.
- Gaps: hybrid and office-day rules are rarely captured in ads; actual attendance, policy documents and exits by work pattern aren't in Draup; check works-council or consultation duties before changing policy.
- Detail: raw counts per company and role; names used.

RULES
- Ads show what employers advertise, not what they allow: never state a peer's actual policy.
- Never report hybrid or on-site shares: most ads don't state them.
- A missing sub-score = "Not in Draup", never ranked.
- Keep the policy under discussion out of the tables; test it only in "What it means".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name first and say which name was used.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months. Treat remote shares as "at least X% explicitly remote"; leave out job boards.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Hybrid and remote evidence for [Our company] vs [Peers] in [Country]: explicitly remote share of each company's job ads, the market floor for [Key roles], and each company's Work Design & Flexibility score, with a read-out for leadership.
```

### Follow-ups

- Repeat the remote-share check for [Key role] only, at us and each peer.
- Which employers advertise the most explicitly remote roles for [Key role] in [Country]?
- Draft three talking points for managers explaining the policy, using only these figures. Check your Draup licence before publishing Draup data externally.
- Compare our Work Design & Flexibility score in [Country] with our score in [Second country].

### Tips

- Explicit remote shares are a floor; the gap between companies is usually more telling than the level.
- Pair the ad evidence with your own exit interviews: the employee score shows sentiment, your data shows behaviour.
- Re-run it a quarter after a policy change; a drop in the flexibility score often shows up before exits do.

## Revenue per employee against peers

- **id:** `exec-productivity-vs-peers`
- **What you get:** A board-ready page comparing revenue and EBITDA per employee with up to 2 peers (a third on request), next to each company's revenue growth and workforce growth, with a verdict on whether headcount is growing faster than the business.
- **Use it when:** Before an annual operating-plan or headcount-budget discussion, or when the board or CFO asks "are we carrying more people than our peers?". Use "Board workforce scorecard against peers" for hiring, exit and brand measures, and "How fast are peers growing this function?" when the question is one function's growth rather than the whole company.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. northwindhealth.com); Peers (e.g. litwarehealth.com, cityhospitalgroup.org); Context (optional) (e.g. our HR system shows 38,500 employees incl. contractors; we sold a regional unit in January)

### Detailed prompt

```text
Act as my people-analytics lead preparing a board page on workforce productivity. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites in the first pass, e.g. litwarehealth.com, cityhospitalgroup.org — skip if you saved talent competitors; offer a third peer at the end]
- Context (optional): [e.g. "our HR system shows 38,500 employees incl. contractors; we sold a regional unit in January"]

STEPS
1. Find each company by website; if the match is a subsidiary, brand or different organisation, retry once by name, show both and ask me.
2. Per company: reported headcount and sub-industries; latest revenue and EBITDA with year-on-year growth, financial year and rate to USD.
3. Per company: monthly talent flow for the 12 months ending about 3 months ago: starting tracked workforce (first month minus its net change), ending, and the largest month of exits.
4. Compute: revenue and EBITDA per employee (USD thousands, ÷ reported headcount); tracked workforce growth %; growth gap = revenue growth − workforce growth (points); coverage = ending tracked ÷ reported headcount.
5. If one month's exits exceed 3 times the company's median month (editable default), check where they went: a one-way move to one organisation (sale, transfer, outsourcing) is shown separately, with growth given with and without it; the verdict uses "without".
6. Verdict per company (editable defaults), checked in this order, first match wins:
   - "Data gap" if revenue or reported headcount is missing, or coverage is under 30% (common for mutual and privately held insurers: offer to use figures I give in Context, labelled "user-supplied"), or its financial year is more than one year older than the others';
   - "Contracting" if revenue growth is below 0;
   - "Adding people faster than revenue" if the growth gap is −3 points or lower;
   - "Scaling efficiently" if the growth gap is +3 points or higher;
   - otherwise "In step".
7. Rank revenue per employee; within 5% (relative) = same rank, "in line"; Data gap = unranked.

OUTPUT
- Bottom line: 2 sentences: where we sit on revenue per employee and growth discipline against these peers, and what it means for next year's headcount plan.
- Recommended next step: one action (owner, what, by when) and the number behind it.
- "Productivity and growth": Company (rank) | Revenue per employee (USD k, FY) | EBITDA per employee (USD k, FY) | Revenue growth vs tracked workforce growth (%, FY / 12 months to [month]) | Verdict. Us first.
- "So what": 3 bullets: fact → implication for the board.
- Gaps: contractors and outsourced staff are outside reported headcount (outsourcing raises revenue per employee); business mix changes staffing needs; workforce cost and our HR-system headcount are internal.
- Detail: per company headcount (reported, tracked start and end), coverage, revenue and EBITDA (local and USD), largest exit month, any one-way move.

RULES
- Revenue per employee mixes a financial year with a headcount of unstated date, and tracked growth covers a different 12 months: print the year or window in every column header and never present the growth gap as exact.
- When peers' sub-industries differ from ours, say so beside the table and treat a revenue-per-employee gap under 15% (editable default) as explained by mix, not efficiency.
- Coverage under 30%: show that company's workforce growth as "directional" and give it no verdict beyond "Data gap".
- Keep our HR-system figures (from Context) out of the table; mention them once under Gaps.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used; a missing company means Draup didn't recognise it or has no data, not zero: retry once, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported vs people Draup tracks): label each figure and use the pair only for coverage.
- Talent flow counts job moves, not people: print the window. Financial figures follow each company's fiscal calendar; convert to USD at Draup's own rate.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare revenue and EBITDA per employee for [Our company] and [Peers] (up to 2), with each company's revenue growth against its tracked workforce growth, and say who is adding people faster than revenue.
```

### Follow-ups

- Add a third peer and keep the same windows and verdict rules.
- For the peer with the highest revenue per employee, show which functions' job postings rose or fell over the last 12 months.
- Turn this into one slide for the board: one headline, the table and three bullets.
- Show how many people each peer's workforce gained or lost to us over the same 12 months.

### Tips

- Revenue per employee is most useful against peers with a similar business mix; a reinsurer or a health plan often staffs very differently from a property insurer.
- Pair this page with your own HR-system headcount, including contractors, before drawing conclusions about efficiency.
- Run it once a year with the same peers so the growth gap becomes a trend the board recognises.

## Market update for clients and candidates

- **id:** `exec-desk-market-report`
- **What you get:** A short, publishable quarterly market update for one desk in one market: postings for its roles against last year and last quarter, the in-house employers hiring most, base-pay ranges and hiring difficulty, three takeaways for clients or candidates and a Heating, Mixed or Cooling call.
- **Use it when:** Once a quarter per desk, as a newsletter, social post, client email or a reason to call. Use "What changed this month for my role" for an internal monthly read on one role, "Client market pack for a business review" when the update is about one client's own hiring, and "Turn any answer into a slide" to make a slide from the result.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Desk roles (e.g. Java Developer, Data Engineer, Business Analyst); Market (e.g. Toronto); Quarter (e.g. last 3 complete months); Audience (e.g. clients, candidates, or both); Context (optional) (e.g. we place mainly contract staff for banks)

### Detailed prompt

```text
Act as my market-research lead at a staffing firm, writing a market update for clients and candidates. Use Draup for Talent for every fact.

INPUTS (edit these)
- Desk roles: [2–3 roles one desk places, e.g. Java Developer, Data Engineer, Business Analyst]
- Market: [one metro or country, e.g. Toronto]
- Quarter: [default the last 3 complete months]
- Audience: [clients, candidates, or both (default)]
- Context (optional): [e.g. "we place mainly contract staff for banks"]

STEPS (about 13 lookups; first pass up to 3 roles, offer the 4th)
1. Resolve each role and the market to Draup's exact names; common titles may not be Draup roles: use the nearest role and say so.
2. Trend: monthly postings per role in the market (one lookup per role), last 15 complete months, in date order; add the roles together for the desk. The quarter vs the same quarter a year earlier and vs the quarter before, for each role and for the desk.
3. Who is hiring: top 30 posting companies for the desk roles in the quarter, job boards excluded, and the same for the quarter a year earlier. Clean as the posting rule below says, flagging untagged names that look like agencies. Keep up to 8 in-house employers (say so if fewer survive) and mark any new to the list or up or down 30%+ (editable default) only where both quarters have 10+ postings; otherwise write "small numbers". Drop trade bodies and community job boards as well as job portals.
4. Pay: one lookup for all desk roles: median base pay, 10th–90th percentile, confidence, salaries, refresh date.
5. Difficulty: one lookup for all desk roles: score, band and top driver.
6. News, last 90 days: one search for layoffs, openings and expansions in the market touching these roles; keep up to 3 dated items.
7. Verdict per role and for the desk, first match wins (editable defaults): Heating = up 10%+ on both a year earlier and the quarter before; Cooling = down 10%+ on both; Mixed = the rest; a missing window = "unknown"; under 50 postings in either compared quarter = "too thin to call" (editable default), never Heating or Cooling, and keep it out of the headline.

OUTPUT
- Bottom line: 2 sentences: is this market heating or cooling for the desk, and what it means for the chosen audience this quarter.
- Recommended next step: one action for our desk (who, what, by when) and the number behind it.
- Headline: one plain, factual line. No hype.
- Table "The market this quarter": Role | Postings (vs a year earlier) | Median base pay (local; 10th–90th) | Difficulty (band) | Verdict.
- "Who is hiring": up to 8 in-house employers with postings and change; one line each on the IT-services and staffing-firm shares.
- "What it means": 3 bullets for the audience (clients: pay to offer, heaviest competition; candidates: who is adding roles, pay ranges).
- Gaps: postings are ads, not hires; Draup has no time-to-fill or contract-rate data.
- Detail: the monthly series; raw employer lists; pay confidence and salaries; dated news.

RULES
- Written for outside readers: plain words and the line "Source: Draup for Talent, [refresh month]". Check your Draup licence before publishing Draup data externally.
- Name companies only as market facts, never as our clients; never name people.
- Leave pay with under 30 salaries, Low confidence or a 10th equal to the 90th out of the table; note it in Detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Never fill gaps from memory or outside sources; put the window and unit on every number.
- Job postings: leave out job boards and aggregators, flag staffing firms, merge duplicate company names, and separate IT-services and consulting employers from companies hiring for themselves.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; scores within 0.3 points are a tie.
- News: the company must be the actor; drop duplicates and mis-tagged items; job-cut numbers are "as reported".
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Write a quarterly market update for my [Desk roles] desk in [Market] for [Audience]: postings vs last year and last quarter, top in-house hirers, base pay, difficulty, 3 takeaways, Heating/Mixed/Cooling. Plain words, sourced.
```

### Follow-ups

- Rewrite the update as a 150-word social post. Check your Draup licence before publishing Draup data externally.
- Make a candidate version that leads with who is adding roles and pay ranges.
- Run the same update for our finance desk (Accountant, Financial Analyst, Payroll Analyst) in Calgary.
- Which of the top in-house hirers are not yet our clients, and what would we pitch them?

### Tips

- Publish on the same schedule with the same roles so readers can compare quarters.
- Lead with one honest number; a cooling-market story often builds as much client trust as a hot one.
- A large IT-services and staffing share often explains why clients feel the competition for contractors; say so plainly.
- Keep company names to market facts and never imply they are your clients.

## Quarterly TA review with market context

- **id:** `exec-ta-quarterly-review`
- **What you get:** A quarterly page for the CHRO and finance that sets your hires, days to fill and agency share for up to 4 roles against what the market did in the same quarter, so every result is read as a market headwind, a market tailwind, a real gain or a process issue.
- **Use it when:** In the first two weeks after a quarter closes, before the TA business review with the CHRO, CFO or operations leaders. Use "Monthly scorecard for my critical roles" for the monthly look forward, "Market problem or our process?" to dig into one slow req with its funnel, and "Monthly talent market pulse for the CHRO" for an industry news view without your own results.
- **Best for:** Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Place (e.g. Denver, Colorado); Quarter (e.g. July–September 2026); Our results (e.g. Registered Nurse: 210 hires, 47 days, 18% agency (last year 240, 41 days, 22%)); Context (optional) (e.g. nurse pay up 4% in April; a new hospital opened nearby in June)

### Detailed prompt

```text
Act as my TA analyst preparing the quarterly review for the CHRO and finance. Use Draup for Talent for every market fact; the TA results are mine.

INPUTS (edit these)
- Place: [one metro or country, e.g. Denver, Colorado]
- Quarter: [last complete quarter, e.g. July–September 2026]
- Our results: [up to 4 roles, each with hires, median days to fill and agency share of hires, this quarter and the same quarter last year, e.g. "Registered Nurse: 210 hires, 47 days, 18% agency (last year 240, 41 days, 22%); Medical Coder: 14, 39 days, 0% (12, 44 days, 0%)"]
- Context (optional): [e.g. "nurse pay up 4% in April; a new hospital opened nearby in June"]

STEPS
1. Resolve the place and roles; map job families to the nearest Draup role, flagging approximate matches. Over 4 roles: take the 4 with most hires and offer to continue.
2. Per role, one lookup: monthly postings in the place from the start of the same quarter last year to the end of this quarter, re-sorted by month. Market change = this quarter vs the same quarter last year; also vs the previous quarter. Print windows.
3. Hiring difficulty for all roles in one lookup (on Draup's 0–10 scale), band and top driver.
4. For the 2 roles with the highest agency share: the quarter's postings, job portals excluded, all industries summed (unassigned included), and the same for Draup's "Recruitment & Staffing Services" sub-industry. Market staffing share = staffing ÷ all, shown as "at least X% of postings, not hires": staffing firms without an industry tag sit in the unassigned bucket, so print that bucket's share too.
5. Our change vs the same quarter last year; under 10% (3 points for shares) = "steady" (editable defaults).
6. Days-to-fill read (first match wins; editable defaults):
   - Too thin: under 50 market postings in either quarter.
   - Steady: our days steady (step 5).
   - Market headwind: our days worse, market postings up 10%+.
   - Our process: our days worse, market postings flat or down.
   - Market tailwind: our days better, market postings down 10%+.
   - Real gain: our days better, market postings flat or up (flat = within 10% either way).
7. Agency read (editable default): our agency share 5+ points above the market staffing share = "room to convert"; otherwise "in line with the market". If the unassigned bucket is over 30% of postings (editable default), add that "room to convert" may be overstated.

OUTPUT
- Bottom line: 2 sentences: which results the market explains and which are ours to own or claim.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Our results against the market": Role | Our days (change) | Market postings (change vs last year) | Difficulty (band) | Read.
- Table "Agency use": Role | Our agency share (change) | Market staffing share (at least) | Read.
- "For finance": 3 bullets, one number each.
- Gaps: postings are not hires and include reposts; Draup has no time-to-fill, offer or agency-spend data: those come from your ATS and invoices.
- Detail: monthly postings and drivers.

RULES
- Never credit the team with a gain the market explains: "Market tailwind" stays labelled as such.
- A month 40%+ above the window's monthly average is a spike: say whether the read changes without it.
- Name any context I give beside the rows it may explain; never treat it as proven.
- Missing difficulty or postings: read "unknown", never a verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check that every role I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Leave out job boards and aggregators, flag staffing firms. Growth comes from two explicit windows.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; scores within 0.3 points are a tie. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Our results] in [Place], [Quarter]: set our days to fill and agency share against market postings vs a year ago, hiring difficulty and staffing share, and read each as headwind, tailwind, real gain or process.
```

### Follow-ups

- Turn this review into three slides for the CFO: results, what the market explains, and what we will change next quarter.
- For each role read as "Our process", list the funnel stages to check first and the Draup figure that shows the market loosened.
- Rerun the review against the previous quarter instead of the same quarter last year.
- For the role with "room to convert", show whether a direct hire or an agency hire makes sense for the next openings.
- Write a 120-word note to the CHRO summarising which results we can claim and which the market gave us.

### Tips

- Bring the same four roles every quarter so the trend in the reads, not just one quarter, shows up in the review.
- A "Market tailwind" quarter is a good time to bank process changes: when the market tightens again, the gain you made yourselves is the part that stays.
- Agency share of hires is usually best taken from vendor invoices rather than the ATS source field, which is often left blank.
