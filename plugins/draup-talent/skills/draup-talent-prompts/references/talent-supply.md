# Talent supply

How many people do a role, where they sit, how fast the pool is growing and how experienced it is.

## How big is the talent pool?

- **id:** `supply-pool-size`
- **What you get:** Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are.
- **Use it when:** You need a fast, defensible answer to 'how many of these people are there, and is the pool growing?' for a hiring plan, a business case or a hiring-manager conversation. Use "Compare one role across cities" instead when you are choosing between two or more places.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC, HR Business Partner, Staffing & RPO Firms
- **Time:** 1–2 min
- **Inputs:** Role (e.g. Data Engineer); Place (e.g. Hyderabad); Hiring need (optional) (e.g. 60 hires in the next 12 months); Context (optional) (e.g. we already employ 40 data engineers in Pune)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Engineer]
- Place: [city, metro area or country, e.g. Hyderabad]
- Hiring need (optional): [how many, by when, e.g. 60 hires in the next 12 months]
- Context (optional): [anything else, e.g. "we already employ 40 data engineers in Pune"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used (e.g. Hyderabad → Hyderabad Area, India). If Draup holds two close roles, use the one that matches my title and name the other.
2. Pull Draup's talent-size estimate for the role in the place: estimate, 95% range, projected supply growth, relative standard error, profiles behind it and the refresh month.
3. If Place is a city or metro, pull the same estimate for its country in a separate lookup (a city and its country in one lookup return a single figure). Work out the place's share of the national pool and compare the two growth figures.
4. Pull the experience mix for the role in the place: % of Draup profiles by years of total experience, median experience and median tenure at current employer. Group the years into 0–2, 3–5, 6–10, 11–15 and 16+.
5. If I gave a Hiring need, express it as a share of the estimate and of the bottom of the 95% range.

OUTPUT
- Bottom line: 2 sentences: how many people there are (estimate and range), whether the pool is growing faster or slower than the country's, and what that means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "The pool": Measure | Value | Unit and window. Rows: estimate; 95% range; projected supply growth; share of the national pool; national projected growth; profiles behind the estimate; precision; last refreshed.
- "Experience and tenure": Years of experience | % of profiles (5 rows), then one line with median experience and median tenure and what they suggest (median tenure under about 3 years often signals a mobile pool; over 5, a settled one that needs a stronger pitch).
- Gaps: what Draup doesn't have here (growth history, since the growth figure is a forecast; who is open to a move; contractors outside the estimate) and what to check internally (your time-to-fill, offer-acceptance rate and referral yield for this role).
- Detail: the year-by-year experience mix.

RULES
- Mark the estimate "low precision" if the relative standard error is above 20% or the range runs more than 25% either side of the estimate (editable defaults); then lead with the range, not the point estimate.
- Call the Hiring need a stretch for one place if it is above 5% of the estimate or 10% of the bottom of the range (editable defaults), and suggest checking nearby cities.
- If the growth figure is missing, write "Not in Draup"; never infer growth from profile counts.
- Under about 100 profiles, call the experience mix directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
How many [Role] are there in [Place]? Give Draup's estimate with its 95% range, projected yearly growth against the national pool, the experience mix and median tenure, and whether [Hiring need] is realistic.
```

### Follow-ups

- Now compare the same role in [City 2] and [City 3] side by side.
- Split this pool into junior, mid and senior bands using Draup's experience cut-offs.
- Which industries hold most of these people, and which of those industries are hiring least?
- How many of these people also have [Skill]? Show how much the pool shrinks.
- Turn this into a three-line summary I can send the hiring manager.

### Tips

- Use the title your hiring managers use; if Draup holds it under a slightly different name, the answer tells you which name it used. If your title may not be a Draup role at all, run "Find Draup's role for our job title" first.
- Lead with the range rather than the single number when you present to finance or leadership; it answers 'how sure are you?' before anyone asks.
- A plan to hire more than about 5% of a city's pool in a year is often a sign to add a second city or widen the role.

## Compare supply across several roles

- **id:** `supply-compare-roles`
- **What you get:** A side-by-side view of 2–10 roles in one place: pool size with range, projected yearly growth, typical experience and the industries each role is concentrated in, so you can see which roles are thin and which compete for the same people.
- **Use it when:** You are choosing between job designs, planning a mixed team, or deciding which roles to hire versus build. Use "How big is the talent pool?" instead when you only need one role in depth, and "Size several roles across several places" when you are comparing places as well.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Cloud Engineer, DevOps Engineer, Site Reliability Engineer, Cyber Security Engineer); Place (e.g. Dublin); Context (optional) (e.g. we are deciding which of these to make our core platform hire)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–10 job titles, e.g. Cloud Engineer, DevOps Engineer, Site Reliability Engineer, Cyber Security Engineer]
- Place: [one city, metro area or country, e.g. Dublin]
- Context (optional): [e.g. "we are deciding which of these to make our core platform hire"]

STEPS
1. Resolve each role and the place to Draup's exact names and list them (e.g. Site Reliability Engineer → Site Reliability Engineer (SRE)). First pass: up to 5 roles; offer to run the rest.
2. Pull Draup's talent-size estimate for all the roles in the place in one lookup: estimate, 95% range, projected supply growth, relative standard error and profiles per role. Check every role came back.
3. Pull Draup's industry mix for the same roles in the place in one lookup: each role's top 3 industries with share and talent, and Draup's confidence rating for that role's mix.
4. For each role, pull the experience mix (one lookup per role, because roles pulled together are pooled into one answer): median experience and median tenure at current employer.
5. Rank the roles by estimate and by growth. Where two roles' 95% ranges overlap, treat their sizes as similar rather than ranking one above the other.

OUTPUT
- Bottom line: 2 sentences: which role has the deepest pool, which is thinnest or slowest-growing, and what that means for my hiring plan or role design.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Supply side by side": Role | Talent (95% range) | Growth/yr (projected) | Median experience | Top industry (share). Largest pool first.
- "Who else wants them": one line per role on its top 3 industries, then one line naming any roles that draw on the same industries (they compete for the same people, so hiring an adjacent role will not widen the pool much).
- Gaps: what Draup doesn't have here (how many people have held two of these titles, pay, current hiring demand) and what to check internally (your own moves between these roles, time-to-fill).
- Detail: relative standard error, profiles, median tenure and industry-mix confidence per role.

RULES
- Call a role "thin" if its estimate is under a quarter of the largest role's or under 500 people, and "slow-growing" if its projected growth is under half the group median (editable defaults).
- Show industry shares as Draup gives them (they already add up to about 100% per role); label industries Draup marks as below its threshold "small".
- Don't add the role estimates into one total unless I ask; if I do, say that people move between these titles, so the sum overstates distinct people.
- If a role's industry mix has a low confidence rating, call its split indicative. Call experience medians resting on under about 100 profiles directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Experience breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare Draup talent supply for [Roles] in [Place]: pool size with 95% range, projected yearly growth, median experience and top 3 industries per role. Flag thin or slow-growing roles and roles that compete for the same people.
```

### Follow-ups

- For the thinnest role, which industries hold the talent and which of them are hiring least?
- Run the same comparison in [Second place] and show where the ranking changes.
- Size the thinnest role with and without [Skill] as a must-have.
- Split the two largest roles into junior, mid and senior bands.

### Tips

- Compare roles you could realistically substitute for one another; very different roles give a ranking but not a decision.
- Overlapping ranges mean two pools are about the same size, so a small gap shouldn't decide a job design.
- Draup's role names sometimes carry an abbreviation in brackets; the answer lists the exact names it used so you can reuse them.

## Compare one role across cities

- **id:** `supply-compare-cities`
- **What you get:** A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged.
- **Use it when:** You already have a shortlist of places (in one country or several) and need a like-for-like supply comparison. Use "Where the talent sits in a country" instead when you don't yet know which cities to consider, and "Size several roles across several places" when several roles must be sized at once.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Java Developer); Places (e.g. Kraków, Guadalajara, Manila, Vietnam); Hiring need (optional) (e.g. 35 hires in 18 months); Context (optional) (e.g. shortlist for a 120-person engineering centre)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Java Developer]
- Places: [2–6 cities, metro areas or countries, e.g. Kraków, Guadalajara, Manila, Vietnam]
- Hiring need (optional): [e.g. 35 hires in 18 months]
- Context (optional): [e.g. "shortlist for a 120-person engineering centre"]

STEPS
1. Resolve the role and each place to Draup's exact names and list them (e.g. Manila → National Capital Region, Philippines). If a city resolves only to its country, use the country, label the row "country-level" and say so. First pass: up to 5 places (about 12 lookups); offer to run the rest.
2. For each place separately, pull Draup's talent-size estimate: estimate, 95% range, projected supply growth, relative standard error and profiles. Pull places one at a time: a combined pull adds them together.
3. For each place, pull the experience mix: median experience, median tenure at current employer, and % of profiles with 0–2 years and with 10 or more years.
4. Rank the places by estimate, show each as a multiple of the smallest, and note where 95% ranges overlap. If I gave a Hiring need, show it as a share of each place's estimate; above 5% is a stretch (editable default).

OUTPUT
- Bottom line: 2 sentences: which place has the deepest and which the fastest-growing pool for the role, and what that means for my shortlist.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Side by side": Place (level) | Talent (95% range; × smallest) | Growth/yr (projected) | Median experience | Median tenure. Largest first.
- "What stands out": 3 bullets: deepest pool, fastest growth, and the most junior or most senior pool, each with its number and what it means for the kind of team I can build there.
- Gaps: what supply data doesn't cover here (pay, cost of living, competition for the same people, real estate, incentives) and what to check internally (where your current team, leaders and clients are).
- Detail: relative standard error, profiles, and the 0–2 and 10+ year shares per place.

RULES
- Mark a place "low precision" if its relative standard error is above 20% (editable default); show "approx." next to its numbers and don't name it the winner on size alone.
- If a place has no growth figure, write "Not in Draup" and leave it out of the growth ranking.
- Keep country-level rows in the table but don't rank them against metros: a national pool isn't comparable with a city pool.
- Treat growth differences under 1 percentage point, and sizes with overlapping ranges, as similar (editable default). Call a place's experience mix directional if it rests on fewer than about 100 profiles (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Experience breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare Draup talent supply for [Role] across [Places]: pool size with 95% range, projected yearly growth, median experience and median tenure, ranked largest first. Flag low-precision and country-level rows.
```

### Follow-ups

- Add median annual base pay for the role in each of these places, with Draup's 10th–90th range and confidence.
- For the top two places, compare the pool with job postings in the last 12 months.
- Within [Country], which other cities hold this talent?
- Split the pool in [Place] into junior, mid and senior bands.

### Tips

- Compare like with like: metros with metros. A country row is useful context but not a fair contest with a city.
- A wide range or a low-precision flag usually means a small pool; check with local recruiters before shortlisting on it.
- Median tenure is a useful mobility hint: a long-tenured pool often needs a stronger pitch to move.

## Size several roles across several places

- **id:** `supply-role-city-grid`
- **What you get:** One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan.
- **Use it when:** You are planning a multi-role team across several candidate locations and want every role-place pool in one view instead of five separate runs. Use "Compare one role across cities" instead when one role matters most and you want experience and tenure for each place, and "Which cities can absorb our hiring?" when the hiring number is fixed and you want a scored city recommendation.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Data Engineer, DevOps Engineer, Cyber Security Analyst); Places (e.g. Kuala Lumpur, Bucharest, Lisbon, Romania); Hiring plan (optional) (e.g. 20 Data Engineers, 10 DevOps Engineers in 18 months); Context (optional) (e.g. choosing where to put a 40-person data and security team)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–5 job titles, e.g. Data Engineer, DevOps Engineer, Cyber Security Analyst]
- Places: [2–5 cities, metro areas or countries, e.g. Kuala Lumpur, Bucharest, Lisbon, Romania]
- Hiring plan (optional): [hires per role, e.g. 20 Data Engineers, 10 DevOps Engineers in 18 months]
- Context (optional): [e.g. "choosing where to put a 40-person data and security team"]

STEPS
1. Resolve every role and place to Draup's exact names and list them (e.g. Kuala Lumpur → Federal Territory of Kuala Lumpur, Malaysia). If a city resolves only to its country, use the country and label it country-level. First pass: 5 roles × 5 places (one lookup per place, plus name lookups); offer to run the rest.
2. For each place separately, pull Draup's talent-size estimate for all the roles in one lookup: estimate, 95% range, projected supply growth, relative standard error and profiles per role. Pull places one at a time: a combined pull adds the places together. Check that every role came back in every place.
3. Build the grid (rows = roles, columns = places); mark low-precision cells and cells with no growth figure.
4. For each role, name the deepest and the thinnest place, and its total across city-level places only (never add a country to its own cities).
5. If I gave a Hiring plan, show each role's hires as a share of each place's estimate; above 5% is a stretch (editable default).

OUTPUT
- Bottom line: 2 sentences: which place offers the most depth across my roles, which role-place cell is thinnest, and what that means for where each role should sit.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Supply grid": Role | up to 4 places as columns, each cell the estimate, * if low precision. Roles with the largest city-level total first; a fifth place goes under Detail.
- "Where each role fits": one line per role: deepest place (estimate, projected growth), thinnest place, and with a Hiring plan a fit or stretch verdict per place.
- Gaps: what supply data doesn't cover (pay, hiring difficulty, competition, people moving between these titles) and what to check internally (where your teams and managers sit, time-to-fill by site).
- Detail: 95% range, projected growth, relative standard error and profiles for every cell, plus any fifth place.

RULES
- Mark a cell low precision (*) if its relative standard error is above 20% or fewer than about 100 profiles sit behind it (editable defaults); never name it the deepest on size alone. If Draup shows a cell as "< 50" or below its profile count, write "not sized", never call it the thinnest, and try the nearest role once.
- Treat cells with overlapping 95% ranges as similar.
- Keep country columns as context; never rank them against cities.
- Never add different roles into one headcount: people move between these titles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build a Draup supply grid for [Roles] across [Places]: talent estimate per role and place with 95% range and projected yearly growth, deepest and thinnest place per role, and whether [Hiring plan] fits each pool.
```

### Follow-ups

- Add Draup's hiring-difficulty score to every cell of the grid, one place at a time.
- Add median annual base pay for each role in each place, with Draup's 10th–90th range and confidence.
- For the thinnest role-place cell, which industries hold that talent and how many people work in each?
- Split [Role] in the deepest place into junior, mid and senior bands.
- Compare these pools with job postings in the last 12 months to see which cells are most contested.

### Tips

- List the roles you are least flexible on first; the grid then shows quickly which places can carry them.
- A place that is deep for one role and thin for another often suits a split team rather than one hub.
- Keep the same role and place names across quarterly runs so the grids stay comparable.

## Where the talent sits in a country

- **id:** `supply-country-hotspots`
- **What you get:** A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs.
- **Use it when:** You know the country but not the cities: site selection, a second hub, or where to point sourcing. Use "Cheaper second-tier cities in a country" instead when you already have a hub and want lower-cost alternatives to it, "Find easier cities for a hard role" when hiring difficulty is the problem, "Which cities can absorb our hiring?" when a fixed hiring number must fit, and "Where a skill clusters in a country" when a skill, not the title, defines the hire.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Country (e.g. Germany); Cities to check (optional) (e.g. Leipzig); Context (optional) (e.g. open to a second site outside our Munich office)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Scientist]
- Country: [e.g. Germany]
- Cities to check (optional): [metros you already have in mind, e.g. Leipzig]
- Context (optional): [e.g. "open to a second site outside our Munich office"]

STEPS
1. Resolve the role, country and any Cities to check to Draup's exact names and say which were used.
2. Pull Draup's national talent-size estimate for the role: estimate, 95% range and projected supply growth.
3. Pull Draup's ranked list of metros for the role in the country, 10 rows: talent and median annual base pay per metro. Ignore any difficulty score; if fewer than 10 come back, say so.
4. Work out each metro's share of the national estimate, the combined share of the top 3 and the top 10, and each metro's median pay against the largest metro (%).
5. For the top 3 metros and any Cities to check, pull the metro estimate for its 95% range and projected growth (one lookup per metro). Show a named city outside the top 10 in a separate row.
6. Pull pay detail for the listed metros, Cities to check and the country in one lookup: 10th–90th percentile and Draup's confidence level.

OUTPUT
- Bottom line: 2 sentences: where the talent is concentrated, how much, and the best-value sizeable alternative to the largest metro, or that Draup's pay data can't name one.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Top metros": Rank | Metro | Talent (share of country) | Median base pay, local (USD) | Pay vs no. 1. Up to 10 rows.
- "Concentration and growth": one line: top 3 hold X%, top 10 hold Y%, and the rest of the country Z%; then the top 3 metros' 95% range and projected growth against the national figure.
- Gaps: what Draup doesn't show (relocation appetite, office costs, local competition) and what to check internally (where your employees and managers live).
- Detail: 10th–90th percentile and confidence for each metro and the country.

RULES
- Call the market concentrated if the largest metro holds over 40% of the national estimate (editable default).
- A sizeable alternative holds at least 10% of the largest metro's talent with median base pay at least 10% lower (editable defaults); name the best one and point to "Cheaper second-tier cities in a country" for the full screen.
- Satellite cities overlap their main city: say so; never count them as separate options.
- Pay is not comparable if it is low confidence, repeats exactly across several metros, or sits over 40% from the country median (editable default): write "not comparable" under Pay vs no. 1 and name no alternative from it. If the largest metro's own pay is not comparable, compare metros with the country median instead and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where in [Country] do [Role] work? Rank the top 10 metros by Draup talent size with share of the national pool and median base pay, show how concentrated it is, and growth in the top 3.
```

### Follow-ups

- For the top 3 metros, compare the pool with job postings in the last 12 months to see where competition is highest.
- Which cheaper cities hold at least 10% of [Largest metro]'s talent? Show pay savings and growth.
- Profile the talent in [Metro]: top current employers, schools and certifications, in aggregate.
- Repeat this for [Second role] and show which metros hold both roles in depth.

### Tips

- If one metro holds most of the country's talent, a second site elsewhere usually depends on relocation or remote hiring.
- Pay here is a metro median for context; if several cities show the same figure, treat it as a placeholder, and for offers use a pay benchmark with the full range and confidence.
- Name any city you already favour in Cities to check; the answer shows its figures even if it misses the top 10.

## Junior, mid and senior availability

- **id:** `supply-seniority-mix`
- **What you get:** How a role's pool splits into Draup's junior, mid and senior experience bands (people and share in each), plus your own target level, with tenure and a clear call on which level is scarce.
- **Use it when:** You are setting the level for a requisition, planning a pyramid, or a hiring manager insists on 'senior only'. Use "How big is the talent pool?" instead when you only need the overall size and growth, and "Compare the senior bench across cities" to compare senior depth across a shortlist of places.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Product Manager); Place (e.g. Bengaluru); Level I need (optional) (e.g. 5–8 years); Hiring need (optional) (e.g. 25 hires this year)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Product Manager]
- Place: [city, metro area or country, e.g. Bengaluru]
- Level I need (optional): [years of experience, e.g. 5–8 years]
- Hiring need (optional): [e.g. 25 hires this year]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Pull Draup's experience cut-offs for the role in the place: a lower and an upper cut-off, in years. Set Junior = 0 to (lower cut-off − 1) years, Mid = lower cut-off to (upper cut-off − 1), Senior = upper cut-off and above (use 40 years as the top so people past 20 years count). Print the cut-offs; they differ by role and place. If I gave a Level, add it as a fourth row.
3. Pull the all-experience talent estimate: estimate, 95% range, projected supply growth.
4. Pull the talent estimate filtered to each band's years, one lookup per band. These come with a range but no growth figure.
5. Pull the experience mix: % of Draup profiles by year of total experience, median experience and median tenure at current employer.
6. Work out each band's share of the total estimate. The bands should add up to the total; show any difference as "not banded" (rounding between separate estimates).

OUTPUT
- Bottom line: 2 sentences: which level is easiest and which hardest to find, and what that means for how I set this requisition or team pyramid.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Availability by level": Band (years) | Talent (95% range) | Share of pool | Verdict. Rows: Junior, Mid, Senior, my Level, Not banded.
- "Shape of the pool": median experience, median tenure, share of profiles with 20+ years, and the year where profiles peak; one line on what this means (a pool that peaks early has plenty of people to grow; one that peaks late has a deep bench but fewer juniors).
- Gaps: what Draup doesn't have (pay by level, promotion speed, how titles map to your grades) and what to check internally (leveling guide, internal bench, offer declines by level).
- Detail: the year-by-year experience mix.

RULES
- Call a band scarce if it holds under 15% of the pool or fewer than 300 people (editable defaults).
- If my Level is scarce and the band below it is at least twice as large, suggest hiring one band lower and building, and say how many more people that opens up.
- If Hiring need is set, show it as a share of my Level's estimate (or the closest band's); above 10% is a stretch (editable default).
- Band estimates come from the same model as the total; present them as an estimated split, never as independent counts, and never mix them with profile counts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "years of total experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Split the Draup talent pool for [Role] in [Place] into junior, mid and senior bands (Draup's cut-offs) plus [Level I need]: people and share per band, median experience and tenure, and which level is scarce.
```

### Follow-ups

- What does each band earn? Show modelled median base pay by experience band in [Place].
- Compare the senior band in [Place] with [City 2] and [City 3].
- If we hire one band lower, which skills should we test for and which can we train?
- Show the same split for [Second role] so I can plan a mixed team.

### Tips

- Draup's band cut-offs move with the role and city, so quote levels in years rather than in level names when you brief hiring managers.
- Senior scarcity is common; hiring one band lower and building is often faster than waiting for the perfect profile.
- Map Junior, Mid and Senior to your own grades before sharing; the same years can mean different titles at different employers.

## Compare the senior bench across cities

- **id:** `supply-senior-bench`
- **What you get:** For one role across up to 5 places: how many experienced people sit in one common senior band, what share of each pool that is, and a deep, workable or thin verdict for staffing leads and managers.
- **Use it when:** Your site or hub decision depends on leads and managers rather than total headcount, and you have a shortlist of places. Use "Junior, mid and senior availability" instead for the full junior-to-senior split in one place, and "Compare one role across cities" for total pools with experience and tenure medians.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cloud Engineer); Places (e.g. Toronto, Manchester, Kuala Lumpur); Senior band (optional) (e.g. 12+ years); Senior hires (optional) (e.g. 6 in the next 12 months); Context (optional) (e.g. the hub needs its own leads)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Cloud Engineer]
- Places: [2–5 cities or metro areas, e.g. Toronto, Manchester, Kuala Lumpur]
- Senior band (optional): [years of experience, e.g. 12+ years; default: Draup's upper cut-off for the first place]
- Senior hires (optional): [leads and managers you need, e.g. 6 in the next 12 months]
- Context (optional): [e.g. "the hub needs its own leads"]

STEPS
1. Resolve the role and each place to Draup's exact names. First pass: up to 5 places.
2. If I gave no Senior band, pull Draup's experience cut-offs for the role in the first place and use its upper cut-off and above as the senior band, with 40 years as the top so people past 20 count (if that cut-off is 20 or more, ask me). Apply it to every place and print it.
3. Pull Draup's all-experience talent estimate for the role in every place in one lookup. Ignore any rate it returns.
4. For each place separately, pull the talent estimate filtered to the senior band: estimate, 95% range and the number of Draup profiles behind it.
5. Work out each place's senior estimate as a share of its all-experience estimate, rank the places by senior estimate and show each as a multiple of the smallest. If I gave Senior hires, show them as a share of each place's senior estimate.

OUTPUT
- Bottom line: 2 sentences: which place has the deepest senior bench, where seniors are scarce, and what that means for where leads and managers should sit.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Senior bench": Place | Senior talent (95% range) | Share of the place's pool | × smallest | Verdict. Largest first.
- "What it means": 3 bullets: deepest senior bench, largest senior share (a mature market) and smallest senior share (a younger market that may need leaders moved in), each with its number; if the shares sit within 3 percentage points (editable default), say the markets are alike instead.
- Gaps: what Draup doesn't show (who has managed people, how titles map to your grades, senior pay) and what to check internally (your leveling guide, internal successors, leaders willing to relocate).
- Detail: the band, the first place's two cut-offs, each place's all-experience estimate and the profiles behind each senior estimate.

RULES
- Verdict: Thin if the senior estimate is under 150 people or Senior hires exceed 10% of it; Deep if it is over 500 and Senior hires are under 3% of it; otherwise Workable (editable defaults).
- Call a senior estimate directional if fewer than about 100 profiles sit behind it, and too small to size if Draup masks the profile count.
- Senior estimates are a split of the same model's total, not independent counts: never mix them with profile counts or attach the role's growth figure.
- Use one band for every place.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "years of total experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range. Experience filters shrink the pool and remove the growth figure: say which band was applied.
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] across [Places], how deep is the senior bench? Use one experience band ([Senior band] or Draup's cut-off) everywhere: senior talent with 95% range, share of each pool, and a deep, workable or thin verdict.
```

### Follow-ups

- Show each place's own experience cut-offs and say whether the ranking changes with them.
- Add the modelled median base pay for the senior band in each place.
- Rerun with an 8–12 year band to see the lead-level pool rather than the most experienced people.
- For the place with the thinnest bench, which nearby cities hold more senior talent for this role?

### Tips

- Quote the band in years when you brief hiring managers; 'senior' means different years in different markets.
- A place with a small senior share can still work if you move a few leaders in from an existing site.
- Senior benches are often thin in fast-growing markets, because most people there are early in their careers.

## Can each place staff our team pyramid?

- **id:** `supply-team-pyramid`
- **What you get:** For a planned team shape (roles × junior, mid and senior targets) in 2–3 places, the share of each level's local pool your targets would take, a Can staff / Staff with changes / Can't staff call per place, and the band or place swap that fixes each stretched cell.
- **Use it when:** A new team or hub has a planned shape (for example 40 people at 60/30/10 junior, mid and senior) and you are choosing or defending the place. Use "Junior, mid and senior availability" for one role in one place, "Size several roles across several places" for all-experience pools with no team shape, and "Can this city staff our new centre?" when the city is chosen and timeline and competition matter.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Places (e.g. Lisbon, Pune, Kraków); Team shape (e.g. 40 people: 20 Data Engineers, 12 Data Scientists, 8 Cyber Security Engineers; 60% junior, 30% mid, 10% senior); Bands (optional) (e.g. Junior 0–3, Mid 4–8, Senior 9+ years); Context (optional) (e.g. Northwind Health is choosing where to stand up a data and security hub next year)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Places: [2–3 cities, metro areas or countries, e.g. Lisbon, Pune, Kraków]
- Team shape: [total, role mix and level split, e.g. "40 people: 20 Data Engineers, 12 Data Scientists, 8 Cyber Security Engineers; 60% junior, 30% mid, 10% senior"]
- Bands (optional): [years of experience per level; default Junior 0–3, Mid 4–8, Senior 9+ (editable default)]
- Context (optional): [e.g. "Northwind Health is choosing where to stand up a data and security hub next year"]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used; a common title may not be a Draup role (e.g. Software Engineer → Software Development Engineer): use the nearest role and say so. First pass: 4 roles × 3 places; offer the rest.
2. Target per role and level = role count × level share, rounded to whole people so each role still adds up (or my counts as given). Print the target grid.
3. For each place separately (a combined pull adds places), pull the estimate for all roles once per band: estimate, 95% range, profiles. Use 40 years as the senior band's top so people past 20 count.
4. Share per cell = target ÷ that band's estimate in that place.
5. One call per cell, first match wins: "Not sized" ("< 50", masked or no estimate); "Stretch" (over 10%); "Tight" (3–10%); else "Comfortable" (editable defaults). Add "(directional)" under about 30 profiles.
6. Place verdict, first match wins: "Can't staff this shape" (3+ Stretch cells, or a Not sized cell holding 3+ hires); "Staff with changes" (any Stretch or Not sized cell); else "Can staff".
7. For each Stretch or Not sized cell, name the better fix: hire one band lower and grow into the level (only if that band is at least twice as large there), or move the cell to a listed place where it is Comfortable.

OUTPUT
- Bottom line: 2 sentences: which place can staff the pyramid as planned, and which level breaks it elsewhere.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "Place verdict": Place | Verdict | Stretch or not-sized cells | Thinnest cell (target vs talent) | Suggested fix.
- "Cells to fix": Role and level | Place | Target vs talent (95% range) | Share | Call. Largest share first.
- Gaps: what Draup doesn't show (pay by level, growth for banded pools, how Draup's years map to your grades) and what to check internally (internal transfers, offer acceptance by level).
- Detail: the full grid per place and the bands used.

RULES
- Same bands in every place; band estimates are a modelled split of each place's pool, not independent counts.
- Never add bands, roles or places together, or mix band estimates with profile counts.
- A Comfortable cell can still be slow where demand is heavy; suggest a difficulty check for Tight cells.
- A Not sized cell never counts as the easiest cell.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "years of total experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range. Experience filters shrink the pool and remove the growth figure: say which bands were applied.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Can [Places] staff [Team shape]? For each role and level, show our target as a share of the local pool in that experience band, call each place Can staff / Staff with changes / Can't staff, and suggest fixes.
```

### Follow-ups

- Rerun with the team shape at 70% junior, 20% mid and 10% senior and show which cells change.
- For the stretched cells, check hiring difficulty for those roles in each place.
- Add base pay for each role in each place so I can cost this pyramid.
- Turn this into a one-page note for the hub business case. Check your Draup licence before publishing Draup data externally.

### Tips

- Senior targets usually break first in younger markets; moving a few senior roles to an established hub often fixes the whole shape.
- Set bands to match your grade ladder before you run it; the default bands are a starting point, not your levels.
- A cell under 3% of its pool is usually comfortable, but a heavy hiring spike by others can still slow it down.

## Which industries hold the talent

- **id:** `supply-industries`
- **What you get:** The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools.
- **Use it when:** You want to widen sourcing beyond your own industry, or understand who you really compete with for a role. Use "Profile the talent pool" instead when you need employer-by-employer counts for the role itself, and "Talent with our industry experience" when you only need how many people already work in your industry, place by place.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Supply Chain Analyst); Place (e.g. Chicago); My industry (optional) (e.g. retail); Context (optional) (e.g. we keep losing finalists to consumer-goods companies)

### Detailed prompt

```text
Act as my talent-sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Supply Chain Analyst]
- Place: [city, metro area or country, e.g. Chicago]
- My industry (optional): [e.g. retail — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we keep losing finalists to consumer-goods companies"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used (e.g. Chicago → Greater Chicago Area, United States).
2. Pull Draup's industry mix for the role in the place: each industry's talent share and estimate, Draup's confidence rating and below-threshold flags.
3. Pull job postings for the role in the place, last 12 months, split by the hiring company's industry, leaving out job portals. Include the unclassified bucket in the total; compute each industry's share of classified postings and say what share was unclassified.
4. Match industries across the two lists (names differ only in capitalisation) and give each a verdict.
5. For the top 2 recruit-from industries (if fewer qualify, the highest talent-to-postings ratios, and say so), pull Draup's biggest employers in that industry in the place (Draup-tracked local workforce, all roles). Keep the top 8; drop universities, defunct or merged companies and duplicates, and flag parent and subsidiary listed separately.

OUTPUT
- Bottom line: 2 sentences: where the talent works, which industries to recruit from, and who I really compete with.
- Recommended next step: one concrete action (who builds a target list from which industry, by when) and the single number that justifies it.
- "Where the talent works vs who is hiring": Industry | Talent share | Talent | Postings share | Verdict. Top 10 by talent share.
- "Companies to recruit from": Industry | Top employers with Draup-tracked local workforce (all roles). Two lines.
- Gaps: what Draup doesn't have (each employer's count for this role, who is open to move, pay by industry; talent shares partly reflect postings, so gaps look smaller than they are) and what to check internally (where past hires and finalists came from).
- Detail: full industry list, the unclassified postings share, and the industry-mix confidence.

RULES
- Recruit-from pool: re-based talent share at least 1.3× its postings share and at least 5% of the re-based talent. Contested: postings share at least 1.3× its talent share. Otherwise balanced (editable defaults). Call ratios within 0.1 of a cut-off borderline; mark a recruit-from industry Draup flags below its threshold "small sample".
- Set IT services, professional services, product engineering services and staffing apart: they hire for clients. Leave these rows out of both the talent shares and the postings shares (re-base each to 100%) before giving the other industries verdicts.
- If My industry is set, show its row even outside the top 10 and say what share of all classified talent sits outside it (how much wider the pool gets).
- Employer lists count each company's whole local workforce: present them as places to look, never as counts of the role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "% of talent, Draup estimate"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that the role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say so, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Industry talent figures are Draup's modelled estimates with no range or growth figure; say so.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Separate IT-services and consulting employers from companies hiring for themselves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Place], which industries hold the talent and which post the jobs? Compare Draup's industry talent share with 12-month postings share, flag recruit-from and contested industries, and list top local employers in the best two.
```

### Follow-ups

- Build a target-company list from the top recruit-from industry, with one pitch angle for each company.
- Which employers in these industries are growing or shrinking their workforce?
- Repeat this for [City 2] and show where the industry mix differs.
- How many of these people work outside [My industry], and what skills do they bring that ours lack?

### Tips

- Industries that hold plenty of the talent but post few jobs are often the easiest places to recruit from.
- IT services and consulting firms often top the postings because they hire for clients; treat them as a separate competitor group.
- The employer lists show where to look; size the role at each company with your own sourcing tools before you commit a campaign.

## Talent with our industry experience

- **id:** `supply-industry-experience`
- **What you get:** For one role across up to 5 places: how many people already work in your industry (and adjacent ones), what share of each pool that is, where your industry ranks, and how much wider the pool gets if industry experience becomes a nice-to-have.
- **Use it when:** A hiring manager, client or regulator wants people who already know your industry, and you need to know how much that narrows the pool in each place. Use "Which industries hold the talent" instead when you want every industry in one place set against hiring demand to find recruit-from pools.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cyber Security Analyst); Places (e.g. Kuala Lumpur, Bucharest, Toronto); My industry (e.g. banking and financial services); Adjacent industries (optional) (e.g. insurance); Context (optional) (e.g. our regulator expects banking experience)

### Detailed prompt

```text
Act as my talent-sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Cyber Security Analyst]
- Places: [1–5 cities, metro areas or countries, e.g. Kuala Lumpur, Bucharest, Toronto]
- My industry: [e.g. banking and financial services — skip if you ran the start-here prompt]
- Adjacent industries (optional): [up to 2 industries whose experience transfers, e.g. insurance]
- Context (optional): [e.g. "our regulator expects banking experience"]

STEPS
1. Resolve the role and each place to Draup's exact names and say which were used. Match My industry and Adjacent industries to the industry names in Draup's mix (e.g. banking → banking & financial services). First pass: up to 5 places.
2. For each place separately, pull Draup's industry mix for the role: the role's total talent, each industry's talent and share, Draup's confidence rating for the mix and any below-threshold flags. Pull places one at a time: a combined pull blends them.
3. For each place, pull the role's talent-size estimate and 95% range.
4. For each place, take My industry's talent and share, the same with Adjacent industries added, and my industry's rank among all industries. Rank places by My industry's talent.
5. Name each place's two biggest industries other than mine and the adjacent ones.

OUTPUT
- Bottom line: 2 sentences: where the most people with my industry experience are, what share of each pool that is, and what it means for making industry experience a must-have.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Industry-experienced talent": Place | Role talent (95% range) | My industry: talent (share) | Plus adjacent: talent (share) | My industry's rank. Largest my-industry pool first.
- "If it's a nice-to-have": one line per place: the two biggest other industries with talent and share, and how many times wider the pool gets without the industry requirement (100 ÷ my industry's share).
- Gaps: what Draup doesn't show here (years in the industry, domain credentials, past employers' industries) and what to check internally (how past hires without it performed; what regulators or clients actually require).
- Detail: top 5 industries per place, each mix's confidence rating and below-threshold flags.

RULES
- Use each industry's talent figure and share as Draup gives them: shares are of classified talent (say so), so never multiply a share by the role total.
- If a mix's confidence rating is Low or Moderate, call that place's shares indicative. Label industries Draup flags below its threshold "small sample" and don't rank places on them.
- If my industry holds under 10% of a place's talent (editable default), suggest making industry experience a nice-to-have there.
- Mark IT services, professional services and staffing rows: their people may have worked on my industry's projects, but don't count them as my industry.
- Draup's mix blends where people work now with where postings are: call it an estimate of where the talent sits, not a count of past industry experience.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% of the role's talent"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range; industry splits carry no range or growth, so say so.
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Places], how many people work in [My industry], plus [Adjacent industries]? Show talent and share per place, my industry's rank, and how much wider the pool gets without the industry requirement.
```

### Follow-ups

- Build a target-company list of [My industry] employers in [Place], with one pitch angle for each.
- For the place with the most industry-experienced talent, split the pool into junior, mid and senior bands.
- Which skills would people from [Other industry] need to learn to do this role in [My industry]?
- Repeat this for [Second role] and show which place has the most industry-experienced people for both.

### Tips

- Industry experience often matters most for senior hires; check whether junior roles really need it before narrowing every requisition.
- IT services and consulting staff often work on client projects in your industry; ask about those projects at screening.
- Reuse Draup's industry names from the answer in follow-ups so the results stay comparable.

## Size a niche skill combination

- **id:** `supply-skill-combo`
- **What you get:** How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.
- **Use it when:** A hiring manager's must-have list looks too long, or you need to know whether a niche profile exists before you open the role. Use "How big is the talent pool?" instead when you need the role's overall pool without skill filters, and "Where a skill clusters in a country" to find which cities hold one scarce skill.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Machine Learning Engineer); Place (e.g. London); Must-have skills (e.g. PyTorch, Kubernetes, LangChain); Second place (optional) (e.g. Manchester)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Machine Learning Engineer]
- Place: [city, metro area or country, e.g. London]
- Must-have skills: [2–5 skills, e.g. PyTorch, Kubernetes, LangChain]
- Second place (optional): [e.g. Manchester]

STEPS
1. Resolve the role, place(s) and every skill to Draup's exact names and list them (e.g. LangChain → LangChain Framework). Pull Draup's skill list for the role first and match each skill to it; look up only the skills not on that list. A skill name Draup doesn't recognise distorts the count (in an all-skills search it can shrink the pool to almost nothing), so confirm every one before sizing. More than 5 skills: ask me which 5 are true must-haves.
2. Pull the base estimate for the role in the place with no skills: estimate, 95% range, projected supply growth.
3. For each skill on its own, pull the estimate with that one skill required (one lookup per skill).
4. Order the skills from most to least common. Pull the estimate requiring all skills so far, adding one skill at a time in that order: this is the waterfall.
5. Pull the estimate requiring any one of the skills.
6. If I named a Second place, pull its base and all-skills estimates only. Aim for 12 lookups or fewer; with 4 or more skills, offer the second place as a follow-up.

OUTPUT
- Bottom line: 2 sentences: how many people have the full combination, which skill is the bottleneck, and what relaxing it would add.
- Recommended next step: one concrete action for the hiring manager or recruiter (e.g. move one skill to nice-to-have before the intake meeting) and the single number that justifies it.
- "How the pool shrinks": Step | Skills required | Talent (95% range) | % of base. Rows: base, then each added skill (all required), then "any of the skills".
- "Skill by skill": Skill | Talent with this skill alone | % of base | Common or scarce.
- Gaps: what Draup doesn't have here (skill depth or recency, people who use a skill but don't list it, growth for skill-filtered pools) and what to check internally (which skills your top performers actually use).
- Detail: second-place figures and the exact Draup skill names used.

RULES
- Call a skill scarce if under 20% of the base pool holds it, otherwise common (editable default). The bottleneck is the skill with the smallest stand-alone pool. If dropping it at least doubles the all-skills pool, recommend making it nice-to-have or train-after-hire (editable default).
- Call the combination niche if the all-skills pool is under 5% of the base or under 200 people (editable defaults). If Draup shows the profile count as masked or under 30, say the pool is too small to size reliably.
- Skill-filtered estimates have no growth figure; never apply the base growth to them.
- Skills filter Draup profiles and postings, not proven proficiency: call the result "people listing these skills".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% of base pool"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
In [Place], how many [Role] have all of [Must-have skills]? Show Draup's pool shrinking skill by skill, each skill on its own, any-of versus all-of, the bottleneck skill, and what dropping it would add.
```

### Follow-ups

- Which of these skills should we test for at interview, and which can we train in the first 90 days?
- Run the same combination in [City 2] and [City 3] and rank them.
- Show the pool if we swap [Skill] for [Adjacent skill].
- Write a must-have versus nice-to-have list for the hiring manager based on this.

### Tips

- List the skill you are least willing to drop first; the waterfall then shows the cost of every extra must-have.
- If the full combination leaves only a few hundred people, moving one skill to nice-to-have often multiplies the pool.
- Reuse the exact skill names from the answer when you rerun it; a misspelt skill can make a combination look far rarer than it really is.

## Supply against hiring demand

- **id:** `supply-vs-demand`
- **What you get:** For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth.
- **Use it when:** You need to know where a role is most contested before committing a hiring plan or a site, or why a requisition is stalling. Use "Compare one role across cities" instead when you only need supply, with experience and tenure.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Places (e.g. Warsaw, Kraków, Wrocław, Poland); Main place (optional) (e.g. Warsaw); Context (optional) (e.g. we need 30 analysts and are choosing a city)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Analyst]
- Places: [1–5 cities or metro areas, plus the country if useful, e.g. Warsaw, Kraków, Wrocław, Poland]
- Main place (optional): [the place to trend, e.g. Warsaw; default: the first place]
- Context (optional): [e.g. "we need 30 analysts and are choosing a city"]

STEPS
1. Resolve the role and each place to Draup's exact names and say which were used.
2. For each place separately, pull Draup's talent-size estimate: estimate, 95% range and projected supply growth (a combined pull adds places together). If a place has no growth figure, write "Not in Draup"; if it is the Main place, say the direction-of-travel line rests on postings only.
3. Pull Draup's postings by place for the role across all places in one lookup. Draup gives average monthly postings over the last 12 months: multiply by 12 for the 12-month figure and show both.
4. For each place, work out postings per 100 people in the pool (12-month postings ÷ estimate × 100) and its ratio to the group average (the simple average of the places' ratios, excluding any country row).
5. For the Main place, pull postings split by industry for two explicit 12-month windows ending last month (the latest 12 and the 12 before). Add up every row, including unclassified, to get each window's total and the change in %.

OUTPUT
- Bottom line: 2 sentences: where the role is most and least contested, and what that means for where and how fast I can hire.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Supply vs demand": Place | Talent (95% range) | Postings, last 12 months | Postings per 100 people | vs group average.
- "Direction of travel": for the Main place, projected supply growth beside the 12-month change in postings (state both windows), and one line on whether demand is outrunning supply or easing, naming the industry whose postings changed most (count in both windows).
- Gaps: postings are not hires (reposts and multi-city ads inflate them; cross-country ratios are rougher as posting habits differ) and there's no time-to-fill or applicant data; check your own applicants per opening and time-to-fill by place.
- Detail: average monthly postings per place and the two window totals (the Main place's annualised figure and window total differ slightly: their windows end on different dates).

RULES
- Tighter than the group: at least 1.25× the group average postings per 100 people; looser: 0.8× or less (editable defaults). Judge places against each other, not on the ratio alone.
- Never combine supply growth and demand change into one ratio: their windows differ.
- No postings row for a place means its name wasn't recognised: retry once; never show zero.
- A country row is a benchmark line, not ranked. With only one place, compare it with its country instead of a group average.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "people, Draup estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Places], set Draup's talent pool against job postings in the last 12 months: postings per 100 people, tighter or looser than the group, and demand change versus supply growth in [Main place].
```

### Follow-ups

- Which companies post the most jobs for this role in [Main place], with IT services and consultancies separated?
- Show monthly postings for the last 24 months in [Main place] so I can see the trend.
- For the tightest place, which industries hold the talent but are hiring least?
- Add Draup's hiring-difficulty score for each place, one place at a time.

### Tips

- Postings are a demand signal, not hires; compare places with each other rather than reading the ratio as an absolute.
- A city with a big pool but even more postings can be harder to hire in than a smaller, quieter one.
- Rerun this each quarter for your hardest roles; a widening gap between supply growth and demand is an early warning.

## Supply risk at our existing sites

- **id:** `supply-site-risk`
- **What you get:** A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first.
- **Use it when:** At an annual workforce or site review, or before committing more hiring to sites you already run. Use "Is our current site getting harder?" instead for a full health check of one site (difficulty, pay, demand and news), "Grow or shrink each of our sites" for a Grow, Hold or Reshape call on each site from several signals, and "Cheaper second-tier cities in a country" when you are looking for a new site.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, Talent Acquisition Leader, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Sites (e.g. Detroit, Greenville (South Carolina), Columbus (Ohio)); Critical roles (e.g. Embedded Software Engineer, Controls Engineer, PLC Programmer); Our headcount (optional) (e.g. Detroit: 40 embedded, 25 controls; Greenville: 12 controls); Context (optional) (e.g. Fabrikam Manufacturing plans to add a second shift in Greenville next year)

### Detailed prompt

```text
Act as my workforce-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Sites: [2–5 cities where we already employ people, e.g. Detroit, Greenville (South Carolina), Columbus (Ohio)]
- Critical roles: [up to 4 job titles, e.g. Embedded Software Engineer, Controls Engineer, PLC Programmer]
- Our headcount (optional): [per site and role, e.g. "Detroit: 40 embedded, 25 controls; Greenville: 12 controls"]
- Context (optional): [e.g. "Fabrikam Manufacturing plans to add a second shift in Greenville next year"]

STEPS
1. Resolve every site and role; common titles may not be Draup roles (e.g. Controls Engineer → Control Engineer): use the nearest role and say so. First pass: 4 sites × 4 roles (one lookup per site and per country, plus names and retries); offer the rest.
2. For each site separately, pull the talent estimate for all roles in one lookup: estimate, 95% range, projected supply growth, relative standard error, profiles. A combined pull adds sites together.
3. Pull the same roles once per country: the national baseline growth ("Not in Draup" where missing).
4. With headcount, work out our share of each site's estimate per role.
5. One flag per role-site cell, in this order; first match wins:
   a. Not sized ("< 50", masked or no estimate): Amber "verify"; show the nearest role's estimate in the reason, labelled "nearest role", without re-flagging.
   b. Shrinking (projected growth below 0): Red.
   c. We are the market (our headcount 10%+ of the estimate: Red; 5% to under 10%: Amber; editable defaults).
   d. Lagging (growth above 0 but under half the national figure; editable default; skip when national growth is 0, negative or missing): Amber.
   e. Unmeasured (no growth figure): Amber.
   f. Otherwise Green. Name any second flag in the reason.
6. Site rating: Red if any role is Red, Amber if any is Amber, else Green. Rank Red first, then by number of Ambers.

OUTPUT
- Bottom line: 2 sentences: which site and role carry the most supply risk and why, and what that means for where we keep hiring.
- Recommended next step: one concrete action (who, what, by when, e.g. "the Detroit HRBP reviews embedded-engineer succession this quarter") and the data point behind it.
- "Site risk": Site | Rating | Riskiest role | Flag and reason | Growth/yr (projected) vs national.
- "Cells to watch": Role | Site | Talent (95% range) | Our share | Flag. Red and Amber only, Red first.
- Gaps: what Draup doesn't show (your attrition and bench, why a pool shrinks; growth is a forecast) and what to check internally (attrition, time-to-fill, succession cover by site).
- Detail: the full grid per site and the national baseline.

RULES
- A shrinking forecast is a reason to review retention and succession, not proof people are leaving; say so.
- Mark low precision (relative standard error above 20% or under about 100 profiles; editable defaults) in the rating, e.g. "Red (low precision)".
- Without headcount, skip test c and say the read covers the market only.
- Never add different roles into one headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Label every figure city-level or country-level; if a city has no city-level data, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Critical roles] at our sites [Sites], rate supply risk Red/Amber/Green: pool size, projected yearly growth versus national, our [Our headcount] as a share of each pool, and pools Draup can't size. Name the site to act on first.
```

### Follow-ups

- For the Red site, run a full health check: hiring difficulty, pay versus national, the postings trend and local news.
- For [Role] at the Red site, which cheaper cities in the same country still hold enough of this talent?
- Split [Role] at [Site] into junior, mid and senior bands to see where the bench is thinnest.
- Turn this into a one-page site-risk note for our annual workforce review.

### Tips

- Run it with the same sites and roles each quarter; a Green cell turning Amber is often the earliest warning you'll get.
- Pair a 'we are the market' cell with your own attrition: if few people leave, the risk sits mostly in growth plans rather than retention.
- Where a pool can't be sized, the nearest large metro often shows the commuting pool; ask for it.

## Track our critical pools quarter on quarter

- **id:** `supply-quarterly-tracker`
- **What you get:** A quarter-on-quarter read of 4–6 critical role and place pools: each pool's movement with a "real change or noise" call against last quarter's 95% range, growth-forecast revisions, Draup's refresh dates, and ready-to-paste lines for next quarter.
- **Use it when:** Every quarter, for the handful of pools your plans depend on, or before a quarterly business or site review. Use "Supply risk at our existing sites" for a one-off Red/Amber/Green risk read with your headcount, "Size several roles across several places" for a first sizing with no history, and "Quarterly representation snapshot for key roles" for the gender view.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Pools to track (e.g. Data Engineer in Lisbon; Data Scientist in Lisbon; Cyber Security Engineer in Pune; Data Engineer in Poland); Last quarter's figures (optional) (e.g. Data Engineer, Lisbon: 2,400 (2,270–2,530), 9.1%/yr, 30 Aug); Context (optional) (e.g. Northwind Health reviews its Lisbon and Pune hubs every quarter)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Pools to track: [4–6 role and place pairs, e.g. Data Engineer in Lisbon; Cyber Security Engineer in Pune; Data Engineer in Poland]
- Last quarter's figures (optional): [last run's "Paste next quarter" lines, or per pair: estimate, 95% range, growth/yr (projected), run date, e.g. "Data Engineer, Lisbon: 2,400 (2,270–2,530), 9.1%/yr, 30 Aug"]
- Context (optional): [e.g. "Northwind Health reviews its Lisbon and Pune hubs every quarter"]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. A pair whose name resolves differently from last quarter is "not comparable". First pass: 6 pairs, up to 5 places; offer the rest.
2. Pull the talent estimate once per place for all its roles (never two places in one lookup; a combined pull adds them): estimate, 95% range, projected supply growth, relative standard error, profiles, and Draup's refresh dates for the estimate and the growth forecast.
3. Match each pair to last quarter's figures. With none pasted, call this the baseline run and skip to the "Paste next quarter" lines.
4. Change = new − old estimate, in people and %.
5. One call per pair; first match wins:
   a. "Not sized" ("< 50" or masked); say if it was sized last quarter.
   b. "No refresh": estimate unchanged and Draup's refresh date no later than last quarter's run.
   c. "Real rise" or "Real fall": new estimate outside last quarter's 95% range.
   d. No old range pasted: a 10%+ change is "Possible change", less is "Within noise (unverified)" (editable default).
   e. Otherwise "Within noise".
6. Forecast revision: growth/yr (projected) moved 1 percentage point or more, or changed sign: "Forecast revised up" or "down" (editable default). If Draup's growth refresh date hasn't moved, say so. Missing growth is "unknown", never zero.

OUTPUT
- Bottom line: 2 sentences: which pools really moved, which only wobbled, and what that means for our plans.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "Quarter on quarter": Pool (role, place) | Now (95% range) | Change vs last quarter | Call | Growth/yr now (vs last). Real changes first.
- "Paste next quarter": one line per pair, ready to copy: role | place | estimate | 95% range | growth/yr (projected) | today's date | Draup refresh month.
- Gaps: what Draup doesn't show (why a pool moved; growth is a forecast) and what to check internally (your attrition and time-to-fill for the same pools).
- Detail: each pair's relative standard error, profiles and refresh dates.

RULES
- If every pair in one country moves the same way after the same refresh, say it may be a data refresh, not a market shift.
- Mark low precision (relative standard error above 20% or under about 100 profiles; editable defaults), e.g. "Real fall (low precision)".
- Compare like with like: same role name, place level and filters as last quarter.
- Never add pools across roles or places.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people, Draup estimate"; "% a year, projected"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Track [Pools to track] against [Last quarter's figures]: each pool's change with a real-change-or-noise call (outside last quarter's 95% range), growth-forecast revisions and Draup's refresh dates, plus lines to paste next quarter.
```

### Follow-ups

- For the pool that really fell, split it into junior, mid and senior bands to see which level is thinning.
- For every Real fall, check whether hiring difficulty for that role and place has moved too.
- Add [Role] in [Place] to the tracker as a baseline row and give me the updated paste block.
- Turn this into a five-line note for our quarterly workforce review.

### Tips

- Keep the paste block with your quarterly pack; the read is only as good as last quarter's figures.
- A pool that moves inside its old range is usually noise; resist re-planning on it.
- When many pools move together straight after a Draup refresh, a methods or source update is often the cause; check one pool against your own data before acting.

## Where a skill clusters in a country

- **id:** `supply-skill-hotspots`
- **What you get:** For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities.
- **Use it when:** A skill, not the title, defines the hire (e.g. AUTOSAR for embedded engineers, a specific control platform for controls engineers) and you need to know which cities to source from or site in. Use "Where the talent sits in a country" for the role without a skill filter, and "Size a niche skill combination" to test several must-have skills in one place.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Location Strategy & GCC, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Embedded Software Engineer); Skill (e.g. AUTOSAR); Country (e.g. United States); Cities to check (optional) (e.g. Greenville (South Carolina)); Context (optional) (e.g. Fabrikam Manufacturing needs 8 AUTOSAR engineers for a vehicle-controls programme)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one job title, e.g. Embedded Software Engineer]
- Skill: [one skill or product, e.g. AUTOSAR]
- Country: [e.g. United States]
- Cities to check (optional): [up to 2, e.g. Greenville (South Carolina)]
- Context (optional): [e.g. "Fabrikam Manufacturing needs 8 AUTOSAR engineers"]

STEPS
1. Resolve Role, Skill, Country (in full) and any Cities to check. A product can map to several Draup skills (e.g. AUTOSAR → AUTOSAR Software, AUTOSAR Adaptive Platform): list them and count people listing any, unless I say otherwise.
2. Pull Draup's metro ranking for the role in the country twice (top 15), with and without the skill: the first only picks metros to size; the second gives each metro's role pool and median pay. Ignore any difficulty score.
3. Shortlist 4 metros: the top of the skill ranking, Cities to check replacing the lowest. Pull each one's estimate with the skill required (one lookup per metro): estimate, 95% range, profiles.
4. Pull the role's country estimate with and without the skill (two lookups).
5. Metro share = metro skill estimate ÷ metro role pool (step 2); national share = country skill estimate ÷ country role estimate; concentration = metro share ÷ national share.
6. Pull the role's base pay for the 4 metros and the country in one lookup; pay vs national = metro ÷ country median − 1 (role pay, not a skill premium).
7. Verdict per metro, first match wins: "Not sized" ("< 50" or masked); "Skill cluster" (concentration 2×+ and 50+ people listing the skill; editable defaults); "Big but diluted" (under 0.8×); else "In line with national".

OUTPUT
- Bottom line: 2 sentences: where the skill clusters and what that means for sourcing or siting.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Skill clusters": Metro | Listing the skill (95% range) | Share of role pool | Concentration | Verdict. Largest first.
- "Pay check": Metro | Median base pay (local, USD) | vs national | Confidence.
- Gaps: what Draup doesn't show (skill depth, unlisted use, growth for skill-filtered pools) and what to check internally (where your skill holders came from).
- Detail: both rankings (top 10), country figures, exact skill names.

RULES
- Never add metros into a national total or divide a metro's skill estimate by the country's.
- If over 20% of the role lists the skill nationally (editable default), call it common and rank metros by people listing it.
- Under about 30 profiles behind a skill estimate, call it directional, never a cluster.
- Identical medians across metros, a 10th percentile equal to the 90th, or Low confidence = placeholder pay: never rank on it.
- Call the result "people listing the skill", not proven proficiency.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people listing the skill, Draup estimate"; "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range. Skill filters shrink the pool and remove the growth figure: say which were applied.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Label every figure city-level or country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where in [Country] do [Role] who list [Skill] cluster? Size the skill pool in the top metros with range, its share of each metro's role pool versus national, median base pay, and recommend where to source.
```

### Follow-ups

- Run the same check for [Second skill] and show which metros hold both.
- For the top cluster, which employers do people listing this skill work for today?
- Split the people listing [Skill] in [Metro] into junior, mid and senior bands.
- Compare the top cluster with our current site for this role: pool, pay and how contested it is.

### Tips

- A metro with a modest role pool but a high concentration is often where the specialist employers sit, and where a targeted search pays off fastest.
- If a product has several editions or modules, decide up front whether any of them will do; it can change the answer a lot.
- Big hubs often rank first on raw numbers and low on concentration; look at both before you choose where to source.
- If most people in the role already list the skill, run "Where the talent sits in a country" instead; concentration adds little for a common skill.

## Compare a scarce skill across countries

- **id:** `supply-skill-countries`
- **What you get:** For one role and one skill across 3–5 countries, how many people list the skill, its share of each country's role pool, the role's national base pay in USD, and which country is deepest and which is best value.
- **Use it when:** A skill, not the title, decides the hire and the country is still open, for example a lakehouse team or a cloud-security platform team. Use "Where a skill clusters in a country" for metros inside one country, "Size a niche skill combination" for several must-have skills in one place, and "Source countries for international recruitment" when people will relocate to you.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Engineer); Skill (e.g. Databricks); Countries (e.g. Poland, Portugal, Romania, India); Context (optional) (e.g. Contoso Retail needs a 15-person lakehouse team and is open on country)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one job title, e.g. Data Engineer]
- Skill: [one skill or product, e.g. Databricks]
- Countries: [3–5, in full, e.g. Poland, Portugal, Romania, India]
- Context (optional): [e.g. "Contoso Retail needs a 15-person lakehouse team and is open on country"]

STEPS
1. Resolve Role, Skill and each country (in full, e.g. United Kingdom) and say which names were used. A product may carry another Draup name or map to several skills (e.g. Databricks may also appear as Databricks Lakehouse): list them and count people listing any. First pass: 4 countries; offer the rest.
2. For each country separately, pull the role's estimate twice: without the skill (estimate, 95% range, projected growth) and with it required (estimate, 95% range, profiles).
3. Skill share = skill estimate ÷ role estimate, same country only.
4. Pull the role's base pay for every country in one lookup: median (local and USD), 10th–90th percentile, confidence. Role pay, not a skill premium.
5. One call per country, first match wins: "Not sized" ("< 50" or masked); "Thin" (under 100 people listing the skill, or under about 30 profiles; editable defaults); "Deepest" (largest skill estimate, or a 95% range overlapping it); "Workable" (at least 25% of the deepest; editable default); else "Small".
6. Best value: among Deepest and Workable countries with comparable pay, the lowest USD median, with its gap to the dearest listed country (%). Low confidence or a 10th percentile equal to the 90th = not comparable: never pick on it.

OUTPUT
- Bottom line: 2 sentences: where the skill is deepest, where it is best value, and what that means for siting or sourcing.
- Recommended next step: one concrete action (who, what, by when) and the data point behind it.
- "Skill by country": Country | Listing the skill (95% range) | Share of role pool | Role pool (growth/yr, projected) | Call. Largest first.
- "Pay check": Country | Median base pay (local; USD) | 10th–90th percentile | Confidence | vs dearest (USD).
- Gaps: what Draup doesn't show (employer costs on top of base pay, skill depth, growth for skill-filtered pools, work permits) and what to check internally (employment-cost quotes, where your skill holders were hired).
- Detail: exact skill names, profiles behind each estimate, Draup's exchange rates.

RULES
- If over 20% of the role lists the skill in every country (editable default), call it common for the role and judge countries on people listing it and pay, not on share.
- Skill shares within 3 percentage points are a tie: say "no meaningful difference" (editable default).
- Never add countries together or divide one country's skill estimate by another's.
- Call the result "people listing the skill", not proven proficiency.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "people listing the skill, Draup estimate"; "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which were applied.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Label every figure country-level.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Role] who list [Skill] across [Countries]: people listing the skill with range, its share of each country's role pool, national median base pay in USD, and which country is deepest and best value.
```

### Follow-ups

- In the best-value country, which metros hold most of the people listing this skill?
- Run the same comparison for [Second skill] and show which countries hold both.
- Add hiring difficulty for the role in the top two countries.
- Turn this into a short country-choice note for our location steering group.

### Tips

- If the skill is common for the role, the decision usually comes down to pool size and pay; skill share adds little.
- Base pay gaps between countries are only part of cost; employer charges and benefits can narrow them a lot.
- Decide up front whether related products or editions count as the skill; it can change the ranking.

## Talent market report for one role

- **id:** `supply-talent-market-report`
- **What you get:** One shareable report on a role in one place: talent pool and projected growth, experience mix, hiring demand and its trend, base pay with range and confidence, hiring difficulty with its drivers, and the top employers hiring.
- **Use it when:** A leader, client or hiring manager asks for "supply, demand and median base pay" for a role and you want one document rather than three answers. Use "How big is the talent pool?" when you only need supply, "Hiring demand snapshot for one role" for demand alone, "Pay range for one role and city" for a pay benchmark to file, and "Supply against hiring demand" to compare the balance across several places.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner, Location Strategy & GCC, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Engineer); Place (e.g. Toronto); Context (optional) (e.g. for our VP Engineering; we plan 25 hires here next year)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job title, e.g. Data Engineer]
- Place: [one city, metro area or country, e.g. Toronto]
- Context (optional): [reader and purpose, e.g. "for our VP Engineering; we plan 25 hires here next year"]

STEPS (about 9 lookups)
1. Resolve Role and Place to Draup's exact names. If my title is not a Draup role, show the 2–3 closest and use the best match.
2. Supply: the talent pool for Role in Place: estimate, 95% range, projected supply growth, precision and refresh month. If Place is a city, pull its country in a separate lookup and work out the city's share of the national pool.
3. Experience mix: % of Draup profiles (not of the pool) by years of experience, grouped 0–2, 3–5, 6–10, 11–15 and 16+, with median experience and median tenure.
4. Pay, one lookup: Role's base pay in Place and in its country: median, 10th and 90th percentiles, confidence, salaries behind it and exchange rate.
5. Hiring difficulty for Role in Place: score, band and driver scores.
6. Demand: monthly job postings for Role in Place over the last 24 months, put in date order. Demand = the latest 12 months; trend = that total ÷ the 12 months before − 1: Rising above +10%, Falling below −10%, otherwise Flat (editable defaults).
7. Who is hiring: the 15 employers with the most postings for Role in Place, last 12 months. Leave out job boards, merge duplicate names, tag each as hiring for itself, IT services or staffing.

OUTPUT (a report I can forward; keep these headings)
- Bottom line: 2 sentences: how deep, how contested and how costly this market is.
- Recommended next step: who does what, by when, and the number behind it.
- Executive summary: 4 bullets (supply, demand, pay, difficulty), each with its number.
- "Market at a glance" table: Measure | Value | Unit, window or basis. Rows: talent pool (95% range); growth/yr (projected); share of national pool; postings, latest 12 months; demand trend; median base pay (local and USD); 10th–90th percentile; confidence and salaries; city vs national pay; hiring difficulty (band).
- "Who is hiring" table: Employer | Postings (12 months) | Type. Top 8.
- Experience and difficulty: one line each: the five bands with median experience and tenure; the top 2 difficulty drivers in plain words.
- Gaps: no time-to-fill, offer or pay-history data; growth is a forecast; postings are not hires; check your own applicant and offer data.
- Detail: monthly postings, driver scores, employers set aside.

RULES
- Pool range more than 25% either side of the estimate (editable default) = "low precision": lead with the range.
- Staffing and IT-services firms above half of the top 8: say demand is partly indirect.
- Latest month under half the monthly average: incomplete; leave it out of the trend.
- No city-level pay or difficulty: use the country's, labelled "country"; never blend the two.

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
- Job postings cover about the last 12 months. Leave out job boards, flag staffing firms, and separate IT-services employers from companies hiring for themselves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup talent market report for [Role] in [Place]: talent pool with 95% range and projected growth, experience mix, job postings in the last 12 months against the 12 before, median base pay with 10th–90th percentile, confidence and salaries behind it, hiring difficulty with top drivers, and the top 8 employers hiring. Start with a four-bullet executive summary. Base pay only.
```

### Follow-ups

- Run the same report for [Role] in [Second place] and put the two markets side by side.
- Split the pay section by experience: run "Pay by years of experience" for this role and place.
- Which skills do the top employers' postings ask for most? Add a short skills section.
- Turn this into a one-page brief for my leadership team. Check your Draup licence before publishing Draup data externally.

### Tips

- Use the title your hiring managers use; the report says which Draup role it landed on, and a near-miss title is the most common reason a section comes back thin.
- Read demand and difficulty together: falling postings with a High score often means a small pool, not a hot market.
- For a country, expect national figures throughout; add a city when the decision is about one site.
