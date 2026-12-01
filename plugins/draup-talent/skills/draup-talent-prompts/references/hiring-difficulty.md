# Hiring difficulty

How hard a role is to hire, why, and easier roles, cities or experience bars to try instead.

## Compare hiring difficulty across cities

- **id:** `difficulty-compare-places`
- **What you get:** One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first.
- **Use it when:** You're deciding where to open requisitions or add headcount for one role and already have a short list of places. Use "Difficulty heatmap: roles by places" when several roles are involved, and "Find easier cities for a hard role" when you don't have a city list yet.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); Places (e.g. Dallas, Toronto, Hyderabad); Hires needed (optional) (e.g. 6 in the next two quarters); Context (optional) (e.g. we already have a team of 12 in Toronto)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Places: [2–5 cities, or 2–5 countries, e.g. Dallas, Toronto, Hyderabad]
- Hires needed (optional): [e.g. 6 in the next two quarters]
- Context (optional): [e.g. "we already have a team of 12 in Toronto"]

STEPS
1. Resolve the role and places to Draup's exact names. Keep cities and countries in separate tables: Draup scores each against its own level.
2. Pull Draup's hiring-difficulty score for the role in each place, one place per lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band, plus its driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) (higher = more pressure).
3. Pull the talent pool in each place, one place per lookup (several places at once are added together): size, 95% range, projected supply growth per year.
4. Pull median annual base pay for all the places in one lookup.
5. Rank places easiest first. Scores within 0.3 are tied (editable default); break ties on the larger pool. If every place ties, say so and decide on pool, pay and stretch.
6. If I gave Hires needed, flag a place as a stretch when the hires exceed 2% of its pool (editable default).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the easiest and hardest place, and what that means for where I open the role.
- Recommended next step: one action (who, what, by when), and the figure that justifies it.
- Table "Difficulty by place", easiest first: Place | Score and band | Top 2 drivers | Talent pool (95% range) | Growth/yr (projected).
- Table "Base pay": Place | Median (local) | USD | 10th–90th percentile | Confidence.
- "What drives the gap": 3 bullets comparing the easiest and hardest place's driver scores; if all are tied, what separates them (pool, pay, stretch).
- "Stretch check" (if I gave Hires needed): one line per flagged place.
- Gaps: no time-to-fill, applicant or offer data in Draup; check your own applicant-tracking data.
- Detail: all driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) per place.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).
- If the easiest place is also the most expensive, or the cheapest, say so in the Bottom line.
- Low-confidence pay, a 10th percentile equal to the 90th, or the same median in several places is a placeholder: label it, never decide on it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

### Quick version

```text
How hard is [Role] to hire in [Places] (up to 5)? Draup's 0–10 difficulty score and band per place, top 2 drivers, talent pool with 95% range, projected growth per year and median base pay. Recommend where to hire first.
```

### Follow-ups

- Why is [Role] hard to hire in the hardest of these places? Explain each driver with evidence.
- Which adjacent roles would be easier to hire in the hardest place?
- Add [Another city] to the comparison and re-rank.
- Turn this into a five-line summary I can paste into our hiring-plan review.

### Tips

- Compare cities with cities and countries with countries: Draup scores each against its own level, so a country score next to city scores can mislead.
- A gap of a few tenths rarely matters on its own; for in-demand tech roles several hubs often tie, and pool size, pay and the stretch check then decide.
- Add Hires needed: a plan that would absorb a visible share of a small pool is often harder in practice than the score alone suggests.

## Difficulty heatmap: roles by places

- **id:** `difficulty-heatmap`
- **What you get:** A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells.
- **Use it when:** Planning a multi-site hiring plan or a new centre where several roles must be staffed. Use "Compare hiring difficulty across cities" for one role with pay and pool detail, "Rank open roles by hiring difficulty" for many roles in one site, and "Hardest roles across a company's sites" when the roles should come from one company's own postings.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Accountant, Financial Analyst, Payroll Administrator, Accounts Payable Administrator); Places (e.g. Manila, Krakow, Mexico City); Context (optional) (e.g. shortlisting a site for a 150-person finance centre)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–4 roles, e.g. Accountant, Financial Analyst, Payroll Administrator, Accounts Payable Administrator]
- Places: [2–4 cities, or 2–4 countries, e.g. Manila, Krakow, Mexico City]
- Context (optional): [e.g. "shortlisting a site for a 150-person finance centre"]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. Cities and countries go in separate grids: Draup scores cities against cities and countries against countries. Over 4 roles or 4 places: do the first 4 × 4 and offer to continue.
2. For each place, pull Draup's hiring-difficulty score for all the roles in one lookup (one lookup per place). Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band. A role missing from a place's answer is a "–" cell: "No Draup score".
3. For each place, pull the talent pool for all the roles in one lookup (size and 95% range), used to flag low-confidence cells and break ties.
4. Build the grid: rows = roles, columns = places, each cell = score and band letter (L, M, H, VH), e.g. "5.6 H". Add "*" to low-confidence cells.
5. For each role, name the easiest place (within 0.3 points is a tie, broken on the larger pool, editable default). For each place, give the average score across scored roles (say how many) and the count of High or Very High cells.
6. Give the top 2 drivers for the 3 hardest cells; if one driver tops all three, say so once and add the next one.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the easiest place overall and the role that is hard everywhere, and what that means for the site or hiring plan.
- Recommended next step: one action (who, what, by when), e.g. "Shortlist [place] and compare pay for the hardest role there this week", and the grid figure behind it.
- Table "Difficulty heatmap": Role | [Place 1] | [Place 2] | [Place 3] | [Place 4].
- Table "Place summary": Place | Average score (roles scored) | High or Very High cells | Easiest for.
- "Hardest cells": 3 bullets with drivers.
- Gaps: the score is relative, with no time-to-fill or cost data; pay, cost of living and site risk need their own checks.
- Detail: talent pool and growth/yr (projected) per cell; easiest place per role.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy. Leave "–" cells out of averages.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).
- Never average a city grid with a country grid.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
```

### Quick version

```text
Build a hiring-difficulty heatmap for [Roles] (up to 4) across [Places] (up to 4): Draup's 0–10 score and band per cell, easiest place per role, average per place and the drivers behind the 3 hardest cells.
```

### Follow-ups

- Compare base pay for these roles across the same places.
- Why is [hardest role] hard in [place]? Explain each driver with evidence.
- Add [Another place] and rebuild the grid.
- Turn the heatmap into a one-slide summary for the site-selection steering group.

### Tips

- Keep the grid to roles you will actually hire at volume; one niche role can dominate the averages.
- A role that is hard everywhere is a role problem, not a location problem: test adjacent roles or a training route.
- Read the place summary together with pay and site-risk checks before shortlisting.

## Find easier cities for a hard role

- **id:** `difficulty-easier-places`
- **What you get:** The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today.
- **Use it when:** A role is hard in your current city and you're open to remote hiring, a second site or relocation, but don't yet have a city list. Use "Compare hiring difficulty across cities" when you already know the places, and "Easier roles to hire instead" to keep the city and change the role. Use "Cheaper second-tier cities in a country" when cost, not difficulty, drives the move, and "Which cities can absorb our hiring?" when hiring volume does.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Embedded Software Engineer); Country (e.g. Germany); Current city (optional) (e.g. Munich); Number of metros to score (optional) (e.g. 6 (default))

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Embedded Software Engineer]
- Country: [one country, e.g. Germany]
- Current city (optional): [where the role is hard today, e.g. Munich]
- Number of metros to score (optional): [default 6]

STEPS
1. Resolve the role, country and current city to Draup's exact names.
2. Pull Draup's ranked list of the largest metros for the role in the country (top 8): pool and median base pay. Ignore any difficulty figure in this list: it is a different measure from the score below.
3. Pull Draup's hiring-difficulty score in each of the top 6 metros (or my number), one metro per lookup, plus the current city if missing. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band and top 2 drivers.
4. Pull median annual base pay for the same metros and the country in one lookup.
5. Rank scored metros easiest first (within 0.3 is a tie, broken on the larger pool; editable default). Shortlist up to 3 that score 0.5+ below the current city (or the hardest metro if none given) with a pool of at least 25% of the current city's (editable defaults).
6. Flag pay trade-offs: a shortlisted metro whose median base is 10%+ above the current city or the national median (editable default).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the easiest viable metro versus the current city, and what that means for remote hiring, a second site or, for on-site roles, relocation sourcing.
- Recommended next step: one action (who, what, by when), and the score and pool behind it.
- Table "Metros ranked by difficulty": Metro | Score and band | Talent pool | Median base (local, USD) | Confidence.
- "Shortlist": up to 3 metros, each with one line on why and any pay trade-off.
- Gaps: these figures describe the talent pool only, not cost of living, site risk or licensing rules between regions; Draup has no time-to-fill data.
- Detail: driver scores per metro; 10th–90th percentile pay per metro; metros with no score; the national median base.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy.
- Mark a score "low confidence" when its metro pool is under 50 (editable default).
- Rank metros only against metros; keep the country's own score out of it.
- Call a pay figure "indicative" when its confidence is low or its 10th–90th spread looks implausible; never let it decide the shortlist.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate. The metro list gives size only, with no range or growth figure: say so once; don't look them up metro by metro.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

### Quick version

```text
Where in [Country] is [Role] easiest to hire? Take Draup's largest metros for the role, score each on 0–10 difficulty, add pool and median base pay, and shortlist up to 3 cities easier than [Current city].
```

### Follow-ups

- Profile the top shortlisted city: cost of living, stability and top employers.
- Why is [Role] easier in [shortlisted metro]? Explain the drivers.
- Run the same search for [Second country].
- Draft a remote-eligible job ad aimed at [shortlisted metro]. Check your Draup licence before publishing Draup data externally.

### Tips

- Large pools aren't always easy: the biggest metro is often the most contested, so read score and pool together.
- A metro missing a score in the list usually has too little data for one; treat it as unknown, not easy.
- An easier city can still cost more; check the pay column before you promise savings.

## Rank open roles by hiring difficulty

- **id:** `difficulty-rank-open-roles`
- **What you get:** Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- **Use it when:** At a quarterly hiring-plan review or kickoff, when you must decide where recruiter time and agency budget go across many roles in one site. Use "Difficulty heatmap: roles by places" when the roles span several locations, "Why is this role hard to hire?" to dig into the hardest one, "Triage my stalled reqs" when reqs are already stuck and you need the fastest single fix for each, "Score a niche role Draup doesn't name" when a requisition title has no close Draup role, and "Set fill-time targets by role difficulty" to turn the same scores into agreed days-to-fill targets.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Location (e.g. Manchester, UK); Open roles (e.g. Software Development Engineer ×4, DevOps Engineer ×2, Payroll Administrator ×1); Recruiters (optional) (e.g. 3 recruiters); Context (optional) (e.g. agency budget for two roles this quarter)

### Detailed prompt

```text
Act as my recruiting-operations analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Location: [one city or country, e.g. Manchester, UK]
- Open roles: [up to 10, with openings, e.g. Software Development Engineer ×4, DevOps Engineer ×2, Payroll Administrator ×1]
- Recruiters (optional): [e.g. 3 recruiters]
- Context (optional): [e.g. "agency budget for two roles this quarter"]

STEPS
1. Resolve the location and roles to Draup's exact names. Map internal titles to the closest Draup role and flag approximate matches; if two roles fit one high-volume title, size both and keep the plausible pool. Over 10 roles: do the 10 with most openings first and offer to continue.
2. Pull Draup's hiring-difficulty score for all the roles in the location in one lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band. Keep the highest of its driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) as the main driver; if the same driver tops every role, say so once and show the second-highest instead.
3. Pull the talent pool for all the roles in one lookup: size, 95% range, projected supply growth per year.
4. Rank hardest first and group: Very High and High = Hard; Moderate = Medium; Low = Easy. Scores within 0.3 are tied (editable default): tied roles get the harder one's approach.
5. Effort split (editable default): weight = openings × score; share recruiter time by weight. If I gave Recruiters, show shares as recruiter equivalents.
6. Flag surprises (editable defaults): High or Very High on a pool over 5,000, or Moderate or Low on a pool under 200, with the driver that explains it.

OUTPUT (phone-first: 2 tables before Gaps)
- Bottom line: 2 sentences: the hardest requisitions, and what that means for recruiter staffing this quarter.
- Recommended next step: one action (who, what, by when) and the score behind it.
- Table "Requisitions ranked by difficulty": Rank | Role (openings) | Score and band | Main driver | Talent pool (95% range).
- Table "Where recruiter time should go": Role | Weight | Share of time | Suggested approach. Approach by band (editable default): Very High = specialist search partner or role redesign; High = dedicated sourcing and referrals; Moderate = job ads plus light sourcing; Low = job ads and internal mobility.
- "Surprises": up to 3 bullets.
- Gaps: no time-to-fill, applicant or offer data in Draup; adjust the split with your own pipeline numbers.
- Detail: growth/yr (projected) per role; the full driver scores for the 3 hardest roles.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy. Weight it at openings × the other roles' average score, labelled "estimate".
- Mark a score "low confidence" when its pool is under 50, masked, under 10 times my openings for a stand-in role, or its 95% range exceeds ±15% of the estimate (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
```

### Quick version

```text
Rank my open roles in [Location] by Draup's 0–10 hiring-difficulty score: [Open roles] (with openings). Show band, main driver and talent pool, flag surprises, then split [Recruiters] by openings × difficulty.
```

### Follow-ups

- Why is [hardest role] hard to hire here? Explain each driver with evidence.
- Suggest easier adjacent roles for the two hardest requisitions.
- Run the same ranking for our [Second site] requisitions: [Roles with openings].
- Compare median base pay for the three hardest roles here, with the 10th–90th percentile range.

### Tips

- Use Draup role names rather than internal titles where you can: the closer the match, the more the score means.
- Titles that sound easy can score High; small specialist pools often matter more than seniority.
- The effort split measures workload (openings × difficulty), not where outside help adds most: for agency budget, start from the hardest roles, then adjust with your own pipeline data.

## Why is this role hard to hire?

- **id:** `difficulty-why-hard`
- **What you get:** A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.
- **Use it when:** A requisition has stalled, offers are being declined, or a leader asks why candidates are thin. Use "Market problem or our process?" when you have your own funnel numbers and need to know whether the market or your process is the cause, "Intake meeting brief for a new req" for a one-page version to hand the manager, "Rescue a req that won't fill" to size every lever on a stalled req at once, "Easier roles to hire instead" once you suspect the role itself is the problem, and "Is this role getting harder to hire?" when the question is whether the market is getting worse over time.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Cloud Architect); Place (e.g. Chicago); Our situation (optional) (e.g. open 95 days, two offers declined on pay); Pay budget (optional) (e.g. USD 150,000 base)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Cloud Architect]
- Place: [one city or country, e.g. Chicago]
- Our situation (optional): [e.g. "open 95 days, two offers declined on pay"]
- Pay budget (optional): [annual base, e.g. USD 150,000]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull Draup's hiring-difficulty score on the 0–10 scale (×10 if given as 0–1) with its band and driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply) (higher = more pressure).
3. Pull the talent pool: size, 95% range, projected supply growth per year.
4. Pull the pool's median experience and median tenure at the current employer.
5. Pull postings for the last 12 full months and the 12 before (all industries, unclassified included); compute growth.
6. Pull the top 8 employers posting there (last 12 months).
7. Pull median base pay, 10th–90th percentile and national median (Low confidence: no pay lever); place my budget, if given.
8. For each driver at 5+ (editable default), give evidence and a lever: demand vs supply → postings per 100 people; competition → top posters; demand growth → posting trend; pool size or growth → pool figures; adjacent-skill supply → trainable nearby roles; pay → budget position, if below median or offers were declined. A settled, senior pool (median experience 15+ or tenure 5+ years, editable default) is a driver too.
9. Flag contradictions (e.g. a high score with falling postings: thin supply, not a demand surge).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the main reason it's hard and what that means for our search.
- Recommended next step: one action (who, what, by when) on the strongest driver, and the number behind it.
- Table "Why it's hard": Driver | Score (0–10) | Evidence (with window) | Lever. Highest first.
- Table "Who you're competing with": Employer | Postings (last 12 months) | Type (in-house, consulting, staffing).
- "Pay check": one line: median, range and confidence, national median, my budget's position.
- Gaps: Draup has no time-to-fill, applicant or offer-decline data; use your own records.
- Detail: both posting windows, experience profile, all drivers.

RULES
- Label postings per 100 people "indicative", never "jobs per candidate".
- No score returned: write "No Draup score"; explain difficulty from pool, postings per 100 people and competitors.
- Mark the score "low confidence" if its pool is under 50, masked, or its 95% range exceeds ±15% (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

### Quick version

```text
Why is [Role] hard to hire in [Place]? Draup's 0–10 score with each driver and its evidence: pool and growth, posting trend vs last year, top competing employers, experience profile, pay vs national median. One lever per driver.
```

### Follow-ups

- Which adjacent roles would be easier to hire here, and what skills would they need to learn?
- Would dropping the minimum experience requirement widen the pool enough to matter?
- Turn this into a one-page brief for the hiring manager.
- Compare the same role in [Two other cities] to see whether location is the real problem.
- How many people in this role here already work in [Our industry], and what share of postings comes from that industry, so I know whether we compete mainly within our industry or outside it?

### Tips

- Fill in Our situation: declined offers point you to the pay check, while a thin pipeline points you to pool size and competition.
- A role can stay hard even when postings fall: a small, senior pool doesn't refill quickly.
- Staffing firms in the competitor list often signal that other employers are already outsourcing the search.

## Is this role getting harder to hire?

- **id:** `difficulty-getting-harder`
- **What you get:** A tightening, stable or easing verdict for one role in one place: 24 months of postings, the latest quarter against a year earlier, which employers moved in or pulled back, pool growth and today's difficulty score.
- **Use it when:** A leader asks whether the market for a role is tightening, or your own time-to-fill is creeping up and you want to know whether it's the market. Use "Is demand rising or falling?" for a demand-only trend broken down by industry, "Is our current site getting harder?" for a whole-site health check, and "Why is this role hard to hire?" for today's drivers in depth.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Place (e.g. Toronto); Why I'm asking (optional) (e.g. our time-to-fill rose from 50 to 75 days this year); Context (optional) (e.g. we plan 10 hires here next year)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Scientist]
- Place: [one city or country, e.g. Toronto]
- Why I'm asking (optional): [e.g. "our time-to-fill rose from 50 to 75 days this year"]
- Context (optional): [e.g. "we plan 10 hires here next year"]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull monthly postings for the last 24 full months, in date order. Compute: last 12 months vs the 12 before; latest 3 months vs a year earlier; peak and low month.
3. Pull the talent pool: size, 95% range, projected supply growth per year (already yearly: never divide it).
4. Pull Draup's hiring-difficulty score with its six drivers, on the 0–10 scale (×10 if it comes back as 0–1) with its band. Draup keeps no score history: its demand-growth and pool-growth drivers are its only trend signals.
5. Pull the top 15 employers posting in each 12-month window; clean them, merge sites into their parent group, keep the top 8. Compare the top 8's share of all postings in each window, newcomers to the top 8, and employers that dropped out or halved.
6. Verdict (editable defaults; first match wins):
   - Tightening: postings up 10%+ (or the latest quarter up 15%+) and growing faster than projected pool growth per year (no growth figure: postings test alone); or the top 8's share up 5+ points.
   - Easing: postings down 10%+, the latest quarter also down, and the top 8's share not up 5+ points.
   - Stable: anything else.
   Say which test decided it.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: tightening, stable or easing, and what that means for our hiring plan over the next two quarters.
- Recommended next step: one action (who, what, by when), and the figure that justifies it.
- Table "Then vs now": Measure | Previous 12 months | Last 12 months | Change. Rows: postings; latest 3 months vs a year earlier; top 8 employers' share of postings; new names in the top 8.
- Table "Who moved": Employer | Postings before | Postings now | Change. Up to 6 of the biggest risers and fallers, staffing firms flagged.
- "Supply side": one line: pool with 95% range and growth/yr (projected); today's score, band and two trend drivers.
- Gaps: Draup has no score history, time-to-fill or applicant data; set the verdict against your own time-to-fill trend for the role.
- Detail: the 24 monthly counts, oldest first; all driver scores (talent pool size, supply relative to demand, employer competition, demand growth, talent pool growth, adjacent-skill supply).

RULES
- A change under 10% either way (editable default) is "flat", not a trend.
- Under 200 postings in either 12-month window (editable default): call the trend directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings: leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = last 12 months vs the previous 12, from two explicit windows.
```

### Quick version

```text
Is [Role] getting harder to hire in [Place]? Compare 24 months of postings, the latest quarter vs a year ago, which employers ramped up, pool growth and today's 0–10 difficulty score. Verdict: tightening, stable or easing.
```

### Follow-ups

- Which employers are ramping up fastest for this role here, and what do their postings ask for?
- Run the same check for [Second city] and tell me whether moving the search there helps.
- Turn this into a three-line update for our monthly hiring review.
- Why is [Role] hard to hire here today? Explain each driver with evidence.

### Tips

- Fill in Why I'm asking: a slower time-to-fill with a flat or easing market usually points inward, to process, pay or the role spec.
- Watch the top-employer share as well as total postings: a few big employers hiring harder can tighten a market even when total postings dip.
- Rerun it each quarter for your hardest two or three roles; the trend matters more than any single reading.

## Easier roles to hire instead

- **id:** `difficulty-easier-roles`
- **What you get:** Up to 8 adjacent roles ranked by how much easier they are to hire than your target role in the same place, with talent pool, score, shared skills and the bridge skills a hire would need to learn.
- **Use it when:** A role scores High or Very High and you can redesign it, or hire adjacent and train. Use "Will lowering the experience bar help?" when you'd rather keep the role and relax experience, and "Are my must-have skills too narrow?" when the skills list is the blocker.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Target role (e.g. Site Reliability Engineer); Place (e.g. Bengaluru); Roles to test (optional) (e.g. DevOps Engineer, Cloud Engineer); Context (optional) (e.g. we can fund 8 weeks of training per hire)

### Detailed prompt

```text
Act as my workforce-design analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [the hard role, e.g. Site Reliability Engineer]
- Place: [one city or country, e.g. Bengaluru]
- Roles to test (optional): [up to 3, e.g. DevOps Engineer, Cloud Engineer]
- Context (optional): [e.g. "we can fund 8 weeks of training per hire"]

STEPS
1. Resolve the target role, place and any roles to test to Draup's exact names.
2. Pull Draup's role record for the target: description and peer roles. Shortlist up to 8 peers (including mine) doing the same core work at a similar level. Drop manager, director and one-level-up architect roles, and specialists in unrelated products; say in one line what you dropped.
3. Pull Draup's hiring-difficulty score for the target and shortlist in one lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band.
4. Pull talent pools for the same roles in one lookup: size, 95% range, projected supply growth per year.
5. Take the 3 lowest-scoring alternatives below the target's score, with a pool at least half the target's (editable default). For them and the target, pull Draup's ordered skill list for the role (top 20). Count the target skills each shares; list the missing ones as bridge skills.
6. Verdict: Easier (0.5+ below the target, editable default), Similar (within 0.5) or Harder. Rank Easier roles by skill overlap, then pool. If no Easier role clears step 5's pool test, say there's no like-for-like swap; suggest location, pay or training.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the best alternative, how much easier it is, and what that means for the requisition.
- Recommended next step: one action (who, what, by when), and the score gap behind it.
- Table "Alternatives": Role | Score and band | Talent pool (95% range) | Skill overlap (of 20) | Verdict. Target first, then up to 8.
- "Bridge skills": for each top-3 alternative, the 3–6 target skills a hire would need.
- Gaps: overlap compares Draup's skill lists for whole roles, not candidates; pay isn't covered; confirm training time and budget internally.
- Detail: driver scores per role; peer roles dropped.

RULES
- A big pool with overlap under 10 of 20 (editable default) is a reskilling route, not a like-for-like swap; so is one whose bridge skills include a licence or the target's core technique.
- No score returned = "No Draup score": keep it out of the ranking and never call it easy. A low-confidence role never ranks first.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
```

### Quick version

```text
[Target role] is hard to hire in [Place]. Find up to 8 adjacent roles from Draup's peer roles, rank them by 0–10 difficulty score and talent pool, and show skill overlap and the bridge skills each would need.
```

### Follow-ups

- Compare base pay for the target role and the top 3 alternatives in [Place].
- Draft a 6-week training outline for [alternative] to cover the bridge skills.
- Run the same check for [Target role] in [Second city].
- Rewrite the job ad so [alternative] candidates recognise themselves in it. Check your Draup licence before publishing Draup data externally.

### Tips

- Name one or two roles you already suspect would work; the prompt tests them alongside Draup's peers.
- The best swap usually combines a lower score with high skill overlap; a huge pool with little overlap is a training programme, not a quick fix.
- Share the bridge-skills list with the hiring manager early: it turns a debate about titles into a training plan.
- For in-demand tech roles the target and its peers often score within half a point of each other; when that happens, lead with skill overlap and pool size rather than the score.

## Will lowering the experience bar help?

- **id:** `difficulty-experience-bar`
- **What you get:** How much the talent pool grows if you lower the minimum experience for a role (e.g. 8+ to 5+ years), what local postings typically ask, the modelled pay difference, and a lower, consider or keep verdict.
- **Use it when:** A hiring manager insists on a high minimum years of experience and the role is slow to fill. Use "Are my must-have skills too narrow?" when skills rather than years narrow the pool, and "Easier roles to hire instead" when a different role could do the job. Use "Hire junior and train, or experienced?" to set a whole team's experience mix, and "Rescue a req that won't fill" to size experience alongside skills, pay, place and role.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cyber Security Engineer); Place (e.g. Washington DC); Current minimum experience (e.g. 8); Proposed minimum experience (e.g. 5); Context (optional) (e.g. the manager wants someone who can lead incident response on day one)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Cyber Security Engineer]
- Place: [one city or country, e.g. Washington DC]
- Current minimum experience: [years, e.g. 8]
- Proposed minimum experience: [years, e.g. 5]
- Context (optional): [e.g. "must lead incident response on day one"]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull Draup's hiring-difficulty score for the role in the place. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band and top 2 drivers; it covers all experience levels.
3. Pull Draup's experience bands for this pool (the years where a third and two thirds of profiles are reached); say whether each bar sits in the junior, mid or senior third.
4. Pull the talent pool for [Current]–20 years and [Proposed]–20 years (one lookup each): size and 95% range; compute the change.
5. Pull the minimum years asked in postings for the role in the place (last 12 months): median, share asking less than [Current], share asking [Proposed] or less. Ignore values above 20.
6. Pull Draup's modelled median base pay for [Proposed] to [Current] years and for [Current]–20 years.
7. Verdict (editable defaults): Lower the bar if the pool grows 25%+ AND half or more of postings ask less than [Current]; Consider if one holds; Keep if neither.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how much the pool grows at the lower bar, and whether the market already hires there.
- Recommended next step: one action (who, what, by when), and the pool change behind it.
- Table "Pool by experience bar": Minimum experience | Talent pool (95% range) | Change vs current bar | Modelled median base pay (band shown: [Proposed]–[Current] or [Current]–20).
- "What local postings ask": median minimum years; share below the current bar; share at or below the proposed bar.
- Verdict: Lower the bar, Consider or Keep, with one reason.
- Gaps: no performance, ramp-up or time-to-fill data by experience in Draup; the score won't move with the bar; ask the manager which tasks truly need the extra years.
- Detail: Draup's band cut-offs; the score's drivers.

RULES
- Write bands as "[N]–20 years"; never subtract a band from the all-experience pool.
- A banded pool shown only as a masked small number is "fewer than 50": skip its percentage change.
- Under 100 postings in 12 months (editable default): call the posting shares directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Pay is annual base pay in local currency: show the currency and the USD equivalent using Draup's own exchange rate. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings cover about the last 12 months unless I give dates.
```

### Quick version

```text
For [Role] in [Place], how much bigger is the talent pool at [Proposed minimum experience]+ years than at [Current minimum experience]+? What minimum do local postings ask for, and what's the modelled pay difference? Verdict: lower, consider or keep.
```

### Follow-ups

- Which skills should a [Proposed minimum]-year candidate already have so the manager is comfortable?
- Run the same check for a [Third option] years bar.
- Draft a two-paragraph note to the hiring manager making the case.
- Which employers post the most for this role here, and what experience do they ask for?

### Tips

- Pair the pool change with what competitors ask: if most local postings already ask for less, a high bar mainly sends candidates elsewhere.
- Years are a proxy; agreeing two or three must-have tasks with the manager often unlocks more than any number.
- Experience-band pay is a modelled median, useful for budgeting the change but not a full range.

## Are my must-have skills too narrow?

- **id:** `difficulty-must-have-skills`
- **What you get:** How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool.
- **Use it when:** Before an intake call, or when a manager's skills list reads like a unicorn. Use "Will lowering the experience bar help?" for years-of-experience requirements, "Rescue a req that won't fill" when a stalled req needs every lever sized at once, "Easier roles to hire instead" if the role itself is too scarce, "Score a niche role Draup doesn't name" when the title itself is a niche that Draup doesn't list, and "How hard is this skill to hire?" for one emerging skill across the roles that hold it.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Engineer); Place (e.g. Warsaw); Must-have skills (e.g. Snowflake, dbt, Apache Airflow, Python); Context (optional) (e.g. the hiring manager calls all four non-negotiable)

### Detailed prompt

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Place: [one city or country, e.g. Warsaw]
- Must-have skills: [2–4 for the first pass, e.g. Snowflake, dbt, Apache Airflow, Python]
- Context (optional): [e.g. "the hiring manager calls all four non-negotiable"]

STEPS
1. Resolve the role, place and each skill to Draup's exact names. Check each skill means what the manager means: short names can match unrelated skills. If a match looks wrong, retry once with the fuller name (e.g. "Apache Airflow", not "Airflow").
2. Pull Draup's hiring-difficulty score for the role in the place. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band. Skill filters don't change it; the pools below show what each skill costs.
3. Pull the baseline talent pool: size, 95% range, projected supply growth per year.
4. Pull the pool for each skill alone (one lookup each), then for all of them together, each as a share of the baseline.
5. Pull the top 30 skills in postings for the role in the place (last 12 months) and total postings (total across all industries, unclassified included). Give each must-have's share of postings; outside the top 30, write "under X%" from the 30th skill's count.
6. Verdict (editable defaults): Keep if in 25%+ of postings and it keeps 40%+ of the pool; Nice-to-have if in under 15% of postings; otherwise Discuss.
7. Suggest the must-have set: Keep skills, then Discuss skills (most-asked first) while the pool stays at 20%+ of the baseline (editable default); confirm with one more pool lookup.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how much the full list shrinks the pool, and which skills to move to nice-to-have.
- Recommended next step: one action (who, what, by when), e.g. "Agree a two-skill must-have set with the manager before sourcing", and the pool figure behind it.
- Table "Pool by skill": Filter | Talent pool (95% range) | % of baseline | Share of postings | Verdict. Rows: baseline, each skill, all, suggested set.
- "Suggested must-have set": the skills, the pool left, what moves to nice-to-have.
- Gaps: pools reflect skills listed on profiles and postings, not proven proficiency; Draup has no assessment or applicant data.
- Detail: top 10 posting skills with counts; the score's drivers.

RULES
- A pool shown only as a masked small number is "fewer than 50": no percentage from it. Never show profile counts beside these pools.
- If a skill's resolved name means something else, say it wasn't found; don't use it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates.
```

### Quick version

```text
For [Role] in [Place], how much does each of [Must-have skills] shrink the talent pool, alone and all together? How often do local postings ask for each? Recommend the largest must-have set that keeps a workable pool.
```

### Follow-ups

- Which adjacent roles already carry most of these skills?
- Rewrite the job ad with the suggested must-haves and the rest as nice-to-haves. Check your Draup licence before publishing Draup data externally.
- Run the same test for [Second city] to see whether the skills are easier to find there.
- Draft three interview questions to check the skills we moved to nice-to-have.

### Tips

- Spell skills the way vendors do ("Apache Airflow", "Data Build Tool"): short names can land on an unrelated skill.
- A skill that few local postings ask for is often learnable on the job; a skill most postings ask for is the market's real must-have.
- Show the hiring manager the "all of them" row first: it usually ends the debate faster than any argument.
- Four must-have skills cost about 18 lookups once name checks are counted; start with the two or three the manager cares most about.

## Score a niche role Draup doesn't name

- **id:** `difficulty-niche-title`
- **What you get:** For an internal or niche title Draup doesn't list, the closest Draup role and its difficulty score, the skills that set the niche apart, the niche's share of the pool and of postings, and whether it is harder than the parent role suggests.
- **Use it when:** A requisition carries an internal or niche title (e.g. "fraud data scientist") that isn't a Draup role, and you need a difficulty read before sourcing. Use "Are my must-have skills too narrow?" when the role is a standard Draup role and you want to test the manager's own skill list, "Rank open roles by hiring difficulty" for many requisitions at once, and "How hard is this skill to hire?" when the hire is defined by one skill rather than a title.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Niche title (e.g. Fraud Data Scientist); Place (e.g. London); Niche keyword (optional) (e.g. fraud); Context (optional) (e.g. the team builds real-time card-fraud models)

### Detailed prompt

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Niche title: [the title on the requisition, e.g. Fraud Data Scientist]
- Place: [one city or country, e.g. London]
- Niche keyword (optional): [e.g. fraud; if blank, use the title's distinctive word and say which]
- Context (optional): [e.g. "the team builds real-time card-fraud models"]

STEPS
1. Search Draup for the title as written. If it is a Draup role, use it and suggest "Why is this role hard to hire?" instead. Otherwise pick the closest parent role and up to 2 other candidates; say how close each is.
2. Pull the parent role's postings in the place (last 12 months; total across all industries, unclassified included), then the same with the niche keyword. Give the niche's share.
3. Pull the top 15 skills in niche postings and the top 30 in parent postings. Distinguishing skills (1–3; editable defaults): in 15%+ of niche postings, outside the parent's top 30, at least twice the 30th skill's share; never general tools or languages.
4. Pull Draup's hiring-difficulty score for the parent and candidates in one lookup (0–10), with band and top 2 drivers.
5. Pull the parent's talent pool (size, 95% range, growth/yr, projected), then the parent with any distinguishing skill (one lookup) as the niche pool, and its share.
6. Pressure = postings per 100 people in the pool (indicative), niche vs parent. Verdict (editable defaults): "Harder than the parent's score suggests" at 1.5 times the parent's pressure or a niche pool under 200; "Easier than it sounds" under half; else "In line with the parent".

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how hard the niche is against its parent role, and what that means for the search.
- Recommended next step: one action (who, what, by when), and the figure behind it.
- Table "How we mapped it": My title | Draup role used | Match (exact, close, approximate) | Distinguishing skills.
- Table "Niche vs parent": Measure | Parent role | Niche | Niche as % of parent. Rows: score and band (niche: "no score of its own"); talent pool (95% range); postings, last 12 months; postings per 100 people.
- "Other candidate roles": one line each: score, band, better match or not.
- Gaps: the niche pool rests on profile skills; check your own pipeline.
- Detail: both top-15 skill lists with counts; all driver scores.

RULES
- Never give the niche its own score or adjust the parent's.
- A keyword also catches passing mentions: if no skill clears the bar, call the keyword too loose and retry once with a narrower one; if still none, give no verdict.
- Under 30 niche postings (editable default): skip pressure; judge on the niche pool alone (under 200 = harder), directional.
- A pool shown only as a masked small number is "fewer than 50": no percentage from it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the roles and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which were applied.
- Job postings cover about the last 12 months unless I give dates.
```

### Quick version

```text
[Niche title] isn't a Draup role. Map it to the closest role in [Place], find the posting skills that set it apart, size the niche pool and postings against the parent, and say if it's harder.
```

### Follow-ups

- Which companies post most for this niche here, and which of them are in-house employers?
- Build a Boolean search string from the parent role's titles plus the distinguishing skills.
- Run the same check for [Second city] to see whether the niche is easier to find there.
- Rewrite the job ad so parent-role candidates with the distinguishing skills recognise themselves. Check your Draup licence before publishing Draup data externally.

### Tips

- Give the niche keyword yourself when the title has several unusual words; the clearest single word usually gives the cleanest postings.
- If a specialist Draup role exists alongside the parent (for example an analyst version of the niche), compare both: one is often the easier route.
- For clinical specialties (for example an intensive-care or operating-room nurse), run the specialty as the niche title with Registered Nurse as the parent role.
- If the niche's own domain skills (for example a credit-risk or fraud skill) return a pool of fewer than 50, the niche is often scarce whatever the postings say: plan to hire the parent role and teach the domain.

## A client's hardest roles to fill

- **id:** `difficulty-client-hard-roles`
- **What you get:** For one client or prospect: what it posted most in your market over 12 months, those roles ranked by Draup's 0–10 hiring-difficulty score, and who else competes for the hardest ones, ready to use as a staffing pitch angle.
- **Use it when:** Before a pitch, account review or account plan with a company where you place talent. Use "Rank open roles by hiring difficulty" when you already have the client's requisition list, "Why is this role hard to hire?" to build the full case for one role, "Price a hard-to-fill search" once you know the role and need to set fee terms, and "Hardest roles across a company's sites" when the client hires in two or three markets.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Company (e.g. wingtipbio.com); Market you serve (e.g. Minneapolis–St. Paul); Function focus (optional) (e.g. R&D and engineering)

### Detailed prompt

```text
Act as my staffing-firm account strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [target company website, e.g. wingtipbio.com]
- Market you serve: [the city or country you recruit in, e.g. Minneapolis–St. Paul]
- Function focus (optional): [e.g. R&D and engineering]

STEPS
1. Find the company by website; with no match or only loose name matches, retry once by name and ask me if they differ. Confirm it's the parent, not a subsidiary. Resolve the market.
2. Pull the company's postings in the market (last 12 months).
3. Pull its top 15 posting titles in the market (last 12 months), within the function focus if given (matched to one of its top business functions there). Drop junk titles, merge level and specialty variants ("senior", "II", "emergency department") into title groups with summed postings, keep the top 5 and say what share of market postings they cover.
4. Map each group to the closest Draup role; flag approximate matches. A pool smaller than the group's own postings means a bad match: leave it unranked.
5. Pull Draup's hiring-difficulty score for all mapped roles in the market in one lookup. Show it on the 0–10 scale (×10 if it comes back as 0–1) with its band and top driver. Pull their talent pools in one lookup.
6. For the 2 hardest roles, pull the top 8 employers posting in the market (last 12 months). Keep staffing firms, flagged: they compete with us. Note the company's own rank (role-mapped counts, so higher than the title group).
7. Rank groups hardest first, each with a one-line pitch angle (difficulty, postings, rivals chasing the same pool).

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the company's hardest roles in the market, and where we can help first.
- Recommended next step: one action (who, what, by when), and the figures behind it.
- Table "Roles ranked by difficulty": Title group (postings) | Draup role | Score and band | Talent pool (95% range) | Pitch angle.
- Table "Who else is hiring [hardest role]": Employer | Postings (last 12 months) | Type (in-house, staffing, consulting).
- "Pitch talking points": 3 bullets, each with one number and its window.
- Gaps: Draup has no fill rates, current-vendor or pay-on-posting data; confirm with the client.
- Detail: top-15 titles before merging; mapping notes; second-hardest role's competitors; driver scores.

RULES
- No score returned = "No Draup score": keep it out of the ranking and never call it easy.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% of the estimate (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Company job postings carry no pay, and posting counts are postings, not open requisitions or hires.
```

### Quick version

```text
For [Company] in [Market you serve]: its top posting titles in the last 12 months, merged and mapped to Draup roles, ranked by 0–10 hiring-difficulty score with pool size, plus who else hires the 2 hardest roles. Give pitch angles.
```

### Follow-ups

- Write a 120-word outreach email to the company's hiring leader for [hardest role]. Check your Draup licence before publishing Draup data externally.
- Compare base pay for the 3 hardest roles in [Market you serve] so we can price our offer.
- Run the same analysis for [Second company], a peer in the same industry.
- Which adjacent roles could we present if the hardest role stays unfilled?

### Tips

- Start with the company website; if Draup offers only near matches, the company name often finds the exact one. Check you landed on the parent, not a subsidiary.
- Set a function focus to match what your firm places; otherwise sales and admin titles can crowd the list.
- Other staffing firms in the competitor list show where the client may already be using agencies: worth asking about in the pitch.

## Hardest roles across a company's sites

- **id:** `difficulty-multi-site`
- **What you get:** For one company across 2–3 of its sites: its most-posted roles in the last 12 months, each scored on Draup's 0–10 hiring-difficulty scale site by site and sorted into hard everywhere, a local problem or manageable, with the action each pattern calls for.
- **Use it when:** A multi-site employer, or a client with hospitals, plants or offices in several markets, asks where hiring is hardest and whether the problem is the role or the place. Use "A client's hardest roles to fill" for one market with the rival employers chasing each role, "Difficulty heatmap: roles by places" when you already have your own role list, and "Find easier cities for a hard role" to look beyond the company's current sites.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Company (e.g. lamnahealthcare.com); Sites (e.g. Chicago, Milwaukee, Charlotte); Function focus (optional) (e.g. clinical roles); Context (optional) (e.g. a health-system client asked us where hiring is hardest)

### Detailed prompt

```text
Act as my multi-site talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, ours or a client's, e.g. lamnahealthcare.com]
- Sites: [2–3 cities, or 2–3 countries, e.g. Chicago, Milwaukee, Charlotte]
- Function focus (optional): [e.g. clinical roles]
- Context (optional): [e.g. "a health-system client asked us where hiring is hardest"]

STEPS
1. Find the company by website; with no match or only loose name matches, retry once by name and ask me if they differ. Confirm it's the parent, not a subsidiary. Resolve the sites (over 3: do 3, offer the rest).
2. Match any function focus to one of its top business functions there.
3. Pull its top 15 posting titles across all sites (last 12 months, within that function). Drop junk, intern and graduate titles; merge level and specialty variants (e.g. "senior", "emergency department") into groups with summed postings.
4. Map the biggest groups (5+ postings, editable default) to the closest Draup roles (flag approximate matches) until you have 4.
5. Per site, pull the hiring-difficulty score for the 4 roles in one lookup (0–10) with band and top driver, then their pools in one lookup.
6. A group whose summed site pools fall below its own postings is a bad match: leave it unranked; use the next group.
7. Pattern per role (editable defaults; first match wins):
   - Not enough data: under 2 sites scored.
   - Hard everywhere: High or Very High at every scored site ("worst in [site]" if 1.5+ points above the easiest).
   - Local problem: High or Very High at one site, 1.0+ points lower at another.
   - Manageable: Moderate or Low everywhere.
   - Mixed: anything else.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the roles hard everywhere, the local problems, and what that means for recruiting effort.
- Recommended next step: one action (who, what, by when), and the score gap behind it.
- Table "Difficulty by site": Role (postings) | [Site 1] | [Site 2] | [Site 3] | Pattern. Cells like "7.3 VH"; "–" = No Draup score; "*" = low confidence.
- Table "Where to act": Role | Pattern | Easiest site (ties within 0.3: larger pool) | Approach (editable defaults: Hard everywhere = redesign, training or specialist partner; Local problem = shift headcount to, or source from, the easier site; Manageable = job ads; Mixed = site by site).
- "Angles to use": 3 bullets, each with one number and its window.
- Gaps: no time-to-fill or vacancy data in Draup; postings under facility or brand names may be missing; titles aren't split by site, so check the company hires a role at its easiest site before moving work.
- Detail: titles before merging; mapping notes; per-cell driver, pool and growth/yr (projected).

RULES
- No score returned = "No Draup score": keep it out of patterns and never call it easy.
- Mark a score "low confidence" when its pool is under 50, masked, or its 95% range exceeds ±15% (editable default); a low-confidence cell alone never decides a pattern.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
```

### Quick version

```text
For [Company] across [Sites] (up to 3): its most-posted roles in the last 12 months, Draup's 0–10 difficulty score at each site, and which roles are hard everywhere versus a local problem. Recommend where to act first.
```

### Follow-ups

- Why is [Local-problem role] so much harder in [hardest site]? Explain each driver with evidence.
- For [Hard-everywhere role], suggest easier adjacent roles we could hire and train at every site.
- Who else is hiring [hardest role] in [hardest site], and which of them are staffing firms?
- Turn this into a one-page market note for the company's talent leadership. Check your Draup licence before publishing Draup data externally.

### Tips

- A role that is hard at every site is usually a role problem: redesign, training or a specialist partner tends to help more than moving the work.
- A local problem is often the best pitch or planning angle: the easier site's market can feed the hard one through relocation or travel sourcing.
- Not sure which sites to name? Run "Map a company's sites and new locations" first and pick the two or three with the most postings.
- Two sites keep the run quicker; three gives a clearer pattern.

## Price a hard-to-fill search

- **id:** `difficulty-search-pricing`
- **What you get:** A data-backed case for retained, exclusive or contingent terms on one hard search: difficulty score and drivers, pool, postings pressure, rival recruiters already posting, the experience bar, and your fee at three points of the base-pay range.
- **Use it when:** Before you quote terms to a client for a hard role, or when a client pushes back on a retainer. Use "A client's hardest roles to fill" to find which of a client's roles to pitch, and "Why is this role hard to hire?" for an employer-side diagnosis of one role. Use "How much hiring runs through agencies" to size the rival agency desks in depth.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Actuarial Manager); Place (e.g. Chicago); Client (optional) (e.g. a mid-size insurer); Our fee rate (optional) (e.g. 25% of first-year base)

### Detailed prompt

```text
Act as my search-firm commercial lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Actuarial Manager]
- Place: [one city or country, e.g. Chicago]
- Client (optional): [e.g. "a mid-size insurer"]
- Our fee rate (optional): [e.g. 25% of first-year base]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Pull Draup's hiring-difficulty score on the 0–10 scale (×10 if given as 0–1) with its band and top 2 drivers.
3. Pull the talent pool: size, 95% range, projected supply growth per year.
4. Pull median annual base pay with its range, confidence and salary count. With a fee rate, compute the fee (rate × base) at the 10th percentile, median and 90th; with under 50 salaries, Low confidence or an implausible percentile, show only the median fee, labelled indicative.
5. Pull total postings (last 12 months; total across all industries, unclassified included) and postings per 100 people (indicative).
6. Pull the minimum years those postings ask: median and spread (under 100 stating years: directional).
7. Pull the top 15 posting employers (last 12 months); drop boards and non-employers. Mark recruitment and search firms (judged from the name) and their share.
8. Recommend terms (editable defaults; first match wins; no score: judge on pool and postings):
   - Retained or exclusive: Very High; or High or no score, with a pool under 500 or over 100 postings per 100 people.
   - Exclusive contingent (set period): other High; no score with a pool under 2,000.
   - Contingent: anything else.
   Say which test decided it; go one level up if three or more recruitment firms already post.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: the terms to propose and the strongest number behind them.
- Recommended next step: one action (who, what, by when), and the number to lead with.
- Table "The difficulty case": Measure | Value | Why it matters. Rows: score and band; top 2 drivers; talent pool (95% range); postings per 100 people; median years asked; recruitment firms already posting.
- Table "Fee basis" (only if I gave a fee rate): Base point | Annual base (local, USD) | Fee. Rows: the price points from step 4.
- "Client talking points": 3 bullets, each with one number and its window.
- Gaps: no fee or placement data in Draup; your history sets final terms.
- Detail: driver scores; top 15 employers; minimum-years spread.

RULES
- Never invent a fee rate or promise a time to fill.
- Use sector words, not company names, in client talking points.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that the role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the nearest spelling or role, and if still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
```

### Quick version

```text
Should a search for [Role] in [Place] be retained, exclusive or contingent? Use Draup's 0–10 difficulty score, pool, postings per 100 people, rival recruiters posting and the base-pay range, and show our fee at [Our fee rate].
```

### Follow-ups

- Write a 150-word proposal paragraph for the client making the case for these terms. Check your Draup licence before publishing Draup data externally.
- Which adjacent roles could we present if the client won't move on the profile?
- Run the same case for [Second city] so we can offer a wider search.
- Draft answers to the three objections clients most often raise about a retainer, each backed by one number from this case.

### Tips

- Lead the conversation with the pool and postings-per-100 figures: clients usually accept scarcity faster than a score.
- Rival recruiters already posting for the role are a signal the client may be shopping the search; exclusivity protects your effort.
- Fill in the fee rate: when the pay figure is solid, showing the fee at the median and the 90th percentile often settles the budget question before it is asked.
- Some flagship clinical and specialist roles have no Draup difficulty score; the pool and postings figures then carry the case, and they are often enough.

## Rescue a req that won't fill

- **id:** `difficulty-rescue-req`
- **What you get:** Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager.
- **Use it when:** A req has been open 60+ days and you need one plan rather than five separate checks. Use "Triage my stalled reqs" to rank several stalled reqs first, and "Market problem or our process?" when the funnel, not the market, may be the cause. Use "Are my must-have skills too narrow?" or "Will lowering the experience bar help?" to go deep on a single lever, "Why is this role hard to hire?" for a driver-by-driver diagnosis without levers, and "Intake meeting brief for a new req" to set expectations before a req opens. Staffing and search firms can run it on a client's stalled req; the script then goes to the client.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Scientist); Place (e.g. Toronto); Experience asked (e.g. 7 years); Lowest experience acceptable (optional) (e.g. 4 years); Must-have skills (e.g. Python, PyTorch, Natural Language Processing); Budget (optional) (e.g. CAD 130,000 base); Days open (e.g. 75); Can hire elsewhere? (optional) (e.g. yes, anywhere in Canada); Context (optional) (e.g. two offers declined on pay)

### Detailed prompt

```text
Act as my recruiting strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Scientist]
- Place: [one city, e.g. Toronto]
- Experience asked: [minimum years, e.g. 7]
- Lowest experience acceptable (optional): [e.g. 4; default 3 years less]
- Must-have skills: [2–4 skills, most important first, e.g. Python, PyTorch, Natural Language Processing]
- Budget (optional): [maximum annual base, e.g. CAD 130,000]
- Days open: [e.g. 75]
- Can hire elsewhere? (optional): [default yes]
- Context (optional): [e.g. "two offers declined on pay"]

STEPS
1. Resolve names; check each skill's meaning.
2. For the role in the place, one lookup each: the pool as written ([Experience asked]–20 years AND all must-haves); the experience lever ([Lowest]–20 years); the skills lever (last must-have dropped).
3. Pay lever: median base, 10th–90th percentile, salary count; modelled median for [Experience asked]–20 years.
4. Role lever: up to 5 same-level peers doing the same core work, from Draup's role record (no managers). With my role as baseline: scores (band, top 2 drivers) in one lookup, unfiltered pools in another.
5. Place lever (skip if I said no): Draup's top 6 metros in the country; score the 2 largest others, one per lookup; ignore the list's difficulty figure.
6. Rate each lever, first match wins, else None (editable defaults):
   - Skills, experience: Strong if the pool grows 50%+; Some at 20–49%.
   - Pay (no budget: Not assessed), in order: budget under the all-experience median = Strong; band median above the 90th percentile and budget below it = Some (flag); 10%+ under the band median = Strong; 0–10% under = Some.
   - Place, role: Strong if 1.0+ lower with half (place) or all (role) of my role's unfiltered pool; Some if 0.5+ lower with 25% or half.
7. Pick two: Strong before Some; ties go skills, experience, pay, place, role. Size two pool levers together.

OUTPUT (phone-first)
- Bottom line: 2 sentences: why it's stuck; the two levers.
- Recommended next step: who, what, by when, with the number. At 90+ days open (editable default) pull both now; else one now, one in two weeks.
- Table "Levers sized": Lever | Change tested | Effect | Rating. Rows: As written (pool; score and band), Skills, Experience, Pay, Place, Role.
- "Pull these two": the number behind each; the pool with both.
- "Hiring-manager script": 5–6 neutral lines: facts, the two asks with numbers, my commitment, a report-back date.
- Gaps: no time-to-fill, applicant or offer data in Draup; with no Strong or Some lever, check your funnel.
- Detail: drivers, peers dropped, metros, pay.

RULES
- Compare band pools only with each other. A masked pool is "fewer than 50": no percentage; lifting it to 50+ is Strong.
- Scores within 0.3 tie. No score = "No Draup score", never easy. Pools under 50 never count as a lever.
- Other metros are unfiltered: say so. Pay on under 30 salaries, Low confidence or a 10th percentile equal to the 90th can't rate Strong.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check every role, skill and place came back: a missing row means no match or no data, not zero; say which, retry once, else "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years); filters remove growth: say which applied.
- Pay is annual base pay, local currency, with USD at Draup's exchange rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Experience-band pay is a modelled median with no range of its own.
```

### Quick version

```text
My [Role] req in [Place] has been open [Days open] days: [Experience asked]+ years, must-haves [Must-have skills], budget [Budget]. Size each lever (skills, experience, pay, place, role), pick the two to pull, and write a hiring-manager script.
```

### Follow-ups

- Rewrite the job ad with the must-haves we kept and the rest as nice-to-haves. Check your Draup licence before publishing Draup data externally.
- Turn the hiring-manager script into a short email I can send today.
- Run the place lever for [Second city] as a remote or second-site option.
- Which employers post most for this role here, and what experience do they ask for?
- Re-run the check with both levers pulled and tell me whether a third is still needed.

### Tips

- List must-haves most important first: the skills lever drops the last one, so the order you give is the trade you are offering.
- Open the manager conversation with the 'as written' pool; one concrete number often moves the discussion faster than any argument.
- If no lever rates Strong, look at your own funnel (time to first interview, offer declines) before redesigning the role.
- Experience-band pay is a modelled figure: useful for budgeting a change, but check it against your own recent offers.

## Market problem or our process?

- **id:** `difficulty-market-or-process`
- **What you get:** A clear verdict on whether a slow req is held back by the market (difficulty, pool, demand, pay) or by your own hiring process, with the one funnel stage to fix and the number behind it.
- **Use it when:** A req is slow and you have your own funnel numbers (applicants, screens, interviews, offers, declines, days per stage). Use "Why is this role hard to hire?" when you have no funnel data and want the market drivers, "Rescue a req that won't fill" once you know the market is the problem and need levers sized, "Triage my stalled reqs" for several reqs at once, and "Quarterly TA review with market context" to read a whole quarter's results for several roles against the market.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); Place (e.g. Toronto); Days open (e.g. 70); Funnel (e.g. 140 applicants, 22 screened, 9 manager interviews, 3 final rounds, 2 offers, 0 accepted); Days per stage (optional) (e.g. screen 6, manager review 19, final 12); Decline reasons (optional) (e.g. both on pay); Budget (optional) (e.g. CAD 120,000 base); My usual rates (optional) (e.g. screen to interview 35%)

### Detailed prompt

```text
Act as my recruiting-operations analyst. Use Draup for Talent for every market fact; the funnel is mine.

INPUTS (edit these)
- Role: [one role, e.g. Data Engineer]
- Place: [one city or country, e.g. Toronto]
- Days open: [e.g. 70]
- Funnel: [count per stage, e.g. 140 applicants, 22 screened, 9 manager interviews, 3 final rounds, 2 offers, 0 accepted]
- Days per stage (optional): [e.g. screen 6, manager review 19, final 12]
- Decline reasons (optional): [e.g. "both on pay"]
- Budget (optional): [maximum annual base, e.g. CAD 120,000]
- My usual rates (optional): [past stage conversions]

STEPS
1. Resolve the role and place; say which names were used.
2. Pull Draup's hiring-difficulty score (0–10) with band and top 2 drivers.
3. Pull the talent pool: size, 95% range, growth/yr (projected).
4. Pull postings, last 12 months and the 12 before; growth.
5. Pull median base pay, 10th–90th percentile, salary count, confidence.
6. Market signals (editable defaults), each true, false or unknown: score 5+; pool under 500 or masked; postings up 10%+; budget under the median (at or under the 10th percentile counts twice).
7. Funnel: each conversion against my rates, else editable defaults: applicant to screen 15%, screen to interview 40%, interview to final 40%, final to offer 50%, offer accepted 70%. Flag "Below rate", and "Slow" over 10 days (editable default).
8. Verdict, first match wins:
   - 3+ signals = "Mostly market".
   - A decline reason matching a true signal, or 2 signals with a flagged stage = "Both".
   - 2 signals = "Mostly market".
   - 0–1 signals with a flagged stage = "Mostly process".
   - Otherwise = "Neither stands out": re-check in 30 days.
9. Stage to fix: furthest below its rate; if none, the slowest flagged stage.

OUTPUT (phone-first)
- Bottom line: 2 sentences: market or process; the biggest cause.
- Recommended next step: who, what, by when, with the number behind it.
- Table "Market check": Signal | Draup figure (with window) | Result.
- Table "Your funnel": Stage | Count | Conversion | Rate used | Flag.
- "What this means": up to 3 bullets; a market cause names its lever (pay, place, role, must-haves).
- Gaps: no applicant, interview or offer data in Draup.
- Detail: drivers, posting windows, pay range.

RULES
- Defaults are starting points, never market benchmarks; with my rates given, use only those.
- Under 10 at a stage: "small sample", never flagged on rate alone.
- Unknown signals never count as true; say how many. No score = "No Draup score".
- Pay on under 30 salaries, Low confidence or a 10th percentile equal to the 90th: pay signal unknown.
- Pay declines with budget at or above the median point to the offer made, not the budget.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check the role and place came back in each answer: a missing row means no match or no data, not zero; say which, retry once with the nearest spelling or role, else "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

### Quick version

```text
My [Role] req in [Place] has been open [Days open] days. Funnel: [Funnel]; days per stage [Days per stage]; budget [Budget]. Check Draup's market signals against my funnel and tell me: market, process or both, and which stage to fix.
```

### Follow-ups

- Draft a short note to the hiring manager with the slow stage, the number and the fix we agreed. Keep it neutral.
- If the market is the cause, size the levers: run the rescue check with my must-haves [Must-haves] and lowest experience [Years].
- Re-run the market check for [Second city] to see whether moving the req would change the verdict.
- Turn the funnel table into a weekly tracker I can update for this req.

### Tips

- Use your own past conversion rates where you have them: the defaults are only a starting point and vary a lot by role and level.
- Days per stage often tell more than conversion rates on a small req; a long manager review is one of the most common fixable delays.
- If offers are declined on pay while your budget sits above the market median, look at the offers actually made before asking for more budget.
- Run it again after 30 days: a verdict that moves from market to process usually means a lever has worked.

## Triage my stalled reqs

- **id:** `difficulty-triage-stalled-reqs`
- **What you get:** Up to four stalled reqs across up to three places, each classed as pay-blocked, spec-blocked, market-hard or likely process, ranked by how fast one change would unblock it, with an owner and a check-back date for each.
- **Use it when:** At a weekly stand-up or pipeline review when several reqs are stuck and you need to know which single change unblocks which. Use "Rank open roles by hiring difficulty" to rank roles by difficulty before they stall, "Rescue a req that won't fill" to size every lever on the one req this flags as market-hard, and "Market problem or our process?" when you have funnel data for one req.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Stalled reqs (e.g. Data Engineer, Toronto, 10 yrs, CAD 125,000, 80 days; Product Manager, Toronto, 6 yrs, CAD 140,000, 65 days; Cyber Security Engineer, London, 5 yrs, GBP 70,000, 95 days); Context (optional) (e.g. budget approvals take 2 weeks here)

### Detailed prompt

```text
Act as my recruiting-operations lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Stalled reqs: [up to 4, in up to 3 places; each: role, place, years asked, budget, days open, e.g. "Data Engineer, Toronto, 10 yrs, CAD 125,000, 80 days; Product Manager, Toronto, 6 yrs, CAD 140,000, 65 days"]
- Context (optional): [e.g. "budget approvals take 2 weeks here"]

STEPS
1. Resolve roles and places; say which names were used. Over 4 reqs: take the 4 open longest; offer to continue.
2. Per place, one lookup each for all its roles: hiring-difficulty score (0–10; band, top driver); talent pool (size, 95% range); median base pay with 10th–90th percentile, salary count and confidence; then Draup's modelled median for each years-asked band ±1 (roles sharing a band share a lookup; empty = overall median, labelled).
3. Per req, one lookup: the pool's experience profile; compute the share of profiles with at least the years asked.
4. Classify each req, first match wins (editable defaults):
   - "Pay-blocked": budget more than 5% under the modelled median for the years asked (editable default), or no budget given and I said offers were declined on pay.
   - "Spec-blocked": under 30% of profiles have the years asked.
   - "Market-hard": score 7+, or score 5+ with a pool under 500 or masked.
   - "Likely process": none of the above.
   Pay on under 30 salaries, Low confidence or a 10th percentile equal to the 90th can't make a req Pay-blocked: write "pay unclear".
5. Single change per class: Pay-blocked = raise the budget to that modelled median; Spec-blocked = lower the years asked to the level where 50%+ of profiles qualify (editable default); Market-hard = a rescue plan (place or role); Likely process = audit the funnel.
6. Rank by how fast one change can unblock it: Pay-blocked, Spec-blocked, Likely process, Market-hard; within a class, longest open first.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: which req one change unblocks fastest, and which needs a bigger plan.
- Recommended next step: who, what, by when on the top-ranked req, with its number.
- Table "Triage": Rank | Req (place, days open) | Class | The one change | Number behind it.
- Table "Market facts": Req | Score and band | Pool (95% range) | Median base pay (currency, USD) | Share with years asked.
- "This week": one line per req: owner (recruiter, hiring manager or reward), the change, a check-back date.
- Gaps: no applicant, interview or offer data in Draup.
- Detail: drivers, pay ranges, experience profiles.

RULES
- Scores within 0.3 tie. No score = "No Draup score", never easy: classify that req on pay and spec only, then "Likely process", flagged.
- Never multiply an experience share by the pool size.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Seniority mix is a share of Draup profiles, not of the estimated talent pool.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
```

### Quick version

```text
Triage my stalled reqs: [Stalled reqs] (role, place, years asked, budget, days open; up to 4). Class each as pay-blocked, spec-blocked, market-hard or likely process, and rank by which one change unblocks fastest.
```

### Follow-ups

- Run the full rescue check on [Market-hard req]: must-haves [Must-haves], lowest experience [Years].
- Draft the budget request for the pay-blocked req with the median, range and confidence behind it.
- Triage the next four stalled reqs on my list: [Reqs].
- For the likely-process reqs, check my funnel: [Funnel numbers].

### Tips

- List the reqs that matter most first if you have more than four; the first pass takes the longest-open ones by default.
- Pay-blocked reqs often move fastest, but only if budget approval is quick where you are: add that in Context so the ranking reflects it.
- A spec-blocked req is often a conversation, not a data problem: bring the experience share to the hiring manager as one number.
- Re-run the triage every two weeks; a req that stays 'likely process' twice needs a funnel review, not more sourcing.

## How hard is this skill to hire?

- **id:** `difficulty-skill-hard`
- **What you get:** For one skill in one place (often a new AI skill), how many people in the roles that hold it list it, what share of those pools that is, how fast postings asking for it are growing, and a plain verdict with the best role to hire from or build on.
- **Use it when:** A hire is defined by a skill rather than a title (LLM fine-tuning, model evaluation, a new platform) and a role's difficulty score can't answer it, because Draup scores roles, not skills. Use "Size a niche skill combination" to test several must-have skills together, "Where a skill clusters in a country" to find the cities that hold it, and "Score a niche role Draup doesn't name" when the hire has a niche title.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Skill (e.g. Large Language Models); Place (e.g. Bengaluru); Holder roles (optional) (e.g. Machine Learning Engineer, Data Scientist); Context (optional) (e.g. first hire with this skill)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skill: [one skill, e.g. Large Language Models]
- Place: [one city or country, e.g. Bengaluru]
- Holder roles (optional): [up to 4, e.g. Machine Learning Engineer, Data Scientist]
- Context (optional): [e.g. "first hire with this skill"]

STEPS
1. Resolve the skill and place; say which names were used. If Draup has a narrower and a broader name (e.g. a fine-tuning variant), use the one I meant and note the other.
2. Pull the top 15 titles in postings asking for the skill here. Map the biggest groups to up to 4 Draup roles (flag approximate matches), plus any I named: the holder roles.
3. Pull the holder roles' pools with the skill filter (people listing it), then without (whole pools), one lookup each; compute the skill's share of each.
4. Pull postings asking for the skill here, all roles, last 12 months and the 12 before; compute growth.
5. Pull the holder roles' hiring-difficulty scores in one lookup (band, top driver). Draup has no score for a skill, and skill filters don't change a role's score: say so.
6. Verdict, first match wins (editable defaults):
   - "Very scarce": every holder pool with the skill is masked or under 50.
   - "Scarce and heating up": the Scarce test below, with postings up 25%+.
   - "Scarce": holders under 500 in total, or under 5% of the combined role pools.
   - "Contested": postings up 25%+ and the main holder role scores High or Very High.
   - Otherwise "Findable".
   No prior-window postings: growth "new, unknown", never rising. Under 30 postings in the last 12 months: demand "thin, directional".
7. Best route: the holder role with the most people listing the skill, unless another scores 1.0+ lower with at least half as many. If Very scarce or Scarce, hire the role and build the skill, starting from the role with the highest share.

OUTPUT (phone-first: at most 2 tables before Gaps, 5 columns and 10 rows each)
- Bottom line: 2 sentences: how hard the skill is to hire here; the best route.
- Recommended next step: who, what, by when, with the number behind it.
- Table "Who holds the skill": Holder role | People listing the skill (95% range) | Share of role pool | Role score and band.
- Table "Demand for the skill": Window | Postings (all roles) | Growth | Top 3 titles.
- "Route": 2–3 bullets: hire, build or both, and from which role.
- Gaps: no difficulty score for a skill in Draup; check your own interview pass rates on the skill.
- Detail: mapped titles; whole pools with growth/yr (projected).

RULES
- Never divide postings by holders: profiles and postings tag skills differently.
- Masked pools are "fewer than 50": no share; count 0 in totals, flagged.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check the skill, every role and the place came back in each answer: a missing row means no match or no data, not zero; say which, retry once with the nearest spelling or role, else "Not in Draup".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
```

### Quick version

```text
How hard is [Skill] to hire in [Place]? Find the roles that hold it, how many people list it and their share of each role's pool, postings growth for the skill, and give a verdict with the best route.
```

### Follow-ups

- Run the same check for the narrower skill [Variant] and compare the two.
- Which employers post most for this skill here, and which are in-house rather than IT services?
- Compare this skill across [Two other cities] to see where it is easier to find.
- Build a short reskilling outline from [Holder role with highest share] to this skill.

### Tips

- New skills are often listed in job postings under many titles; check the mapped titles before trusting the holder roles.
- A broad skill name and its narrow variant can give very different answers: run the narrow one if that is what the job needs.
- When a skill is scarce, hiring the closest role and building the skill is often faster than waiting for the exact profile.

## Which job orders to work first

- **id:** `difficulty-job-order-priority`
- **What you get:** Your desk's open job orders ranked by expected fee or contract margin, weighted by Draup's hiring difficulty, the size of the talent pool and whether the order is exclusive or shared, with the two to work first and the ones to renegotiate or park.
- **Use it when:** At the Monday desk meeting or whenever new orders land and recruiters can't work them all. Use "Rank open roles by hiring difficulty" for an in-house team splitting recruiter time across one site's requisitions, "Triage my stalled reqs" for orders already stuck, and "Price a hard-to-fill search" to argue for exclusive or retained terms on one hard order.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Job orders (e.g. J1 | Java Developer | Toronto | 2 | contract | shared with 3 agencies; J2 | Registered Nurse | Toronto | 3 | perm | shared with 1 agency); Perm fee rate (e.g. 20% of first-year base); Contract spread (e.g. CAD 18 per hour, or 25% of base per hour); Contract length (e.g. 6 months at 1,950 hours a year); Context (optional) (e.g. quarter ends in 3 weeks)

### Detailed prompt

```text
Act as my desk manager's analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job orders: [up to 8, in up to 2 places: code | role | place | openings | perm or contract | terms, e.g. "J1 | Java Developer | Toronto | 2 | contract | shared with 3 agencies"]
- Perm fee rate: [e.g. 20% of first-year base]
- Contract spread: [margin per hour, e.g. CAD 18, or % of base, e.g. 25%]
- Contract length: [default 6 months at 1,950 hours a year (editable default)]
- Context (optional): [e.g. "quarter ends in 3 weeks"]

STEPS (first pass: 8 orders, 2 places)
1. Resolve places in one lookup and each role to Draup's exact name (search only unsure titles); for titles Draup lacks, use the nearest role and say so. Stop near 12 lookups.
2. Per place, three lookups for all its roles: difficulty score, band and top driver; talent size, 95% range, growth/yr (projected); median base pay, 10th–90th, confidence, salaries.
3. Order value (editable defaults):
   - Perm: Fee rate × median base × openings.
   - Contract: spread per hour × hours in the contract length × openings (a % spread applies to median base ÷ yearly hours).
   - Indicative pay (under 30 salaries, Low confidence, or 10th = 90th): value "unknown" unless I give a figure.
4. Fill odds factor, first match wins (editable defaults): Very High 0.35; High 0.55; Moderate 0.75; Low 0.9; no score 0.5, marked "unknown". Then ×0.7 if talent size is under 50 × openings (thin pool); a masked or missing pool = thin, "unknown".
5. Terms factor (editable defaults): exclusive or retained 1.0; shared, 1–2 agencies 0.6; 3+ 0.35; not stated 0.5, marked "assumed".
6. Priority score = order value × fill odds × terms. Rank highest first. Unknown-value orders rank after all valued ones, by fill odds.
7. Flag "renegotiate" (first match wins): Very High difficulty on shared terms; thin pool with 2+ openings; a client budget I mention below Draup's median. Then "park": an unflagged order under 25% of the top priority score (editable default). Nothing flagged: say so.

OUTPUT
- Bottom line: 2 sentences: the 2 orders to work first and any to renegotiate or park.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Work these first": Rank | Order (role, place) | Value (local) | Fill odds (band; pool) | Priority score.
- "Renegotiate or park": one line per flagged order: flag, number behind it, ask (exclusivity, wider spec, higher rate).
- Gaps: Draup has no submittal, client-response or interview-to-offer data; tune factors to your desk's fill history.
- Detail: drivers, pools, pay detail, USD, factors.

RULES
- Values and scores are estimates: say so once.
- Never compare difficulty scores across places; a score within 0.3 of a band edge takes the harder band's factor.
- Use the codes only; never output a client's or candidate's name.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries is indicative only.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years); a missing growth figure is "unknown".
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its top driver: the highest-scoring of pool size, supply vs demand, employer competition, demand growth, pool growth, adjacent-skill supply. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank my job orders [Job orders] (code | role | place | openings | perm or contract | terms) by fee at [Perm fee rate] or margin at [Contract spread] over [Contract length], weighted by Draup's difficulty, pool and terms; flag what to renegotiate or park.
```

### Follow-ups

- For the order flagged to renegotiate, build the case for exclusive terms with the data.
- Which employers are posting the top-ranked role in this city, so we can market candidates to them too?
- Rerun the ranking with a contract spread of 22% instead.
- Suggest a wider spec for the thin-pool order: adjacent titles and cities to search.

### Tips

- Refresh the ranking when terms change: an order going exclusive often jumps several places.
- Tune the fill-odds factors to your own desk's fill rates after a quarter of use.
- Orders with no reliable Draup pay figure are not worthless; get the client's budget and rerun.
- Keep perm and contract orders in one list only if the same recruiters work both.

## Set fill-time targets by role difficulty

- **id:** `difficulty-fill-time-targets`
- **What you get:** Tiered days-to-fill targets for up to 10 roles in one place, built from your own history and Draup's hiring difficulty, pool pressure and posting momentum, with the roles that are slower than the market explains flagged for a process review.
- **Use it when:** Once a year when you agree recruiting targets with service-line or business leaders, or when a hiring manager disputes a target. Use "Rank open roles by hiring difficulty" to split recruiter time across open reqs without targets, "Market problem or our process?" to diagnose one slow req with its funnel, and "Recruiter capacity for our hiring plan" to turn the same tiers into recruiter headcount.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Place (e.g. Milwaukee, Wisconsin); Roles (e.g. Registered Nurse 46 days, 180 hires; Phlebotomist 38 days, 40 hires; Business Analyst 52 days, 12 hires); Planned hires next year (optional) (e.g. Registered Nurse 200); Target policy (optional) (e.g. no target more than 15% looser than today); Context (optional) (e.g. corporate roles share one recruiter)

### Detailed prompt

```text
Act as my recruiting-operations lead setting days-to-fill targets with hiring managers. Use Draup for Talent for every market fact; days-to-fill history is mine.

INPUTS (edit these)
- Place: [one metro or country, e.g. Milwaukee, Wisconsin]
- Roles: [up to 10, each with our median days to fill and hires, last 12 months, e.g. "Registered Nurse 46 days, 180 hires; Phlebotomist 38 days, 40 hires"]
- Planned hires next year (optional): [per role, e.g. "Registered Nurse 200"]
- Target policy (optional): [e.g. "no target more than 15% looser than today"]
- Context (optional): [e.g. "corporate roles share one recruiter"]

STEPS
1. Resolve the place and roles (search only titles you are unsure of); use the nearest Draup role for internal titles, flagged approximate. Over 10 roles: take the 10 with most hires. Retry missing roles together; stop near 12 lookups.
2. Hiring difficulty for all roles in one lookup (0–10; ×10 if given as 0–1), with band and top driver.
3. Talent pool for all roles in one lookup: size, 95% range, growth/yr (projected). Pool pressure = planned hires (else last 12 months' hires) ÷ talent size, %; say which.
4. For the 3 hardest roles only (tie for third: more hires wins): monthly postings, last 24 complete months, re-sorted by month. Momentum = last 3 months vs a year earlier.
5. Tier per role (first match wins; editable defaults):
   - Tier 1 (specialist): Very High difficulty, pool pressure 5%+, or a pool under 100 or masked.
   - Tier 2 (hard): High difficulty or pool pressure 2–4.9%.
   - Tier 3 (standard): Moderate or Low difficulty; or no score but a known pool with pressure under 2% ("score unknown").
   - Unknown: no score, no pool: keep the row, no market target.
6. Tier baseline = median of OUR days across that tier's roles (under 2 roles: our median across all roles, say so). Roles under 5 hires a year (editable default) stay out of baselines. A harder tier's baseline must exceed the easier tier's; else use the easier one's +10% (editable default) and say so.
7. Target = tier baseline; Heating (+10% or more) adds 10%, Cooling (−10% or less) takes off 10%; apply my policy; round to 5 days, never breaking my policy.
8. Flag: our days 25%+ above target = "behind the market" (fix intake, interviews or approvals first); 25%+ below = "ahead" (don't loosen).

OUTPUT
- Bottom line: 2 sentences: roles per tier, and which are slower than the market explains.
- Recommended next step: one action (who, what, by when) and the number behind it.
- Table "Fill-time targets": Role | Tier (difficulty, band) | Our days now | Target days | Flag. Tier 1 first.
- Table "Why this tier": Role | Talent pool (95% range) | Pool pressure | Momentum | Main driver.
- "Talking points for hiring managers": up to 3 bullets, one number each.
- Gaps: Draup has no time-to-fill, applicant or offer data; targets rest on your history.
- Detail: drivers, monthly postings, tier baselines.

RULES
- Scores within 0.3 are a tie: take the harder tier.
- A role with no days-to-fill history gets its tier baseline, marked "provisional".
- Momentum on under 50 postings in either window is "thin" and changes nothing.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. Check every role came back in each answer: a missing row means Draup didn't recognise the name or has no data, not zero; retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Monthly postings include job boards: use them for momentum only, never as demand totals.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] in [Place], with our days to fill and hires: tier each role by hiring difficulty, pool pressure and posting momentum, set days-to-fill targets per tier from our history, and flag roles slower than the market explains.
```

### Follow-ups

- For each role flagged "behind the market", list the three process questions to ask its hiring manager and the Draup figure that rules out the market.
- Turn these targets into a one-page agreement for service-line leaders, one row per role, with the reason for each tier in plain words.
- Rerun the targets using next year's planned hires instead of last year's, and show which roles change tier.
- Use these tiers to work out how many recruiters our hiring plan needs each quarter.
- Add our other site and show where the same role lands in a different tier.

### Tips

- Agree the tiers before the numbers: hiring managers usually accept a longer target for a specialist role once they see the pool and the competition behind it.
- Licensing, credentialing and background checks often add days that no market data explains; track them as a separate stage so they don't hide inside days to fill.
- Rerun mid-year for roles whose momentum changed: a cooling market is a fair reason to tighten a target.
