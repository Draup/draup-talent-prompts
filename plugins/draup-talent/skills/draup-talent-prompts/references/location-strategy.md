# Location and GCC strategy

City shortlists and profiles, country risk, competitors' footprints and centre openings.

## Shortlist cities for a new hub

- **id:** `location-hub-shortlist`
- **What you get:** A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first.
- **Use it when:** You're choosing where to put a new team or hub and have 3–4 candidate cities (more on request). Use "Two cities head to head" once you're down to two finalists, "Which cities can absorb our hiring?" or "Cheaper second-tier cities in a country" when you don't have a candidate list yet, and "Can this city staff our new centre?" once a city is picked.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Data Engineer, Financial Analyst); Headcount mix (optional) (e.g. 30 Data Engineers, 20 Financial Analysts); Candidate cities (e.g. Kraków, Lisbon, Bucharest, Budapest); Weights (optional) (e.g. supply 35, pay 25, difficulty 25, cost of living 15); Context (optional) (e.g. must overlap UK working hours; we already have 40 people in Lisbon); Industry (optional) (e.g. Insurance (adds a peer-centre count))

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 3 (3 roles: 3 cities per pass), e.g. Data Engineer, Financial Analyst]
- Headcount mix (optional): [hires per role, e.g. 30 and 20]
- Candidate cities: [up to 4, e.g. Kraków, Lisbon, Bucharest, Budapest]
- Weights (optional): [default supply 35, pay 25, difficulty 25, cost of living 15]
- Industry (optional): [e.g. Insurance; adds a peer-centre count]
- Context (optional): [e.g. "UK-hours overlap"]

STEPS
1. Resolve roles and cities to Draup's exact names.
2. Supply: per city, one pull for all roles: pool, 95% range, growth/yr (projected).
3. Pay: per role, one pull across all cities: median, 10th–90th percentiles, confidence.
4. Difficulty: per city, one pull for all roles; where a city has none for a role with usable data, use the country's, labelled.
5. Place: cost of living, crime and commute per city, with each city's country in the same pull (a city left out has no figures: use its country, labelled). With Industry, after scoring, count companies whose main industry is Industry with a capability centre in the top 2 cities (one lookup each; context only; on a zero, retry the wider area).
6. Score each criterion 0–10: best city 10, others in proportion (pool: 10 × value ÷ best; pay, difficulty, cost of living: 10 × best ÷ value); within 5% (difficulty: 0.3 points) both take the higher score. Weight roles by headcount mix (equal if none), then apply weights.

OUTPUT
- Bottom line: 2 sentences: the city to back, the runner-up and what it means for the plan.
- Recommended next step: one action (who validates what, by when) and the number behind it.
- "Shortlist": Rank | City | Score (0–10) | Strongest factor | Weakest factor.
- "By role": City | Role | Talent pool (95% range; growth/yr, projected) | Median base pay (USD; confidence) | Difficulty (0–10, band). Up to 10 rows.
- Gaps: rents, incentives, visas, labour law.
- Detail: local-currency pay ranges, labelled place figures, scoring sheet; with Industry, peer-centre counts (companies, not jobs or people).

RULES
- "Thin": a role's pool under 10 × its planned hires (editable default). A city thin for the biggest role can't rank first; if all are, rank on score and suggest splitting roles.
- No usable data for a role in a city (no row, or a pool under 50 after the retry): supply 0; pay and difficulty "unknown", other weights scaled up; say so in the Bottom line.
- A city lacking usable supply, pay or difficulty for most roles despite many Draup profiles has a city-level data gap, not a talent shortage: don't rank it; show its country figures labelled "country, not comparable with cities" and suggest "Nearshore options for a high-cost home team".
- Placeholder pay (LOW confidence, round median with narrow range, a 10th percentile at the median or near the 90th, or one median in several cities): flag "indicative", score 5; if only one city has usable pay for a role, all score 5.
- Within 0.5 points: a tie; name the tie-breaker.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and industry to Draup's exact name and say which was used. A missing row means not recognised or no data, not zero: say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "median annual base pay, PLN"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers.
- Label every location figure city or country.
```

### Quick version

```text
Rank [Candidate cities] for a hub hiring [Roles] (hires per role: [Headcount mix]; weights: [Weights]; if not given, use supply 35, pay 25, difficulty 25, cost of living 15). Look up talent pool and hiring difficulty one city at a time (several cities in one lookup come back added together, or as one city only). Per city and role show the talent pool with its 95% range and projected growth, median annual base pay in local currency and USD with confidence, and hiring difficulty (0–10, higher = harder); per city show cost of living, labelled city or country. Never rank on LOW-confidence pay or pay whose 10th and 90th percentiles are equal. Scores within 0.5 points are a tie. If a city has no talent pool, pay or difficulty figure for a role, write "Not in Draup", keep that city out of the ranking and say it is a data gap, not a talent shortage. Flag pools under 10 times the hires, show how you scored, and name the city to visit first.
```

### Follow-ups

- Plan how to split [Role] between the top two cities with "Split one team across two cities".
- Cost the full team in the top two cities with "Team cost across three locations".
- Run "Two cities head to head" on the top two cities.
- Run "Can this city staff our new centre?" for the winning city with our full role mix.
- Turn this into a one-slide summary for our location committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Give the headcount mix: a city that is deep for your smaller role but thin for your biggest one often looks better than it is.
- Cities can resolve to a wider metro or county area; the answer says which name was used, so check it matches the place you mean.
- Treat scores within half a point as a tie and let a visit, rents or incentives decide.
- Projected supply growth is often a good tie-breaker for a hub you plan to grow for years.

## One-page city talent profile

- **id:** `location-city-profile`
- **What you get:** A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.
- **Use it when:** Someone asks "what do we know about this city?" before a visit, board discussion or site decision. Use "Site-visit briefing for one city" when you're about to visit and want questions to ask, "Shortlist cities for a new hub" to rank several cities, and "Country risk screen" when the question is about the country rather than a city.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** City (e.g. Guadalajara); Roles (optional) (e.g. Java Developer, Data Analyst); Industry (optional) (e.g. automotive); Context (optional) (e.g. board asked for a one-pager before the site visit)

### Detailed prompt

```text
Act as my location-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Guadalajara]
- Roles (optional): [up to 3, e.g. Java Developer, Data Analyst]
- Industry (optional): [e.g. automotive]
- Context (optional): [e.g. "site-visit one-pager"]

STEPS
1. Resolve the city (metro and country) and roles to Draup's exact names.
2. Pull the city's location profile; note whether each figure is city- or country-level.
3. Population, labour force, unemployment, median age and female workforce share (most cities have none: use the country's).
4. Pull the city's 50 largest employers by Draup-tracked workforce (Industry only, if given). Drop universities, government bodies, self-employed placeholders, dealers and retail outlets (unless Industry is retail) and defunct or merged names; merge duplicates and parent/subsidiary pairs.
5. Roles (if given), one pull each: talent pool; median base pay with national median; hiring difficulty (the country's if the city has none, labelled).

OUTPUT
- Bottom line: 2 sentences: what kind of talent market this is and the main reason for or against it.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "The place": Measure | Value | Level (city/country) | As of. Up to 13 rows: cost of living (index, band), meal for two, commute, crime, population, median age, female workforce share, unemployment, inflation, corporate tax, rule of law, political stability, time zone.
- "Who employs people here": Employer | Tracked workforce in city | Likely type (in-house, IT services/outsourcing, staffing, public sector; by name). Top 10 (in Detail if roles are given).
- "Your roles here" (if given): Role | Talent pool (range; growth/yr, projected) | Median base pay (local; USD; confidence) | vs national median | Difficulty (band).
- Gaps: what Draup doesn't cover (rents, incentives, visas).
- Detail: governance trends, employers, removals.

RULES
- Scales: governance −2.5 to +2.5 (higher = better); labour freedom 0–100 (higher = more flexible); civil liberties 1–7, crime and pollution 0–100 (higher = worse); cost of living indexed to a reference city at 100. Bands describe size, not good or bad.
- A role pool under 50 or with no range is "too thin to estimate"; its pay and difficulty are unreliable.
- City and national medians more than 40% apart: show both and flag a possible data issue; identical: the city figure is probably the national one (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Label every location figure city or country. Governance, inflation and tax are country figures. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
- Employer counts are Draup-tracked people in the city, all functions: not reported headcount, not your roles.
```

### Quick version

```text
One-page Draup profile of [City]: cost of living, safety, commute, country governance, tax and inflation (each labelled city or country), top 10 employers after cleaning, and pool, pay and difficulty for [Roles].
```

### Follow-ups

- Compare this city with [City B] using "Two cities head to head".
- Show the 10 companies posting most for [Role] here in the last 12 months.
- Re-run the employer list for [Industry] only (for an engineering hub, try Product Engineering Services to see the engineering-services firms).
- Build the full visit pack with "Site-visit briefing for one city". Check your Draup licence before publishing Draup data externally.

### Tips

- Add an industry filter: the all-industry list is often led by universities, public bodies and contract manufacturers.
- Every figure says whether it is city or country level; many smaller cities only have quality-of-life figures of their own.
- Add your top 2–3 roles: a city's profile matters less than whether your people are there.
- Draup's role names are specific; if a role comes back missing, the answer retries with the closest Draup name and says which it used.

## Site-visit briefing for one city

- **id:** `location-site-visit`
- **What you get:** A one-page brief to take on a site visit: the talent picture for your roles, the employers and hirers you'd meet or compete with, the last 90 days' openings and layoffs, place facts, and questions to ask agencies, universities, peer employers and the city's investment agency.
- **Use it when:** A few weeks before visiting a shortlisted city. Use "One-page city talent profile" for a desk profile without a visit agenda, "Who I'd compete with in a city" for the full competitor read, and "Industry peers with centres in a city" to list peers that already run a centre there.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** City (e.g. Porto); Roles (e.g. Mechanical Engineer, Embedded Software Engineer); Industry (e.g. Automotive); My company (optional) (e.g. Fabrikam Manufacturing); Context (optional) (e.g. visiting with the COO; meeting the investment agency and two universities)

### Detailed prompt

```text
Act as my site-visit briefing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [the city you're visiting, e.g. Porto]
- Roles: [up to 3, e.g. Mechanical Engineer, Embedded Software Engineer]
- Industry: [as Draup names it, e.g. Automotive]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]
- Context (optional): [e.g. "meeting the investment agency and two universities"]

STEPS
1. Resolve the city, roles and industry (say if the city resolves to a wider area).
2. Talent: one pull for all roles (pool, 95% range, growth/yr, projected); one for difficulty with drivers (the country's if none, labelled).
3. Hirers: the 15 companies posting most for the roles in the city (12 months, job boards excluded); keep 8 after removing boards and flagging staffing firms. The pull adds roles up: never split it by role.
4. Industry employers: the city's 50 largest; drop universities, public bodies, dealers and retail outlets (unless Industry is retail) and defunct names; merge parent/subsidiary pairs; keep 8.
5. News: one search for the city, last 90 days: centre setups and expansions, and layoffs; keep items naming the company and the city.
6. Place: cost of living, crime, commute, unemployment and corporate tax.

OUTPUT
- Bottom line: 2 sentences: the case for this city, and the one thing the visit must confirm.
- Recommended next step: the first meeting to book and the data point behind it.
- "Talent at a glance": Role | Talent pool (95% range; growth/yr, projected) | Difficulty (0–10, band).
- "Who to meet or watch": Company | Why (big employer, hires our roles, opening or cutting) | Evidence (figure, window). Up to 8.
- Questions to ask: 2–3 each for agencies, universities, peer employers and the investment agency, each naming the finding it tests.
- In the news: up to 5 lines (date, company, what happened, as reported).
- Place facts: one line, levels labelled.
- Gaps: what Draup doesn't cover (rents, incentives, visas, labour law, languages, university intake).
- Detail: drivers, cleaned lists, news dropped.

RULES
- A pool under 50 or without a range is "too thin to estimate": ask agencies; don't conclude.
- Big Industry employer = top third of the cleaned list (editable default); one that also hires our roles is a direct competitor: mark it.
- Questions must be answerable on the visit and never ask for individuals' details.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Job postings cover about the last 12 months. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Employer counts are Draup-tracked people in the city, all functions: not reported headcount, not your roles.
- News: state the window (90 days). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job numbers are "as reported".
- Label every location figure city or country; if a city has no city-level data, use the country and say so.
```

### Quick version

```text
Brief me for a site visit to [City] for [Roles] in [Industry]: talent pool and difficulty, top hirers, big local employers, last 90 days' openings and layoffs, place facts, and questions for agencies, universities, peers and officials.
```

### Follow-ups

- Add "Who could build our centre for us?" for [City] to the pack.
- Run "Find a leader for the new centre" in [City] before the visit.
- Turn this into a two-page visit pack for the travelling team. Check your Draup licence before publishing Draup data externally.
- After the visit, compare what we heard with this brief: [paste notes].

### Tips

- Send the questions to your hosts a week ahead; agencies and universities answer better with notice.
- The investment agency usually has incentive and rent figures Draup doesn't; bring the talent numbers to anchor the conversation.
- A company that is both a big local employer and a top hirer for your roles is worth meeting as a peer, and watching as a competitor.
- Run "Monthly watch on our candidate cities" in the weeks before the trip so the news is fresh.

## Can this city staff our new centre?

- **id:** `location-centre-staffing`
- **What you get:** A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- **Use it when:** You've picked (or nearly picked) a city and a role mix for a new centre, hospital, clinic, plant or distribution site and need to know whether the city can fill it on your timeline. Use "Shortlist cities for a new hub" while you're still choosing the city, "Peer centre ramp and attrition benchmarks" to set a realistic Ramp from how fast peers grew in the city, "Split one team across two cities" when one city can't carry a role, "One-city centre business case" to put cost, staffing, peers and country risk on one page for finance, and "Stress-test our hiring plan" when the plan spans several locations or you want budgets checked against market pay.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** City (e.g. Pune); Role mix (e.g. Java Developer 120, Customer Service Representative 100, Data Analyst 50, Business Analyst 30); Ramp (optional) (e.g. 12 months); Context (optional) (e.g. operations team leads must be in place before agents start)

### Detailed prompt

```text
Act as my centre-setup analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Pune]
- Role mix: [up to 6 roles with planned hires, e.g. Java Developer 120, Customer Service Representative 100, Data Analyst 50, Business Analyst 30]
- Ramp (optional): [months to full headcount; default 12]
- Context (optional): [e.g. "team leads before agents"]

STEPS
1. Resolve the city and roles to Draup's exact names.
2. Supply: one pull for all roles: pool, 95% range, growth/yr (projected).
3. Difficulty: one pull for all roles, with drivers (the country's, labelled, if the city has none).
4. Competition: city postings for the 4 largest roles, one role per pull (combined pulls add up): monthly average, last 12 months.
5. Per role: share of pool = hires ÷ pool; pace = hires ÷ Ramp months, and as a share of monthly postings.
6. Give each role a verdict, name the bottleneck (most hires above 5% of its pool, else highest share; ties by difficulty) and draft waves.
7. For the bottleneck role, pull the country's 5 largest metros; if none beats this city, name the next-largest as a split site, or a partner or second country.

OUTPUT
- Bottom line: 2 sentences: can this city staff the centre on this ramp; which role decides it.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Role check": Role | Hires as % of pool | Postings/month (last 12 months) | Difficulty (0–10, band) | Verdict. Largest role first.
- "Ramp plan": Wave | Months | Roles and hires | Why. Up to 3 waves.
- "Fallback" (if needed): Metro | Talent pool. Top 5.
- Gaps: offer acceptance, notice periods, internal moves, vendor capacity: check locally.
- Detail: pools (95% range, growth/yr, projected), planned hires, pace, difficulty drivers.

RULES
- Verdict, first match wins: No data (no row, or a pool under 50: "Not in Draup"; test with an agency first); Place elsewhere (hires over 5% of the pool); Stretch (2–5% of the pool, Very High difficulty, or pace above 20% of monthly postings); else Staffable, written "Staffable (difficulty unknown)" when Draup has no difficulty row for the role in the city. Ramps under 12 months: halve the pool thresholds. Roles under 10 hires: judge on difficulty and a pool of 50+ only (editable defaults).
- Under 10 postings a month: show the count, no pace share.
- Waves: Context prerequisites first; Stretch roles start in wave 1 and spread; Staffable roles fill evenly; Place-elsewhere roles go to the fallback metro or a partner (editable defaults).
- Use Draup's difficulty score, not the fallback list's hotspot flag.
- Specialist roles (claims, underwriting, actuarial): add their 2–3 largest peer roles to step 2; a peer 5×+ larger gets a "Hire as [peer role]" row and verdict (business confirms the work).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and city to Draup's exact name before pulling data and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Job postings cover about the last 12 months unless I give dates; city posting counts include every posting company.
```

### Quick version

```text
Can [City] staff our centre of [Role mix] within [Ramp]? Per role: planned hires vs talent pool, competing postings per month, hiring difficulty and a Staffable, Stretch or Place elsewhere verdict; name the bottleneck role and suggest hiring waves.
```

### Follow-ups

- Re-run with an 18-month ramp and show which verdicts change.
- Split [Bottleneck role] between [City] and [Second city] with "Split one team across two cities".
- Run "Who could build our centre for us?" in [City] for the roles rated Stretch or Place elsewhere.
- Put the base-pay cost of this role mix next to [Second city] with "Team cost across three locations".
- Turn this into a one-page staffing plan for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Name the roles the centre needs first (team leads, trainers, a site HR lead) in Context so the wave plan puts them up front.
- A role at 2–5% of the local pool is often fillable, but plan for a longer time-to-fill and some pay pressure.
- Monthly postings show how many other employers recruit the same people every month; your own pace is usually safest as a small share of that.
- If a narrow role returns no data, re-run it with a broader Draup role before ruling the city out.

## Split one team across two cities

- **id:** `location-team-split`
- **What you get:** A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb.
- **Use it when:** You're down to two finalist cities and neither can carry the whole team alone, or you want two sites for resilience. Use "Two cities head to head" to pick a single winner, "Can this city staff our new centre?" to test one city's full role mix, and "Which cities can absorb our hiring?" when the cities in a country are still open.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Roles and hires (e.g. Embedded Software Engineer 60, Mechanical Engineer 40, Electrical Engineer 30); City A (e.g. Kraków); City B (e.g. Bucharest); Ramp (optional) (e.g. 18 months); Lead city (optional) (e.g. Kraków); Context (optional) (e.g. each site needs at least 15 people to be viable)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles and hires: [up to 4, e.g. Embedded Software Engineer 60, Mechanical Engineer 40, Electrical Engineer 30]
- City A: [first finalist, e.g. Kraków]
- City B: [second finalist, e.g. Bucharest]
- Ramp (optional): [months to full headcount; default 12]
- Lead city (optional): [where leaders and specialists sit, e.g. Kraków]
- Context (optional): [e.g. "each site needs 15+ people"]

STEPS
1. Resolve both cities and every role to Draup's exact names.
2. Per city, one pull each for all roles: talent pool (95% range, growth/yr, projected); difficulty with drivers (the country's if none, labelled); median base pay (10th–90th percentiles, confidence, salaries if given).
3. Capacity per role and city = 5% of that city's pool (2.5% if Ramp is under 12 months).
4. Split each role (rules below), total each city, and cost the split at median base pay.

OUTPUT
- Bottom line: 2 sentences: the split, the hires neither city can absorb, and what it means for the plan.
- Recommended next step: one concrete action (who, what, by when) and the number behind it.
- "Split plan": Role | City A hires | City B hires | Not placeable | Why. Largest role first, then a total row.
- "City by role": City | Role | Talent pool (95% range; growth/yr, projected) | Difficulty (0–10, band) | Median base pay (USD; confidence).
- Cost: annual base pay per city (hires × median, USD) vs placing every placeable hire in the cheaper city; placeholder-pay roles named and left out.
- Gaps: what Draup doesn't show (two-site overheads, travel, rents, incentives, offer acceptance).
- Detail: local-currency pay ranges, capacities, difficulty drivers.

RULES
- Split, in order: (1) by share of pool; (2) cap each city at its capacity, moving the excess to the other city up to its capacity; (3) the rest is "Not placeable": suggest a partner, a third city or a longer ramp; (4) if one city's USD median is 15%+ lower and it is not 1+ point harder, shift hires there up to its capacity (editable defaults).
- Under 5 hires of a role in a city: move them to the other city unless capacity forbids. Leaders and prerequisite roles in Context go to Lead city (editable defaults).
- No row, or a pool under 50: capacity 0 there, "Not in Draup". No growth figure: "Not in Draup", never 0.
- Placeholder pay (LOW confidence, under 30 salaries, a round median, near-equal 10th and 90th percentiles, or one median in both cities): "indicative", no cost shift.
- Difficulty within 0.3 points, or pools with overlapping 95% ranges, are ties.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
```

### Quick version

```text
Split a team of [Roles and hires] between [City A] and [City B]: per role, hires each city can take within a safe share of its talent pool, base pay, difficulty, the split's cost and any hires neither can absorb.
```

### Follow-ups

- Re-run with an 18-month ramp and show how the "Not placeable" row changes.
- For the hires neither city can absorb, run "Who could build our centre for us?" in [City A].
- Add [City C] as a third site for the roles that can't be placed and re-split.
- Run "Find a leader for the new centre" in [Lead city].
- Turn this into a one-slide two-site plan for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Two sites rarely halve a hiring problem: a role that is thin in both cities often needs a partner or a longer ramp as well.
- Keeping each role to a small share of each local pool usually protects time-to-fill and pay; the 5% cap is a starting point you can change.
- Putting leads and specialists in one city often makes the second site easier to run; name it as Lead city.
- Pay gaps between two cities can be large; check that both medians rest on enough salaries before the cost line drives the split.

## Find a leader for the new centre

- **id:** `location-site-leader`
- **What you get:** The leadership bench in one candidate city: how deep the local pool is for 2–3 leadership roles and its senior band, how experienced and settled those people are, which employers hold the most senior leaders locally (counts only) and who else is recruiting leaders there.
- **Use it when:** You've picked or shortlisted a city and need a site head or engineering, operations or delivery leaders before the team arrives. Use "Market map for a leadership search" for a general leadership search not tied to a site launch, "Compare the senior bench across cities" to compare one role's senior bench across up to 5 places, and "Can this city staff our new centre?" for the whole role mix.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, CHRO & HR Leadership, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** City (e.g. Kraków); Leadership roles (e.g. Software Development Manager, Systems Engineering Manager); Leader titles (e.g. head of engineering, engineering director, site leader); Experience floor (optional) (e.g. 12 years); Leaders needed (optional) (e.g. 4); My company (optional) (e.g. Fabrikam Manufacturing); Context (optional) (e.g. the site head must have run a 100+ person engineering team)

### Detailed prompt

```text
Act as my leadership-search analyst for one city. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Kraków]
- Leadership roles: [up to 3 Draup roles, e.g. Software Development Manager, Systems Engineering Manager]
- Leader titles: [2–4 titles people use locally, e.g. head of engineering, engineering director, site leader]
- Experience floor (optional): [years; default 12]
- Leaders needed (optional): [e.g. 4]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]
- Context (optional): [e.g. "the site head must have run 100+ engineers"]

STEPS
1. Resolve the city and roles; titles like "Engineering Manager" or "Site Head" are often not Draup roles: use the nearest and say so.
2. Pool: one pull for all roles in the city: talent pool, 95% range, growth/yr (projected).
3. Senior pool: one pull for all roles filtered to Experience floor to 20+ years: estimate and 95% range.
4. Per role: median total experience and median tenure at the current employer, from Draup profiles.
5. Current employers of people in the city with the Leader titles and Experience floor+ years: merge variants and parent/subsidiary pairs; drop universities, job boards and My company; keep 15.
6. The 15 companies posting most for the roles in the city (12 months, job boards excluded); keep 10 after removing boards and staffing firms.

OUTPUT
- Bottom line: 2 sentences: can this city supply the centre's leaders, and which role to search first or bring in.
- Recommended next step: one concrete action (e.g. brief a search partner on 3 target employers) and the number behind it.
- "Leadership bench": Role | Talent pool (95% range; growth/yr, projected) | Senior pool (95% range) | Median experience / tenure (years) | Verdict.
- "Where senior leaders sit": Employer | Leaders tracked (profiles) | Type (in-house, services, consulting) | Also recruiting leaders? Top 10.
- Gaps: what Draup doesn't show (who has run a site, willingness to move, senior pay, notice periods, languages).
- Detail: the band used, recruiting companies with posting counts, removals.

RULES
- Verdict, first match wins: Not in Draup (no row, or a senior pool under 50); Thin (senior pool under 150, or under 20 × Leaders needed); Deep (over 50 × Leaders needed and median tenure under 6 years); else Workable. Default Leaders needed: 1 per role (editable defaults).
- Median tenure of 6+ years: call the bench "settled" and expect a longer search and notice buy-outs (editable default).
- Employer leader counts are Draup profiles matching the titles, small and partial: rank and pick targets only; hide employers under 3; never divide them by a pool.
- An employer that holds many leaders and is also recruiting them is a two-way competitor: say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Experience filters shrink the pool and remove the growth figure: say which band was applied.
- Experience and tenure figures are shares and medians of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
Leadership bench in [City] for [Leadership roles]: pool and senior pool ([Experience floor]+ years), median experience and tenure, employers holding the most [Leader titles] locally (counts only) and who's recruiting leaders now.
```

### Follow-ups

- Run the same check in [City B] and compare the two benches.
- For the top 3 leader-holding employers, show their site size in [City] for the function closest to ours.
- Draft a search brief for a site head in [City] using these target employers.
- Run "Compare the senior bench across cities" for [Role] across our shortlist.

### Tips

- Leader titles vary a lot; give two to four common local variants so the employer list isn't too narrow.
- A long median tenure usually means a settled bench: budget time and a buy-out for notice periods.
- Employers that both hold and recruit leaders compete with you twice; a search partner can tell you which teams are restless.
- If the senior pool is thin, plan to relocate a leader for the first year and hire the deputy locally.

## Country risk screen

- **id:** `location-country-risk`
- **What you get:** A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country.
- **Use it when:** Before a country goes on a location shortlist, or when leadership asks "is it safe to grow there?". Use "Nearshore options for a high-cost home team" to compare countries on talent and pay, and "One-page city talent profile" for a single city.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Countries (e.g. Vietnam, Egypt, Colombia (2–3 if you add a benchmark)); Benchmark country (optional) (e.g. India); Focus (optional) (e.g. software engineering and customer service); News window (optional) (e.g. last 180 days (up to 365))

### Detailed prompt

```text
Act as my country-risk analyst for location decisions. Use Draup for Talent for every fact.

INPUTS (edit these)
- Countries: [2–4 countries, 2–3 with a benchmark, e.g. Vietnam, Egypt, Colombia]
- Benchmark country (optional): [a country you already operate in, e.g. India]
- Focus (optional): [work you'd place there, e.g. software engineering and customer service]
- News window (optional): [default last 180 days, because centre openings are sparse; up to 365]

STEPS
1. Resolve each country to Draup's exact name.
2. For each country (benchmark included, at most 4), pull the full country profile: rule of law, political stability, government effectiveness, regulatory quality, control of corruption, labour freedom, civil liberties, fragile-state index, inflation, corporate tax, unemployment, GDP per capita and innovation index, each with period and trend.
3. From the same profiles, note cost of living, crime, labour force, median age and female workforce share.
4. News for the window, one search per country for both types (up to 20 stories): (a) centre setups and expansions: keep offices and technology, delivery, capability, shared-services and contact centres; drop factories, warehouses, showrooms, retail, hotels, real estate and charity; (b) layoffs. Count what's kept per country with up to 2 examples; if a type returns under 3 stories, call its count a floor.
5. Rate each factor and each country (rules below).

OUTPUT
- Bottom line: 2 sentences: which country carries least risk for the Focus work, and the one risk that could change the decision.
- Recommended next step: one concrete action (e.g. who runs legal or security due diligence on which country, by when) and the factor behind it.
- "Risk table": Factor | one column per country. Each cell: value + R/A/G. Rows: rule of law, political stability, government effectiveness, control of corruption, labour freedom, civil liberties, fragile-state index, inflation, overall.
- "Momentum": Country | Centre openings kept | Layoff stories | Two examples (company, city, date).
- Gaps: what Draup doesn't cover (sanctions, data-residency and labour law, visas, security incidents, currency controls) and what to check internally.
- Detail: regulatory quality, corporate tax, unemployment, GDP per capita, cost of living and the trend direction of every governance score.

RULES
- Governance scores (about −2.5 to +2.5, higher is better): Green +0.5 or above, Amber −0.5 to +0.5, Red below −0.5 (editable defaults).
- Labour freedom (0–100): Green 60+, Amber 40–59, Red under 40. Civil liberties (1 strong to 7 weak): Green 1–2, Amber 3–4, Red 5–7. Fragile-state index (0–120, lower is better): Green under 60, Amber 60–89, Red 90+. Inflation: Green under 4%, Amber 4–8%, Red over 8% (all editable defaults).
- Overall, checked in order, first match wins: Red with 3+ Reds; Amber with 1–2 Reds or 4+ Ambers; else Green (editable default). A missing factor is "Not in Draup", left out and never Green; with 3+ missing, Overall is "Incomplete".
- Mark a score "worsening" if it fell in 3 of the last 4 periods.
- Never name people quoted in news.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every country I asked about came back in each answer (write countries in full, e.g. "United States of America"). A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Label every location figure city or country. Governance, inflation and tax are country figures. Location and population figures describe the place, not the talent pool.
- News: state the window (180 days by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
```

### Quick version

```text
Red/amber/green country risk for [Countries] against [Benchmark country]: rule of law, stability, corruption, labour freedom, civil liberties, fragility, inflation; plus centre openings and layoffs in [News window]; overall rating per country.
```

### Follow-ups

- Add [Country] and re-rate.
- For the lowest-risk country, run "Nearshore options for a high-cost home team" for [Role].
- Show every centre opening in [Country] over the last 12 months with jobs announced.
- Write a half-page risk note for our location committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Add a benchmark country you already operate in; risk scores are easier to judge next to a place you know.
- The red/amber/green cut-offs are defaults; set them to your company's risk appetite before sharing.
- Momentum shows where other companies are investing; many "openings" are factories or logistics hubs, which the prompt filters out.
- Some countries lack a figure or two (for example inflation or unemployment); the table says "Not in Draup" rather than guessing.

## Who I'd compete with in a city

- **id:** `location-local-competition`
- **What you get:** The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- **Use it when:** Before hiring at scale in a city where you operate or are about to open. Use "Industry peers with centres in a city" to list which companies in your industry already run a capability centre there, "Where rivals are building sites" to track named competitors across cities, and "Where local centre staff move to" to see where people at local centres go when they leave.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** City (e.g. Hyderabad); Roles (e.g. Data Scientist, Data Engineer); Industry (optional) (e.g. life sciences); My company (optional) (e.g. Northwind Health); Context (optional) (e.g. we're opening a 150-person analytics centre next year)

### Detailed prompt

```text
Act as my talent-market analyst for one city. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [e.g. Hyderabad]
- Roles: [up to 3, e.g. Data Scientist, Data Engineer]
- Industry (optional): [to focus the big-employer list, e.g. life sciences]
- My company (optional): [to leave out of results, e.g. Northwind Health]
- Context (optional): [e.g. "we're opening a 150-person analytics centre next year"]

STEPS
1. Resolve the city, roles and industry to Draup's exact names.
2. Big employers: pull the 50 largest employers in the city by Draup-tracked workforce (filtered to Industry if given). Remove universities, government bodies, self-employed placeholders and defunct or merged names; merge parent/subsidiary pairs; keep the top 15.
3. Hirers: for each role, pull the 15 companies with the most job postings in the city in the last 12 months, job boards excluded. Remove remaining boards and aggregators, flag staffing firms (by name, even untagged), merge duplicate names, and mark IT-services and consulting firms.
4. Overlap: companies in both lists are "direct rivals". For the top 3 direct rivals by postings, pull up to 40 of their sites for the function closest to my roles (IT, ER&D, Finance & Accounting, Customer Support & Service and so on): this city's site workforce, postings (12 months), capability-centre tag, and hiring intensity (postings per site employee) against the company's own normal range. If this city isn't listed, write "no site tracked here". All sites at 0 postings: say so; skip intensity.
5. Leave My company out everywhere.

OUTPUT
- Bottom line: 2 sentences: who you'll really compete with here and how crowded it is for your roles.
- Recommended next step: one concrete action (e.g. which rival's alumni to target first) and the data point behind it.
- "Direct rivals": Company | Tracked workforce in city | Postings for my roles (12 mo) | Site tag | Hiring intensity (above / within / below its normal range). Up to 8.
- "Hiring most for my roles": Company | Postings (12 mo) | Type (in-house, IT services/consulting, staffing). Top 10 across roles.
- Gaps: what Draup doesn't show here (pay offered in postings, time-to-fill, applicant volumes).
- Detail: 15 biggest employers, postings per role, removals.

RULES
- Direct rival = in both lists (editable default); if fewer than 3, say so and treat the top 3 non-staffing hirers as the main competition. A big local employer that isn't posting for my roles is "latent competition": list up to 3.
- Hiring intensity above the company's own normal range means that site is growing faster than its usual pace: call it "hiring hard".
- Employer counts cover every function, not your roles; never divide postings by them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount. Company job postings carry no pay.
- Label every location figure city or country. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

### Quick version

```text
In [City], who will I compete with for [Roles]? Biggest local employers in [Industry], top posting companies in the last 12 months, the overlap as direct rivals, and whether their local sites are hiring hard.
```

### Follow-ups

- Show the skills the top 3 direct rivals ask for most in their [Role] postings.
- Run "Where rivals are building sites" for the top 3 direct rivals.
- Compare employer-brand scores for the top 3 direct rivals.
- Turn this into a one-page competitor map for the hiring managers.

### Tips

- Add your industry: the all-industry list is often led by IT-services firms, universities and public bodies.
- Staffing and RPO firms: run it for the roles you place to see which employers hire them most in a city.
- IT-services firms post a lot on behalf of clients; the answer separates them so you can see who hires for themselves.
- Latent competition matters: a large local employer that isn't posting today can start a hiring wave quickly.

## Where rivals are building sites

- **id:** `location-rival-footprints`
- **What you get:** For 2–3 named competitors: where their sites and capability centres are, which cities they're gaining people in, what they've announced in the last 12 months, and a Building / Scaling / Stable / Shrinking status per city set against your own cities.
- **Use it when:** Quarterly, or when a competitor's expansion makes the news. Use "Who I'd compete with in a city" when you start from a city rather than companies, "Map a company's sites and new locations" for one company's full site map without my candidate cities, and "Centre openings by industry or place" to see every company opening in an industry or country.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Competitors (e.g. relecloudbank.com, southridgebank.com); Function (optional) (e.g. IT); My cities (optional) (e.g. Dallas, Bengaluru, Warsaw); My company (optional) (e.g. Woodgrove Bank); News window (optional) (e.g. last 12 months (up to 365 days))

### Detailed prompt

```text
Act as my competitive location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Competitors: [2–3 websites, e.g. relecloudbank.com, southridgebank.com]
- Function (optional): [IT, ER&D (engineering and R&D), Finance & Accounting, Customer Support & Service, Human Resources, Sales & Marketing or Supply Chain; default all]
- My cities (optional): [e.g. Dallas, Bengaluru, Warsaw]
- My company (optional): [e.g. Woodgrove Bank]
- News window (optional): [default 12 months, as announcements are rare; up to 365 days]

STEPS
1. Find each competitor by website; check the name is the parent company I meant. If it is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Sites: per competitor, its top 25 sites for the Function (so My cities appear): metro, tracked site workforce, postings (12 months), tags (HQ, capability centre, new site) and hiring intensity (postings per site employee) vs its own normal range. All sites at 0 postings: say so; skip intensity.
3. Movement: per competitor, the 8 metros with the most hires and exits (with net).
4. Announcements: one news search for all competitors over the News window (centre setups and expansions). Keep new or expanded offices, tech hubs and engineering, delivery, operations and capability centres; drop analyst forecasts, client or charity facilities and education programmes. Date items by capture date.
5. Rate each competitor–city pair (rules below) and compare with My cities.

OUTPUT
- Bottom line: 2 sentences: where these competitors are putting people and what it means for us.
- Recommended next step: one concrete action (e.g. pre-empt hiring in a city) and the data point behind it.
- "Moves that matter": Competitor | City | Status | Evidence (figure or headline, date). Up to 10, Building and Scaling first.
- "Overlap with my cities" (if given): My city | Competitors present | Their site workforce | Net moves (12 mo) | Status.
- Gaps: what Draup doesn't show (lease sizes, incentives, unannounced headcount).
- Detail: sites, movement, dropped announcements.

RULES
- Status, checked in order, first match wins: Building (new-site tag, or a dated new or expanded office or centre in the city within the window); Shrinking (net loss); Scaling (net gain in its top 3 metros, or hiring intensity above its normal range); else Stable. No movement data: rate from sites and news, and say so (editable defaults).
- Hundreds of hires with almost no exits in a metro (or the reverse) usually signal an acquisition, transfer or layoff wave: flag it, don't rate it.
- Announced jobs and investment are "as reported"; keep an item only if the headline or highlights name the competitor and a place.
- Never name people quoted in news. Leave My company out.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Moves within the company's own group are not gains or losses. No percentages on fewer than 30 moves.
- News: state the window (12 months by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
```

### Quick version

```text
For [Competitors]: top sites for [Function], cities with the most hires and exits, centre announcements in the last 12 months; a Building, Scaling, Stable or Shrinking status per city and the overlap with [My cities].
```

### Follow-ups

- Add [Competitor] and refresh the table.
- For [City], run "Who I'd compete with in a city" for [Roles].
- Which skills is [Competitor] hiring for in [City]? Use its postings from the last 12 months.
- What changed since [Date]? Re-run and show only new Building or Scaling rows.

### Tips

- Use websites, not names; it's the most reliable way to land on the parent company.
- Pick a function: all-function site lists mix branches and sales offices with tech hubs.
- Talent movement lags about 3 months; announcements fill the gap.
- Banks and big employers announce many "centres" that are client or education facilities; the prompt drops them, and Detail shows what was dropped.

## Who could build our centre for us?

- **id:** `location-build-partners`
- **What you get:** A shortlist of IT-services, engineering-services and outsourcing firms that could build or run a centre for you in one city: each firm's local workforce, its footprint serving your industry, whether it is hiring your main role there now, and its delivery cities, customer industries and workloads.
- **Use it when:** You're weighing a build-operate-transfer arrangement, a managed centre or a partner-run start in a city instead of building it yourself. For engineering, R&D or embedded centres it also checks engineering-services firms. Use "Vet a staffing, RPO or IT vendor" for a full due-diligence scorecard on one firm, and "Can a vendor staff this role?" to test named vendors' bench for one role.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** City (e.g. Hyderabad); Industry (e.g. Insurance); Main role (e.g. Business Analyst); Context (optional) (e.g. 300-person tech and claims centre; open to build-operate-transfer)

### Detailed prompt

```text
Act as my centre-partner analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [where the centre will be, e.g. Hyderabad]
- Industry: [your industry as Draup names it, e.g. Insurance]
- Main role: [the role you'll need most, e.g. Business Analyst]
- Context (optional): [e.g. "300-person centre; open to build-operate-transfer"]

STEPS
1. Resolve the city, industry and role to Draup's exact names.
2. Local scale: pull the 50 largest IT-services employers in the city by Draup-tracked local workforce; for engineering, R&D or embedded work, also the 50 largest product-engineering-services employers. Merge name variants and parent/subsidiary pairs.
3. Industry footprint: pull Industry's outsourcing vendors with Draup's footprint size.
4. Candidates: firms in both lists, by local workforce; keep the top 8, plus up to 2 "specialists" (industry list's top third, smaller local workforce).
5. Hiring now: pull the 20 IT-services and engineering-services companies posting most for Main role in the city in the last 12 months, job boards excluded. Merge name variants and match them to the candidates.
6. For the top 3 by fit, then industry footprint, pull each one's outsourcing profile: top customers, customer industries, top delivery cities, workloads; note whether City is a top delivery city.
7. Rate each candidate's fit (rules below).

OUTPUT
- Bottom line: 2 sentences: which firms could credibly build a centre for you here and the main risk of handing it over.
- Recommended next step: one concrete action (e.g. which 3 firms to invite to an RFI, by when) and the data point behind it.
- "Partner shortlist": Firm | Tracked workforce in city | Industry footprint (top, middle or bottom third) | Postings for Main role (12 months) | Fit. Up to 10.
- "Top 3 up close": Firm | Top delivery cities | Customer industries | Main workloads.
- Gaps: what Draup doesn't show (whether a firm offers build-operate-transfer, rates, attrition on client teams, bench available now, references) and RFI questions.
- Detail: cleaned lists, merges, firms dropped and why.

RULES
- Fit, checked in order, first match wins: Strong (top third of the city list and of the industry list, and posting for Main role); Good (in both lists and posting for Main role or in the industry list's top third); Possible (in both lists otherwise); Specialist (added in step 4). "Top third" uses each list's own cut-off from Draup (editable defaults).
- The industry footprint is Draup's worldwide measure of a firm's outsourcing work for that industry: compare firms only with each other; it is not headcount.
- Local workforce covers every function, mostly other clients' teams: never divide it by footprint or postings.
- Staffing firms, advertising or media groups and clients' own captive units are not centre builders: drop them. Flag business-process and customer-experience firms unless the centre is for operations. Customer names show who a firm works for; never present them as references.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every place, industry, role and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Company job postings carry no pay.
- Outsourcing records are Draup-derived records of work with vendors, not contracts: use vendor names, footprint and workloads, not headcount.
```

### Quick version

```text
Which IT- or engineering-services firms could build a centre for us in [City]? Cross their local workforce with their [Industry] outsourcing footprint and current [Main role] postings; rate fit and show the top 3's delivery cities, customer industries and workloads.
```

### Follow-ups

- Run "Vet a staffing, RPO or IT vendor" on the top 2 firms.
- Which of these firms is also posting for [Second role] in [City] in the last 12 months?
- Repeat for [City B] and show which firms could serve both cities.
- Draft an RFI question list for the top 3 firms covering build-operate-transfer terms, ramp plan, attrition and transfer of staff.

### Tips

- For engineering or embedded centres, engineering-services firms are often better builders than IT-services giants; the answer checks both.
- A large local workforce is mostly other clients' teams; ask each firm how many people it could move or hire for you in the first 6 months.
- A specialist with a smaller local team but deep industry work can be a better build-operate-transfer partner than a giant.
- Draup doesn't record which firms offer build-operate-transfer; make it the first RFI question.

## Two cities head to head

- **id:** `location-head-to-head`
- **What you get:** A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall.
- **Use it when:** You're down to two cities for a team. Use "Shortlist cities for a new hub" for three or more candidates, "Split one team across two cities" if neither city can carry the whole team, and "Is our current site getting harder?" when one of the two is where you already are and you want a health check first.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Total Rewards & Compensation, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** City A (e.g. Charlotte); City B (e.g. Atlanta); Roles (e.g. Cyber Security Analyst, Data Analyst); Headcount (optional) (e.g. 25 Cyber Security Analysts, 40 Data Analysts); Weights (optional) (e.g. supply 30, pay 25, difficulty 25, competition 10, cost of living 10)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City A: [e.g. Charlotte]
- City B: [e.g. Atlanta]
- Roles: [up to 3, e.g. Cyber Security Analyst, Data Analyst]
- Headcount (optional): [planned hires per role, e.g. 25 and 40]
- Weights (optional): [default supply 30, pay 25, difficulty 25, competition 10, cost of living 10]

STEPS
1. Resolve both cities and all roles to Draup's exact names.
2. Per city, one pull each for all roles: supply (pool, 95% range, growth/yr, projected); pay (median annual base, 10th–90th percentiles, confidence, salary count); difficulty with drivers.
3. Competition: per role, postings in both cities (Draup gives the monthly average over the last 12 months; × 12 for the year). People per monthly posting = pool ÷ monthly postings (higher = less crowded).
4. Place: cost of living, crime, commute, unemployment and population (labelled country figures where a city has none).

OUTPUT
- Bottom line: 2 sentences: the winner, the margin and what it means for the team plan.
- Recommended next step: one concrete action (who tests what, by when) and the data point behind it.
- "Head to head": Factor | City A | City B | Edge. Rows: pool, growth/yr (projected), median base pay, difficulty, postings/month, people per monthly posting, cost of living, commute, crime. Show the largest role's values (others in "Per role"); roll up by planned headcount (equal if none) only in the scores.
- "Per role": Role | Pool A / B | Median pay A / B | Difficulty A / B.
- "Verdict": overall winner, weighted score and the single factor that would flip it.
- Gaps: what Draup doesn't cover (rents, incentives, local taxes); check your time-to-fill and offers.
- Detail: pay ranges, salary counts, postings, scoring sheet.

RULES
- Score each factor 0–10: better city 10, the other 10 × weaker ÷ stronger (inverted for pay, difficulty and cost of living).
- Call it a tie when pay or pool differ by under 5%, difficulty by under 0.3 points, or the 95% ranges overlap (editable defaults).
- Under 10 people per monthly posting = crowded; under 10 postings a month: count only (editable defaults).
- Pay on under 30 salaries, LOW confidence or equal 10th and 90th percentiles is a placeholder: flag it and score pay a tie; 30–99 salaries: "thin".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Job postings cover about the last 12 months unless I give dates; city posting counts include every posting company.
- Label every location figure city or country. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

### Quick version

```text
[City A] vs [City B] for [Roles]: talent pool and growth, median base pay, hiring difficulty, postings per month, people per posting and cost of living; winner per factor and overall, weighted [Weights].
```

### Follow-ups

- Add a third city: [City C].
- Show the 5 companies posting most for [Role] in each city in the last 12 months, job boards excluded.
- Cost the full team in each city at the median base pay.
- Run "Location decision memo" for these two cities for the location committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Give planned hires per role so the roll-up reflects the team you'll actually build.
- People per monthly posting is a quick crowding check; pair it with your own time-to-fill in each city.
- Overlapping 95% ranges mean the supply difference may not be real; let pay or difficulty decide.
- Small pay gaps are usually noise; the answer calls anything under 5% a tie.

## Industry peers with centres in a city

- **id:** `location-industry-centres`
- **What you get:** How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.
- **Use it when:** Validating a city for a capability centre ("who like us is already there?") or benchmarking peers before a business case. Use "Who I'd compete with in a city" to see all big employers and who is hiring your roles, "Centre openings by industry or place" for recent announcements, and "What peers run from their centres" to see which functions and roles those peers staff there.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** City (e.g. Chennai); Industry (e.g. Automotive); Minimum company size (optional) (e.g. 1,000 employees); My company (optional) (e.g. Fabrikam Manufacturing); Context (optional) (e.g. weighing Chennai for a 300-person engineering centre)

### Detailed prompt

```text
Act as my capability-centre location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [e.g. Chennai]
- Industry: [your industry, e.g. Automotive]
- Minimum company size (optional): [reported employees, e.g. 1,000]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]
- Context (optional): [e.g. "weighing Chennai for a 300-person engineering centre"]

STEPS
1. Resolve the city and industry to Draup's exact names; say which were used.
2. Count the companies whose main industry is Industry and that run a capability centre in the city; also count all companies with a capability centre there, for context.
3. List the 10 largest of those industry companies by reported headcount (apply the size filter if given). For each keep: HQ country, reported headcount, workforce growth, hiring and attrition rates (company-wide), number of capability-centre locations, and flags for recent centre expansion, layoffs and mergers.
4. Pull the 50 largest employers in the city for Industry by Draup-tracked local workforce, and match them to the list to get each peer's local presence. A peer missing from that list is "not in the city's top 50", never 0; it may be tracked under a subsidiary name.
5. Give each peer one size class from the local list: Anchor (among the city's 10 largest employers in Industry), Established (elsewhere in the list's top third, using Draup's own cut-off), Light (lower, or not in the top 50). Add a signal tag where it applies: Expanding (centre-expansion flag and positive workforce growth) or Watch (layoff flag) (editable defaults).
6. From the local employer list, pick up to 5 large industry employers that aren't in the capability-centre list (often domestic firms or plants).

OUTPUT
- Bottom line: 2 sentences: how established this city is for your industry and what that means for setting up here.
- Recommended next step: one concrete action (e.g. which peer centres to benchmark, or which talent pool to test) and the data point behind it.
- "Peers with a centre here": Company | Tracked workforce in city | Company workforce growth | Signals | Class (size; signal). Up to 10.
- "Big local employers without a tagged centre": Company | Tracked workforce in city. Up to 5.
- Gaps: what Draup doesn't show (centre size by function, opening date, lease, incentives) and what to check internally.
- Detail: the counts and filters used; reported headcount and HQ for each peer.

RULES
- Reported company headcount and Draup-tracked local workforce are different measures: show both, never compare or divide them.
- Each company's visible list of centre locations shows only its top 10; a company can match the city even when the city isn't in that list. Trust the match.
- Workforce growth, hiring and attrition rates are company-wide with no stated window; label them so.
- Watch for parent, subsidiary and alliance entities listed separately (e.g. a carmaker and its alliance or parts arm); merge or flag them.
- Leave out My company.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every place and industry I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or wider area holding the city, then write "Not in Draup".
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount.
- Label every location figure city or country. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

### Quick version

```text
In [City], how many [Industry] companies run a capability centre? The 10 largest, their Draup-tracked local workforce, growth and expansion or layoff flags, plus big local employers without a tagged centre.
```

### Follow-ups

- Which of these peers posted most for [Role] here in the last 12 months?
- Run "Where rivals are building sites" for the top 3 peers.
- Repeat for [City B] and compare the two cities.
- Turn this into a peer-benchmark slide for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Use your industry as Draup names it (e.g. Automotive, Life Sciences, Banking & Financial Services); the answer shows the name used.
- A city full of peers means proven talent and also direct competition; read the counts against your hiring plan.
- Add a minimum size to keep the list to companies you'd actually benchmark against.
- Big local employers without a tagged centre are often domestic leaders; they compete for the same people.

## Nearshore options for a high-cost home team

- **id:** `location-nearshore`
- **What you get:** For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country.
- **Use it when:** Your home team (for example in the US, UK, Germany or the Nordics) is too costly or hard to grow and you're weighing Latin America, Central and Eastern Europe, Africa or Asia. Use "Country risk screen" for a deeper governance check and "Cheaper second-tier cities in a country" once you've picked a country.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Total Rewards & Compensation, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Java Developer); Home city (e.g. Dallas); Countries (e.g. Mexico, Colombia, Costa Rica, Brazil (for a UK or German team: Poland, Portugal, Romania, South Africa)); Team size (optional) (e.g. 20); Context (optional) (e.g. needs at least 4 hours' overlap with US Central time)

### Detailed prompt

```text
Act as my nearshoring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Java Developer]
- Home city: [e.g. Dallas]
- Countries: [3–4, e.g. Mexico, Colombia, Costa Rica, Brazil]
- Team size (optional): [e.g. 20]
- Context (optional): [e.g. "4+ hours' overlap with US Central time"]

STEPS
1. Resolve the role, home city and countries to Draup's exact names.
2. Pay: in one pull, the role's median annual base pay for the home city and each country, with 10th–90th percentiles and confidence; convert to USD with Draup's rate. Saving per head = home median − country median.
3. Supply: in one pull, the role's estimated talent pool for the home city and each country.
4. Difficulty: the role's hiring-difficulty score in the home city and each country.
5. Place: one side-by-side pull for the countries: cost of living, crime, unemployment, labour force and corporate tax.
6. For the top 2 countries on saving and pool, pull the country profile for rule of law, political stability, inflation and time zone; if one fails the rule-of-law test, pull the next.
7. For the top country, pull its 5 largest metros for the role with talent pool and median base pay.

OUTPUT
- Bottom line: 2 sentences: the best nearshore option for this role and the saving it offers.
- Recommended next step: one concrete action (e.g. which metro to pilot, by when) and the data point behind it.
- "Nearshore comparison": Country | Talent pool | Median base (USD; confidence) | Saving per head vs home (USD; %) | Difficulty (band). Home city first.
- "Inside [top country]": Metro | Talent pool | Median base (local; USD). Top 5.
- Gaps: what Draup doesn't cover (employer costs, vendor margins, legal entity, language) and what to check internally.
- Detail: local-currency pay ranges; place and governance figures; team saving at Team size.

RULES
- Team saving = saving per head × Team size, labelled "base pay only" (not fully loaded cost).
- A country pool smaller than 20 × Team size is "thin" (editable default). Country pools are national; size the hub from the metro table.
- Rank countries by saving, then pool. A country with Very High difficulty or rule of law below −0.5 can't rank first; one with no pay figure or LOW confidence ranks last on saving (editable defaults).
- Use the hiring-difficulty score, not the metro list's hotspot indicator.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate. This screen shows size only; offer the 95% range and projected supply growth (yearly average over the next 3 years) for the finalists.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Label every location figure city or country. Governance, inflation and tax are country figures. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
```

### Quick version

```text
[Role] in [Home city] vs [Countries]: talent pool, median base pay in USD, saving per head and for [Team size], hiring difficulty, governance and time zone; best metros inside the top country.
```

### Follow-ups

- Run "Country risk screen" on the top 2 countries.
- Run "Cheaper second-tier cities in a country" for [Role] in the top country.
- Add [Country] to the comparison.
- Write a one-page nearshoring business case for finance. Check your Draup licence before publishing Draup data externally.

### Tips

- Savings are base pay only; employer costs, benefits and vendor margins can change the ranking.
- Check the metro table: a country can be deep overall but thin in the metro you'd actually use.
- Pay confidence matters most in smaller markets; treat LOW rows as indicative.
- Time zone isn't recorded for every country; when it's missing, check it yourself before shortlisting.

## Cheaper second-tier cities in a country

- **id:** `location-second-tier-cities`
- **What you get:** The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen.
- **Use it when:** The capital or top hub is too expensive or crowded and you want alternatives in the same country. Run it in "Quick supply" or "Quick pay" mode for a fast first screen. Use "Find easier cities for a hard role" when hiring difficulty, not cost, is the problem, "Which cities can absorb our hiring?" when the question is volume, "Shortlist cities for a new hub" when you already have candidate cities, possibly across countries, and "Nearshore options for a high-cost home team" to choose the country first.
- **Best for:** Location Strategy & GCC, Total Rewards & Compensation, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Accountant); Country (e.g. Spain); Main hub to beat (optional) (e.g. Madrid); Minimum pool (optional) (e.g. 1,000 people); Planned hires (optional) (e.g. 60); Mode (optional) (e.g. Full (default), Quick supply or Quick pay)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Accountant]
- Country: [e.g. Spain]
- Main hub to beat (optional): [default: largest metro, e.g. Madrid]
- Minimum pool (optional): [default 1,000, or 10 × Planned hires if larger]
- Planned hires (optional): [e.g. 60]
- Mode (optional): [Full (default), Quick supply or Quick pay]

STEPS
1. Resolve the role and country; say which names were used.
2. Pull the 12 largest metros for the role in the country, with median base pay (use the names returned).
3. Hub: my choice, else the largest (satellite cities count as the hub). Candidates: pool at or above Minimum pool (none: relax to half, say so). Set aside identical or over-40%-below-hub list medians, then keep the 5 lowest-paid, naming any left out.
4. One pay pull (hub, candidates, country): median, 10th–90th percentiles, confidence; each metro's gap to the hub and index vs national.
5. Finalists: up to 3 with comparable pay at least 10% below the hub (editable default). For them and the hub: pool and growth/yr (projected), and difficulty (one city per pull).
6. One lookup: average monthly postings in the hub and finalists; × 12, per 100 people in the pool.
7. Place: cost of living, crime, commute (hub, finalists).
Quick supply: steps 1–3, pools for the hub and 3 largest candidates, and 6; no pay claims. Quick pay: steps 1–4; index beside pool, never ranked on pay alone. Name the mode run.

OUTPUT
- Bottom line: 2 sentences: the best alternative to the hub and its trade-off.
- Recommended next step: one action (who, by when) and the data point behind it.
- "Alternatives": Metro | Pool (growth/yr, projected) | Median base (local; % vs hub; confidence) | Difficulty (band) | Postings per 100 people. Hub first.
- "Why not the others": one line per dropped candidate.
- Gaps: rents, incentives, relocation appetite, senior bench.
- Detail: metro list with index vs national; pay ranges; place figures.

RULES
- Comparable pay: MEDIUM or HIGH confidence, not identical across metros, a 10th percentile neither equal to the 90th nor under 40% of the median, within 40% of national (editable defaults); otherwise "pay not comparable": no saving, no finalist. If none is left, say so.
- Recommend a finalist at least 15% cheaper, with a pool of at least 20% of the hub's (or 25 × Planned hires, if smaller) and postings per 100 people no higher than the hub's (editable defaults); if none passes all three, name the closest and the failed test.
- More than 1 point harder than the hub = "harder despite cheaper"; within 0.3 = no meaningful difference. Use Draup's difficulty score, not the metro list's hotspot indicator.
- Planned hires above 5% of a pool = "thin". A finalist missing growth or difficulty is "unknown" and never beats a complete one.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used; retry a miss once with Draup's closest spelling. A missing row means Draup didn't recognise the name or has no data, not zero: say which, and write "Not in Draup" if the retry fails.
- Put the window and unit on every number (e.g. "median annual base pay, EUR"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it by its drivers (supply vs demand, competition, demand growth, pool growth, adjacent-skill supply); one location at a time.
- Postings cover about the last 12 months, compared between places, not as hires.
- Label place figures city or country; without city data, use the country and say so. They describe the place, not the talent pool.
```

### Quick version

```text
Best alternatives to [Main hub to beat] in [Country] for [Role]: metros with [Minimum pool]+ people and comparable lower pay, checked for difficulty, projected growth, postings per 100 people and cost of living. Mode: [Mode] (Full, Quick supply or Quick pay).
```

### Follow-ups

- Run "Two cities head to head" on the hub and the top finalist.
- Which companies posted most for [Role] in [Finalist] in the last 12 months?
- Repeat for [Second role] and show the metros that work for both roles.
- Show junior (0–2 years) pay for [Role] in the finalists.
- Draft a one-page site-option note for our leadership team from this. Check your Draup licence before publishing Draup data externally.

### Tips

- Second-tier cities are often cheaper but thinner; check the pool and the senior bench against your planned hires.
- Identical pay figures across several metros, or LOW confidence, usually mean too few salaries; treat those cities as unknown, not cheap.
- Savings shrink if you relocate leaders from the hub; budget for a few moves when you compare cities.
- A cheaper city with a higher hiring-difficulty score can cost more in time-to-fill than it saves in pay.

## Monthly watch on our candidate cities

- **id:** `location-city-watch`
- **What you get:** A monthly update on 2–4 cities you are deciding between: last month's postings for your roles against each city's monthly average, 3-month momentum, new centre openings and layoffs in the last 45 days, a flag per city and whether anything should change the shortlist.
- **Use it when:** Monthly during a 3–6-month site decision. Use "Centre openings by industry or place" for a country-wide openings scan, "Demand for one role, city by city" for a 24-month demand trend and who drove it, and "Weekly talent sweep of my competitors" to follow companies rather than cities.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Cities (e.g. Kraków, Bucharest, Porto); Roles (e.g. Embedded Software Engineer, Electrical Engineer); News window (optional) (e.g. 45 days); Last month's watch (optional) (e.g. paste last month's City watch table); My company (optional) (e.g. Fabrikam Manufacturing)

### Detailed prompt

```text
Act as my location-watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Cities: [2–4 candidate cities, e.g. Kraków, Bucharest, Porto]
- Roles: [1–2 roles you'd hire most, e.g. Embedded Software Engineer, Electrical Engineer]
- News window (optional): [default 45 days; up to 90]
- Last month's watch (optional): [paste last month's "City watch" table to compare]
- My company (optional): [to leave out, e.g. Fabrikam Manufacturing]

STEPS
1. Resolve the cities and roles to Draup's exact names (some cities resolve to a wider area: say so).
2. Postings: per city, one pull of monthly postings for the roles combined over the last 12 months. Sort by month. Drop the current month if it isn't complete, and any stub month at the start of the series.
3. For each city: last complete month; the average of the other complete months; momentum = average of the last 3 complete months vs the 3 before.
4. News: one search across all the cities over the News window for centre setups and expansions and for layoffs. Keep items that name the company and one of the cities; drop duplicates, logistics or retail openings unless they hire my roles, and My company.
5. Give each city a flag (rules below). If I pasted last month's watch, mark what changed.

OUTPUT
- Bottom line: 2 sentences: whether anything this month should change the shortlist, and which city moved most.
- Recommended next step: one concrete action (e.g. move a site visit forward, brief an agency on released talent) and the data point behind it.
- "City watch": City | Postings, last complete month (vs monthly average) | Momentum, 3 months vs prior 3 (%) | Openings / layoffs kept (News window) | Flag. One row per city.
- "What happened": Date | City | Company | Opening, expansion or layoff (jobs as reported). Up to 8, newest first.
- Changes since last month (if pasted): one line per city whose flag changed.
- Gaps: what Draup doesn't show (pay movement month to month, office or incentive news, unannounced hiring); check your own pipeline numbers.
- Detail: monthly series per city, months and news dropped.

RULES
- Momentum: Up at +15% or more, Down at −15% or less, else Flat. A city averaging under 10 postings a month is "too few to read" for momentum (editable defaults).
- Spike: a last complete month above 1.5 × the monthly average is a spike; name it, but don't call a trend on one month.
- Flag, checked in order, first match wins: Too few to read (under 10 postings a month and no news kept); Heating (momentum Up and at least one opening kept); Busier (momentum Up, or 2+ openings kept); Talent released (a layoff kept and momentum not Up); Cooling (momentum Down); else Steady (editable defaults).
- A layoff is a sourcing opportunity: name the roles it may release only if the news does.
- Posting counts are a direction check, not market size: never rank cities on them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Job postings: say the months covered, merge duplicate names, and leave out job boards and aggregators.
- News: state the window (45 days by default here, up to 90). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job numbers are "as reported"; if sources conflict, say so.
```

### Quick version

```text
Monthly watch on [Cities] for [Roles]: last month's postings vs each city's average, 3-month momentum, openings and layoffs in the last 45 days, a flag per city, and whether the shortlist should change.
```

### Follow-ups

- Which companies drove the change in [City] last month? Show the top 5 posting for [Role].
- Compare with last month's watch: [paste table].
- For the layoff in [City], which of our roles might it release?
- Re-run "Shortlist cities for a new hub" if any city is now flagged Heating or Cooling.

### Tips

- Run it on the same day each month with the same roles so the numbers line up.
- One month is noise; the momentum column smooths it, so act on two months in a row.
- Layoff news often reaches Draup before candidates reach the market; brief your agency the same week.
- Keep last month's table and paste it in; the answer then shows only what changed.

## Is our current site getting harder?

- **id:** `location-site-health`
- **What you get:** A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby.
- **Use it when:** At an annual site review, or when time-to-fill at an existing site starts slipping. Use "Two cities head to head" to compare the site with an alternative, and "Demand for one role, city by city" for a multi-city demand trend, and "Grow or shrink each of our sites" to compare all your sites at once.
- **Best for:** Location Strategy & GCC, HR Business Partner, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Site city (e.g. Manila); Roles at the site (e.g. Customer Service Representative, Financial Analyst); Our headcount there (optional) (e.g. 600 Customer Service Representatives, 80 Financial Analysts)

### Detailed prompt

```text
Act as my site-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Site city: [where we have a team, e.g. Manila]
- Roles at the site: [up to 3, e.g. Customer Service Representative, Financial Analyst]
- Our headcount there (optional): [per role, e.g. 600 and 80]

STEPS
1. Resolve the city and roles to Draup's exact names.
2. One pull each, all roles: talent pool; hiring difficulty; median base pay with the national median.
3. Demand: per role, monthly city postings over the last 24 full months; last 12 vs previous 12, and last 6 vs a year earlier.
4. Competition: the 8 companies posting most for the largest role (12 months; job boards excluded; staffing and IT services marked).
5. News, last 90 days, in the site's country: layoffs (talent freed up) and centre openings (new competition) naming this city or nationwide.

OUTPUT
- Bottom line: 2 sentences: is the site getting harder or easier for these roles, and why.
- Recommended next step: one action (e.g. pay review or second-site study) and the data point behind it.
- "Site health": Signal | Reading | Rating (R/A/G) | Window. Rows: pool growth, difficulty, pay vs national, demand from others, our share of pool, layoffs nearby, openings nearby, overall. Rate the largest role; note where others differ.
- "Who's hiring here": Company | Postings (12 mo) | Type. Top 8.
- Gaps: what Draup doesn't show (your attrition, offer declines) to check internally.
- Detail: per-role figures, monthly postings, news kept.

RULES
- Pool growth/yr (projected): Green 5%+, Amber 0 to under 5%, Red below 0. Difficulty: Green under 5, Amber 5–6.9, Red 7+. Demand from others (12 vs 12): Green below +10%, Amber +10% to +25%, Red above +25%. Our share (headcount ÷ pool, per role): Green under 5%, Amber 5–10%, Red over 10% (all editable defaults).
- Pay vs national: over 40% apart or identical = possible data issue, not rated; else over 15% above = Amber; else Green. Openings nearby: count only engineering, technology or capability centres likely to hire my roles (not co-working spaces, skills-training centres or plants for other trades), each once however many outlets report it; 3+ kept, or one whose reported hiring plan is 5%+ of the largest role's pool, = Amber. Layoffs nearby: an opportunity, not rated.
- Overall, first match wins: Red with 2+ Reds; Amber with 1 Red or 3+ Ambers; else Green. A signal with no data is "Not rated", never Green; 3+ unrated = "Incomplete" (editable default).
- Never name people quoted in news.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup". Never silently drop an item.
- Put the window and unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years), or "Not in Draup" if none comes back.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Job postings cover about the last 12 months unless I give dates. City counts include every posting company; company rankings drop job boards and aggregators, flag staffing firms and merge duplicate names.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
```

### Quick version

```text
Health check on our [Site city] site for [Roles at the site]: pool growth, hiring difficulty, pay vs national median, other employers' postings trend, top local hirers, our share of the pool, layoffs and openings nearby; red/amber/green.
```

### Follow-ups

- Run "Two cities head to head" between [Site city] and [Alternative city].
- Where else in the country is [Role] cheaper with enough talent? Run "Cheaper second-tier cities in a country".
- Show the skills other employers ask for in [Role] postings here vs a year ago.
- Draft a site-review summary for the regional leadership team. Check your Draup licence before publishing Draup data externally.

### Tips

- Add your headcount: a site that employs more than a tenth of the local pool often feels the squeeze first.
- Pair the demand trend with your own time-to-fill; falling postings with rising time-to-fill usually point to pay or employer brand, not supply.
- Re-run every 6 months with the same inputs so the ratings are comparable.
- A national median far from the city median is worth a second look before anyone quotes it in a pay review.

## Grow or shrink each of our sites

- **id:** `location-grow-or-shrink`
- **What you get:** A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings.
- **Use it when:** At the annual footprint or budget review, when you must decide where the next headcount goes and which site to slow down. Use "Is our current site getting harder?" for a deeper check on one site (news, top local hirers, your share of the pool), and "Supply risk at our existing sites" when you only need the supply side.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. northwindhealth.com); Sites to review (optional) (e.g. Pune, Krakow, Manila); Benchmark role (e.g. Java Developer (Manila: Customer Service Representative)); Our headcount per site (optional) (e.g. Pune 1,200; Krakow 450; Manila 900)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Sites to review (optional): [up to 4 metros, e.g. Pune, Krakow, Manila]
- Benchmark role: [role each site hires most, e.g. Java Developer; one per site if they differ]
- Our headcount per site (optional): [e.g. Pune 1,200; Krakow 450]

STEPS
1. Find our company by website (subsidiary or loose name match: retry once by name, show both, ask me). Resolve sites and roles.
2. Pull our sites (all functions, 40 rows). Each metro repeats per function with the same site workforce: de-duplicate by metro, summing our postings. No sites named: take the largest tracked; let me swap. First pass: 3 sites (about 15 lookups); offer the 4th.
3. One lookup: our talent flow at the review sites (hires, exits, net); two more for coverage (reported headcount, tracked workforce).
4. Pay: one lookup per benchmark role covering every site and its country; pay gap = site ÷ national median − 1.
5. Per site (one place per lookup): the role's pool and growth/yr (projected); hiring difficulty; monthly postings for the last 24 full months.

OUTPUT
- Bottom line: 2 sentences: where the next headcount goes, which site to slow (or "none"), why.
- Recommended next step: one action (who, by when) and the number behind it.
- "Site calls": Site | Call | Deciding signals | Our net hiring (moves). Ordered Grow, Hold, Reshape, Exit-watch, Incomplete.
- "Signals": Site | Pool growth/yr (projected) | Difficulty (band) | Pay vs national | Competing postings, 12 vs 12. With ratings.
- Gaps: attrition, time-to-fill, leases, incentives.
- Detail: Draup-tracked site workforce (not headcount), our postings, ranges, flow window, coverage.

RULES
- Ratings (editable defaults; F good, U bad, else N). Pool growth/yr (projected): F 4%+, U under 1%. Difficulty: F under 5, U 7+. Pay vs national: F up to +5%, U over +20%. Our net hiring: F at +5% or more of all moves (hires + exits), U at −5% or lower; under 30 moves = Not rated. Competing postings: F down 10%+, U up 20%+; all sites within 10 points = N (market-wide).
- Call, first match wins: Incomplete if 3+ Not rated; Exit-watch if 3+ U, or net hiring and difficulty both U; Reshape if exactly 2 U (keep the site, move the hardest or costliest work); Grow if 3+ F and no U; else Hold.
- Not rated: any missing figure, or pay at LOW confidence, identical across sites, a 10th percentile under 40% of the median, or over 40% from national; never count it as F.
- Difficulty within 0.3 is a tie. With Our headcount, show our share of each pool in Detail; flag over 10%.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used; retry a miss once with Draup's closest spelling. A missing row means Draup didn't recognise the name or has no data, not zero: say which, and write "Not in Draup" if the retry fails.
- Put the window and unit on every number (e.g. "median annual base pay, INR"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it by its drivers (supply vs demand, competition, demand growth, pool growth, adjacent-skill supply); one location at a time.
- Talent flow counts moves, not people, over the 12 months ending about 3 months ago (print the window). Coverage = whole-company tracked ÷ reported headcount; warn under 30%. No percentages under 30 moves.
- Postings count every employer in the metro; growth = last 12 months vs previous 12, from two explicit windows.
```

### Quick version

```text
Grow, Hold, Reshape or Exit-watch for each of [Our company]'s sites [Sites to review] using [Benchmark role]: pool growth, hiring difficulty, pay vs national median, our net hiring in the metro and competing postings trend; ranked.
```

### Follow-ups

- Run "Is our current site getting harder?" on the Reshape or Exit-watch site for news, top local hirers and our share of the pool.
- For the Grow site, run "Can this city staff our new centre?" with next year's planned hires.
- Rerun with [Second role] as the benchmark and show which calls change.
- For the Reshape site, run "Cheaper second-tier cities in a country" to find where the costliest work could move.
- Draft a one-page footprint memo for the leadership team from this. Check your Draup licence before publishing Draup data externally.

### Tips

- Pick the role that drives each site's hiring; a growing centre clears the net-hiring test easily, so read that signal mainly for flat or shrinking sites.
- A negative net-hiring figure can reflect a move you already decided; check before calling a site Exit-watch.
- Run it at the same point each year with the same benchmark roles so the calls are comparable.
- Treat Exit-watch as a prompt to look closer, not a decision; weigh it with lease dates, local leadership and client commitments.

## Language-skill demand across hub cities

- **id:** `location-language-hubs`
- **What you get:** A ranking of 3–5 hub cities by job postings tagged with a language such as German or French, the employers asking for it most, and whether a trend can be read yet.
- **Use it when:** You are choosing or defending a shared-services, contact-centre or GCC site where language coverage matters, or deciding where to recruit multilingual staff. Use "Who I'd compete with in a city" for all-role competition in one city, "Customer-hours coverage across hub cities" when time-zone fit with your customers comes first, and "Shortlist cities for a new hub" when language is one factor among pay, pool and difficulty.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Languages (e.g. German, French); Cities (e.g. Krakow, Lisbon, Bucharest, Dublin); Role (optional) (e.g. Customer Service Representative); Window (optional) (e.g. last 6 full months (default)); Context (optional) (e.g. we need 80 German-speaking finance-operations staff in 2027)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Languages: [1–2, e.g. German, French]
- Cities: [3–5, e.g. Krakow, Lisbon, Bucharest, Dublin]
- Role (optional): [e.g. Customer Service Representative; leave blank for all roles]
- Window (optional): [default: the last 6 full months]
- Context (optional): [e.g. "we need 80 German-speaking finance-operations staff in 2027"]

STEPS
1. Resolve the cities (and role, if given) to Draup's exact names and say which were used. Write languages in English, capitalised (German).
2. For each city and language, count job postings tagged with the language in the window, all employers, with the industry split (one lookup per city-language pair). First pass: up to 6 pairs (e.g. 3 cities × 2 languages, or 5 cities × 1); name what was left out and offer to continue.
3. For each language, take the top 2 cities and pull the 15 employers posting most for it there, job boards excluded. Sort each employer into in-house, IT services or consulting, contact-centre or business-process outsourcer, or staffing firm, and merge duplicate names.
4. Trend check: for each language's top city, count the same postings in the window of equal length just before it.
5. If I gave a role, apply it to every count and say how small the base becomes.

OUTPUT
- Bottom line: 2 sentences: which city has the deepest visible demand for each language, its outsourcer and staffing share, and what it means for us.
- Recommended next step: one action (who, by when) and the number behind it.
- "Language demand by city": City | [Language 1] postings (window) | [Language 2] postings (window) | Leading industry (untagged excluded) | Trend. Sorted by the first language.
- "Who needs it": Employer | City | Language | Postings (window) | Type. Top 10.
- Gaps: Draup's talent-pool data has no language skill: this shows demand, not how many people speak the language. Check your bilingual hiring rates.
- Detail: industry splits, window dates, cities with no data, employer lists.

RULES
- Counts are a floor: only some postings are tagged with a language (as a requirement or a plus), and tagging has grown. A city's main local language is rarely tagged: show its count, never rank on it. Compare cities within the same window; never present the counts as the size of the multilingual workforce or as hires.
- Trend, first match wins (editable defaults): "Not measurable yet" if the earlier window has under 30 postings or under a third of the recent count; "Rising" if up 20%+, with the note "may partly reflect wider tagging"; "Falling" if down 20%+; else "Flat". Never compute a year-on-year growth figure outside this rule.
- A city with under 10 postings for a language in the window is "thin": list it, but don't rank thin cities against each other (editable default).
- Outsourcers, IT-services firms and staffing firms hire for clients: label them, and name the top in-house employer separately in the Bottom line.
- A zero needs a reason: the place name resolved and nothing was tagged ("no tagged postings"), or it didn't resolve ("Not in Draup").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings requiring German, May–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every city, language and role I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Pull enough rows (15) that the list survives the clean-up.
```

### Quick version

```text
Rank [Cities] by job postings tagged with [Languages] in the last 6 months: count per city, leading industry, top employers by type (in-house, services, outsourcer, staffing) and a trend only where one can be read. Counts are a floor.
```

### Follow-ups

- For the top city, run "Who I'd compete with in a city" to see all-role competition.
- Add [Third language] for the same cities and the same window.
- For [City], show the job titles most often posted with a [Language] requirement in the window.
- Show median base pay for [Role] across these cities; Draup has no language premium, so treat it as the floor. Base pay only: not bonus, equity or total compensation.
- Turn this into a one-page site-selection note. Check your Draup licence before publishing Draup data externally.

### Tips

- Language tags are patchy, so lean on the ranking between cities more than on the absolute counts.
- Adding a role gives a sharper signal but a much smaller base; run the language alone first.
- Employers that need the same language in several of your cities are often the best benchmark for a new shared-services site.
- Pair the result with local university language output and your own bilingual hiring rates before committing to a site.

## Where to open our next recruiting office

- **id:** `location-agency-office`
- **What you get:** A ranked shortlist of up to 5 cities for a new office or desk, scored on postings for the role you place, growth, how much of that demand already runs through agencies, hiring difficulty and pay (your fee size), with an Open, Watch or Skip call for each.
- **Use it when:** Your staffing, RPO or search firm is planning a new office or a remote desk and has candidate cities. Use "How much hiring runs through agencies" for one market's agency share in depth, and "Find clients for my staffing desk" once the city is chosen.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 6–10 min
- **Inputs:** Role we place (e.g. Data Engineer); Candidate cities (e.g. Dallas, Atlanta, Charlotte, Phoenix, Denver); Our fee (optional) (e.g. 20% of first-year base); Context (optional) (e.g. budget for one office next year)

### Detailed prompt

```text
Act as my staffing-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role we place: [one role, e.g. Data Engineer]
- Candidate cities: [3–5, e.g. Dallas, Atlanta, Charlotte, Phoenix, Denver]
- Our fee (optional): [default 20% of first-year base]
- Context (optional): [e.g. "budget for one office next year"]

STEPS
1. Resolve the role and cities to Draup's exact names.
2. Screen all cities in three lookups: average monthly postings for the role (× 12 ≈ last 12 months); median base pay per city plus national, with 10th–90th percentiles and confidence; and Recruiter median base pay per city (Draup's Recruiter role).
3. Fee per placement = median base × Our fee, in USD at Draup's rate; fee pool = 12-month postings × fee per placement (a ranking index, not revenue); placements to fund one recruiter = Recruiter median ÷ fee per placement. Keep the 3 largest fee pools; name the others with figures.
4. For each kept city, one city per lookup: hiring difficulty with its drivers; the 20 employers posting most for the role (job boards excluded); monthly postings over the last 24 full months (last 12 vs previous 12).
5. Type each employer: staffing firm, IT services or consulting, or in-house. Agency share = staffing-firm postings ÷ the city's 12-month postings for the role (a floor: agencies outside the top 20 are missed); also give their share of the top 20.

OUTPUT
- Bottom line: 2 sentences: the city to open in, and why it beats the runner-up.
- Recommended next step: one action (who, by when) and the number behind it.
- "City scorecard": City | Postings, 12 mo (growth) | Agency share (floor) | Difficulty (band) | Median base (fee; placements per recruiter). Ranked by call, then fee pool.
- "Calls": City | Open / Watch / Skip | Why, in one line | Top 3 in-house hirers to call.
- Gaps: no bill rates, fees, fill rates, office costs or client relationships in Draup; postings aren't agency reqs. Check client lists and non-competes.
- Detail: screen, pay ranges, typed employers, monthly postings.

RULES
- Call, first match wins (editable defaults): Skip if postings fell 20%+ (12 vs 12) or the fee pool is under a third of the best city's; Open if postings grew (0% or more), difficulty is 5+ and agency share is 5–30% (or IT-services firms hold 40%+ of the top 20); else Watch. Within 1 point of a threshold: "borderline". A city missing growth, difficulty or comparable pay can't be Open: "Watch (incomplete)".
- Pay at LOW confidence, identical across cities, with a 10th percentile equal to the 90th, or over 40% from the national median is "indicative": show it, compute no fee pool, never rank on it.
- Draup's filters don't remove staffing firms: identify them by name; list unsure ones as "possible agency". IT-services firms are not agencies.
- Difficulty within 0.3 is a tie. Never call a city Open on volume alone.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used; retry a miss once with Draup's closest spelling or wider area holding the city. A missing row means Draup didn't recognise the name or has no data, not zero: say which, and write "Not in Draup" if the retry fails.
- Put the window and unit on every number (e.g. "postings, last 12 months"; "median annual base pay, USD"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it by its drivers; one location at a time.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
```

### Quick version

```text
Rank [Candidate cities] for a new [Role we place] desk: postings and growth, agency share of postings, hiring difficulty and median base pay (fee per placement at [Our fee]); Open, Watch or Skip each city.
```

### Follow-ups

- For the top city, run "Find clients for my staffing desk" to list the in-house employers to call first.
- Repeat with [Second role] and show which city wins for both roles.
- Run "How much hiring runs through agencies" for [Role we place] in [City] to see which rival agencies lead and whether they are growing.
- Draft a one-page office business case for our partners from this. Check your Draup licence before publishing Draup data externally.

### Tips

- A market with almost no agency postings is not always open ground; employers there may simply hire direct by habit.
- IT-services firms often subcontract to agencies, so a services-heavy city can still suit a staffing desk.
- Run it for the two or three roles that earn most of your fees; a city that wins on only one role is a riskier bet.
- A remote desk can often serve a nearby metro before you commit to an office lease.

## Where local centre staff move to

- **id:** `location-leaver-magnets`
- **What you get:** For up to 3 peer centres in one city, the employers their local leavers moved to over the latest tracked year, combined into a ranked list of local talent magnets (who draws from several peers, and who is a net taker), with transfers and one-off bulk moves set aside.
- **Use it when:** Before opening or growing a centre in a city where peer centres already operate, to see which local employers will pull your people once you hire them. Use "Where a rival's leavers go" for one company's leavers in depth (any place), "Which rivals are growing in our city" to rank companies by local net gain, and "Who I'd compete with in a city" for who is posting jobs there now.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** City (e.g. Hyderabad); Peer centres (e.g. woodgrovebank.com, tailspinbank.com, proseware-bank.com); Job family (optional) (e.g. Software Developers); Our company (optional) (e.g. northwindhealth.com); Context (optional) (e.g. we open a 300-person technology and claims centre here next year)

### Detailed prompt

```text
Act as my location and retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Hyderabad]
- Peer centres: [up to 3 company websites with a centre in the city, e.g. woodgrovebank.com, tailspinbank.com, proseware-bank.com]
- Job family (optional): [e.g. Software Developers; default: all]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we open a 300-person centre here next year"]

STEPS
1. Resolve the city to Draup's metro name. Find each peer by website; a different organisation, subsidiary or loose name match: retry once by name, show both, ask me. Check a job family against those Draup tracks.
2. Per peer, filtered to the city (and job family): exits and exit rate, default window (one lookup each).
3. Per peer, same filters: top 15 destinations by exits, with moves back (one lookup each).
4. Clean each list: drop the peer's parent, subsidiaries and same-brand units, "Self Employed" and unnamed rows; merge one group's entries. A destination taking 15+ of a peer's leavers with no moves back, or over 10% of its exits with under a tenth as many back, is a likely transfer, divestiture or outsourcing move: "set aside", out of the ranking (editable defaults; ask me if unsure).
5. Combine: per destination, add exits and moves back across peers; net taken = exits − moves back. Count the peers it draws from. A peer on my list can appear as a destination: keep it, marked "peer".
6. Type each destination by name: peer or in-house centre, IT services or consulting, large tech, staffing, other.
7. With our company, read only our row in each list (exact Draup name) and give our combined rank.

OUTPUT
- Bottom line: 2 sentences: who the local talent magnets are and what that means for retention and pay at our centre.
- Recommended next step: one action (who, by when) and the number behind it.
- "Local talent magnets": Destination | Leavers from my peers (moves, window) | Peers it draws from (of N) | Net taken | Type. Top 10, sorted by leavers.
- "Peer exits": Peer | Exits from the city (moves, window) | Exit rate | Largest destination (moves). Up to 3 rows.
- Gaps: a move counts because it started at the peer's site in the city; the next job may be elsewhere or remote. No reasons, pay or roles: check exit interviews.
- Detail: window, filters, set-aside and removed rows, cleaned lists, our row.

RULES
- Magnet, first match wins (editable defaults): "Strong magnet" if it draws from 2+ peers and takes 30+ leavers in total with a positive net taken; "Magnet" if it draws from 2+ peers; "Single-peer draw" otherwise. Never call a set-aside row a magnet.
- City figures cover only moves with a recorded location: compare peers with each other, never with company-wide totals or headcount.
- A peer with under 30 city exits: counts only, no exit rate.
- Never divide a destination count by another peer's total.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent. No percentages on fewer than 30 moves.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
For [Peer centres] in [City], where did their local leavers go over the latest tracked year? Combine into a top-10 list of local talent magnets, showing how many peers each draws from and its net moves, with transfers set aside.
```

### Follow-ups

- For the top 3 magnets, run "Hiring and attrition rates vs rivals" against [Our company].
- Repeat for the Software Developers job family only and show which magnets change.
- Which skills do the top 2 magnets ask for in their [Role] postings in [City]? Use the last 12 months.
- Draft a retention brief for our centre leadership on the top 3 local magnets. Check your Draup licence before publishing Draup data externally.

### Tips

- Pick peers that run centres like the one you plan (same industry or same kind of work); a mixed list blurs the magnets.
- A magnet that also sends people back to your peers is two-way churn, often a pay-band neighbour rather than a threat.
- Large tech firms and global banks often top these lists; it is usually worth benchmarking your pay against them before launch.
- Re-run each year after opening: your own centre then appears on the peers' lists.

## Customer-hours coverage across hub cities

- **id:** `location-customer-hours`
- **What you get:** For 3–4 candidate service hubs, how many of your home market's business hours each city can cover in local daytime or evening, the shift it would need for full cover, plus language-tagged job postings and hiring difficulty for your service role, with a Full / Partial / Night-shift fit per city.
- **Use it when:** You are choosing a contact-centre, support or operations hub that must serve customers in another time zone, and time-zone fit is the first filter. Use "Language-skill demand across hub cities" when language coverage is the main question, "Shortlist cities for a new hub" when pay, pool and difficulty decide, and "Location decision memo" to put the final choice to leadership.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Home market and hours (e.g. US Eastern customers, 08:00–20:00 local, UTC−5 in winter); Candidate cities (e.g. Manila, Bogotá, Kraków, Guadalajara); Service role (e.g. Customer Service Representative); Language (optional) (e.g. English); Acceptable local shift window (optional) (e.g. 07:00–22:00); Context (optional) (e.g. 120 agents for a US insurance claims helpline)

### Detailed prompt

```text
Act as my service-location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Home market and hours: [e.g. US Eastern customers, 08:00–20:00 local, UTC−5 in winter]
- Candidate cities: [3–4, e.g. Manila, Bogotá, Kraków, Guadalajara]
- Service role: [e.g. Customer Service Representative]
- Language (optional): [the language customers need; default English]
- Acceptable local shift window (optional): [default 07:00–22:00 local (editable default)]
- Context (optional): [e.g. "120 agents for a US claims helpline"]

STEPS
1. Resolve the cities (metro and country) and the role to Draup's exact names.
2. Time zones: one lookup per country (cities in one country share it); Draup lists each country's UTC offsets in standard time. Several offsets: show them and use the one I confirm for the city, else work out the best and worst case.
3. Overlap, per city: convert home hours to UTC, then to local time. Hours covered = home business hours inside the local window. Name the local shift for full cover (e.g. "16:00–04:00").
4. Language demand, per city: postings tagged with Language, last 6 full months, all employers, with the leading industry (one lookup each). Language is the city's main local language: show the count, don't rank on it.
5. Difficulty, per city: the role's hiring difficulty with drivers (one lookup each; the country's, labelled, if the city has none).

OUTPUT
- Bottom line: 2 sentences: which city covers our customer hours best without night work, and the trade-off against language demand and difficulty.
- Recommended next step: one action (who, by when) and the number behind it.
- "Hours coverage": City | UTC offset (standard time) | Home hours covered in the local window (of N) | Local shift for full cover | Fit.
- "Service market": City | [Language]-tagged postings (last 6 full months) | Leading industry | Role difficulty (0–10, band). Same order.
- Gaps: time zones are per country, standard time only: check daylight saving and the city's own zone. No data on shift premiums, night-work rules or night-shift attrition. Language counts show demand, not speakers.
- Detail: offsets, hour-by-hour conversion, industry splits, difficulty drivers.

RULES
- Fit, first match wins (editable defaults): "Unknown" if the offset is missing or unconfirmed with best and worst cases on different sides of a threshold; "Full" if every home hour falls in the local window; "Partial" if at least half do; "Night shift" otherwise. A daylight-saving change can move a city by one hour for part of the year: if that flips the fit, say "Full in winter, Partial in summer" (or similar).
- Language counts are a floor: only some postings are tagged, and tagging has grown. Under 10 tagged postings in the window is "thin": list it, don't rank on it.
- Difficulty scores within 0.3 points are a tie: say "no meaningful difference".
- If the city strongest on difficulty or language needs night work, say so in the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings tagged English, May–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Label every location figure city or country. If a city has no city-level data, use the country and say so.
```

### Quick version

```text
For [Candidate cities], how many of [Home market and hours] can each cover between 07:00 and 22:00 local? Add [Language]-tagged postings (last 6 months) and hiring difficulty for [Service role], and rate each city Full, Partial or Night shift.
```

### Follow-ups

- Add the talent pool and median base pay for [Service role] in the Full-fit cities with "Shortlist cities for a new hub".
- Re-run for UK customers, 08:00–18:00, and show which fits change.
- Show who posts most for [Language]-tagged roles in [City] and how many are outsourcers or staffing firms.
- Draft a one-page time-zone and language summary for the operations steering group. Check your Draup licence before publishing Draup data externally.

### Tips

- Write the home hours you actually staff, not office hours; extended-hours helplines change the answer most.
- A city covering most hours in an evening shift is often easier to staff than a full night shift; ask your operations lead which they can run.
- Countries spanning several time zones (Mexico, Brazil, Indonesia) need the city's own zone confirmed before the overlap counts.
- Language tags under-count a city's main local language, so a Spanish-speaking city can look thin on Spanish.

## One-city centre business case

- **id:** `location-centre-business-case`
- **What you get:** A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics.
- **Use it when:** The city is chosen (or nearly) and finance or the CFO wants cost, staffing risk, peers and country risk on one page. Use "Location decision memo" to choose between 2–3 cities, "Can this city staff our new centre?" for the full staffing check with a hiring-wave plan, "Which roles to move offshore first" to agree which roles go in the first wave, and "Team cost across three locations" to cost the same team in three places.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** City (e.g. Manila); Role mix (e.g. Claims Adjuster 120, Data Analyst 40, Software Development Engineer 60); Industry (e.g. Insurance); Cost loading (optional) (e.g. 1.25× base for benefits and employer taxes); Ramp (optional) (e.g. 12 months); Context (optional) (e.g. Northwind Health's first Asia centre; board paper in March)

### Detailed prompt

```text
Act as my centre business-case analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Manila]
- Role mix: [up to 6 roles with hires, e.g. Claims Adjuster 120, Data Analyst 40, Software Development Engineer 60]
- Industry: [for peers, e.g. Insurance]
- Cost loading (optional): [benefits and employer taxes as a multiplier, e.g. 1.25]
- Ramp (optional): [months to full headcount; default 12]
- Context (optional): [e.g. "board paper in March"]

STEPS
1. Resolve the city (metro and country), roles (nearest Draup role, said) and industry. Specialist roles with a pool under 20 × hires: flag any peer role with 5×+ the pool; cost as entered.
2. Pay, one lookup for all roles: median, 10th–90th percentiles, confidence, salaries, exchange rate.
3. Supply, one lookup for all roles: pool, 95% range, growth/yr (projected).
4. Difficulty, one lookup for all roles, with drivers (the country's, labelled, if the city has none).
5. Peers: the city's largest Industry employers by tracked workforce (one lookup). Drop public bodies, brokers' branches, defunct names; merge duplicates; keep 8.
6. Country: rule of law, political stability, labour freedom, inflation, corporate tax (one lookup).
7. Cost per role: annual base bill = hires × median (bounds: 10th and 90th percentiles; a spread, not a forecast); USD at Draup's rate; Cost loading, if given, labelled "loaded". Total the medians.
8. Verdict per role, first match wins (editable defaults): No data (no row or pool under 50); Place elsewhere (hires over 5% of pool); Stretch (2–5%, or Very High difficulty); else Staffable. Ramps under 12 months halve the thresholds. Bottleneck = highest hires-to-pool share.

OUTPUT
- Bottom line: 2 sentences: yearly base-pay bill (USD) at full headcount, whether the city can staff it, biggest risk.
- Recommended next step: one action (who, by when) and the number behind it.
- "Cost and staffing": Role | Hires | Median base pay, local (USD; confidence) | Annual bill, USD (bounds) | Verdict. Total row.
- "The case in five lines": peers present (count; top 3); the bottleneck and why; difficulty headline; rule of law and political stability (with scale); inflation and corporate tax (with year).
- Gaps: no bonus, rents, incentives, set-up costs, attrition or offer acceptance (benefits only via Cost loading): check locally. For a peer-based attrition and backfill assumption in the same city, run "Peer centre ramp and attrition benchmarks".
- Detail: local ranges, salaries per figure, pools, difficulty drivers, peers, dated country figures.

RULES
- Indicative pay (Low confidence, under 30 salaries, identical medians across roles, or a 10th percentile equal to the median): mark it and state its share of the bill; above 25%, say so in the Bottom line (editable default).
- One summary currency; never mix local and USD or use your own rate.
- Peer counts: Draup-tracked people in the city, all functions, not headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, PHP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check every role, place and company came back; a missing row means not recognised or no data, not zero: say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salaries behind it (under 30: indicative only). Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers.
- Label every location figure city or country; governance, inflation and tax are country figures.
```

### Quick version

```text
Build a one-page business case for a centre in [City] with [Role mix]: annual base-pay bill per role (median, 10th–90th bounds, USD), staffing verdict per role, the bottleneck, top [Industry] peers in the city and country risk basics.
```

### Follow-ups

- Re-run with a 1.3× cost loading and an 18-month ramp and show what changes.
- For the bottleneck role, run "Split one team across two cities" with [Second city].
- Run "Country risk screen" for [Country] and add its news to the risk line.
- Turn this into a one-page board paper with a decision request. Check your Draup licence before publishing Draup data externally.

### Tips

- Ask finance for your standard benefits-and-tax loading for the country; base pay alone often understates the run cost noticeably.
- If a role's pay is indicative, check two or three recent offers in the city before the bill goes to the board.
- The 90th-percentile bound is a useful 'pay to win' ceiling for scarce roles, not a budget to plan on.
- Pair this with "Who could build our centre for us?" if the bottleneck role suggests starting with a partner.

## What peers run from their centres

- **id:** `location-peer-centre-scope`
- **What you get:** For up to 3 peers with a centre in one city: the people Draup tracks there, what functions and work types they hire for there, a scope label per peer and which of your planned functions are already proven locally.
- **Use it when:** Before you set the charter for a new centre, or when the board asks "what do companies like us already run from this city?". Use "Industry peers with centres in a city" first to find which peers are there, "Where rivals are building sites" to follow named competitors across cities, and "Who I'd compete with in a city" for every employer hiring your roles.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** City (e.g. Hyderabad); Peers (e.g. woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com); Our planned scope (optional) (e.g. IT, data, claims operations, actuarial support); My company (optional) (e.g. Woodgrove Insurance); Context (optional) (e.g. board wants peer evidence before approving a 500-person charter)

### Detailed prompt

```text
Act as my capability-centre benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Hyderabad]
- Peers: [up to 3 company websites that run a centre there, e.g. woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com]
- Our planned scope (optional): [functions or work we plan to place, e.g. "IT, data, claims operations, actuarial support"]
- My company (optional): [left out, e.g. Woodgrove Insurance]
- Context (optional): [e.g. "board wants peer evidence before approving our charter"]

STEPS
1. Resolve the city and say which name was used. Find each peer by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 3 peers.
2. For each peer, two pulls: (a) its job postings in the city by business function, last 12 months; (b) the people Draup tracks at the peer in the city at the end of the latest complete month (about 3 months ago). Under 50 tracked people: label it "no sizeable tracked presence".
3. For each peer, pull its top 10 posted titles in the city (last 12 months) and group them into work types (software, data and AI, testing, business analysis, industry operations such as claims, KYC or payments, risk and actuarial, finance, HR, leadership), and say what share of the peer's city postings the top 10 cover.
4. Per peer: share of its city postings in each function, its two largest work types, and how many leadership titles appear in its top 10.
5. One scope label per peer, checked in order, first match wins (editable defaults): Too few postings to read (under 30 in the city); Narrow tech (IT and technology hold 85%+ of its city postings); Broad (three or more non-IT functions each hold 5%+); Tech plus operations (an operations, finance or customer function holds 10%+); else Mixed.
6. If Our planned scope is given, map each planned function to Draup's business functions (or, if none matches, to the work types from step 3) and mark it Proven here (at least two peers each put 5%+ of their city postings into it, editable default), Thin (one peer) or Unproven (none).

OUTPUT
- Bottom line: 2 sentences: what peers mainly run from this city and what scope we can credibly place here first.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Peer centre scope": Peer | People Draup tracks in the city (month) | Postings, last 12 months | Largest functions (share) | Scope label. One row per peer.
- "Our scope against peers" (if given): Planned function | Peers posting in it | Verdict.
- Gaps: Draup doesn't show headcount by function, opening date, charter or vendor-run work; check with peers, the investment agency and partners.
- Detail: each peer's top 10 titles grouped by work type, and the raw function counts.

RULES
- Tracked people in the city is one Draup figure per peer, never split across functions, and never compared with reported headcount, site workforce figures or city employer counts.
- Function shares describe hiring over the last 12 months, not the size of each team: say so once.
- A peer with postings but under 50 tracked people in the city: show its postings, labelled "no sizeable tracked presence".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city and company to Draup's exact name and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Job postings cover about the last 12 months unless I give dates.
- Tracked people are profiles Draup follows in the city (talent-flow data: print the month), not official headcount; they usually sit below it.
- Label every location figure city or country.
```

### Quick version

```text
For [Peers] (up to 3) in [City]: the people Draup tracks there, which functions and job types they posted for there in the last 12 months, a scope label each, and whether [Our planned scope] are proven locally.
```

### Follow-ups

- Show the top 10 titles for the peer with the broadest scope and what experience they ask for.
- Run the same check in [City B] so I can compare the two cities' peer scope.
- Which of these peers is ramping fastest in the city? Use "Centre openings by industry or place" for the last 6 months.
- Turn this into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Pick peers whose business mix looks like yours; a health insurer's centre often carries different work from a P&C insurer's.
- Postings show what a centre is growing, which often differs from what it already does; use peer conversations to fill in the rest.
- A function no peer hires for in the city may still work, but it often needs a longer ramp and more relocation.
- Run it again each quarter: scope labels shift as centres move from IT into operations and analytics.

## Industry-experienced bench for a new centre

- **id:** `location-domain-bench`
- **What you get:** For up to 4 centre roles across up to 3 candidate cities: the all-industry pool, the pool already working in your industry, a call per role on whether to hire domain experience or train it, and the city with the deepest domain bench.
- **Use it when:** While shortlisting cities for a centre whose work needs industry knowledge (insurance claims, banking operations, clinical data), or when the business insists every hire has domain experience. Use "Talent with our industry experience" for one role across up to 5 places with adjacent industries, "Can this city staff our new centre?" for the full staffing check and ramp plan, and "Shortlist cities for a new hub" to score cities on pay, difficulty and cost too.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Insurance); Roles and hires (e.g. Business Analyst 60, Data Analyst 40, Software Development Engineer 200, Claims Specialist 100); Candidate cities (e.g. Hyderabad, Pune, Krakow); Context (optional) (e.g. claims leads must have insurance experience; engineers can learn the domain)

### Detailed prompt

```text
Act as my centre talent-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [the domain experience you care about, e.g. Insurance — skip if you ran the start-here prompt]
- Roles and hires: [up to 4 roles with planned hires, e.g. Business Analyst 60, Data Analyst 40, Software Development Engineer 200, Claims Specialist 100]
- Candidate cities: [up to 3, e.g. Hyderabad, Pune, Krakow]
- Context (optional): [e.g. "claims leads must have insurance experience; engineers can learn the domain"]

STEPS
1. Resolve the industry, roles and cities and say which names were used; for a title that isn't a Draup role, use the nearest role and say so. For a specialist role (e.g. claims, underwriting, actuarial), check Draup's peer roles in its family and size up to 4 of those peer roles in the first city only (one lookup) and name any with a much larger pool: offshore centres often hire under those titles.
2. For each city, one pull for all roles: talent pool with 95% range and projected growth per year (all industries).
3. For each city, one pull for all roles filtered to talent at companies whose main industry is Industry: the domain-experienced pool with 95% range.
4. Per role and city: domain share = domain pool ÷ all-industry pool (same Draup model); domain cover = domain pool ÷ planned hires.
5. One call per role and city, first match wins (editable defaults): Not in Draup (no row, or all-industry pool under 50); Domain-scarce (domain pool under 5 × hires); Hire domain for leads only (5–20 × hires); Domain-hireable (over 20 × hires). Under 10 hires: Domain-hireable if the domain pool is 50+, else Domain-scarce.
6. Rank the cities by how many planned hires sit in roles called Domain-hireable, then by total domain pool.

OUTPUT
- Bottom line: 2 sentences: which city has the deepest domain bench for this centre, and which roles should hire domain experience versus train it.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Domain bench": City | Role | All-industry pool (95% range) | Domain pool (share) | Call. Largest role first, up to 12 rows.
- "Where to train instead": up to 3 Domain-scarce role-and-city pairs, with the all-industry pool to train from and any larger peer role from step 1.
- Gaps: Draup doesn't show years in the industry, product lines, licences or past employers' industries. People doing this work for your industry at IT-services, outsourcing or consulting firms sit outside the domain pool. Check what the business truly requires.
- Detail: growth per year (all industries only; "Not in Draup" where no figure is given), filters applied, peer-role pools checked.

RULES
- If the domain pool rests on fewer than 30 Draup profiles, or Draup shows no profile count for it, mark it "thin" and never let a thin figure decide a city's rank.
- A domain share above 100% or a domain pool larger than the all-industry pool means the estimates disagree: show both, mark "check", and don't use it.
- Within 10% of each other on total domain pool, call the cities tied and name what else differs (pool size, growth).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, industry and city to Draup's exact name before pulling data and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling, nearest role or wider area holding the city, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup modelled estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill, industry or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Label every location figure city or country.
```

### Quick version

```text
For [Roles and hires] (up to 4) in [Candidate cities] (up to 3): all-industry pool vs pool already in [Industry], a hire-domain-or-train call per role, and the city with the deepest domain bench.
```

### Follow-ups

- For the Domain-scarce roles, which industries hold most of that talent in [City]? Use "Which industries hold the talent".
- Run "Can this city staff our new centre?" for the top city using the role names that gave the larger pools.
- Which local employers in [Industry] hold the most of this talent in [City]? Use "Industry peers with centres in a city".
- Draft a one-paragraph note for the business on which roles need domain experience and why.

### Tips

- Specialist titles often have small modelled pools offshore; the same work is frequently hired as associate, specialist or examiner titles, so check the peer roles the answer names.
- Domain experience is often essential for team leads and reviewers but optional for most engineers; set the requirement by role, not for the whole centre.
- Treat a domain pool resting on few profiles as a direction, not a number to plan against.
- Pair this with your own data on how past hires without domain experience performed.

## Peer centre ramp and attrition benchmarks

- **id:** `location-peer-ramp-attrition`
- **What you get:** For up to 3 peers with a centre in your candidate cities: how fast each actually grew there, its stage, its local attrition and hiring rates, and whether your planned ramp and attrition assumption sit within peer precedent.
- **Use it when:** Finance asks "how fast can we really get to full size, and what attrition do we budget for?" for a new or growing centre. Use "Which rivals are growing in our city" to rank who is building up and losing people in one city, "Industry peers with centres in a city" to find which peers are there first, and "One-city centre business case" to cost the centre once the ramp and attrition assumptions are set.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Cities (e.g. Hyderabad, Pune); Peers (e.g. woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com); Our plan (optional) (e.g. 500 people in 18 months); Context (optional) (e.g. finance wants an attrition assumption for the business case)

### Detailed prompt

```text
Act as my capability-centre benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Cities: [1–2 candidate or chosen cities, e.g. Hyderabad, Pune]
- Peers: [up to 3 company websites with a centre there, e.g. woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com]
- Our plan (optional): [headcount and months to reach it, e.g. "500 people in 18 months"]
- Context (optional): [e.g. "finance needs an attrition assumption"]

STEPS (first pass: up to 6 peer-city pairs, about 10 lookups; then offer more)
1. Resolve each city to Draup's metro name. Find each peer by website; if the match is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me.
2. Per peer and city, one monthly series, 24 months ending about 3 months ago, filtered to the city: hires, exits and people Draup tracks there at month end. Under 50 tracked throughout: "no tracked centre here".
3. If the last 1–2 months each show hires or exits under a third of the previous 6 months' average, treat them as incomplete: leave them out and say so. "Latest 12 months" = the 12 complete months before them.
4. Stage, first match wins (editable defaults): Small (under 100 tracked at the end: counts only); Launch ramp (up 50%+ over the series); Scaling (up 15% to under 50%); Steady (−5% to under +15%); Shrinking (below −5%).
5. Ramp: best rolling 12-month net add (hires minus exits) and best single month. A month with hires over 3 times the others' average may be an acquisition or transfer: check the peer's news (365 days at most). Unless news shows organic hiring, remove the excess over the average from the ramp, stage and plan check, label it "likely transfer or acquisition" ("not checked in news" if older than 365 days), and show the raw figure in Detail.
6. Rates, latest 12 months: attrition = exits ÷ average tracked people (start, end) × 100; hiring on the same base. Under 30 exits or hires: counts only.
7. Our plan (if given): monthly net adds needed = headcount ÷ months, against the fastest peer's best 12-month net add ÷ 12: Within peer precedent (at or below); Faster than any peer (up to 1.5 times); No precedent here (above). Attrition assumption = median rate of Steady and Scaling peers (if none, the highest rate available, labelled); yearly backfill hires = headcount × that rate.

OUTPUT
- Bottom line: 2 sentences: how fast peers here grew, what attrition to plan on, and what that means for our ramp and budget.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Peer benchmarks": Peer (city) | Tracked people, start → end | Stage | Best 12-month net add (best month) | Attrition, latest 12 months.
- "Our plan against peers" (if given): Measure | Our plan | Peer benchmark | Verdict. Rows: monthly net adds; attrition assumption; yearly backfill hires.
- Gaps: tracked people sit below real headcount, so real ramps were likely faster; Draup can't see regretted exits, vendor staff or notice periods. Check your HRIS and peers.
- Detail: each pair's monthly table, months dropped and the window.

RULES
- Launch-ramp peers show low attrition because most staff are new: never use their rate alone as the run-rate; say so if they are all you have.
- Rates within 10% of each other (relative, e.g. 5.0% vs 5.4%) are a tie: "no meaningful difference" (editable default).
- "Faster than any peer" is a caution, not a stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city and company to Draup's exact name and say which was used; check each came back (a missing row means not recognised or no data, not zero): retry once with the closest spelling, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "tracked people, Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Talent flow counts job moves, not people: print the window.
- Never compare people Draup tracks with reported headcount.
- Label every location figure city or country.
```

### Quick version

```text
For [Peers] in [Cities], show how fast each centre grew over 24 months, its stage, local attrition over the latest 12 months, and whether [Our plan] is within peer precedent.
```

### Follow-ups

- Add two more peers in [City] and rerun the benchmark with the same window.
- Use the attrition assumption to update the yearly backfill hires in "One-city centre business case" for [City].
- Split our 18-month ramp into quarterly hiring targets that stay within the fastest peer's pace.
- Which employers do the Steady peers' local leavers move to? Use "Where local centre staff move to".
- Turn the benchmark into one steering-committee slide. Check your Draup licence before publishing Draup data externally.

### Tips

- Pick peers that opened in the last 2–3 years as well as mature ones: the young centres show you the ramp, the mature ones show you the run-rate attrition.
- Tracked figures are a floor; peers' real ramps were usually faster, so use the comparison to test the shape of your plan rather than its exact number.
- Attrition in a centre's first year often looks low because almost everyone is new; budget for it to rise as the first cohort reaches 18–24 months.
- Rerun it each quarter once your own centre opens and add yourself as a peer to see your ramp against theirs.

## Which roles to move offshore first

- **id:** `location-transition-waves`
- **What you get:** A wave plan for up to 6 roles you plan to move to a new centre: how much more (or less) often your industry already hires each role in the destination country than its overall norm, whether the city's pool can take your hires, the base-pay saving per head, and Wave 1, 2, 3 or Hold for each.
- **Use it when:** Once the centre's city is chosen (or nearly) and you must decide which onshore roles move first. Use "What peers run from their centres" to see what named peers run from that city, "Offshoring savings on base pay" for a fuller savings case across up to 3 destinations, and "Can this city staff our new centre?" for a month-by-month hiring-wave plan once the roles are agreed.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Insurance); Home country (e.g. United States of America); Destination city (e.g. Hyderabad); Roles and planned hires (e.g. Software Development Engineer 200, Data Analyst 80, Claims Associate 120, Actuarial Analyst 40); Context (optional) (e.g. claims leads must stay onshore for licensing)

### Detailed prompt

```text
Act as my centre-transition planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance — skip if you ran the start-here prompt]
- Home country: [full name, e.g. United States of America]
- Destination city: [e.g. Hyderabad]
- Roles and planned hires: [up to 6, e.g. Software Development Engineer 200, Data Analyst 80, Claims Associate 120, Actuarial Analyst 40]
- Context (optional): [e.g. "claims leads must stay onshore for licensing"]

STEPS (about 12 lookups)
1. Resolve the industry, countries, city and roles; nearest role for titles Draup doesn't name, said.
2. Baseline: job postings, last 12 months, from companies whose main industry is Industry, in the home and destination countries (one lookup). Baseline offshore share = destination ÷ (home + destination).
3. Per role, the same postings in both countries (one lookup per role). Offshore index = role offshore share ÷ baseline share.
4. Destination city pool for all roles (one lookup): size, 95% range, growth/yr (projected). Share of pool = hires ÷ pool.
5. Pay, one lookup each for all roles: home-country and destination-city median base pay with 10th–90th percentiles, confidence and salaries. Saving per head = home median − destination median, in USD at Draup's rate, and as % of home.
6. Evidence, first match wins (editable defaults): Too few postings (home + destination under 40: unknown); Proven offshore (index 1.5+); At industry norm (0.75 to under 1.5); Rarely offshored (under 0.75).
7. Wave, first match wins (editable defaults): Hold (no pool row, pool under 50, or hires over 5% of pool: another city or a partner); Wave 1 (Proven offshore, hires at or under 2% of pool); Wave 2 (Proven offshore at 2–5%, or At industry norm); Wave 3, pilot first (Rarely offshored or Too few postings). Within a wave, higher saving first.

OUTPUT
- Bottom line: 2 sentences: which roles move first and which hold, and the yearly base-pay saving of Wave 1 (hires × saving).
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Wave plan": Role | Offshore index (evidence) | Hires as % of city pool | Saving per head, USD (%) | Wave. Wave 1 first.
- "What sits behind it": 3 bullets: the baseline share, the role furthest above it, the role furthest below it and the likely reason.
- Gaps: postings show in-house hiring, not work sent to vendors, so work offshored through partners looks "rarely offshored"; Draup can't see licensing, regulatory or client-contact limits. Check with operations, compliance and partners.
- Detail: postings per role and country, pools with ranges, local pay with ranges and salaries.

RULES
- Judge roles on the index, never raw destination postings: online posting habits differ by country. These counts can sit well below other Draup posting totals; never compare them with other posting figures.
- Unknown evidence or indicative pay can't be Wave 1. Mark indicative savings "indicative" and never order a wave by them; a negative saving is "no saving".
- Saving is base pay only, before set-up, transition or vendor costs; not a forecast.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and country to Draup's exact name and say which was used; check each came back (a missing row means not recognised or no data, not zero): retry once with the closest spelling or nearest role, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency: show currency, USD at Draup's rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Show salaries behind each pay figure; under 30, Low confidence, or a 10th percentile equal to the median is indicative only.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months. Label every location figure city or country.
```

### Quick version

```text
For [Roles and planned hires] moving from [Home country] to [Destination city], compare how often [Industry] already hires each role offshore against its norm, check the city pool and pay saving, and assign Wave 1, 2, 3 or Hold.
```

### Follow-ups

- For the Wave 1 roles, build a quarterly hiring plan with "Can this city staff our new centre?".
- For the roles on Hold, test a second city or a partner with "Who could build our centre for us?".
- Show which companies in our industry post the Wave 1 roles most in the destination country.
- Rerun with Kraków as the destination city so I can compare the wave plans.
- Turn the wave plan into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- The index compares each role with your industry's own offshore norm, so it still works where online posting habits differ between countries.
- Claims and policy-servicing work is often offshored through outsourcing partners, so it can look rarer here than it is; check vendor use before ruling it out.
- A role your industry rarely hires offshore can still move, but a small pilot team usually de-risks it before a full wave.
- Agree the wave order with operations and compliance before sharing savings figures: licensing and client-contact rules often decide the last roles to move.

## How concentrated is our workforce?

- **id:** `location-workforce-concentration`
- **What you get:** Your own people's share by metro and by country (Draup-tracked, one month), hires and exits at each main metro, an optional local talent bench for one critical role, and a Concentrated, Offshore-concentrated, Moderate or Distributed verdict for a risk-committee or board page.
- **Use it when:** A risk committee, regulator or board asks how exposed the workforce is to one site, storm zone or offshore country, or before adding more roles to an existing hub. Use "Where a company's people are, by country" for any company's country footprint, "Supply risk at our existing sites" to rate the talent market around each site, and "Grow or shrink each of our sites" for a Grow, Hold or Reshape call per site.
- **Best for:** CHRO & HR Leadership, Location Strategy & GCC, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. northwindhealth.com); Critical role (optional) (e.g. Claims Adjuster); Context (optional) (e.g. the risk committee asked about storm-zone and offshore exposure)

### Detailed prompt

```text
Act as my workforce-resilience analyst preparing a risk-committee page. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Critical role (optional): [one job title whose local bench matters most, e.g. Claims Adjuster]
- Context (optional): [e.g. "the risk committee asked about storm-zone and offshore exposure"]

STEPS
1. Find the company by website; if the name returned is a subsidiary, ventures arm, brand or different organisation, retry once by name, show both and ask me. Resolve the role to Draup's role name (nearest role if needed; say so).
2. Base: reported headcount, and the people Draup tracks at the whole company in the latest month of the talent-flow window (12 months ending about 3 months ago). Coverage = tracked ÷ reported; no reported headcount = "coverage unknown", never estimated.
3. Candidate metros: rank metros by job moves (hires plus exits) at the company over the same window, top 8, dropping "Remote" and unnamed rows.
4. Pull the people Draup tracks in the top 4 metros, same month, one lookup each; then the same for the HQ country and the largest other country among them. If that other country has only one metro in the top 4, also pull its next-largest candidate metro.
5. Shares = metro or country tracked ÷ company tracked (same month, same base; never divide by reported headcount).
6. Bench (if a role was given): for the largest metro by tracked people, Draup's talent estimate for the role, one lookup; offer the second-largest metro after.
7. Verdict (editable defaults), in order, first match wins: "Concentrated" if one metro holds 20%+ of tracked people or the 3 largest metros pulled (by tracked people) hold 45%+; "Offshore-concentrated" if a non-HQ country holds 15%+ and two metros hold 80%+ of it; "Moderate" if the largest metro holds 10% to under 20%; otherwise "Distributed". Add "(directional)" when coverage is under 30% or unknown.

OUTPUT
- Bottom line: 2 sentences: how concentrated our people are by metro and country, and what it means for operational resilience and site planning.
- Recommended next step: one action (owner, what, by when, e.g. "COO tests cover for the largest site in the next continuity exercise") and the share behind it.
- "Where our people are": Metro | Tracked people ([month]) | Share | Hires / exits (12 months). Top 4.
- "Country split and verdict": tracked people and share per country, the verdict and the rule that triggered it.
- "Bench": per bench metro, the talent estimate beside our tracked people there, never divided by them.
- Gaps: Draup tracks people with public profiles, so frontline, field and agency staff are often under-counted; no data on hazards, buildings, continuity plans or remote workers' home metros: check with risk, facilities and your HR system.
- Detail: all 8 candidate metros with moves, coverage, names used. Offer the same view for one peer.

RULES
- A metro with under 30 tracked people is "small presence", with no share.
- Shares within 1 point of a threshold are "borderline": say so rather than flipping the verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used. Check each came back in every answer: a missing row means Draup didn't recognise the name or has no data there, not zero; say which, retry once with the closest spelling or nearest role, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup-tracked people, Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported vs people Draup tracks): label each and compare them only for coverage; warn under 30%. Talent flow counts job moves, not people.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Our company], show what share of our Draup-tracked people sit in each of our top 4 metros and top 2 countries, hires and exits there, the local bench for [Critical role], and a concentration verdict.
```

### Follow-ups

- Run the same concentration view for [Peer website] and compare the largest-metro and top-3 shares with ours.
- For our largest metro, which companies do we lose most people to and hire most from?
- How hard is it to hire [Critical role] in our two largest metros, and which nearby city would be the easiest backup?
- Turn this into one board slide with a conclusion title, three bullets and a source line. Check your Draup licence before publishing Draup data externally.

### Tips

- Pair the metro shares with your HR system's site headcount: Draup's view is strongest for office and professional staff, weaker for field and frontline teams.
- Risk committees often care most about the offshore line: two metros carrying most of an offshore country is a common pattern worth naming.
- Re-run it after any centre opening, sale or relocation; one move can change the verdict.

## Check an adviser's city report

- **id:** `location-adviser-report-check`
- **What you get:** A claim-by-claim check of a site-selection adviser's city report against Draup (talent pools, base pay, hiring difficulty, postings, peer centres and place figures), with a Consistent / Directional / Material gap verdict on each and the questions to send back.
- **Use it when:** A consultant, real-estate adviser or the city's investment agency has handed you a city report and you must vouch for its numbers before a board or steering committee. Use "Check Draup against our salary survey" when the outside source is a pay survey covering many roles, and "One-page city talent profile" when you want Draup's own view of the city without an outside report.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** City (e.g. Hyderabad); Adviser's claims (e.g. Data Analyst pool 40,000; Underwriter median base pay INR 7 lakh; 30 insurers run centres here); Industry (optional) (e.g. Insurance); Context (optional) (e.g. board meets in 3 weeks)

### Detailed prompt

```text
Act as my location-strategy analyst checking an outside adviser's numbers. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [the city the report covers, e.g. Hyderabad]
- Adviser's claims: [up to 8 numbers, each with its role or topic, e.g. "Data Analyst pool 40,000; Underwriter median base pay INR 7 lakh; 30 insurers run centres here"]
- Industry (optional): [for peer-centre claims, e.g. Insurance — skip if you ran the start-here prompt]
- Context (optional): [e.g. "board meets in 3 weeks"]

STEPS
1. Search each report title in full before taking a nearest role. A title that isn't a Draup role gets the nearest role, said; that claim is "Not comparable".
2. Type each claim: talent pool, pay, hiring difficulty, postings, peer centres or place (cost of living, inflation, governance). Anything else (rents, incentives, forecasts) is "Outside Draup".
3. Pull only what the claims need (about 6 lookups): pools for all roles in one pull; base pay for all roles in one pull; difficulty in one pull; city postings, one role per lookup (up to 2), given as a monthly average over the last 12 months (× 12 for a yearly figure); Industry companies with a capability centre in the city, plus all companies with one; place figures (city, else country, labelled).
4. Gap = adviser ÷ Draup − 1; for pools, also test Draup's 95% range.
5. Verdict per claim (rules below) and a likely reason for any gap (role definition, one industry vs all, total vs base pay, city boundary, date).

OUTPUT
- Bottom line: 2 sentences: how far to trust the report, and the claim that would change the decision if wrong.
- Recommended next step: one action (which claims go back to the adviser, by when) and the gap behind it.
- "Claim check": Claim | Adviser | Draup (window, unit) | Gap | Verdict. Largest gap first, up to 8 rows.
- "Questions for the adviser": up to 4, each tied to a claim.
- Gaps: what Draup can't settle; ask for the adviser's source and date.
- Detail: ranges, confidence, salary counts, difficulty drivers.

RULES
- Verdict, first match wins (editable defaults): Outside Draup (type not covered); Not comparable (different measure, e.g. total pay vs base pay, a company count vs a job count, or a stand-in role); Not in Draup (no row, a pool under 50, or placeholder pay); Consistent (pool inside Draup's 95% range, a difficulty word in Draup's band, or any other figure within ±15%); Directional (gap 15–40%, or a difficulty word one band away); Material gap (gap over 40% either way, or two or more bands away).
- Placeholder pay = LOW confidence, under 30 salaries, or a 10th percentile equal to the median.
- Peer centres: Draup counts companies whose main industry is Industry with a tagged centre in the city; advisers often count wider sets. Show both Draup counts; unmatched definitions are "Not comparable".
- A city claim checked against a country figure is at best "Directional".
- Never call the adviser wrong; say where sources differ and why.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling, nearest role or wider area, then write "Not in Draup".
- Put the window and unit on every number (e.g. "median annual base pay, INR"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers; one location at a time.
- Label every location figure city or country. Governance, inflation and tax are country figures.
```

### Quick version

```text
Check [Adviser's claims] (up to 8) for [City] against Draup's talent pools, base pay, difficulty, postings and peer-centre counts: gap and verdict per claim, and questions to send back to the adviser.
```

### Follow-ups

- Rewrite the Claim check as a short note to the adviser asking them to reconcile the Material gaps, with their source and date for each.
- Run the same check on the adviser's second-choice city with these claims: [paste claims].
- For the claims marked Not comparable, show Draup's figure on the adviser's definition where Draup has one (for example the all-financial-services centre count).
- Turn the Claim check into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Ask the adviser for each number's source, date and role definition before the meeting; most gaps come from definitions, not errors.
- Advisers often quote total cost or total pay; Draup's pay is base pay only, so compare like with like.
- A pool claim inside Draup's 95% range is as close as two models usually get; spend your time on the Material gaps.
- Keep the questions courteous; the aim is a shared number for the board, not a scorecard on the adviser.

## Can our centre take on higher-value work?

- **id:** `location-centre-next-capability`
- **What you get:** For up to 4 higher-value roles you want to add to an existing centre: how much of the local pool your hires would take, hiring difficulty, the pay step-up over the role you hire most today, whether industry peers already hire that work in the city, and an Add here / Add with a pay plan / Stretch / Elsewhere call with a two-year sequence.
- **Use it when:** A centre that runs operations, testing or support is asked to take on analytics, AI, cyber or actuarial work and you need to know whether the city can supply it. Use "Can this city staff our new centre?" for a new centre's full role mix and ramp, "Is our current site getting harder?" to check the site's health for the roles it already hires, and "What peers run from their centres" to see the full scope of named peers.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** City (e.g. Pune); Current anchor role (e.g. Software Test Engineer); New capabilities (e.g. Data Scientist 25, Machine Learning Engineer 15, Cyber Security Analyst 20, Actuarial Analyst 10); Industry (optional) (e.g. Insurance); Context (optional) (e.g. we run claims operations and testing; the business wants fraud analytics next)

### Detailed prompt

```text
Act as my centre-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [where our centre already runs, e.g. Pune]
- Current anchor role: [the role hired most today, e.g. Software Test Engineer]
- New capabilities: [up to 4 roles with planned hires over 2 years, e.g. Data Scientist 25, Machine Learning Engineer 15, Cyber Security Analyst 20, Actuarial Analyst 10]
- Industry (optional): [for peer proof, e.g. Insurance — skip if you ran the start-here prompt]
- Context (optional): [e.g. "the business wants fraud analytics next"]

STEPS
1. Resolve the city, roles and industry; nearest role for titles Draup doesn't name, said.
2. One pull each for the new roles: talent pool (95% range, growth/yr) and hiring difficulty with drivers.
3. One pull for anchor and new roles: median base pay, 10th–90th percentiles, confidence, salary count. Step-up = new median ÷ anchor median − 1.
4. Competition: average monthly city postings (last 12 months), one role per lookup, for the 2 largest roles.
5. Peer proof (if Industry given): companies whose main industry is Industry posting the new roles in the city, last 12 months, one pull, 15 rows; drop job boards, staffing, IT-services and software firms, and implausible names; count peers with 3+ postings.
6. Call each role (rules below); sequence into Year 1 and Year 2.

OUTPUT
- Bottom line: 2 sentences: which capabilities to add here and which need another route (second city, partner, onshore).
- Recommended next step: one action (who, by when) and the number behind it.
- "Capability check": Role | Hires as % of pool | Difficulty (0–10, band) | Pay step-up vs anchor | Call. Most planned hires first.
- "Sequence": Year | Roles and hires | Why. Up to 2 rows.
- Peer proof: top 3 industry peers posting any new role here (postings, last 12 months) and how many have 3+ postings; offer a per-role split.
- Gaps: our reskilling bench, manager readiness, data-access rules: check internally.
- Detail: pool ranges and growth, local pay ranges, salary counts, drivers, postings.

RULES
- Call, first match wins (editable defaults): Not in Draup (no row or a pool under 50); Elsewhere (hires over 5% of the pool); Stretch (hires 2–5% of the pool, or Very High difficulty); Add here (hires under 2% of the pool and difficulty below High); else Add with a pay plan (the pool is fine but difficulty is High).
- Missing difficulty is "unknown": such a role can never be Add here.
- Show the pay step-up whatever its sign; a negative one often means a junior-weighted local pool: say so, never call it a saving. Placeholder pay (LOW confidence, under 30 salaries, or a 10th percentile equal to the median) is "indicative" and drives no call; a placeholder anchor makes every step-up "indicative".
- Peer proof is context: under 3 peers with 3+ postings is "not yet proven locally", never alone a reason to drop a role.
- Year 1: Add here roles plus any Stretch role the business ranks first; Year 2: the rest, except Elsewhere roles, which get a route, not a year.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling, nearest role or wider area, then write "Not in Draup".
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers; one location at a time.
- Job postings cover about the last 12 months; merge duplicate company names before ranking.
```

### Quick version

```text
Our [City] centre wants to add [New capabilities] (up to 4): share of local pool, hiring difficulty, pay step-up over [Current anchor role], industry peers already hiring it here, and a call and two-year sequence per role.
```

### Follow-ups

- For the roles called Elsewhere, run "Find easier cities for a hard role" in the same country.
- Which of our current roles are the closest feeders for [new role]? Use "Map our shift to future roles".
- Draft a one-page note to the business sponsor on which capabilities we can add here in Year 1 and what each needs.
- Price the Year 1 roles against the anchor role's pay band and show the budget gap per hire.

### Tips

- Higher-value roles often have much smaller local pools than operations roles; a modest hiring plan can still take a large share.
- A pay step-up below zero usually means the local pool is junior-heavy; check the experience mix before setting offers.
- Industry peers already hiring the work locally is a useful argument with sponsors, but a capability can still be the first of its kind in a city.
- Pair this with an internal check of who on your current team could be reskilled; that bench is often the cheapest supply.

## Talent landscape of a city or country

- **id:** `location-talent-landscape`
- **What you get:** A talent landscape of one city or country across up to four roles: pool sizes and projected growth, base pay, hiring difficulty, the largest employers, living cost and country-level context, and what the place is strong and thin in.
- **Use it when:** Someone asks "what is the talent landscape in this place?" before a site review, a client pitch or a first look at a new market, and you need several roles in one view. Use "One-page city talent profile" when the place matters more than the roles, "Shortlist cities for a new hub" to choose between places, and "Talent market report for one role" to go deep on a single role.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Place (e.g. Pune); Roles (e.g. Data Engineer, Financial Analyst, Customer Service Representative, cybersecurity); Hires per role (optional) (e.g. 25); Context (optional) (e.g. comparing with our existing Hyderabad centre)

### Detailed prompt

```text
Act as my location-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one city or one country, e.g. Pune]
- Roles: [up to 4 roles or role families, e.g. Data Engineer, Financial Analyst, Customer Service Representative, cybersecurity]
- Hires per role (optional): [team size I have in mind for each role; default: 25]
- Context (optional): [e.g. "comparing with our existing Hyderabad centre"]

STEPS (about 10 lookups)
1. Resolve Place and each role to Draup's exact names, one search per role. Draup sizes roles, not families: for a family or function, use its most representative Draup role and say which.
2. Location profile for Place: cost of living, meal for two, commute, crime and pollution where given; inflation, corporate tax, rule of law, political stability, labour freedom, time zone. Note the level beside each figure: many are country figures even for a city.
3. Place's 50 largest employers by Draup-tracked workforce. Drop universities, government bodies and defunct names, merge parent and subsidiary pairs, keep the top 10, tag each in-house, IT services or staffing.
4. One lookup, all roles: talent pool in Place: estimate, 95% range, projected supply growth.
5. One lookup, all roles: base pay in Place and, for a city, its country: median, 10th and 90th percentiles, confidence, salaries behind it.
6. One lookup, all roles: hiring difficulty in Place: score, band, driver scores.
7. Read each role, first match wins (editable defaults): "No data" = no pool returned; "Thin" = Hires per role above 2% of the pool, or range more than 25% either side of the estimate; "Contested" = difficulty 5 or higher; "Strong" = the rest.

OUTPUT
- Bottom line: 2 sentences: what this place is strong in and thin in, and the main cost or risk fact.
- Recommended next step: who does what, by when, and the number behind it.
- "Roles here" table: Role | Talent pool (95% range) | Growth/yr (projected) | Median base pay (local; USD) | Difficulty (band) and read.
- "The place" table: Measure | Value | Level (city or country) | As of. Up to 8 rows.
- "Who employs people here": top 10 employers with tracked workforce and type, one compact list.
- Strong in / thin in: up to 2 bullets each, with the figure.
- Gaps: no rents, incentives, visas or time-to-fill; employer counts cover all functions; check your own hiring results here.
- Detail: pay ranges, confidence, salaries; city vs national pay; driver scores.

RULES
- Scales: governance −2.5 to +2.5 (higher = better); crime and pollution 0–100 (higher = worse); cost of living indexed to a reference city at 100.
- Difficulty scores within 0.3 points are a tie: say so.
- Top 10 employers mostly IT services: say in-house roles compete with them.
- A country as Place has no city comparison: skip it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Label every location figure city or country. Governance, inflation and tax are country figures. If a city has no city-level data, use the country and say so. Location and population figures describe the place, not the talent pool.
- Employer counts are Draup-tracked people in the city, all functions: not reported headcount, not your roles.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup talent landscape of [Place] for [Roles] (up to 4): for each role the talent pool with 95% range and projected growth, median base pay in local currency and USD, and hiring difficulty band; then the 10 largest employers, cost of living and country-level risk figures, and what the place is strong and thin in. Label every figure city or country. Base pay only.
```

### Follow-ups

- Run "Talent market report for one role" for the role marked Thin or Contested.
- Compare this landscape with [Second place] for the same roles, one table per measure.
- Which of the top 10 employers are growing here? Show hires, exits and net for the top 3.
- Turn this into a one-page market brief for my leadership team. Check your Draup licence before publishing Draup data externally.

### Tips

- Name roles rather than departments where you can; a family such as "cybersecurity" is sized through one representative role, so the answer tells you which role stood in.
- Set Hires per role to the team you actually plan; the Thin flag scales with it.
- For a country, the pay and pool figures are national; rerun with the one or two cities you would really hire in.
