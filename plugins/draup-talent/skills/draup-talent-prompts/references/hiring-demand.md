# Hiring demand

Who is hiring what, whether demand is rising, and the skills, tools and certifications postings ask for.

## Hiring demand snapshot for one role

- **id:** `demand-snapshot`
- **What you get:** A one-page read on demand for one role in one market: postings and growth, who is hiring, the skills and experience asked for, and the contract and remote mix.
- **Use it when:** Your first look at a role before an intake meeting, a hiring plan or a new agency desk. Use "Who is hiring this role most" when you only need the employer list, and "Is demand rising or falling?" for the full month-by-month trend and what drove it.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Product Manager); Market (e.g. Bengaluru); Context (optional) (e.g. we plan to hire 15 product managers in Bengaluru next year)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Product Manager]
- Market: [one city, metro or country, e.g. Bengaluru]
- Context (optional): [e.g. "hiring 15 product managers here next year"]

STEPS
1. Resolve [Role] and [Market] to Draup's exact names (a metro such as "Bengaluru Area, India", or a full country name); say which you used. If the role is only suggested, confirm postings come back.
2. Volume and momentum: pull monthly postings for the 24 most recent complete months and re-sort them by date. Sum the last 12 and the 12 before for growth; compare the latest 3 months with the same 3 a year earlier.
3. Who is hiring: pull employers for the last 12 months with job portals excluded, twice: the top 25 whose main industry in Draup is IT Services, Professional Services or Product Engineering Services (recruitment agencies carry the Professional Services tag and can fill the first 10), and the top 15 excluding those industries. Merge legal-entity and named-site variants of one company. Check untagged employers by name (often staffing or consulting firms); flag wrong-looking industry tags.
4. Skills: pull the top 12 skills and the industry breakdown for the same filters. Sum every industry row, unassigned included, for the total; show each skill as a share of it.
5. Experience (last 12 months, also for step 6): pull the minimum-experience distribution. Report Draup's median and the shares at 0–2, 3–5, 6–9 and 10+ years as shares of postings that state experience, and say what share of all postings that is; ignore values above 20 years as parsing noise.
6. Work mix: pull the work-type and location-type splits. Give work-type shares of postings stating a type, plus the share stating none; report only the explicitly remote share.

OUTPUT
- Bottom line: 2 sentences: how big and fast-moving demand is, and what that means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Demand at a glance": Measure | Value | Window. Rows: postings; growth vs prior 12 months; latest 3 months vs a year earlier; busiest month; median years required; share open to 0–2 years; contract share (of postings stating a type); explicitly remote (at least).
- "Who is hiring": Employer | Postings (last 12 months) | Type. Top 7 in-house employers, then the top 3 IT-services or consulting firms.
- "What they ask for": the top 8 skills with their share of postings, on one line.
- Gaps: Draup doesn't show pay in postings, time-to-fill or hires, and volumes include job-board and staffing reposts; check your requisitions and offer data.
- Detail: the monthly series and both employer lists in full.

RULES
- Growth within ±5% is flat (editable default).
- Under 300 postings in 12 months (editable default): call the market thin and the figures directional.
- If more than 60% of postings state no work type (editable default), call the contract share directional.
- Use step 2 for volume and growth and step 4's total for shares; counts are postings, not hires.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Treat remote and hybrid shares as "at least X% explicitly remote"; don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup demand snapshot for [Role] in [Market]: 12-month postings and growth, latest-quarter momentum, top in-house and IT-services hirers, top 8 skills by share of postings, median experience asked, contract share and explicitly remote share.
```

### Follow-ups

- Now run "Is demand rising or falling?" for the same role and market and show what drove the change.
- Compare this with the same role in two other cities using "Demand for one role, city by city".
- Which of the top in-house employers grew their postings most year on year?
- Turn this snapshot into a 120-word intake-meeting briefing for the hiring manager.
- Test whether our plan to hire this many here is realistic with "Can we hire this many here?".

### Tips

- Use the metro or country name Draup knows ("Bengaluru Area, India" rather than "Bangalore"); the prompt resolves it for you, but check the name it used.
- If most postings don't state a work type, read the contract share as a hint, not a fact; your agency or contingent spend data is often the better guide.
- For a thin market (a few hundred postings a year), a handful of employers can swing the numbers; look at the employer list before acting on growth.

## Who is hiring this role most

- **id:** `demand-top-hirers`
- **What you get:** A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- **Use it when:** Building a target-company list, sizing the competition for a role, or (for agencies) choosing which employers to approach; run it on the last 90 days vs the 90 before for a monthly sweep of new and ramping hirers. Use "Hiring demand snapshot for one role" for the wider picture, "Which industries hire for a skill" when you start from a skill, "What a company is hiring for now" when you start from one company, "How much hiring runs through agencies" for the agency share and the agencies behind it, and "Target companies to source from" for where the talent works now rather than who is posting; use "Rival hiring for my roles" to track named competitors across your roles.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); Market (e.g. Kraków); Windows (optional) (e.g. last 90 days vs the 90 before); My company (optional) (e.g. Northwind Health); Context (optional) (e.g. we lose data engineers to consultancies)

### Detailed prompt

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Market: [one city, metro or country, e.g. Kraków]
- Windows (optional): [default: 12 complete months vs the 12 before; or 90 days vs 90, for new and ramping hirers]
- My company (optional): [website or name, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we lose data engineers to consultancies"]

STEPS
1. Resolve [Role], [Market] (a metro such as "Krakow, Poland", or a full country name) and my company (by website; reject similar-sounding companies Draup suggests; a subsidiary or other organisation: retry once by name, show both, ask me). Name what you used; print both windows.
2. Current window, job portals excluded: the top 25 employers; the top 10 whose main industry is IT Services, Professional Services or Product Engineering Services; the top 15 excluding those industries. If job boards or staffing firms lead with huge counts, recheck names and rerun once.
3. Industry breakdown, both windows: sum every row (unassigned included) for total postings and growth.
4. The previous window's top 25: match across windows, merging name variants; an absent employer shows "below N" (the 25th employer's count).
5. Clean: merge duplicates (legal entities, named sites, spellings), drop job boards still listed, mark staffing firms (if unsure, "possible staffing"). Employers with no Draup record go on a separate "untagged, check" line, never ranked first in-house. Move employers with wrong-looking industry tags to the right list and say so.
6. Label each employer, first match wins (editable defaults): New = not in the previous top 25 and now at or above its 25th count; Ramping = up 50%+ with 20+ postings now (5+ in windows of 90 days or less); Slowing = down 30%+; Steady = the rest.

OUTPUT
- Bottom line: 2 sentences: who dominates, who is new or ramping, and what it means for me (rivals, or for agencies, client leads).
- Recommended next step: one action (who, by when) and the data point behind it.
- "Companies hiring for themselves": Rank | Employer | Postings (current window) | Share of all postings | Change and label. Top 10.
- "IT services, consulting and staffing": Employer | Type | Postings (current window) | Change and label. Top 8.
- "How concentrated": total postings in both windows and growth; top-5 and top-10 in-house share; supplier share; my company's rank (or "not in the top 25").
- Gaps: no hires, open headcount or pay in postings; check your offer-decline reasons.
- Detail: the cleaned top 25 with tags, labels and merges.

RULES
- A % change only at 20+ postings in the previous window (5+ for short windows; editable default), else both counts. If the top in-house employer has under 20 postings in a short window, call the sweep thin and offer 6 months vs 6.
- Postings are not openings: gaps under 10% between neighbours are a tie.
- Staffing firms post for unnamed clients: never name one as the real competitor behind a role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this window vs the previous one, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank the employers posting most for [Role] in [Market] (default: last 12 months vs prior 12): in-house vs IT-services and staffing firms, each with postings, share, change and a New/Ramping/Steady/Slowing label; show where [My company] ranks.
```

### Follow-ups

- Read the newest job description from the top 3 in-house employers with "What top employers' job ads ask for".
- Re-run with the last 90 days versus the 90 days before and list only the New and Ramping employers, in-house and staffing separately.
- Which of these employers also post most for this role in two other cities I'm considering?
- Show the same ranking for postings that ask for 0–2 years of experience only.
- Draft a one-paragraph note for my hiring manager on who we compete with for this role and why it matters.

### Tips

- Give your company's website rather than its name; it is the surest way to land on the right company record.
- In markets dominated by IT-services firms, the in-house list is often the more useful target list: those teams hire for themselves and tend to keep people longer.
- Keep the same windows when you re-run, so changes and labels stay comparable from month to month.
- Agencies: ramping in-house employers that also appear next to staffing firms are often warm client leads.

## Is demand rising or falling?

- **id:** `demand-trend`
- **What you get:** A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict.
- **Use it when:** Before committing headcount, changing a sourcing plan or briefing leaders on market momentum. Use "Demand for one role, city by city" to compare momentum across locations, "Compare demand across several roles" for up to 4 roles side by side, and "Hiring demand snapshot for one role" for the full picture in one go.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Role or skill (e.g. Cyber Security Analyst); Market (e.g. United Kingdom); Compare with (optional) (e.g. Cloud Security Engineer); Context (optional) (e.g. we plan to add 10 analysts to our security operations centre)

### Detailed prompt

```text
Act as my labour-market trend analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role or skill: [one role or skill, e.g. Cyber Security Analyst]
- Market: [one city, metro or country, e.g. United Kingdom]
- Compare with (optional): [a second role or skill, e.g. Cloud Security Engineer]
- Context (optional): [e.g. "adding 10 analysts to our security operations centre"]

STEPS
1. Resolve each role or skill to Draup's exact name (say whether it is a role or a skill) and [Market] to Draup's exact location (a metro, or a full country name such as "United States of America"). Say which names you used.
2. Pull monthly postings for the 24 most recent complete months and re-sort them by date before any maths.
3. Compute: last-12-month and previous-12-month totals; growth %; the latest 3 and latest 6 months vs the same months a year earlier; the busiest and quietest month in each year.
4. Drivers: pull the industry breakdown for each of the two 12-month windows with job portals excluded. Sum each window (unassigned row included) to cross-check step 3; flag a gap over 5% (editable default). Then find the industries with the biggest rise and fall.
5. If I gave a second role or skill, repeat steps 2–4 for it.
6. Verdict (editable defaults; check in this order, first match wins): No base = under 30 postings in the previous 12 months; Cooling = 12-month growth 0% or higher but the latest quarter down more than 10% on a year earlier; Recovering = 12-month growth below 0% but the latest quarter up more than 10%; Rising = 12-month growth above +5%; Falling = below −5%; otherwise Flat.

OUTPUT
- Bottom line: 2 sentences: the verdict with the 12-month growth figure, and what it means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Trend at a glance": Measure | Value | Window. Rows: postings (last 12 months); postings (previous 12); growth; latest 3 months vs a year earlier; latest 6 months vs a year earlier; busiest month; quietest month.
- "What moved it": Industry | Postings now | Postings a year ago | Change. Up to 3 risers and 3 fallers, only industries with at least 2% of postings and 30 postings in either window (editable default); if fewer than 3 grew, say so.
- If a second role or skill was given: add it as a column in both tables and compare the verdicts in one line.
- Gaps: postings are advertised demand, not hires; Draup doesn't show time-to-fill or applicant volumes; check your requisition ageing and offer-acceptance trend.
- Detail: the monthly series in date order (Month | Postings | Change vs same month last year).

RULES
- Never call a trend from one or two months; compare like-for-like months (seasonal dips recur).
- Under 300 postings in 12 months (editable default): call the verdict directional.
- Report the unassigned industry row in the cross-check but leave it out of the risers and fallers.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is demand for [Role or skill] in [Market] rising or falling? Monthly postings for 24 months, 12-month growth, latest quarter vs a year earlier, busiest and quietest months, the industries driving the change, and a verdict.
```

### Follow-ups

- Run the same trend for this role in three other cities with "Demand for one role, city by city".
- Which employers cut postings most between the two years, and which grew?
- Show the trend for postings asking 0–2 years only: is entry-level demand moving differently?
- Write a 100-word update for my leadership team on what this trend means for our hiring timeline.
- Set this up as a monthly check with "What changed this month for my role".

### Tips

- Compare like-for-like months (this October vs last October); December is quiet almost everywhere.
- A Cooling or Recovering verdict is often the most useful signal: the annual total hides a turn that is already under way.
- If one industry explains most of the change, check whether a handful of its employers drove it before you treat it as a market-wide shift.

## Demand for one role, city by city

- **id:** `demand-by-city`
- **What you get:** A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers.
- **Use it when:** Shortlisting locations, deciding where to open or slow requisitions, spotting where competition for a role is turning, or choosing where an agency team should recruit. Use "Demand across one state or province" to sweep every major metro in one state, "Is demand rising or falling?" for one place in depth, "Who is hiring this role most" for the full employer list in one city, and "Compare demand across several roles" to compare roles in one place, and "Demand grid for my roles and cities" for several roles across several cities.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Engineer); Cities (e.g. Warsaw, Kraków, Wrocław (or a country, e.g. Poland)); Context (optional) (e.g. we are choosing a second delivery site in Poland)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Cities: [up to 5, e.g. Warsaw, Kraków, Wrocław; or a country, e.g. Poland, and use Draup's suggestions]
- Context (optional): [e.g. "we are choosing a second delivery site in Poland"]

STEPS
1. Resolve [Role] and each city to Draup's exact names (metros such as "Krakow, Poland"; bare city names return nothing). Given only a country, take the 5 metros with the largest talent pools for the role and say they were picked by pool size, not demand. Say which names you used.
2. Per city: monthly postings for the 24 most recent complete months (no partial month), re-sorted by date. Compute last-12 and previous-12 postings, growth %, and momentum: the last 6 months vs the same 6 a year earlier.
3. Per city: the top 15 employers, last 12 months, job portals excluded. Merge named sites and subsidiaries, drop job boards still listed, tag in-house, IT services or consulting, or staffing, and keep the cleaned top 5; employers within 10% of each other tie. Flag an employer far above its neighbours as possible repeated or contract postings.
4. Status, first match wins (editable defaults): Too few to rate = under 100 postings in either 12-month window (counts only); Turning = growth and momentum have opposite signs and differ by 10+ points; Heating = growth +10% or more; Cooling = −10% or worse; Flat = the rest. If every city shares one status, say the shift is market-wide.
5. Who drove it: for the 2 cities with the largest absolute change, pull the previous 12 months' top 15, match to step 3 (merging name variants across years) and name who added or cut most. One employer behind more than half a city's change: call the shift concentrated.

OUTPUT
- Bottom line: 2 sentences: where demand is largest, where it is heating or cooling, and what that means for where I recruit or locate.
- Recommended next step: one action (who, by when) and the data point behind it.
- "Cities compared": City | Postings, last 12 months (share of my cities' total) | Growth vs prior 12 | Last 6 months vs a year earlier | Status. Sorted by postings.
- "Who posts and who drove it": City | Top 3 employers (postings, last 12 months) | Biggest mover (2 biggest-change cities) | IT-services or staffing share of the cleaned top 5.
- Gaps: postings show competition for talent, not the talent there; pair with pool size, hiring difficulty and pay. City totals include job boards while company tables don't: never add company rows up to a city total. Draup's metros may not match your commuting zone.
- Detail: the monthly series (month × city), in date order, ready for a chart.

RULES
- No prior-year postings: growth "unknown" and no Heating, Cooling or Turning.
- Never put a metro and a country in the same comparison table.
- The first pass covers 5 cities (14–16 lookups); offer to run more.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare demand for [Role] across [Cities] (up to 5): postings last 12 months, growth vs prior 12, last 6 months vs a year earlier, a Heating/Cooling/Turning/Flat status, top 3 employers per city and who drove the change.
```

### Follow-ups

- For the top two cities, run "Who is hiring this role most" and compare the in-house employers.
- Add talent pool size, hiring difficulty and median base pay for the same cities so I can weigh demand against supply.
- For the fastest-heating city, show the skills employers now ask for most vs a year ago.
- Run the same cities for a related role: is the slowdown role-specific or city-wide?
- Summarise this as a one-slide location shortlist with a recommendation.

### Tips

- Start from a country if you don't have a shortlist yet; the prompt picks candidate metros from where the talent already is.
- High demand is a double-edged signal: more employers hiring means a proven talent market, but also more competition for every candidate.
- Momentum (the last 6 months) often catches a turn earlier than the 12-month change; use full months, as the current month is partial.
- Big swings often come from one or two IT-services firms or a single large employer; the mover column shows whether the shift is broad-based.

## Demand across one state or province

- **id:** `demand-state-sweep`
- **What you get:** Postings for one role across the main metros of one state or province, this year vs last, ranked, with the share of demand outside those metros and the top employers in the busiest and fastest-growing metro.
- **Use it when:** Planning recruiting for regional or rural sites, deciding where in a state to add recruiters, or spotting metros where demand is growing ahead of the state. Use "Demand for one role, city by city" when you already have a shortlist of cities (in any country) and want momentum and the employers behind each change.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Respiratory Therapist); State or province (e.g. Texas); Metros (optional) (e.g. El Paso, McAllen, Lubbock); Context (optional) (e.g. we run three rural hospitals in West Texas)

### Detailed prompt

```text
Act as my regional recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Respiratory Therapist]
- State or province: [e.g. Texas, or Ontario]
- Metros (optional): [up to 5, e.g. El Paso, McAllen, Lubbock]
- Context (optional): [e.g. "we run three rural hospitals in West Texas"]

STEPS
1. Resolve [Role] to Draup's exact role name and the state to Draup's state-level location (state plus country, e.g. "Texas, United States", "Ontario, Canada"; if the lookup gives only the country, use this form). If I named no metros, start from the state's 5 most populous metros and say they were chosen by population, not Draup data. Resolve each metro and check it sits in the state: a near-miss can land in another state or country, so drop it, say so and retry once with a fuller name. First pass: 5 metros (about 10 lookups); offer the next 5.
2. State: monthly postings for the role over the 24 most recent complete months, re-sorted by date; last 12, previous 12, growth %.
3. Each metro: the same monthly pull; last 12, previous 12, growth %, latest 3 months vs a year earlier, and share of the state's last-12-month postings.
4. Rest of state = state total minus the metros' sum, per window, with growth. If the metros add up to more than the state, say boundaries overlap and show no rest-of-state figure.
5. For the busiest metro and the fastest-growing metro with 100+ postings (if the same, the next busiest): top 15 employers, last 12 months, job portals excluded. Drop boards and non-company entries, merge named sites and subsidiaries of one group, mark staffing and travel firms, flag employers based in another region, keep the top 5.
6. Label each area (editable defaults; first match wins): Thin = under 100 postings in the last 12 months (growth directional); No base = no prior-year postings (growth "unknown"); Growing = +10% or more; Shrinking = −10% or worse; else Flat. Add "ahead" or "behind" when growth differs from the state's by 5+ points.

OUTPUT
- Bottom line: 2 sentences: where demand sits in the state, where it is moving, and what that means for where we recruit.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Across [State]": Area | Postings (last 12 months) | Share of state | Growth vs prior 12 | Label. Metros by postings, then Rest of state, then State total.
- "Who posts most": Metro | Top 3 employers (postings) | Staffing share of the cleaned top 5.
- Gaps: postings show competition, not where talent lives; pair with pool size and pay. Metro boundaries may not match your catchment, and postings with no city count only in the state total.
- Detail: quarterly postings per area over the 24 months, in date order.

RULES
- Never rank a Thin or No base area above others on growth.
- Never mix a state with metros outside it, or areas from different countries, in one table.
- Area totals include staffing reposts; only the employer lists exclude job boards.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Postings for [Role] across up to 5 metros in [State or province], last 12 months vs prior 12: each metro's share and growth, the rest of the state, and top employers in the busiest and fastest-growing metro.
```

### Follow-ups

- Run the next 5 metros in the state and update the table.
- Add talent pool size and median base pay for the same metros so I can weigh demand against supply.
- For the rest of the state, which employers post most for this role outside the big metros?
- Summarise this as a one-slide regional recruiting plan with a recommendation.

### Tips

- A large rest-of-state share often means rural and small-town employers compete for the same people; worth its own sourcing plan.
- Name the smaller metros near your sites in the inputs; the default list starts from the biggest metros.
- A metro growing well ahead of the state is often where a new competitor or a large site opening is pulling demand.

## Compare demand across several roles

- **id:** `demand-compare-roles`
- **What you get:** Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team.
- **Use it when:** Planning a multi-role hiring plan or a new team (for example SRE, DevOps and cloud engineers) and you need to know which roles are heating up and who competes for all of them. Use "Demand by specialty within a role" when the specialties sit inside one Draup role (e.g. ICU vs emergency nurses), "Is demand rising or falling?" for one role in depth with the industries behind the change, and "Demand for one role, city by city" to compare places instead of roles, and "Demand grid for my roles and cities" for several roles across several cities.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Site Reliability Engineer, DevOps Engineer, Cloud Engineer, Platform Engineer); Market (e.g. London); Context (optional) (e.g. we are building a 20-person platform team in London in 2027)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 related roles, e.g. Site Reliability Engineer, DevOps Engineer, Cloud Engineer, Platform Engineer]
- Market: [one city, metro or country, e.g. London]
- Context (optional): [e.g. "building a 20-person platform team in London in 2027"]

STEPS
1. Resolve each role and [Market] to Draup's exact names (a metro such as "Greater London, United Kingdom", or a full country name), using the nearest role where a title isn't a Draup role (e.g. platform engineer → "Software Platform Engineer"); say which you used. First pass: 4 roles (about 14 lookups with name checks); offer to continue.
2. Per role: monthly postings for the 24 most recent complete months, re-sorted by date; compute last 12 vs previous 12 months (growth %) and the latest 3 months vs the same 3 a year earlier.
3. Per role: the top 20 employers, last 12 months, job portals excluded. Drop job boards still listed, merge name variants and named sites of one employer, tag each as in-house, IT services or consulting, or staffing (check untagged names, flagging any far above their neighbours as possible variants). Keep the top in-house employer and the staffing share of cleaned postings.
4. Experience (up to 3 roles; with 4, only if I ask): per role, Draup's median minimum years and the share open to 0–2 years, last 12 months, ignoring values above 20.
5. Team-level competitors: employers in 2 or more roles' cleaned lists, with postings for each.
6. Verdict per role (editable defaults; first match wins): No base = under 30 postings in the previous 12 months; Cooling = growth 0%+ but latest quarter down over 10% on a year earlier; Recovering = growth below 0% but latest quarter up over 10%; Rising = above +5%; Falling = below −5%; otherwise Flat.

OUTPUT
- Bottom line: 2 sentences: which roles are heating up or cooling, which face most competition, and the order to open them in.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Roles compared": Role (Draup name) | Postings (last 12 months) | Growth vs prior 12 | Latest quarter vs a year earlier | Verdict. Sorted by postings.
- "Who you compete with": Role | Top in-house employer (postings) | Staffing share | Median years asked (share open to 0–2), or "not pulled".
- "Hiring across your roles": up to 5 step-5 employers and the roles they post for.
- Gaps: postings are advertised demand, not hires, and include staffing reposts; no time-to-fill or pay in postings. Check pool size, pay and your requisitions before setting targets.
- Detail: quarterly postings per role; cleaned employer lists.

RULES
- Under 300 postings in 12 months (editable default): thin, verdict directional, never ranked first.
- Missing measure (no prior-year base, experience data or in-house employer): "unknown"; never drop the role or rank it first on a gap.
- Employers within 10% of each other are a tie: name both. Never sum roles into one total.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare demand for up to 4 roles ([Roles]) in [Market]: postings last 12 months, growth vs prior 12, latest quarter vs a year earlier, verdict, median years asked, top in-house employer, and employers hiring across several roles.
```

### Follow-ups

- Run "Is demand rising or falling?" for the role with the sharpest change and show which industries drove it.
- Add the median years asked and the share open to 0–2 years for every role.
- For our hardest role, run "Who is hiring this role most" and compare the team-level competitors' volumes.
- Turn this into a 120-word note for our hiring plan on which roles to open first and why.

### Tips

- Pick roles that draw on the same people (for example SRE, DevOps and cloud engineers); the shared employers then show who you really compete with for the team.
- If a role you need isn't a Draup role, check the nearest role it used before reading the numbers; a broader or narrower role can change volumes a lot.
- In many cities the top posters for engineering roles are staffing firms; a high staffing share often means employers are struggling to fill the role directly.

## Demand by specialty within a role

- **id:** `demand-specialties`
- **What you get:** For one role in one market: postings grouped into up to 5 specialties, units or practice areas from posted titles (e.g. ICU, emergency and operating room for nurses; audit, tax and cost for accountants), this year vs last, with the top employers in the largest and fastest-growing specialty.
- **Use it when:** Planning requisitions or sourcing by unit, setting or practice area, or explaining why one specialty is harder to fill. Use "Job titles employers use for a role" for title wording and levels, and "Compare demand across several roles" when the specialties are separate Draup roles.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Registered Nurse); Market (e.g. San Antonio); Specialties (optional) (e.g. ICU, emergency, operating room, home health); Context (optional) (e.g. we open 20 ICU beds next spring)

### Detailed prompt

```text
Act as my recruiting-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role with specialties, e.g. Registered Nurse]
- Market: [one metro or country, e.g. San Antonio]
- Specialties (optional): [up to 5, e.g. ICU, emergency, operating room, home health]
- Context (optional): [e.g. "we open 20 ICU beds next spring"]

STEPS
1. Resolve [Role] and [Market] to Draup's exact names (a metro such as "San Antonio, Texas Area, United States", or a full country name); if the title isn't a Draup role, use the nearest role. Say which you used.
2. Pull the top 50 posted titles for the role in the market (latest 12 months, job portals excluded). With no specialties given, pick the 5 named most in titles (unit, setting or practice area) and say which. Leave out titles of another occupation (e.g. nurse practitioner within a nurse role) and say how many postings that is.
3. Give each specialty 2–4 title search terms (e.g. ICU: "icu", "intensive care", "critical care"): whole words or phrases, never short abbreviations that match inside other words (use "operating room", not "or").
4. Monthly postings for the 24 most recent complete months, re-sorted by date: once for the role, then once per specialty (titles matching any of its terms). Compute last 12, previous 12 and growth % for each.
5. Coverage: each specialty's share of the role's last-12-month postings, plus the share naming none (generic titles). If shares add up to over 100%, say titles match two specialties.
6. For the largest and the fastest-growing specialty with 100+ postings: top 10 employers, latest 12 months, job portals excluded, titles limited to its terms. Merge named sites and subsidiaries of one group, mark staffing and travel firms, flag employers based mainly in another metro and gig platforms far above their neighbours.
7. Label each specialty (editable defaults; first match wins): Thin = under 50 postings in the last 12 months; No base = no prior-year postings (growth "unknown"); Growing = +10% or more; Shrinking = −10% or worse; else Flat. Add "ahead" or "behind" when growth differs from the role's by 5+ points.

OUTPUT
- Bottom line: 2 sentences: which specialties drive demand and which are moving, and what that means for our requisitions.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Specialty demand": Specialty | Postings (last 12 months) | Share of role | Growth vs prior 12 | Label. By postings, then "No specialty in title", then the role total.
- "Who hires each": Specialty | Top 3 employers (postings) | Staffing share of the top 10.
- Gaps: counts specialties named in titles only, so shares are floors; totals include job-board reposts; no unit-level pay, shift or vacancy data. Compare with your requisitions by unit.
- Detail: search terms, off-role titles left out, employers 4–10.

RULES
- Never rank a Thin or No base specialty first on growth.
- Never show specialty shares without the "No specialty in title" row.
- Employers within 10% of each other are a tie: name both.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings with ICU in the title, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Group [Role] postings in [Market] into up to 5 specialties from job titles (e.g. ICU, emergency, home health), last 12 months vs prior 12: postings, share, growth, and top employers in the largest and fastest-growing.
```

### Follow-ups

- Run the same specialties in a second market and tell me where the fastest-growing one is easiest to staff.
- For the fastest-growing specialty, which certifications do its postings ask for most?
- Add the next 5 specialties from the title list and update the table.
- Build a sourcing plan by specialty: which employers to target for each, using only these figures.

### Tips

- Many postings use a generic title; the specialty shares are floors, so compare specialties with each other rather than reading them as the whole market.
- Specialties that grow while the role overall falls are often where your hardest requisitions will be next year.
- Settings (home health, hospice, outpatient) can matter as much as units for candidates choosing between offers.

## Skills employers ask for in postings

- **id:** `demand-top-skills`
- **What you get:** The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- **Use it when:** Writing a job ad or intake brief, testing a hiring manager's wish-list against the market, or planning training. Use "Software and tools named in postings" for products and platforms, "Most requested certifications for a role" for credentials, and "Rising and fading skills for a role" for skills gaining or losing ground.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, L&D & Skills
- **Time:** 4–6 min
- **Inputs:** Role (e.g. DevOps Engineer); Market (e.g. United States of America); Hiring manager's list (optional) (e.g. Kubernetes, Terraform, Datadog, Go); Compare levels (optional) (e.g. yes (0–2 years vs 5+ years)); Context (optional) (e.g. rewriting our platform-engineering job ad)

### Detailed prompt

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. DevOps Engineer]
- Market: [one city, metro or country, e.g. United States of America]
- Hiring manager's list (optional): [up to 5 skills, e.g. Kubernetes, Terraform, Datadog, Go]
- Compare levels (optional): [yes or no; default yes: postings asking 0–2 years vs 5+ years]
- Context (optional): [e.g. "rewriting our platform-engineering job ad"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro or a full country name). Resolve each wish-list skill to Draup's exact skill name, looking up only those not already in the step-2 list (e.g. a monitoring tool may be filed as "Datadog Software"). Say which names you used.
2. Pull the top 25 skills in postings for [Role] in [Market] (last 12 months, job portals excluded) and the industry breakdown for the same filters. Sum every industry row, unassigned included, for total postings; show each skill as a share of it.
3. Pull the top 10 soft skills. Drop items that look like extraction artefacts (e.g. language-proficiency or improvisation labels) and say which you dropped.
4. If Compare levels is yes: repeat step 2 for postings requiring 0–2 years and 5 or more years (top 15 skills and the industry total per band); give each skill's share within its band.
5. For each wish-list skill not in the top 25, count postings for [Role] in [Market] that ask for it and divide by the step-2 total. First pass: up to 3 such skills (about 12 lookups in all); offer to check the rest.
6. Tier every skill by share of postings (editable defaults): must-have 50%+; common 25–49%; differentiator 10–24%; rare under 10%.

OUTPUT
- Bottom line: 2 sentences: what the market treats as non-negotiable for this role and what that means for my job ad or intake.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it, e.g. dropping a rare ask that shrinks the pool.
- "Skills by tier": Skill | Share of postings | Tier | 0–2 yrs share | 5+ yrs share. Top 10, sorted by share.
- "Hiring manager's list vs the market": Skill | Share of postings | Tier | Verdict (keep as must-have, move to nice-to-have, or rare: expect a smaller pool).
- "Soft skills": the top 5 after cleaning, on one line.
- Gaps: what Draup doesn't show (how strictly employers screen on each skill, pay premiums for skills) and what to check internally (which skills your successful hires actually had).
- Detail: the full top 25 with Draup's exact skill names, posting counts and tiers.

RULES
- A posting counts once for each skill it names, so shares don't add up to 100%.
- Show short plain names in tables (e.g. "Bash") and Draup's exact names in Detail; mark broad labels (e.g. "Scripting", "DevOps Principles") as generic.
- Compare levels only when a band has at least 200 postings (editable default); level shares cover only postings that state an experience requirement.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators before counting.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Top 25 skills in [Role] postings in [Market], last 12 months, as a share of postings and tiered must-have, common or differentiator; compare 0–2 vs 5+ year postings; check [Hiring manager's list] against the market.
```

### Follow-ups

- Turn the must-have and common tiers into a requirements section for a job ad, with nice-to-haves separated. Check your Draup licence before publishing Draup data externally.
- Which skills are much more common in senior postings than junior ones? Suggest what a junior hire would need to learn in the first six months.
- Now run "Software and tools named in postings" for the same role and market.
- Compare these skill shares with the same role in a second market.
- Which of these skills are gaining or losing ground? Run "Rising and fading skills for a role" for the same role and market.

### Tips

- Bring the hiring manager's actual wish-list: the most useful line is often a "rare" skill that quietly shrinks your pool.
- Generic labels ("Scripting", "Problem Solving") are real asks but poor screening criteria; focus the job ad on the named skills.
- Level comparisons work best in big markets; in a thin market the junior band may be too small to read.

## Which industries hire for a skill

- **id:** `demand-industries`
- **What you get:** Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.
- **Use it when:** Finding new talent pools and target employers outside your own industry, or showing leaders which sectors compete for a skill. Use "Who is hiring this role most" for a ranked employer list for one role, and "AI hiring in my industry or company" for AI skills specifically.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Skill (or role) (e.g. Kubernetes); Market (e.g. India); Context (optional) (e.g. we want to recruit Kubernetes talent from outside IT services)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skill (or role): [e.g. Kubernetes; a role such as Cloud Engineer also works]
- Market: [one city, metro or country, e.g. India]
- Context (optional): [e.g. "we want to recruit Kubernetes talent from outside IT services"]

STEPS
1. Resolve [Skill] to Draup's exact skill name (or, if it is a role, Draup's exact role name, and filter by role instead) and [Market] to Draup's exact location (a metro, or a full country name). Say which names you used.
2. Pull the industry breakdown of postings for the 12 most recent complete months and for the 12 months before, job portals excluded. Sum every row, unassigned included, for each window's total. Give each industry's share of the latest total and its change on the year.
3. Pull the departments (business functions) behind those postings for the latest 12 months. Shares are of postings tagged with a department; say what share of all postings carries one.
4. Pick up to 3 industries to look inside (editable default): the largest industry other than IT Services, Professional Services and Product Engineering Services; the fastest-growing industry holding at least 1% of postings now (if none grew, the one that fell least, and say so); and one more of either kind. For each, pull the top 15 employers (latest 12 months, job portals excluded, limited to that industry). Merge duplicates, flag staffing firms and any employer that looks mis-filed in that industry, and keep the top 5.
5. Sense check: a skill name can match another meaning (e.g. a product name that is also an everyday phrase). If the departments or employers don't fit the skill, say so and rerun with the closest role instead.

OUTPUT
- Bottom line: 2 sentences: which industries drive demand for this skill and which are growing, and what that means for where I recruit.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Industries": Industry | Postings (last 12 months) | Share | Change vs prior 12 months. Top 10 by postings, with IT Services, Professional Services and Product Engineering Services marked "supplier"; give the unassigned share in a note under the table.
- "Departments asking for it": Department | Postings (last 12 months) | Share. Top 6.
- "Employers to look at": one line per chosen industry with its top 3 employers (postings, last 12 months).
- Gaps: industry is the employer's main industry, not the team's (a bank's in-house technology team counts as banking); Draup doesn't show hires or pay in postings.
- Detail: the full industry table for both windows.

RULES
- Show change only for industries with at least 100 postings in the earlier window (editable default); smaller ones get "small base".
- Call out the unassigned share if it is above 20% (editable default): industry figures then describe only part of the market.
- Supplier industries (IT services and consulting) deploy talent to clients; keep them separate when recommending employers to recruit from.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every skill, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which industries post most for [Skill (or role)] in [Market]? Postings by industry, last 12 months vs prior 12, with share and change; the departments asking for it; top employers in the 3 industries that matter most.
```

### Follow-ups

- For the fastest-growing industry, run "Who is hiring this role most" for the closest role to this skill.
- Which departments outside IT ask for this skill most, and what job titles do they use?
- Repeat this for the same skill in a second country and compare the industry mix.
- Write a short pitch for a hiring manager on why we should recruit this skill from these industries.

### Tips

- Industries just behind the leaders, growing fast, are often the best hunting grounds: the talent is there and fewer recruiters are looking.
- If the top employers or departments look odd for the skill, the name may match a different meaning; rerun with a role, which is narrower.
- A large unassigned share is normal; read the industry split as the known part of the market, not all of it.

## Contract, part-time and remote mix

- **id:** `demand-work-mix`
- **What you get:** How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles.
- **Use it when:** Deciding whether to offer contract, part-time or remote roles, pitching contingent or flexible staffing (agencies), or explaining why candidates expect flexibility. Use "How much hiring runs through agencies" for the agency share of postings, "Shift and sign-on terms in job ads" for schedules and hiring incentives, "How much experience postings ask for" for the experience bar, and "Hiring demand snapshot for one role" for the overall picture; use "Remote employers competing for a role" for who posts remote roles nationally.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Accountant); Markets (e.g. London, Manchester, Dublin); Context (optional) (e.g. we are deciding whether to use interim accountants for year-end)

### Detailed prompt

```text
Act as my workforce-mix analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Accountant]
- Markets: [up to 3 cities, metros or countries, e.g. London, Manchester, Dublin]
- Context (optional): [e.g. "we are deciding whether to use interim accountants for year-end"]

STEPS
1. Resolve [Role] to Draup's exact role name and each market to Draup's exact location: a metro (e.g. "Greater London, United Kingdom", "Dublin, Ireland") or a full country name (e.g. "United States of America"; a short form such as "United States" can return nothing). Say which names you used.
2. For each market, pull the work-type split for the 12 most recent complete months and for the 12 months before. Compute each type's share of postings that state a type, and the share of all postings that state none.
3. For each market, pull the location-type split for the latest 12 months and report only the explicitly remote share of all postings, as "at least X%". Ignore hybrid and on-site figures: they are barely captured.
4. For the market with the highest contract-plus-temporary share, pull the top 15 employers posting contract or temporary roles (latest 12 months, job portals excluded). Drop job boards and non-company entries (e.g. email addresses) still listed, merge name variants and named sites, and split staffing and recruitment firms from employers posting directly.
5. Only if I ask (it adds a lookup): the top 5 employers posting explicitly remote roles in that market.

OUTPUT
- Bottom line: 2 sentences: how much of this market hires on contract, part-time or remote terms and what that means for my offer or pitch.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Work-type mix": Market | Contract + temporary (change in points vs prior year) | Part-time | Full-time | Share stating a type. One row per market, latest 12 months.
- "Remote": one line per market: at least X% of postings explicitly remote, latest 12 months.
- "Who posts contract roles" (one market): Employer | Contract + temporary postings (last 12 months) | Type (staffing or direct). Top 8.
- Gaps: no contract day rates, conversion to permanent or hybrid policies; check your contingent spend and agency data.
- Detail: the full split for each market and window (Type | Postings | Share of stated).

RULES
- If fewer than 40% of a market's postings state a work type (editable default), call its mix directional.
- Report change in percentage points, only when both windows have at least 200 postings stating a type (editable default); flag it if the share stating a type moved more than 10 points.
- If no employer has 20+ contract or temporary postings (editable default), say posting is fragmented and summarise by type instead of ranking.
- Keep interns out of the contract figure; report them in Detail.
- Never write "X% are remote" or quote a hybrid share: only "at least X% explicitly remote".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings stating a type, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Treat remote and hybrid shares as "at least X% explicitly remote"; don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Work-type mix for [Role] in [Markets] (up to 3): full-time, contract, temporary, part-time and intern shares, last 12 months vs prior 12; share explicitly remote; and the top contract posters with staffing firms flagged.
```

### Follow-ups

- Which employers posting directly (not staffing firms) use contract roles most for this role?
- Run the same mix for a related role and tell me whether contract hiring is specific to this role or the whole function.
- Draft a short business case for using contractors for this role, using only these figures.
- Agencies: list the staffing firms posting most contract roles here as a competitor list, with their volumes.

### Tips

- Many postings never state a work type; the mix describes the postings that do, so read it as a strong hint rather than a census.
- A rising contract share often shows up a quarter or two before permanent hiring picks up again: worth watching if you plan headcount.
- Remote is under-reported in postings; "at least X%" is a floor, and the real share of roles open to remote work is usually higher.

## How much hiring runs through agencies

- **id:** `demand-agency-share`
- **What you get:** The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients.
- **Use it when:** Contingent-spend or supplier reviews, deciding whether to go direct for a role, or (for agencies) sizing rival desks and how agency-dependent a market is. Use "Which roles should our desk specialise in?" to choose a niche, "Who is hiring this role most" for employers hiring directly, and "Contract, part-time and remote mix" for work types.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Registered Nurse, Licensed Practical Nurse, Respiratory Therapist); Markets (e.g. Houston); Our firm or our agencies (optional) (e.g. Tailspin Talent Partners); Rival detail (optional) (e.g. yes); Context (optional) (e.g. finance wants a market view of our agency spend)

### Detailed prompt

```text
Act as my contingent-workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4, e.g. Registered Nurse, Licensed Practical Nurse, Respiratory Therapist]
- Markets: [one, or up to 4 for one role, e.g. Houston]
- Our firm or our agencies (optional): [e.g. Tailspin Talent Partners]
- Rival detail (optional): [yes/no; default no]
- Context (optional): [e.g. "finance wants a market view"]

STEPS
1. Resolve each role and market (a metro such as "Houston, Texas Area, United States", or a full country name). First pass: 4 role-market pairs (13–15 lookups). Print both windows: 12 complete months and the 12 before.
2. Per pair, latest window, job portals excluded: total = the industry breakdown summed (unassigned included); agency = the same pull limited to Draup's "Recruitment & Staffing Services" sub-industry. Tagged share = agency ÷ total.
3. Earlier window: both pulls once for all pairs (overall trend).
4. The top 15 firms in that sub-industry, latest window, all pairs together. Merge group brands; list marketplaces and matching apps separately with the share points they add.
5. Untagged check, largest pair: top 20 employers outside that sub-industry; names reading like staffing, travel or recruitment agencies are "possible agency" (second share, largest pair only; other pairs "not checked").
6. Verdict per pair, first match wins (editable defaults): Not rated = under 100 postings in the latest window; Agency-heavy = tagged share 20%+; Mixed = 8–19.9%; Mostly direct = under 8%.
7. Our firm or agencies: rank and postings from step 4; any not listed: count their postings by name (one lookup for all).
8. Rival detail only (4–7 more lookups): the step 4 list for the earlier window, with each firm's change; for the top 3 agencies (found by name), Draup's active clients, engagements and top 3 clients; flag clients that are its parent, sister, another staffing firm or a name-alike; no records: next agency.

OUTPUT
- Bottom line: 2 sentences: how much hiring runs through agencies, which way it is moving, and what it means for us.
- Recommended next step: one action, owner and date, and the share behind it.
- "Agency share": Pair | Postings (latest 12 months) | Tagged share | With possible agencies | Verdict; then an "All pairs" row: earlier-window share and change in points.
- "Agencies behind it": Firm | Postings (latest 12 months) | Agency or marketplace | Change and key clients (Rival detail). Top 10.
- Gaps: postings, not placements, spend or bill rates; managed-service hiring may not show. Check vendor invoices.
- Detail: firms 11–15, possible agencies, window totals.

RULES
- The tagged share is the headline; "with possible agencies" is an upper bound, never shown alone.
- Change in points only when both windows have 100+ postings; flag 5+ point moves. A firm's change only at 20+ postings in either window.
- Never guess a posting's client; key clients are the agency's vendor work overall.
- Use the "All pairs" row, never summed pair shares.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "agency share of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Agency share of postings for [Roles] in [Markets] (up to 4 pairs), last 12 months vs prior 12: tagged and upper-bound shares, a verdict per pair, the top agencies and, optionally, their trend and key clients.
```

### Follow-ups

- Show the same agency share for postings asking 0–2 years of experience: are agencies filling the junior end or the senior end?
- For the most agency-heavy pair, which in-house employers hire mostly direct, and how many postings do they run?
- Re-run with Rival detail on, for the single most agency-heavy pair only.
- Draft a one-page note for finance on our agency dependence versus the market, using only these figures.
- Agencies: turn the most agency-heavy pairs into a list of markets where clients rely on staffing firms.

### Tips

- Agency share often falls fastest when the market cools; a falling share can mean employers can fill directly again.
- Untagged posters with staffing, travel or consulting in their name are worth a quick look; some large staffing firms aren't tagged as staffing, and the upper-bound share shows how much they could matter.
- Read a high agency share next to hiring difficulty: hard-to-fill roles often need agencies even in a quiet market.
- Agencies: a falling count for a big rival can signal a lost client or a desk cut back; check its key clients before assuming the market shrank.

## Which roles should our desk specialise in?

- **id:** `demand-desk-niche`
- **What you get:** An Enter / Defend / Avoid call for up to 4 candidate roles in one market, scored on posting volume and growth, how much of the market already runs through agencies, hiring difficulty (fee potential) and median base pay (fee size), with the rival agencies already working each Enter role.
- **Use it when:** Choosing a niche for a new desk, deciding where to add recruiters, or checking whether a desk you run is still worth defending. Use "Most in-demand roles in a market" when you don't have candidate roles yet, "How much hiring runs through agencies" for agency share and rival agencies in depth, and "Who is hiring this role most" to turn the winning role into a client list.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Candidate roles (e.g. Business Analyst, Data Engineer, Financial Analyst, Cyber Security Analyst); Market (e.g. Charlotte); Roles we place now (optional) (e.g. Business Analyst); Our fee (optional) (e.g. 20% of first-year base); Context (optional) (e.g. Tailspin Talent Partners has two recruiters free for a new desk next quarter)

### Detailed prompt

```text
Act as my staffing-market strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Candidate roles: [up to 4, e.g. Business Analyst, Data Engineer, Cyber Security Analyst]
- Market: [one metro or country, e.g. Charlotte]
- Roles we place now (optional): [e.g. Business Analyst]
- Our fee (optional): [e.g. 20% of first-year base]
- Context (optional): [e.g. "two free recruiters"]

STEPS
1. Resolve the roles and market (a metro or a country). First pass: 4 roles. Windows: 12 complete months vs the 12 before.
2. Per role: monthly postings for those 24 months, re-sorted by date (both 12-month totals, growth %), and latest-window postings from Draup's "Recruitment & Staffing Services" sub-industry ÷ the latest-12 total = agency share. For healthcare roles, also check the top 25 posters: travel-nurse firms and job marketplaces may be tagged as software or left untagged; add clearly agency names to the agency count and say so.
3. One lookup each, all roles: hiring difficulty (band, top two drivers) and pay (median base, 10th–90th percentile, confidence, salary count). Fee = fee % × median base (estimate).
4. Score each measure +1 / 0 / −1 (editable defaults): Volume 1.25× the roles' average or more / under half; Growth +5% or more / −5% or worse; Agency share 15%+ / under 5%; Difficulty 0.5+ above / below average; Fee size: median base 10%+ above / below average. Missing = 0, shown "unknown"; 2+ unknowns rule out Enter.
5. Crowding (the 2 top-scoring Enter roles new to us): top 10 staffing firms, latest window, group brands merged, marketplaces dropped; crowded = top 3 hold 50%+ (editable default).
6. Verdict, first match wins: Not rated = under 150 latest-window postings (editable default); Avoid = score −1 or lower, or agency share under 5%; Enter = score +2 or higher, unless crowded and new to us (one we place now: "Defend and grow"); Defend = the rest (hold if ours; enter only on client request). Ties: growth, then fee. No Enter: name the top scorer as runner-up.

OUTPUT
- Bottom line: 2 sentences: the role to build the desk around, and which to avoid.
- Recommended next step: one action (owner, date) and the figure behind it.
- "Desk scorecard": Role | Postings, latest 12 months (growth) | Agency share | Difficulty (0–10, band); median base (fee) | Verdict. Sort: verdict, then score.
- "Why": the deciding measure per role; flag any Enter with falling postings.
- "Rival agencies" (Enter roles): Firm | Postings, latest 12 months | Share of agency postings. Top 5.
- Gaps: postings, not placements, fees or bill rates. Check placement history and margins.
- Detail: score grid, window totals, pay ranges, salary counts.

RULES
- Agency share is a market signal, never a revenue forecast.
- Difficulty within 0.3 points: a tie.
- Pay on under 30 salaries, Low confidence, or 10th percentile = 90th: indicative only; Fee size "unknown".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards, merge duplicate company names, and compute growth from two explicit 12-month windows.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base pay in local currency with its USD equivalent (Draup's exchange rate), 10th–90th percentile range and confidence level. Base pay only: not bonus, equity or total compensation.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Score [Candidate roles] (up to 4) in [Market] on postings and growth, agency share, hiring difficulty and median base pay, then call each Enter, Defend or Avoid, naming the rival agencies in each Enter role.
```

### Follow-ups

- For the Enter role, run "Who is hiring this role most" and list the in-house employers that also appear next to staffing firms.
- Score three more candidate roles in the same market and merge them into one scorecard.
- Run the same four roles in a second market: is the best niche the same in both?
- Show the agency share for the Enter role for postings asking 0–2 years versus 5+ years: which end do agencies fill?
- Draft a one-page desk proposal for our leadership using only these figures. Check your Draup licence before publishing Draup data externally.

### Tips

- A role with high difficulty but almost no agency share often means employers have stopped paying fees for it, not that the market is open.
- A Defend call on a role you already place is often worth more than an Enter on a crowded one: you already have the candidates and the clients.
- Re-run the scorecard each quarter with the same roles and windows; a role sliding from Enter to Defend is an early sign to rebalance recruiters.
- For contract desks, leave the fee blank and read Fee size as a rough guide to bill-rate headroom.

## Shift and sign-on terms in job ads

- **id:** `demand-shift-terms`
- **What you get:** For one shift-based role in one market: the share of postings mentioning nights, weekends, as-needed (per diem) or on-call work and sign-on, retention or relocation incentives, this year vs last, with the employers using each most.
- **Use it when:** Before opening a requisition for a shift-based role (nursing, allied health, warehouse, plant, contact centre), or when candidates keep choosing rivals' rotas or bonuses. Use "Benefits rivals advertise for a role" for the full benefits line-up with named rivals, and "Contract, part-time and remote mix" for full-time, part-time and contract shares.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Registered Nurse); Market (e.g. Houston); Extra terms (optional) (e.g. self-scheduling, 12-hour shifts); Our terms (optional) (e.g. 12-hour nights, every third weekend, no sign-on bonus); Context (optional) (e.g. our night-shift requisitions stay open longest)

### Detailed prompt

```text
Act as my recruiting-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one shift-based role, e.g. Registered Nurse]
- Market: [one metro or country, e.g. Houston]
- Extra terms (optional): [up to 2, e.g. "self-scheduling"]
- Our terms (optional): [e.g. "12-hour nights, every third weekend, no sign-on bonus"]
- Context (optional): [e.g. "night-shift reqs stay open longest"]

STEPS
1. Resolve [Role] and [Market] to Draup's exact names (a metro such as "Houston, Texas Area, United States", or a full country name); say which you used. Set two explicit windows, the 12 most recent complete months and the 12 before, and print them.
2. Total postings per window: the industry breakdown for the role and market, job portals excluded, adding every row including the unassigned one.
3. Schedule terms, searched in posting text, latest window, one pull per group: Nights ("night shift", "nights", "overnight"); Weekends ("weekend", "weekends"); As-needed ("PRN", "per diem"); On-call ("on-call", "on call"); plus my extra terms. Share = postings mentioning the group ÷ that window's total. Repeat the 2 largest groups for the earlier window.
4. Incentives, from Draup's benefit tags (not text search): the benefits named in postings, once per window; keep Sign-On Bonus, Retention Bonus and Relocation Assistance. Share = tagged postings ÷ that window's total.
5. Employers, latest window, job portals excluded, top 10 for (a) the largest schedule group and (b) the most common incentive. Merge sites, legal entities and subsidiaries of one group (ask if a name could be another organisation), drop non-company entries, and mark staffing and travel firms.

OUTPUT
- Bottom line: 2 sentences: which terms this market treats as normal, which are rising or fading, and what that means for our requisition or offer.
- Recommended next step: one action with an owner and a date (e.g. "the nursing recruiter adds the weekend rota to the ad") and the share behind it.
- "Terms in postings": Term | Postings (latest 12 months) | Share | Change vs prior 12 (points) | Level. Schedule groups, then incentives. If I gave Our terms, add a column: Match, We don't offer or Unclear.
- "Who uses them" (the 2 terms from step 5): Term | Top 3 employers (postings) | Staffing share of the top 10.
- Gaps: mentions, not amounts: no bonus values, shift differentials or rota detail; a mention can be negative ("no weekends"). Text search and benefit tags count differently: compare a term with itself over time.
- Detail: search terms, both totals, employers 4–10.

RULES
- Level (editable defaults; first match wins): Not rated = under 100 postings in the window; Standard = 25%+; Common = 10–24.9%; Selective = 2–9.9%; Rare = under 2%.
- Change only when both windows have 100+ postings: Rising = up 3+ points, Fading = down 3+, else Steady; groups not re-pulled show "not pulled", never zero.
- If staffing firms hold over half of an incentive's postings, call it an agency tactic, not an employer norm.
- Never add terms together: one posting can mention several.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings mentioning nights, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Benefit lists are raw text: use benefit names only and merge near-duplicates.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Market], last 12 months vs prior 12: share of postings mentioning nights, weekends, per diem, on-call, sign-on, retention and relocation incentives, with the top employers using each and staffing firms flagged.
```

### Follow-ups

- Run the same terms for a second market and tell me where our rota would stand out most.
- Which in-house employers (not staffing firms) mention sign-on or retention bonuses most, and has that grown this year?
- Draft three job-ad lines that lead with the schedule terms we offer that the market mentions least. Check your Draup licence before publishing Draup data externally.
- Compare these terms for the same role in postings asking 0–2 years of experience versus all postings.

### Tips

- Sign-on bonuses are often an agency tactic in some markets; check the staffing share before matching one.
- A schedule term that most postings mention is table stakes; a rare one you can offer is often a stronger pitch than a bonus.
- Text mentions include negatives such as "no weekends"; open two or three real job ads before acting on a borderline share.

## How much experience postings ask for

- **id:** `demand-experience-bar`
- **What you get:** The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.
- **Use it when:** Calibrating a hiring manager's 8+ years ask, deciding whether to open junior or graduate roles, or sizing an early-careers intake. Use "Skills employers ask for in postings" to see how skills differ by level, and "Job titles employers use for a role" for the seniority mix in titles; use "Junior vs senior demand for my roles" for junior and senior shares across several roles, year on year.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Financial Analyst); Markets (e.g. Philippines, United States of America); Hiring manager's ask (optional) (e.g. 5+ years); Context (optional) (e.g. we are considering a graduate intake for our Manila finance centre)

### Detailed prompt

```text
Act as my recruiting-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Financial Analyst]
- Markets: [up to 3 cities, metros or countries, e.g. Philippines, United States of America]
- Hiring manager's ask (optional): [e.g. "5+ years"]
- Context (optional): [e.g. "we are considering a graduate intake for our Manila finance centre"]

STEPS
1. Resolve [Role] to Draup's exact role name and each market to Draup's exact location (a metro, or a full country name such as "Philippines" or "United States of America"). Say which names you used.
2. For each market, pull the distribution of minimum years of experience required in postings (latest 12 months). Use Draup's median. Compute the shares at 0, 0–2, 3–5, 6–9 and 10+ years. Ignore values of 20 years or more as parsing noise and say how many postings that removed.
3. For each market, pull the industry breakdown for the same role and add up every row, including the unassigned one, for total postings. Coverage = postings stating an experience requirement ÷ total postings.
4. If I gave an ask, compute the share of postings requiring at least that many years, and the share requiring less.
5. For the first market, pull the top 8 job titles among postings requiring 0–2 years, to show what entry-level postings are called.

OUTPUT
- Bottom line: 2 sentences: what the market typically asks for and what that means for my ask or for opening junior roles.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Experience bar": Market | Median years | Open to 0–2 yrs (of which 0 yrs) | 3–5 yrs | 6+ yrs. Latest 12 months; add a line under the table with each market's coverage.
- "Your ask vs the market": one line per market: "X% of postings ask for [ask] or more", with a verdict.
- "Entry-level titles": the top 5 titles from step 5, on one line.
- Gaps: years required is what employers write, not what hires have; Draup doesn't report education requirements from postings here; check your own hires' experience at offer.
- Detail: Years | Postings for each market, in year order, with the 6–9 and 10+ split.

RULES
- An ask is "above market" if fewer than 25% of postings require that much (editable default), "in line" at 25–60%, and "below market" above 60%; within 5 points of a cut-off, add "borderline".
- A market with fewer than 200 postings stating experience, or under 30% coverage (editable defaults), is thin: treat its shares as directional.
- Shares are of postings that state a minimum; say so under the table.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings stating a minimum, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Experience bar for [Role] in [Markets] (up to 3), last 12 months: median years required, shares at 0–2, 3–5, 6–9 and 10+ years, share of postings stating a requirement, and how [Hiring manager's ask] compares.
```

### Follow-ups

- Show the skills that 0–2 year postings ask for, compared with 5+ year postings, using "Skills employers ask for in postings".
- Which employers post most roles open to 0–2 years in the first market?
- Draft a two-line note to the hiring manager explaining how our ask compares with the market.
- Repeat this for a closely related role so I can see whether a lower bar is common there.

### Tips

- Bring the hiring manager's ask: "8+ years" often turns out to be above market, and a lower bar can widen the pool without changing the work.
- A median of 3 with a big 0–2 share means employers already recruit juniors for this role, so a graduate scheme has precedent.
- Coverage matters: if few postings state a minimum, the median describes only the employers who write one down.

## Most requested certifications for a role

- **id:** `demand-certifications`
- **What you get:** The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict.
- **Use it when:** Setting requirements for a job ad, deciding which certifications to sponsor, or screening a shortlist. Use "Skills employers ask for in postings" for skills, and "Software and tools named in postings" for products.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Project Manager); Market (e.g. Toronto); Compare with (optional) (e.g. London); Context (optional) (e.g. deciding whether to keep PMP as a must-have)

### Detailed prompt

```text
Act as my credentials analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Project Manager]
- Market: [one city, metro or country, e.g. Toronto]
- Compare with (optional): [a second market, e.g. London]
- Context (optional): [e.g. "deciding whether to keep PMP as a must-have"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro such as "Toronto Area, Canada", or a full country name). Say which names you used.
2. Pull the certifications named in postings for [Role] in [Market] (latest 12 months). The list is raw text and long, often several hundred rows: read all of it, not just the first rows.
3. Clean it:
   a. Merge spelling variants into one certification (e.g. "PMP", "PMP certification", "Project Management Professional (PMP)" and "PMP designation" → PMP; "CSM", "Certified ScrumMaster" and "Scrum Master certification" → Certified Scrum Master).
   b. Drop junk: single characters, numbers, cut-off fragments (e.g. "PMP or") and generic words ("Agile", "Management", "Professional", "certification"). Also drop employer accreditations (e.g. trauma-centre or stroke-centre designations), health checks (e.g. vaccinations) and form fields (e.g. date of birth).
   c. Move degrees (e.g. MBA), the role's own licence (e.g. a nursing licence for a nurse role; a role-specific certification, such as a surgical technologist credential, stays in the ranking), "any specialty certification" asks and other roles' credentials (e.g. nurse-practitioner licences in a nurse list) to an "other credentials" note, with mentions. Keep licences that fit the role's industry (e.g. a professional engineering licence for construction project managers) but flag them as sector-specific.
4. Pull the industry breakdown for the same role and market and add up every row, including the unassigned one, for total postings.
5. For each merged certification: Mentions = the sum of its variants; Floor = its largest single spelling ÷ total postings; Ceiling = mentions ÷ total postings, capped at 100% (a posting naming two spellings counts twice).
6. If I gave a second market, repeat steps 2–5 there.

OUTPUT
- Bottom line: 2 sentences: which certifications the market really expects and what that means for my requirements or sponsorship budget.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Top certifications": Rank | Certification | Mentions (last 12 months) | Share of postings (floor–ceiling) | Verdict. Top 10, ranked by mentions after merging.
- "Other credentials": degrees and other professions' licences seen, on one line.
- If compared: one line for each certification that ranks very differently in the second market.
- Gaps: Draup doesn't show whether a certification is required or preferred, or how many candidates hold it; check your shortlists. Very long lists stop at about 500 spellings, so ceilings run slightly low.
- Detail: the variants merged into each of the top 5.

RULES
- Verdict on the midpoint of floor and ceiling (editable defaults): must-ask 25%+; common 10–24%; niche under 10%. With 10+ spellings, say the floor badly understates it.
- Never present the ceiling alone as "X% of postings"; always show the range.
- Under 300 postings in total (editable default): call the ranking directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "mentions in postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Certification, tool and benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Top 10 certifications in [Role] postings in [Market], last 12 months: merge spelling variants, drop junk, and show mentions, share of postings (floor to ceiling) and a must-ask, common or niche verdict for each.
```

### Follow-ups

- Rewrite our requirements so only must-ask certifications are required and the rest are listed as preferred. Check your Draup licence before publishing Draup data externally.
- Which certifications appear more in senior postings (5+ years) than in junior ones?
- Compare the top 5 certifications for this role across three countries.
- Suggest a certification-sponsorship shortlist for our team based on these results.

### Tips

- Read the floor-to-ceiling range rather than a single number: postings often spell the same certification two ways.
- Certifications that are "common" but not "must-ask" are good candidates for "preferred" rather than "required"; it widens your pool.
- Sector licences (engineering, accounting) can top the list for some roles; decide whether your role really needs them before copying the market.
- Certifications with many spellings (life-support cards, project-management credentials) have a low floor; the midpoint is the fairer read.

## Software and tools named in postings

- **id:** `demand-tools`
- **What you get:** The top 15 software products, platforms and AI assistants named in postings for one role in one market, merged across Draup's product and skill lists, grouped by type, with each one's share of postings.
- **Use it when:** Writing the tools section of a job ad, planning tool training, or briefing candidates on the stack employers expect. Use "Skills employers ask for in postings" for broader skills, and "AI hiring in my industry or company" for AI roles and teams.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Market (e.g. Toronto); Tools to check (optional) (e.g. Tableau, Looker, dbt); Compare with last year (optional) (e.g. no); Context (optional) (e.g. our team runs on Power BI and Snowflake)

### Detailed prompt

```text
Act as my tech-stack analyst for recruiting. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Analyst]
- Market: [one city, metro or country, e.g. Toronto]
- Tools to check (optional): [up to 5, e.g. Tableau, Looker, dbt]
- Compare with last year (optional): [yes or no; default no, because it adds a long lookup]
- Context (optional): [e.g. "our team runs on Power BI and Snowflake"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro or a full country name). Say which names you used.
2. Pull the tools and products named in postings for [Role] in [Market] for the 12 most recent complete months. The list is long, often several hundred rows: read all of it. Drop vendor-level rows marked generic (e.g. "Microsoft (Generic Product)"), skills that aren't products, duplicate rows with identical counts (e.g. two rows for the same cloud platform) and junk.
3. Pull the top 30 skills in postings for the same filters and window. Some tools are filed mainly as skills: a BI tool or data platform can show a large count there and a tiny one in the product list. For each tool, use the higher of its two counts; never add them, because they describe the same postings.
4. Pull the industry breakdown for the same filters and window and add up every row, including the unassigned one, for total postings. Show each tool's share of that total.
5. Group the top 15 tools by type: BI and reporting; data platforms and cloud; programming languages; office and collaboration; AI assistants (chat or coding assistants); other.
6. For each tool I asked to check, give its share, or "not named in postings" if it is absent from both lists.
7. If Compare with last year is yes: repeat steps 2–4 for the previous 12 months and flag tools whose share at least doubled and that now appear in 50+ postings (editable default).

OUTPUT
- Bottom line: 2 sentences: the stack employers expect for this role and what that means for my job ad or training plan.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Top tools": Tool | Type | Share of postings | Postings (last 12 months). Top 10 up front, sorted by share; tools 11–15 under Detail.
- "Your tools vs the market": Tool | Share of postings | Verdict.
- "AI assistants named": one line with each assistant's postings, or "none named".
- Gaps: postings list tools, not proficiency levels; Draup doesn't show which tools are required vs preferred; check your own team's stack before copying the market.
- Detail: tools 11–15, the rest of the cleaned list, and the rows you dropped.

RULES
- Rank products, not vendors: a generic vendor row never makes the top 15.
- Verdicts (editable defaults): standard 40%+ of postings; common 15–39%; occasional 5–14%; niche under 5%.
- Under 300 postings in total (editable default): call shares directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Certification, tool and benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Top 15 software tools named in [Role] postings in [Market], last 12 months: merge product and skill lists, drop vendor-level rows, show share of postings, group by type, and check [Tools to check].
```

### Follow-ups

- Write the tools section of a job ad for this role, listing standard tools as required and common ones as a plus. Check your Draup licence before publishing Draup data externally.
- Compare this stack with the same role in a second city: which tools differ?
- Which of these tools appear more in senior postings than junior ones?
- Suggest a 90-day tool-training plan for a new hire coming from a different stack.

### Tips

- Give the tools your own team uses in "Tools to check": a niche tool in your stack is a training need, not a hiring filter.
- AI assistants (chat and coding tools) are starting to appear in postings for non-engineering roles; a small share now can be an early signal.
- Vendor-level rows ("Microsoft", "Proseware") tell you little; the product rows are what candidates put on their CVs.

## AI hiring in my industry or company

- **id:** `demand-ai-hiring`
- **What you get:** How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.
- **Use it when:** Answering board or CHRO questions on AI talent, benchmarking a company's AI hiring against its industry, or planning AI upskilling. Use "Which industries hire for a skill" to see AI demand across all industries, "AI skills in non-tech job postings" for AI terms by department, and "Skills employers ask for in postings" for the skills in one AI role; use "AI skills asked for in my roles" for the AI share inside your own roles.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics, L&D & Skills
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Insurance); Market (e.g. United States of America); Company (optional) (e.g. a peer, e.g. fabrikaminsurance.com); AI terms (optional) (e.g. Generative AI, Machine Learning, LLM, Agentic AI); Context (optional) (e.g. the board asked how our AI hiring compares with peers such as The Hartford)

### Detailed prompt

```text
Act as my AI-workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Market: [a country or metro, e.g. United States of America]
- Company (optional): [website of a peer or your own company, e.g. fabrikaminsurance.com as a peer]
- AI terms (optional): [default: Artificial Intelligence, Generative AI, GenAI, Agentic AI, AI Agent, Machine Learning, Large Language Model, LLM, Natural Language Processing, Computer Vision, MLOps, Prompt Engineering]
- Context (optional): [e.g. "the board wants our AI hiring vs peers"]

STEPS
1. Resolve [Industry], [Market] (a metro or full country name) and, by website, [Company] to Draup's exact names; say which you used. For the company, use the parent, reject similar-sounding companies Draup suggests, and if a different organisation comes back, retry once by name, show both and ask me.
2. AI postings: count postings mentioning any AI term at employers whose main industry is [Industry], in [Market], for the 12 most recent complete months and the 12 before, job portals excluded. Never add bare "AI" or "ML": they match unrelated text.
3. All postings: the same count without the AI terms, for both windows. AI share = AI postings ÷ all postings; report its change in percentage points.
4. Departments and roles (latest 12 months of AI postings): the departments and top 12 job titles. Group titles (data science, ML or AI engineering, data engineering, software engineering, product, other); flag an oddly specific title far above its neighbours as a possible repeated posting.
5. Employers: the top 15 for AI postings (latest 12 months); keep 8 after cleaning.
6. If I gave a company: its AI and all-posting counts (filtered by company, not industry; latest 12 months only), AI share vs the industry's, and top 3 AI departments.
7. Sense check: keywords match boilerplate too; if departments are mostly non-technical or titles unrelated, call the count likely inflated.

OUTPUT
- Bottom line: 2 sentences: how AI-intensive and fast-changing the industry's hiring is, where the company stands, and what it means for me.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "AI hiring at a glance": Measure | Industry | Company. Rows: AI postings (last 12 months); all postings; AI share; AI postings change vs prior 12 months; top AI department.
- "Who is hiring AI talent": Employer | AI postings (last 12 months) | Type. Top 8.
- "Roles behind it": title groups with postings, in 2–3 lines.
- Gaps: Draup doesn't show AI pay premiums, current employees' AI skills or hires; check your AI requisitions and skills data.
- Detail: the top 12 titles and the department table.

RULES
- Growth labels (editable defaults; first match wins): no base (under 30 prior-year AI postings); strong above +50%; growing above +10%; flat down to −10%; otherwise falling.
- Benchmark a company only with 100+ AI postings in 12 months (editable default); otherwise say so.
- Show AI share to one decimal; never round under 1% to zero.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, place and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "AI-mentioning postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company job postings carry no pay; never infer AI salaries.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
AI hiring in [Industry] in [Market]: postings mentioning AI terms, their share of all postings, growth vs prior 12 months, departments, top titles and top employers; compare [Company] with the industry.
```

### Follow-ups

- Run the same check for two peer companies and rank all three by AI share of postings.
- Which skills do the AI postings in this industry ask for most? Use "Skills employers ask for in postings" for the top AI role.
- Turn this into a 5-bullet board update on our AI hiring versus the industry.
- Show the AI postings trend month by month for the last 24 months.

### Tips

- Keep the AI terms specific; short terms like "AI" pick up unrelated text and inflate the count.
- AI share of postings is easier to compare across companies of different sizes than raw AI posting counts.
- If one oddly specific title tops the list, it is often one employer reposting the same role; check before quoting it to leaders.

## What top employers' job ads ask for

- **id:** `demand-read-jds`
- **What you get:** A side-by-side read of recent real job descriptions from 2–3 top employers for one role: years asked, must-haves, tools, scope and selling points, set against the skills the whole market asks for.
- **Use it when:** Before an intake meeting or when writing your own job ad, to see how other employers pitch and scope the role. Use "Skills employers ask for in postings" for counted, market-wide skills, "Who is hiring this role most" to choose which employers to read, and "Decode a company's job ads" to go deep on one company.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Product Manager); Market (e.g. Bengaluru); Employers (optional) (e.g. fabrikamgoods.com, contosocredit.com); Context (optional) (e.g. our product managers own B2B payments products)

### Detailed prompt

```text
Act as my recruiting researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Product Manager]
- Market: [one city, metro or country, e.g. Bengaluru]
- Employers (optional): [up to 3 websites, e.g. fabrikamgoods.com, contosocredit.com; default: Draup's top 3 employers hiring for themselves]
- Context (optional): [e.g. "our product managers own B2B payments products"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro such as "Bengaluru Area, India", or a full country name). Say which names you used.
2. If I named no employers: pull the top 15 employers for [Role] in [Market] (last 12 months, job portals excluded, leaving out employers whose main industry is IT Services, Professional Services or Product Engineering Services). Merge legal-entity variants of one company, drop untagged staffing or consulting firms, and pick the top 3.
3. Find each employer by website in Draup and confirm it is the parent company, not a subsidiary or brand. Reject similar-sounding companies Draup suggests; if the name returned is a different organisation, retry once by name and ask me.
4. For each employer separately, pull its single newest job description for [Role] in [Market] (one pull per employer: a combined pull returns only the newest employer's ads). Note the posting date, the title and how many postings that employer has for the role in the window. If an employer has none in [Market], try the country once, then say so.
5. Pull the top 15 skills in postings for [Role] in [Market] for comparison.
6. Read each description and extract: title and level; years required; must-have skills; nice-to-haves; tools named; scope (what they own, team, stakeholders); selling points (mission, growth, flexibility); and anything unusual (very long wish-lists, seniority that doesn't match the years asked). Skip company boilerplate and any benefits text that looks written for another country.

OUTPUT
- Bottom line: 2 sentences: how top employers scope and sell this role and what that means for my job ad or intake.
- Recommended next step: one concrete action (who does what, by when) and the detail behind it.
- "Side by side": Item | Employer 1 | Employer 2 | Employer 3. Rows: title and date; years asked; must-haves (top 4); tools; scope; selling points.
- "Common, unusual and missing": what all of them ask for; what only one asks for; top market skills none of them mention.
- "Ideas for my ad": 3 short paraphrased ideas (never copied text).
- Gaps: one description per employer is a sample, not its whole pattern; descriptions carry no pay; check your own ad's conversion data. Check your Draup licence before publishing Draup data externally.
- Detail: for each description: employer, title, posting date, location, and that employer's postings for the role (last 12 months).

RULES
- Quote at most a short phrase (under 10 words) from any description; paraphrase everything else.
- Leave out any personal names, emails or phone numbers that appear in a description.
- Descriptions carry no salary: never infer pay from them.
- One description per employer (editable default: up to 2 if I ask for more depth).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Read the newest [Role] job description in [Market] from each of 2–3 top employers ([Employers] or Draup's top in-house hirers): years asked, must-haves, tools, scope and selling points, compared with the market's top skills.
```

### Follow-ups

- Draft our own job ad for this role using the common asks as requirements and the best selling points, in our own words. Check your Draup licence before publishing Draup data externally.
- Read one more description from each employer and tell me whether the first one was typical.
- Which of these employers' asks are rare in the wider market and could shrink their pool?
- Turn the side-by-side into intake-meeting questions for my hiring manager.

### Tips

- Pick employers you actually compete with for candidates; the default top in-house hirers are a good start if you're unsure.
- Selling points are often the most useful part: candidates compare your ad with exactly these.
- Treat each description as one example; employers often run several versions of the same role.

## Job titles employers use for a role

- **id:** `demand-job-titles`
- **What you get:** The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.
- **Use it when:** Choosing a job-ad title candidates will search for, building search terms, or checking how the market levels a role. Use "Demand by specialty within a role" to count postings by unit, setting or practice area, "How much experience postings ask for" for years required, and "Skills employers ask for in postings" for skills.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Market (e.g. London); Your title (optional) (e.g. Data Scientist II); Context (optional) (e.g. we are levelling our data science ladder)

### Detailed prompt

```text
Act as my job-architecture and sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Scientist]
- Market: [one city, metro or country, e.g. London]
- Your title (optional): [the title you plan to post, e.g. Data Scientist II]
- Context (optional): [e.g. "we are levelling our data science ladder"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro such as "Greater London, United Kingdom", or a full country name). Say which names you used.
2. Pull the top 50 job titles in postings for [Role] in [Market] (latest 12 months, job portals excluded). Titles come back as Draup's normalised lowercase text with a long tail.
3. Pull the industry breakdown for the same filters and add up every row, including the unassigned one, for total postings. Coverage = the sum of the top 50 titles ÷ total.
4. Merge variants: "sr" with "senior", singular with plural, word-order swaps and repeated abbreviations (e.g. "registered nurse rn" with "registered nurse").
5. Group each title:
   a. Level, from title words only: entry (intern, graduate, new grad, junior, associate, trainee); mid (no level word); senior (senior, sr); lead (lead, principal, charge as in charge nurse but not full-charge bookkeeper, supervisor; "staff" only in titles like staff engineer, never staff nurse or staff accountant); management (manager, head, director). Titles with ladder numbers (I, II, III) go in a separate "levelled" group.
   b. Specialism: words that narrow the role (e.g. pricing, product, applied, marketing, AI).
   c. Off-role: titles that look like a different job mapped into this role (e.g. assistants or coordinators inside an analyst role). Keep them out of the shares and list them.
6. Seniority mix = each level's share of on-role postings in the top 50.
7. If I gave a title: its postings and rank (with close variants, or the closest title by words and level), its level, the most-posted on-role title, and the most-posted alternative at the same level.

OUTPUT
- Bottom line: 2 sentences: the title most employers use, how the market levels the role, and what that means for my ad or search.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Titles": Title (variants merged) | Postings (last 12 months) | Share of all postings | Level. Top 10.
- "Seniority mix": one line with the entry, mid, senior, lead, management and levelled shares.
- "Specialisms worth knowing": up to 5, with postings.
- "Off-role titles": the ones you excluded, on one line.
- "Your title": rank, postings and the suggested alternatives.
- Gaps: titles are what employers post, not internal grades; Draup doesn't show how many candidates search each title; check your own ad performance by title.
- Detail: the full cleaned top 50 with counts.

RULES
- Coverage under 50% (editable default): say the long tail is large and shares understate rare variants.
- A title needs at least 10 postings (editable default) to be suggested as an alternative.
- Never invent titles that aren't in the list.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators before counting.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Top 50 posted titles for [Role] in [Market], last 12 months: merge variants, group by level (entry, mid, senior, lead, management) and specialism, show share of postings, flag off-role titles, and rate [Your title].
```

### Follow-ups

- Build a search string for this role from the top titles and specialisms, with the off-role titles excluded.
- Compare the seniority mix with the same role in a second market.
- Which employers use the levelled (I, II, III) titles most?
- Suggest a job-ad title and two alternates for our opening, with the reasoning in one line each. Check your Draup licence before publishing Draup data externally.

### Tips

- Post under the title most employers use and put your internal grade in the body; candidates search the market title.
- Specialisms (pricing, product, applied) are useful sourcing keywords even when your own title is generic.
- Off-role titles in the list are a reminder that Draup's role grouping is broad; keep them out of your search terms.

## Most in-demand roles in a market

- **id:** `demand-hot-roles`
- **What you get:** What a city, country or industry is hiring for: departments ranked by postings with change on last year, the top roles inside the biggest and fastest-growing departments, and the largest employers posting there.
- **Use it when:** Entering a new location, choosing desks or specialisms (agencies), or briefing leaders on what the local market competes for. Use "Which roles should our desk specialise in?" to choose between a few candidate roles, "Demand for one role, city by city" when you already know the role, and "Which industries hire for a skill" when you start from a skill.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Market (e.g. Dublin); Industry (optional) (e.g. Banking & Financial Services); Department focus (optional) (e.g. IT); Context (optional) (e.g. we are opening a technology recruitment desk in Dublin)

### Detailed prompt

```text
Act as my market-entry talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market: [one city, metro or country, e.g. Dublin]
- Industry (optional): [e.g. Banking & Financial Services; default: all industries]
- Department focus (optional): [e.g. IT; default: pick the departments for me]
- Context (optional): [e.g. "we are opening a technology recruitment desk in Dublin"]

STEPS
1. Resolve [Market] to Draup's exact location (a metro such as "Dublin, Ireland" or "Greater Manchester, United Kingdom", or a full country name) and, if given, [Industry] to Draup's exact industry name. Say which names you used.
2. Departments: pull up to 25 departments (business functions) by postings for the 12 most recent complete months and for the 12 before, job portals excluded (and limited to employers in [Industry] if given). Shares are of postings tagged with a department. Compute each department's change on the year.
3. Choose up to 3 departments to open up: [Department focus] if given; otherwise the 2 largest plus the fastest-growing department holding at least 3% of tagged postings now (editable default).
4. For each chosen department, pull the top 25 job titles (latest 12 months). Merge seniority and spelling variants into one role (e.g. "senior data engineer" and "data engineer" → Data Engineer; "solution architect" and "solutions architect" → Solutions Architect), note the share that is senior or lead, and keep the top 6 roles.
5. Pull the top 20 employers for the market (latest 12 months, job portals excluded, same industry limit); whole-market lists often lead with job boards and staffing firms. Drop job boards still listed, merge duplicates, tag each as in-house, IT services or consulting, or staffing, and keep the top 10.

OUTPUT
- Bottom line: 2 sentences: what this market hires for most, what is growing, and what that means for my plan or desk.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Departments": Department | Postings (last 12 months) | Share | Change vs prior 12 months. Top 10.
- "Top roles": Department | Role (variants merged) | Postings (last 12 months) | Senior or lead share. Up to 10 rows across the chosen departments (4, 3 and 3).
- "Biggest employers posting here": the top 5 with their type, on 2 lines.
- Gaps: titles and departments are Draup's normalised labels; postings are demand, not supply or pay; check the talent pool and pay for the roles you pick.
- Detail: all 6 roles per chosen department and the full employer list.

RULES
- Show change only for departments with at least 1% of tagged postings and 100 postings in the earlier window (editable default).
- A role needs at least 30 postings (editable default) to make the top roles table.
- For an agency reading: staffing firms in the employer list compete for the same desks; say how many of the top 10 they are.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every place and industry I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
What is [Market] hiring for? Departments by postings, last 12 months vs prior 12; top roles in the 3 biggest or fastest-growing departments (variants merged); top employers with staffing firms flagged. Optional [Industry] filter.
```

### Follow-ups

- For the top role in the fastest-growing department, run "Hiring demand snapshot for one role" in this market.
- Compare this market's department mix with a second city we are considering.
- Which of the top roles also grew fastest year on year? Show the top 5 with their change.
- Write a one-paragraph market-entry summary for our leadership team from these results.

### Tips

- Add an industry when you only serve one sector; the whole-market view is dominated by the largest employers.
- Agencies: departments that are both large and growing are usually the safest new desks; fast growth on a small base is a test-and-learn bet.
- Roles are merged from posted titles, so a role with many senior variants is a signal that employers want experience there.

## Demand grid for my roles and cities

- **id:** `demand-role-city-grid`
- **What you get:** One grid of up to 4 roles × 3 cities with 12-month postings, growth on last year, 6-month momentum and a Heating / Cooling / Turning / Flat status in every cell, plus each role's strongest city and each city's fastest-moving role.
- **Use it when:** Building a multi-site hiring plan where every role could sit in several hubs, and you need all the combinations on one page. Use "Demand for one role, city by city" for one role in up to 5 cities with the employers behind each, "Compare demand across several roles" for roles in one place with competitors and the experience bar, and "Size several roles across several places" for talent pool size instead of postings.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Data Engineer, Cloud Engineer, DevOps Engineer, Data Analyst); Cities (e.g. Toronto, London, Bengaluru); Context (optional) (e.g. our 2027 plan adds engineers in three hubs)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 roles, e.g. Data Engineer, Cloud Engineer, DevOps Engineer, Data Analyst]
- Cities: [2–3 cities, metros or countries, e.g. Toronto, London, Bengaluru]
- Context (optional): [e.g. "our 2027 plan adds engineers in three hubs"]

STEPS
1. Resolve each role and city to Draup's exact names (metros such as "Toronto Area, Canada"; bare city names return nothing), using the nearest role where a title isn't a Draup role. Say which names you used. First pass: 3 roles × 3 cities (9 cells, 11–14 lookups); offer the 4th role (3 more lookups).
2. Per cell (one role in one city): monthly postings for the 24 most recent complete months (no partial month), re-sorted by date. Compute last-12 and previous-12 postings, growth %, and momentum: the last 6 months vs the same 6 a year earlier. Never mix in a quick city-comparison count: it can disagree.
3. Status per cell, first match wins (editable defaults): Too few to rate = under 100 postings in either 12-month window (counts only); Turning = growth and momentum have opposite signs and differ by 10+ points; Heating = growth +10% or more; Cooling = −10% or worse; Flat = the rest.
4. Read across the grid: for each role, the city with the most postings and the rated city with the highest momentum; for each city, its share of the grid's postings and the role whose momentum moved most. If one status fills a whole row, call the shift role-wide; a whole column, city-wide; the whole grid, market-wide.
5. Hottest and coldest cells: the rated, non-thin cells with the highest and lowest momentum, with both figures.

OUTPUT
- Bottom line: 2 sentences: where demand for my roles is biggest and where it is turning, and what that means for which site takes which roles.
- Recommended next step: one action (who, by when) and the cell behind it.
- "Demand grid": rows = roles, columns = cities; each cell "postings, last 12 months · growth vs prior 12 · status". Up to 4 × 3.
- "Momentum": same grid, last 6 months vs a year earlier.
- "Read-across": one line per role (biggest city; fastest-heating city) and one per city (share of grid postings; role moving most), then the hottest and coldest cell.
- Gaps: postings show competition for talent, not the talent there, and include job-board reposts; no employers here (run "Demand for one role, city by city" for those). Check pool size, pay and requisitions first.
- Detail: monthly series per cell, in date order.

RULES
- No prior-year postings: growth "unknown"; never rate that cell Heating, Cooling or Turning, or name it hottest.
- Thin = under 300 postings in the latest 12 months (editable default): mark the cell "thin" and keep it out of hottest and coldest.
- Growth or momentum within 3 points between cells is a tie: name both.
- Never put a metro and a country in the same grid, and never add roles into one city total: Draup's roles overlap.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and city I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Demand grid for [Roles] (up to 4) × [Cities] (up to 3): postings last 12 months, growth vs prior 12, last 6 months vs a year earlier and a Heating/Cooling/Turning/Flat status per cell, with each role's strongest city.
```

### Follow-ups

- Add the 4th role to the grid and update the read-across.
- For the hottest cell, run "Who is hiring this role most" and tell me who is driving it.
- Add talent pool size for every cell so I can weigh demand against supply.
- Turn the grid into a one-slide site-allocation proposal: which hub takes which roles, with the cell behind each choice.
- Re-run the grid next quarter with the same windows and tell me which cells changed status.

### Tips

- Pick roles that share candidates; the grid then shows where the same people are most contested.
- A Turning cell is often the most useful one: the year still looks fine, but the last six months have changed direction.
- Hubs in different countries can have very different posting habits; compare a role's growth across cities rather than raw counts alone.
- If one city dominates every row, check whether a single large employer drives it with "Demand for one role, city by city".

## Rival hiring for my roles

- **id:** `demand-rival-roles`
- **What you get:** For up to 3 named competitors and up to 3 of your roles in one market: each rival's postings per role this year vs last, a New / Ramping / Steady / Slowing / Not posting label per cell, a recent-quarter turn flag and where your company ranks among them.
- **Use it when:** Your monthly or quarterly read on whether named rivals are hiring for the same people you are. Use "Is a rival targeting our team?" to dig into one rival with job moves and cities, "Who is hiring this role most" for every employer posting one role, "What a company is hiring for now" for all of one rival's roles, and "Quarterly talent report on rivals" for a leadership one-pager.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Rivals (e.g. fabrikamgoods.com, wingtiptoys.com, litwaregoods.com); Roles (e.g. Data Engineer, Data Analyst, Software Development Engineer); Market (e.g. United States of America); My company (optional) (e.g. Contoso Retail); Context (optional) (e.g. our data team keeps losing finalists to big-box retailers)

### Detailed prompt

```text
Act as my competitive-hiring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 3 websites or names, e.g. fabrikamgoods.com, wingtiptoys.com, litwaregoods.com]
- Roles: [up to 3, e.g. Data Engineer, Data Analyst, Software Development Engineer]
- Market: [one metro or full country name, e.g. United States of America]
- My company (optional): [website or name, e.g. Contoso Retail — skip if you ran the start-here prompt]
- Context (optional): [e.g. "losing data finalists to retailers"]

STEPS
1. Resolve the roles, [Market] and each company. Find companies by website and check the name returned: if it is a suggested near match, a subsidiary or a different organisation, retry once by name, show both and ask me. Add a rival's separately listed tech or digital arm, reported inside the parent. First pass: 3 rivals × 3 roles (10–13 lookups); say what was left out.
2. Per role: postings by employer for all rivals (and my company) together, filtered to that role and market, for the 12 most recent complete months and the 12 before (two lookups per role).
3. Recent read, all my roles together: the same companies, last 3 complete months vs the same 3 a year earlier (two lookups).
4. Label each rival × role cell, first match wins (editable defaults): Not posting = 0 in the latest 12 months; Thin = under 20 in both windows (counts only); New = under 5 before and 10+ now; Ramping = up 50%+ with 20+ now; Slowing = down 30%+; Steady = the rest.
5. Recent turn: flag a rival "turning up" or "turning down" when its last-3-months change has the opposite sign to its 12-month change (all my roles) and differs by 20+ points, at 20+ postings in either quarter.
6. My company (if given): counts from the same pulls; rank per role.

OUTPUT
- Bottom line: 2 sentences: which rival competes hardest for my roles and which way it is moving, and what that means for my hiring.
- Recommended next step: one action (who, by when) and the cell behind it.
- "Rival hiring grid": rows = rivals (and us), columns = roles; each cell "postings, last 12 months · change vs prior 12 · label".
- "Recent turn": Rival | Last 3 months vs a year earlier (all my roles) | 12-month change (all my roles) | Flag.
- "Where we rank": one line per role, or "my company not given".
- Gaps: postings, not hires; staffing-firm postings don't name the client; no cities (use "Is a rival targeting our team?"). Check offer declines and exit interviews.
- Detail: counts per window per entity, with merged units.

RULES
- A % change only at 20+ postings in the previous window (editable default); otherwise show both counts.
- Gaps under 10% between rivals in a cell are a tie.
- A missing rival row means no matching postings or an unrecognised name: recheck the name once before writing 0. Rival posting in [Market] but not this role? Check one broader role (e.g. Software Development Engineer), labelled.
- Inside the grid, never sum a rival's roles into one figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Merge duplicate company names and a company's separately listed units before comparing. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company job postings carry no pay.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Rivals] (up to 3) × [Roles] (up to 3) in [Market]: postings last 12 months vs prior 12, a New/Ramping/Steady/Slowing/Not posting label per cell, a last-quarter turn flag and where [My company] ranks.
```

### Follow-ups

- For the rival that is ramping fastest, run "Is a rival targeting our team?" for our key metros.
- Add a 4th role to the grid and update the labels.
- Show the same grid for postings asking 0–2 years of experience only: who competes for our juniors?
- Draft a 100-word monthly note for our hiring managers on rival hiring for their roles, using only these figures.
- Re-run next month with the same windows and list only the cells whose label changed.

### Tips

- Give websites rather than names; large rivals often have several Draup records, and the website lands on the right one more often.
- A rival's tech or digital arm can post under its own name; check whether Draup lists one before concluding the rival has stopped hiring.
- Keep the same roles and windows every month, so labels stay comparable and the turn flag means something.
- Small cells are common for specialist roles at one company; read Thin cells as a presence check, not a trend.

## AI skills asked for in my roles

- **id:** `demand-ai-skills-roles`
- **What you get:** For up to 3 roles in one market: the share of postings that ask for AI, machine-learning or large-language-model skills this year vs last, a Mainstreaming / Growing / Flat / Fading label per role, and the employers leading AI-flavoured hiring for those roles.
- **Use it when:** Deciding whether to add AI skills to job ads, intake briefs or upskilling plans for roles you already hire (engineering, data, analytics and beyond). Use "AI hiring in my industry or company" for AI hiring across an industry or one company, "AI skills in non-tech job postings" for AI terms by department, and "Skills employers ask for in postings" for the full skill list of one role.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Data Engineer, Software Development Engineer, DevOps Engineer); Market (e.g. Toronto); AI terms (optional) (e.g. Generative AI, GenAI, LLM, Large Language Model, Machine Learning, Artificial Intelligence, Agentic); Context (optional) (e.g. we are rewriting our engineering job ads for 2027)

### Detailed prompt

```text
Act as my skills-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 3, e.g. Data Engineer, Software Development Engineer, DevOps Engineer]
- Market: [one city, metro or country, e.g. Toronto]
- AI terms (optional): [default: Artificial Intelligence, Generative AI, GenAI, Agentic AI, Machine Learning, Large Language Model, LLM, Natural Language Processing, Computer Vision, MLOps, Prompt Engineering]
- Context (optional): [e.g. "rewriting our engineering job ads for 2027"]

STEPS
1. Resolve each role and [Market] to Draup's exact names (a metro such as "Toronto Area, Canada", or a full country name), using the nearest role where a title isn't a Draup role. Say which names you used. First pass: 3 roles (8–10 lookups).
2. Per role, all postings: monthly postings for the 24 most recent complete months, re-sorted by date; sum the last 12 and the 12 before.
3. Per role, AI postings: the same monthly series limited to postings mentioning any AI term (one lookup covers both windows). AI share = AI postings ÷ all postings, per window; report the change in percentage points and AI postings' own growth %.
4. Employers, all roles together: the top 15 for AI-term postings, latest 12 months, job portals excluded. Drop job boards still listed, merge name variants, tag in-house, IT services or consulting, or staffing; keep 8.
5. Label per role, first match wins (editable defaults): No base = under 30 AI postings in the previous 12 months; Mainstreaming = share up 5+ points; Growing = up 1–4.9 points; Flat = between −1 and +1 point; Fading = down more than 1 point.
6. Sense check: the terms also match company boilerplate ("we use machine learning to…"). If a role whose title isn't AI-related shows an AI share above 50%, or one employer is far above its neighbours, call the share possibly inflated.

OUTPUT
- Bottom line: 2 sentences: how far AI skills have reached my roles and which role is moving fastest, and what that means for our job ads or upskilling.
- Recommended next step: one action (who, by when) and the figure behind it.
- "AI share by role": Role | All postings (last 12 months) | AI share, last 12 vs prior 12 (change in points) | AI postings growth | Label. Sorted by AI share.
- "Who leads AI-flavoured hiring": Employer | AI postings (last 12 months, my roles) | Type. Top 8.
- Gaps: a term match shows a posting mentions AI, not that it requires it; no AI pay premium or employee skills here. Check your own job ads and skills data.
- Detail: monthly AI and all-posting counts per role.

RULES
- Never add bare "AI" or "ML" as terms: they match unrelated text.
- Thin role = under 300 postings in the latest 12 months (editable default): label directional, never ranked first.
- Show AI share to one decimal; never round under 1% to zero.
- Staffing and IT-services firms often post for clients: never name one as the end employer.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings mentioning an AI term, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] (up to 3) in [Market]: share of postings asking for AI, machine-learning or LLM skills, last 12 months vs prior 12, a label per role, and the top employers for AI-flavoured postings in those roles.
```

### Follow-ups

- Show the same AI share for postings asking 0–2 years versus 5+ years: is AI a senior-only ask?
- For the role with the highest AI share, list the AI-related skills that appear most often in its postings.
- Add a 4th role and update the table.
- Draft three lines for our job ad on the AI skills to ask for, using only these figures. Check your Draup licence before publishing Draup data externally.
- Run the same roles in a second market and tell me whether the AI shift is local or general.

### Tips

- Use specific terms (Generative AI, LLM, Machine Learning); short terms such as AI also match words like "maintain".
- IT-services firms often lead AI-flavoured postings in engineering roles; the in-house employers lower down are usually the better benchmark for your own job ads.
- A rising share with falling total postings means AI is becoming a filter, not a growth driver: worth raising with hiring managers.
- Re-run every six months with the same terms, so the change in points stays comparable.

## Remote employers competing for a role

- **id:** `demand-remote-employers`
- **What you get:** The employers posting explicitly remote roles for one role across a country, this year vs last, with a New / Ramping / Steady / Slowing label each, and the explicitly remote share of all postings, so you know who competes with every local market for your candidates.
- **Use it when:** Losing candidates to remote offers, setting remote policy for a role, or (for agencies) finding clients that hire remotely. Use "Contract, part-time and remote mix" for the remote share next to work types in up to 3 markets, "Who is hiring this role most" for employers in one city, and "Remote and relocation pay zones" for pay by location.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Country (e.g. United States of America); My company (optional) (e.g. Northwind Health); Context (optional) (e.g. two of our last five analyst offers were declined for remote roles)

### Detailed prompt

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Analyst]
- Country: [full country name, e.g. United States of America]
- My company (optional): [website or name, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [e.g. "two of our last five analyst offers went to remote roles"]

STEPS
1. Resolve [Role] and [Country] to Draup's exact names (full country names such as "United States of America"; short forms can return nothing), using the nearest role where a title isn't a Draup role; resolve my company by website (reject similar-sounding companies Draup suggests; a subsidiary or other organisation: retry once by name, show both, ask me). Say which names you used. First pass: 6–8 lookups.
2. Remote share: the location-type split for the 12 most recent complete months and the 12 before. Explicitly remote ÷ all postings in each window, written "at least X%", with the change in points.
3. Remote employers: the top 30 employers posting explicitly remote roles for [Role] in [Country], both windows, job portals excluded. (Remote lists carry many boards.)
4. Clean: drop job boards, aggregators and remote-job sites still listed; merge group brands (a parent and its units) and name variants; tag in-house, IT services or consulting, or staffing. Match across windows; an employer absent before shows "below N" (the previous list's 30th count).
5. Label each cleaned employer, first match wins (editable defaults): New = below N before and now in the cleaned top 10; Ramping = up 50%+ with 20+ now; Slowing = down 30%+; Steady = the rest.
6. Pattern: the main industries in the cleaned top 15, one line.
7. My company: its remote postings, latest 12 months (one lookup), or "not posting remote".

OUTPUT
- Bottom line: 2 sentences: how much of this role's market is explicitly remote and who leads it, and what that means for our offer or remote policy.
- Recommended next step: one action (who, by when) and the figure behind it.
- "Remote share": one line: at least X% of postings explicitly remote, latest 12 months, vs Y% the year before.
- "Remote employers": Rank | Employer | Remote postings (last 12 months) | Change vs prior 12 | Label and type. Top 10, in-house first.
- "Pattern" and "Where we stand": one line each.
- Gaps: remote is a floor (many postings state no location type); no remote pay or hybrid policy. Check offer-decline reasons.
- Detail: cleaned ranks 11–20, merges and dropped boards.

RULES
- Never write "X% are remote" or quote a hybrid or on-site share.
- Remote share under 2% (editable default): say remote isn't a real factor here and show the top 5 only.
- A % change only at 20+ remote postings in the previous window; otherwise both counts. Gaps under 10% are a tie.
- Staffing firms post for unnamed clients: never name one as the competitor.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, country and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "explicitly remote postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Treat remote and hybrid shares as "at least X% explicitly remote"; don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Employers posting explicitly remote [Role] roles in [Country], last 12 months vs prior 12: cleaned top 10 with change and a New/Ramping/Steady/Slowing label, plus the explicitly remote share of postings and where [My company] stands.
```

### Follow-ups

- Show the same remote employer list for postings asking 5+ years of experience only.
- For the top 3 in-house remote employers, read their newest job ads with "What top employers' job ads ask for".
- Run the remote share for two related roles: is remote hiring specific to this role?
- Draft a short note for our leadership on remote competition for this role, using only these figures.
- Agencies: turn the ramping in-house remote employers into a client-lead list with their volumes.

### Tips

- Remote lists attract job boards and remote-job sites; expect to drop several names before the real employers show.
- Large groups often post under several units (a parent and its health-plan or tech brands); merged, they can move up the list a lot.
- A falling remote share with steady remote employers usually means local hiring grew, not that remote offers disappeared.
- Remote is under-reported in postings, so the real share of roles open to remote work is usually higher than the floor shown.

## Junior vs senior demand for my roles

- **id:** `demand-junior-senior`
- **What you get:** For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.
- **Use it when:** Setting graduate or apprentice intake, deciding whether to open junior roles, or explaining to leaders why junior candidates struggle. Use "Who is hiring entry-level talent" for one role's entry-level employers and titles, "How much experience postings ask for" to test one hiring manager's ask, and "Hire junior and train, or experienced?" for a build-or-buy call with pool size and pay.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Software Development Engineer, Data Analyst, DevOps Engineer, Cloud Engineer); Market (e.g. Bengaluru); Context (optional) (e.g. we are setting our 2027 graduate intake)

### Detailed prompt

```text
Act as my early-careers and workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4, e.g. Software Development Engineer, Data Analyst, DevOps Engineer, Cloud Engineer]
- Market: [one city, metro or country, e.g. Bengaluru]
- Context (optional): [e.g. "setting our 2027 graduate intake"]

STEPS
1. Resolve each role and [Market] to Draup's exact names (a metro such as "Bengaluru Area, India", or a full country name), using the nearest role where a title isn't a Draup role. Say which names you used. First pass: 4 roles (9–13 lookups).
2. Per role: the distribution of minimum years of experience required in postings for the 12 most recent complete months and for the 12 before (two lookups). Ignore values above 20 years as parsing noise. The base is postings stating a minimum.
3. Per role and window: junior share (0–2 years), mid share (3–4), senior share (5+) and Draup's median. Then junior postings' own growth % next to the growth of all postings stating a minimum.
4. Signal per role, first match wins (editable defaults): Thin = under 300 postings stating a minimum in either window; Junior squeeze = junior share down 2+ points; Junior opening = junior share up 2+ points; Senior shift = senior share up 3+ points; Stable = the rest.
5. Market read: if 3 or more roles share a signal, call it market-wide; otherwise name the role that differs most.

OUTPUT
- Bottom line: 2 sentences: whether junior demand for my roles is shrinking or holding, and what that means for our graduate intake.
- Recommended next step: one action (who, by when) and the figure behind it.
- "Junior and senior shares": Role | Open to 0–2 yrs, last 12 vs prior 12 (points) | Asking 5+ yrs, last 12 vs prior 12 (points) | Median years | Signal.
- "Junior volume": one line per role: junior postings, last 12 months, growth vs prior 12, against all postings stating a minimum.
- Gaps: years required is what employers write, not what hires have; many postings state no minimum. Check your own graduate conversion and junior hires.
- Detail: Years | Postings per role and window, in year order.

RULES
- Report shares in percentage points, never as % changes of a share.
- Shares are of postings stating a minimum; say so under the table.
- Never compare these shares with talent-pool figures.
- Missing window: signal "unknown"; never drop the role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings stating a minimum, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] (up to 4) in [Market]: share of postings open to 0–2 years and asking 5+ years, last 12 months vs prior 12, junior postings' growth, median years asked and a signal per role.
```

### Follow-ups

- For the role with a junior squeeze, run "Who is hiring entry-level talent" and tell me who still hires juniors.
- Show the same shares for two more markets for our biggest role.
- Add Draup's modelled pay for 0–2 years for each role.
- Draft a 120-word note for our early-careers budget meeting using only these figures.
- Show which job titles the 0–2-year postings use for the top role.

### Tips

- A falling junior share with steady junior volume usually means senior hiring grew, not that junior roles vanished; read both lines together.
- Engineering junior shares are often low in postings because graduate schemes recruit outside job boards; treat the share as a trend signal, not a size.
- Run the same roles every six months; a Junior squeeze two runs in a row is a stronger case for changing intake than one.

## Industry peers hiring my role, by hub

- **id:** `demand-industry-peers`
- **What you get:** For one role in up to 3 hub cities: how much of the hiring comes from your own industry, which industry peers are posting now, how that compares with your industry's share of the talent pool, and which other industries to recruit from.
- **Use it when:** You recruit in one industry (for example fintech or banking) across several cities and need to know whether your peers or other sectors are the real competition for a role, and which peers to watch. Use "Who is hiring this role most" for every employer posting the role in one market, "Talent with our industry experience" when the question is how many people already know your industry, and "Which industries hold the talent" for the full industry mix in one place.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Engineer); Hubs (e.g. London, Berlin, Lisbon); My industry (e.g. fintech and banking); Adjacent industry (optional) (e.g. insurance); My company (optional) (e.g. northwindhealth.com); Context (optional) (e.g. we avoid recruiting from consultancies)

### Detailed prompt

```text
Act as my recruiting market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Hubs: [up to 3 cities, e.g. London, Berlin, Lisbon — skip if you ran the start-here prompt]
- My industry: [e.g. fintech and banking]
- Adjacent industry (optional): [e.g. insurance]
- My company (optional): [website, e.g. northwindhealth.com, to keep us out of the lists — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we avoid recruiting from consultancies"]

STEPS
1. Resolve Role, Hubs and My company. Match My industry and Adjacent to Draup's industry names and say which were used; if My industry is fintech or payments, say Draup files these companies under banking & financial services.
2. Per hub, postings for Role (last 12 months, job boards excluded) by employer industry, unassigned included; show the unassigned share. Take my industry's and Adjacent's postings and their share of tagged postings (total minus unassigned), since Draup's pool shares exclude talent without an industry.
3. Per hub, the top 15 employers posting Role whose main industry is mine or Adjacent, job boards excluded. Drop my company and its group and staffing firms (unsure? mark "possible staffing"; mark generic or unclear names "unverified" and keep them out of the top 5), and merge one group's entities (e.g. a bank and its investment arm).
4. Per hub, the industry mix of the Role's talent pool: pool estimate, in-industry talent and share, and the three largest other industries (skip any Context rules out).
5. Read per hub, first match wins (editable defaults), comparing the in-industry share (My industry plus Adjacent, if given) of postings with its share of the pool:
   - "Unknown": fewer than 30 in-industry postings, or Draup marks every in-industry pool share as below its threshold; if only one is below, rate the combined share and name the thin one.
   - "Peers crowd the market": postings share at least 1.5× pool share.
   - "Peers hire below their share": postings share under two-thirds of pool share.
   - "Balanced": anything in between.

OUTPUT
- Bottom line: 2 sentences: the hub where my industry competes hardest for this role, and where cross-industry sourcing matters most.
- Recommended next step: one action (who targets which peers, by when) and the figure behind it.
- "Industry pressure by hub": Hub | In-industry postings (12 months, share of tagged postings) | In-industry talent (share of pool) | Read | Two biggest other industries in the pool.
- "Peers hiring now": one line per hub listing the top 5 in-industry employers and their postings (last 12 months).
- Gaps: postings carry the employer's main industry only; the industry mix blends profiles and postings; check your ATS for past hires' sources.
- Detail: employers 6–15 per hub; industry rows; possible staffing.

RULES
- If unassigned postings exceed a third of a hub's total (editable default), mark that hub's Read low confidence: unassigned postings can hide young firms in my industry.
- Posting counts and talent estimates are different measures: compare shares only, never divide one count by the other.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, and if still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Talent size is Draup's modelled estimate: show the pool's 95% range where given.
```

### Quick version

```text
For [Role] in [Hubs]: my industry's share of postings versus its share of the talent pool, the top industry peers posting now, and the two biggest other industries to recruit from in each hub.
```

### Follow-ups

- Run "Recruit from one target company" for the peer with the most postings in [Hub].
- Repeat this for [Second role] in the same hubs and show both roles side by side.
- Build a target list from the top recruit-from industry in [Hub] using "Target companies to source from".
- Compare the last 6 months of in-industry postings with the 6 months before, per hub.

### Tips

- Fintechs are often filed with banks; if a fintech you know is missing, look it up by website and check its industry tag.
- A hub where peers hire below their share is often a good place to pitch industry experience as a draw.
- Consultancies often lead posting counts; deciding up front whether to recruit from them keeps the recruit-from list useful.

## Monthly scorecard for my critical roles

- **id:** `demand-critical-roles-scorecard`
- **What you get:** One monthly page for up to 4 critical roles in one market: posting momentum against a year ago, hiring difficulty, your pay against the median, who is hiring now and an Act now / Watch / Hold priority for each role.
- **Use it when:** In the first week of each month, before the TA leadership or req-review meeting, when you need one view of where recruiter time and agency budget should move. Use "What changed this month for my role" for a deeper monthly brief on one role with news, "Triage my stalled reqs" when specific reqs are already stuck, "Demand grid for my roles and cities" when the same roles sit in several cities, and "Quarterly TA review with market context" at quarter end to set your own results against the market.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Place (e.g. Charlotte, North Carolina); Critical roles (e.g. Registered Nurse ×60, Respiratory Therapist ×8, Pharmacist ×3); Our pay (optional) (e.g. Registered Nurse USD 82,000); Context (optional) (e.g. respiratory reqs average 70 days open)

### Detailed prompt

```text
Act as my talent-acquisition operations analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one metro or country, e.g. Charlotte, North Carolina]
- Critical roles: [up to 4, with open reqs, e.g. Registered Nurse ×60, Respiratory Therapist ×8, Pharmacist ×3]
- Our pay (optional): [annual base per role, e.g. "Registered Nurse USD 82,000"]
- Context (optional): [e.g. "respiratory reqs average 70 days open"]

STEPS
1. Resolve the place. Over 4 roles, take the 4 with most open reqs; offer to continue. Run step 3 first to check roles: a role missing from its results wasn't recognised; look up only that role's closest Draup name, say which, and use it everywhere.
2. Monthly postings per role, 24 latest complete months, re-sorted by month. Momentum = last 3 months vs the same 3 a year earlier (%), both shown; add last 12 months vs the 12 before as context only.
3. Hiring difficulty, all roles in one pull, 0–10 (×10 if given 0–1), with band and top driver.
4. Base pay, all roles in one pull: median, 10th–90th, confidence, salaries behind it; Our pay as % of median.
5. Top 15 posting companies per role, latest 3 complete months, job portals excluded. Merge one group's sites, entities and brands (e.g. a health system's hospitals; ask if a name could be another organisation; mark generic names such as a place "unverified"). Staffing firms (travel too) get their own line; mark consulting or engineering firms hiring for client projects "(consulting)".

OUTPUT
- Bottom line: 2 sentences: which roles need action this month, and what it means for recruiter time and agency spend.
- Recommended next step: one action, owner, date and the number behind it.
- Table "Scorecard": Role (open reqs) | Momentum and status | Difficulty (0–10, band) | Our pay vs median | Priority. Act now first.
- Table "Who is hiring now": Role | Top 3 in-house hirers (postings, last 3 months) | Staffing share, top 15.
- What changed: up to 3 bullets (e.g. a new top-3 hirer, a status change).
- Gaps: postings, not hires; monthly counts include job-board reposts, the hirer list doesn't; no time-to-fill, vacancy or agency-spend data in Draup: add your days open per row.
- Detail: monthly counts, pay ranges, salaries.

RULES
- Status (first match wins; editable defaults): Not rated = under 100 postings in the last 12 months; Heating = momentum +10% or more; Cooling = −10% or less; else Steady.
- Priority (first match wins; editable defaults): Act now = High or Very High difficulty AND (Heating OR our pay under 95% of median); Watch = any one of those three; Hold = the rest. A missing score or pay makes that test "unknown", never passed; a Not rated role is at most Watch.
- Pay on under 30 salaries, Low confidence or a 10th or median matching the 90th is indicative and can't set a priority.
- Difficulty within 0.3 is a tie: don't call one role "the hardest".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data and say which name was used; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, and if still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services, engineering and consulting employers from companies hiring for themselves.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its top drivers, one location at a time.
- Pay is annual base pay in local currency (with USD at Draup's exchange rate), 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Monthly scorecard for [Critical roles] in [Place]: last 3 months' postings vs a year earlier, hiring difficulty, [Our pay] vs median, top 3 in-house hirers, staffing share, and an Act now / Watch / Hold priority per role.
```

### Follow-ups

- For the Act now role, explain each hiring-difficulty driver and give one lever per driver.
- Show the full ranked list of employers posting for the top Act now role over the last 3 months, with staffing firms on their own line.
- Turn this scorecard into a 5-bullet update for our CHRO and hiring leaders, keeping every number's window and unit.
- Add two more critical roles and rerun the scorecard in the same layout.
- For any role where our pay is under the median, recommend an offer range at our pay policy.

### Tips

- Save the first month's output and paste it in next month: the 'What changed' bullets are often the most useful part of the meeting.
- Put your own days-open and offer-decline numbers beside each row; a Heating role with rising days open usually needs a pay or spec decision, not more sourcing.
- If a big local employer appears under several hospital or legal-entity names, tell the assistant which names belong together once and it will merge them for the rest of the chat.
