# Workforce planning

Build, buy or borrow; whether a hiring plan is feasible; scenarios, peer benchmarks and critical-role risk.

## Build, buy or borrow a capability

- **id:** `planning-build-buy-borrow`
- **What you get:** A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- **Use it when:** A business unit asks for a new capability (for example 40 site reliability engineers) and you must decide how to source it before headcount is approved. Use "Contract or full-time for this role?" when the sourcing route is settled and you only need the employment mix for a fixed headcount, and "Map our shift to future roles" when several of today's roles could feed several future roles.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Capability (role) (e.g. Site Reliability Engineer); Location (e.g. Hyderabad); Headcount needed (e.g. 40 in 12 months); Our company website (e.g. northwindhealth.com); Adjacent roles (optional) (e.g. DevOps Engineer, Cloud Engineer); Context (optional) (e.g. we have 25 DevOps engineers in Hyderabad today)

### Detailed prompt

```text
Act as my strategic workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Capability (role): [e.g. Site Reliability Engineer]
- Location: [one city or country, e.g. Hyderabad]
- Headcount needed: [e.g. 40 in 12 months]
- Our company website: [e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Adjacent roles (optional): [roles you could reskill from, e.g. DevOps Engineer]
- Context (optional): [e.g. "25 DevOps engineers in Hyderabad"]

STEPS
1. Resolve the role, location and adjacent roles. Find our company by website and check it is the company I meant; if it is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me.
2. Buy: pull the role's talent size (95% range, growth per year), difficulty with drivers and base pay (median, 10th–90th percentile, confidence, salaries) in the location.
3. Build: use the adjacent roles I named, else roles my Context says we employ, else the 2 closest of Draup's related roles (skip ERP and sales roles). Pull the same size, difficulty and pay, and compare each with the target's top 15 skills from Draup's skill list (not the role description): shared and missing.
4. Borrow: resolve the nearest workload to Draup's exact workload name first (e.g. "Artificial Intelligence & Data Science", not "Artificial Intelligence"; a near-miss name returns no vendors rather than an error), then list our company's vendors active in it, sorted by engagements yourself: vendor, engagements, delivery locations, relationship type. If our company isn't in Draup, rate Borrow "not checked".
5. Rate each option and recommend a buy/build/borrow mix.

OUTPUT
- Bottom line: 2 sentences: the mix and the number that drives it.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Option scorecard": Option | Key evidence | Rating (Green/Amber/Red) | Share of plan.
- "Adjacent roles": Role (source) | Talent size | Difficulty (0–10, band) | Median base vs target | Shared (of 15) and missing skills.
- Gaps: your bench, training capacity, vendor rates, time-to-fill.
- Detail: the target role's figures; top 10 vendors.

RULES (editable defaults; first match wins)
- Buy: Red at difficulty 7+ or plan over 5% of the pool; Amber at difficulty 5–6.9 or 2–5%; else Green.
- Build: Green when an adjacent role has 3× the target's pool, 10+ shared skills and lower difficulty; Amber when it shares 7+ skills but misses the pool or difficulty test; else Red. A role from our own bench needs only the skills test. Median pay gap = rough uplift for a reskilled person.
- Borrow: Red with no active vendor; Green with 2+ vendors, or one vendor and a need under 12 months; else Amber.
- Compare the plan with yearly net supply growth (talent size × projected growth per year), a pressure gauge, not people you can hire; no growth figure = "not checked".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Vendor data counts engagements (Draup-derived records, not contracts or headcount).
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build, buy or borrow [Headcount needed] [Capability (role)] in [Location]? Score buying (pool, growth, difficulty, pay), building (our bench or 2–3 adjacent roles: skill overlap, pay gap) and borrowing (our vendors for this work); recommend a mix.
```

### Follow-ups

- Build a 90-day reskilling plan for the closest adjacent role: the missing skills in learning order and the certifications postings ask for most.
- Run the same scorecard for [Second location] and show both locations side by side.
- Which of our existing vendors deliver this workload from [Location] or nearby, and how many engagements does each have?
- Turn the scorecard into a one-page decision memo for [Business leader] with the recommended mix and its cost at median base pay.

### Tips

- Name the adjacent roles you actually have on staff, or list them in Context; Draup's related roles come from the same job family and are often not your real bench.
- Add a Context line with your internal headcount: the build option is only as strong as the bench behind it.
- A vendor already doing this work for you is often the fastest bridge while you hire or reskill.

## Map our shift to future roles

- **id:** `planning-role-transition-map`
- **What you get:** A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- **Use it when:** A strategy shift moves work from today's roles to new ones (for example mechanical design to embedded software and functional safety) and you need a portfolio view before a reskilling budget is set. Use "Reskilling path between two roles" for the learning plan of one pair, and "Build, buy or borrow a capability" when one future role also needs a vendor option. Use "Grow, hold or reshape our roles" first if you still need to decide which current roles shrink.
- **Best for:** Workforce Planner & People Analytics, L&D & Skills, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Current roles (e.g. Mechanical/Machine Design Engineer, Embedded Software Engineer); Future roles (e.g. ADAS Engineer, Functional Safety Engineer); Location (e.g. Pune); Future headcount (optional) (e.g. ADAS Engineer 25, Functional Safety Engineer 15); Context (optional) (e.g. we employ 300 mechanical design engineers and 80 embedded engineers in Pune)

### Detailed prompt

```text
Act as my workforce-transition planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Current roles: [up to 3 you employ, e.g. Embedded Software Engineer]
- Future roles: [up to 3, e.g. ADAS Engineer, Functional Safety Engineer]
- Location: [one city or country, e.g. Pune]
- Future headcount (optional): [e.g. "ADAS Engineer 25, Functional Safety Engineer 15"]
- Context (optional): [e.g. "300 mechanical design and 80 embedded engineers in Pune"]

STEPS
1. Resolve every role and the location; a common title may not be a Draup role: use the nearest and say so. First pass: 4 roles in all; offer the rest.
2. Skills: pull Draup's top-15 skill list for each role (never the role description's); if a role has none, or its list describes different work from the title as my industry uses it (e.g. lab-instrument calibration skills for an engine-calibration role), use the top 15 skills in its postings in the location (country if thin; last 12 months, no job boards), marked "from postings" and indicative if the top skill appears in under 10.
3. For each current → future pair, count shared skills (same name) and adjacent ones (close variants, e.g. "C++" and "Embedded C++"); two adjacent = one shared. Don't count general office tools (e.g. Microsoft Office, Excel, PowerPoint) as shared; list them separately. List the top 3 missing.
4. One lookup per measure for all roles: talent size (95% range, growth per year), base pay (median, 10th–90th percentile, confidence, salaries); difficulty with drivers for future roles.
5. Call each pair (editable defaults, first match wins): no skills for either role = "unknown" (never Hire by default); 7+ shared = Reskill; 4–6 shared and the future role hard to buy (difficulty High+ or my headcount over 5% of its pool) = Reskill with a bridge programme; 4–6 otherwise = Either (hire first, reskill second); 3 or fewer = Hire.
6. For each future role, pick the best-matched current role and split my headcount: half from a Reskill pair, a third from a bridge pair (rounded down), the rest hired (editable); never reskill more people than my Context says we employ.

OUTPUT
- Bottom line: 2 sentences: which future roles to grow from your own people and which to hire.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Transition map": Current → Future | Shared + adjacent (of 15) | Pay gap (future vs current, %) | Future pool (difficulty band) | Call. Best pair per future role first.
- "Plan by future role": Future role | Best source role | Reskill | Hire | Why.
- Gaps: your people's real skills, training capacity, willingness to move.
- Detail: skill lists; size, growth/yr (projected) and pay per role.

RULES
- A negative pay gap means the future role pays less here: flag a retention risk, not an uplift.
- A gap built on indicative or placeholder pay is "indicative" and never changes a call.
- If a current role scores Hire against every future role, suggest a nearer future role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Map [Current roles] to [Future roles] in [Location]: shared skills, pay gap and the future role's pool and difficulty for each pair; call reskill or hire, and split [Future headcount] into reskill and hire.
```

### Follow-ups

- For the best Reskill pair, build the learning plan in waves, as in "Reskilling path between two roles".
- Run the same map for [Second location] and show which future roles are easier to hire there.
- Cost the plan by future role: reskilled people at their current median plus the pay gap, and hires at the future role's median. Base pay only.
- Turn the transition map into a one-page note for the CHRO with the reskill and hire numbers per future role.

### Tips

- Shared skills from Draup's lists measure what the roles have in common in the market, not what your people know; check a sample of real profiles before you fund a programme.
- List the roles you actually employ in Context with headcounts, so the plan never reskills more people than you have.
- Newer roles often have thin skill lists; the postings fallback is usually closer to what employers want today.

## Can we hire this many here?

- **id:** `planning-hire-feasibility`
- **What you get:** A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- **Use it when:** Before a hiring number goes into a business case, or when a leader asks "can we get 80 of these in Warsaw by next year?". Use "Stress-test our hiring plan" when you have several role-location lines to check at once, and "Best, base and worst hiring cases" to see at what volume or speed the line turns Red.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Location (e.g. Warsaw); Planned hires (e.g. 80); Timeframe (e.g. 12 months); Context (optional) (e.g. hybrid, English required, 30 analysts there already)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Analyst]
- Location: [one city, e.g. Warsaw]
- Planned hires: [e.g. 80]
- Timeframe: [e.g. 12 months]
- Context (optional): [e.g. "hybrid, English required, 30 analysts there already"]

STEPS
1. Resolve the role and location.
2. Talent size: 95% range, projected growth per year and profile count. If it is masked (e.g. "< 50") or implausibly small next to the profile count, say so and use the area holding the pool.
3. Hiring difficulty with drivers.
4. Total postings for the role in the location, last 12 months (including unclassified), and the top 15 employers posting (flag any out of place). If postings are under 5% of talent size, retry once by common job titles; say which count you used.
5. Median base pay, 10th–90th percentile and salary count.
6. Calculate, scaled to the timeframe: share of pool = hires ÷ talent size; share of yearly growth = hires ÷ (talent size × projected growth per year); share of postings = hires ÷ 12-month postings.
7. If the verdict is Amber or Red, pull the top 5 locations for the role in the same country (size and median pay). Test the 2 largest other pools: plan as % of pool and difficulty.

OUTPUT
- Bottom line: 2 sentences: the verdict and what it means for the plan (keep, phase, split or move).
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Feasibility check": Test | Our plan | Market | Result | Rating. Rows: the four tests, then overall.
- "Who you'd compete with": Employer | Postings (last 12 months) | Type (in-house, IT services, staffing). Top 8 after removing job boards.
- "Fallback locations" (only if Amber or Red): Location | Talent size | Difficulty (band) | Median base pay (local, USD) | Plan as % of pool.
- Gaps: your time-to-fill, offer acceptance, referrals.
- Detail: size with range and profiles; pay with 10th–90th percentile, confidence, salaries.

RULES (editable defaults)
- Share of pool: Green up to 2%, Amber 2–5%, Red over 5%; halve these for timeframes under 12 months.
- Share of yearly growth: Amber at 50–100%, Red above 100%; zero or negative growth = Red; no growth figure = "not checked". It's a pressure gauge, not people available to hire.
- Share of postings: Amber above 10%, Red above 25%.
- Hiring difficulty: High makes the verdict at least Amber, Very High makes it Red. Overall = the worst of the four tests; a test marked "not checked" never lowers it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Job postings cover the last 12 months. Leave out job boards and aggregators, flag staffing firms, merge duplicate names, and separate IT-services and consulting firms from in-house employers.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Can we hire [Planned hires] [Role] in [Location] within [Timeframe]? Show the plan as a share of the talent pool, yearly supply growth and market postings, hiring difficulty, top rival hirers, a Green/Amber/Red verdict and fallback locations.
```

### Follow-ups

- Split the plan between [Location] and the best fallback location so neither goes above 2% of its pool, and show the base-pay difference.
- Which of the competing employers are shrinking or announcing layoffs, so we can recruit from them first?
- Phase the plan by quarter so each quarter stays Green on share of pool.
- Write a short note for the hiring manager (or your client) explaining the verdict and the fallback options. Check your Draup licence before publishing Draup data externally.

### Tips

- Talent size is everyone doing the role, not people looking for a job; a plan above a few percent of the pool usually means paying above median or waiting longer.
- If IT-services firms dominate the competing employers, expect them to hire in volume at lower pay; in-house rivals usually compete harder on pay and brand.
- Run it again with a broader role name if the pool looks thin: Draup often splits broad occupations into several specific roles.

## Best, base and worst hiring cases

- **id:** `planning-plan-scenarios`
- **What you get:** For up to 3 hiring lines in one location, a Green/Amber/Red verdict at three volumes and two timeframes, plus the tipping points: how many hires each line can take before it turns Amber and then Red.
- **Use it when:** Leaders debate how big or how fast a hiring plan should be, or finance wants a range rather than one number. Use "Can we hire this many here?" for a deep check of one fixed number with rival hirers and fallback cities, and "Stress-test our hiring plan" to test budgets across many lines.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Hiring lines (e.g. Embedded Software Engineer 40; Functional Safety Engineer 12); Location (e.g. Pune); Scenarios (optional) (e.g. best 70%, base 100%, worst 150% of plan); Timeframes (optional) (e.g. 12 months and 6 months); Context (optional) (e.g. worst case = a second vehicle programme is approved)

### Detailed prompt

```text
Act as my workforce-scenario planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring lines: [up to 3 roles with base-case hires, e.g. "Embedded Software Engineer 40; Functional Safety Engineer 12"]
- Location: [one city or country, e.g. Pune]
- Scenarios (optional): [volumes as % of base; default: best 70%, base 100%, worst 150%]
- Timeframes (optional): [two; default: 12 months and 6 months]
- Context (optional): [e.g. "worst case = a second vehicle programme is approved"]

STEPS
1. Resolve the roles and location.
2. For all roles in the location, one lookup per measure: talent size (95% range, projected growth per year, profile count) and hiring difficulty with drivers. If a size is masked (e.g. "< 50") or implausibly small, say so and use the area holding the pool.
3. For each role, total job postings in the location over the last 12 months (add up all industries, including unclassified). If postings are under 5% of talent size, retry once by common job titles; say which count you used.
4. For each line, scenario and timeframe, with yearly rate = hires × 12 ÷ months: share of pool = hires ÷ talent size; share of yearly growth = yearly rate ÷ (talent size × projected growth per year); share of postings = yearly rate ÷ 12-month postings.
5. Rate each case (editable defaults; check in this order, first match wins):
   - Red: share of pool over 5% (2.5% under 12 months), share of postings over 25%, share of yearly growth over 100% or zero/negative growth, or Very High difficulty.
   - Amber: share of pool over 2% (1% under 12 months), share of postings over 10%, share of yearly growth 50–100%, or High difficulty.
   - Green: everything else.
   A measure Draup lacks is "not checked" and never makes a case greener.
6. Tipping points per line and timeframe: the hires at which the first of the three share tests crosses its Amber cut-off, and its Red cut-off. If difficulty alone makes a line Amber or Red, say no volume turns it Green.

OUTPUT
- Bottom line: 2 sentences: the largest plan that stays out of Red in each timeframe, and the line that breaks first. If difficulty fixes every rating, lead with the tipping points.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Scenario grid": Line | Timeframe | Best | Base | Worst (each case: hires · rating).
- "Tipping points": Line | Timeframe | Amber at (hires) | Red at (hires) | What breaks first (pool, postings, growth or difficulty).
- Gaps: your time-to-fill, offer acceptance, internal mobility and backfill share.
- Detail: per role: talent size (95% range), growth/yr (projected), postings (last 12 months), difficulty (0–10, band, top drivers).

RULES
- Round hires to whole people and print the scenario volumes used.
- Share of yearly growth is a pressure gauge, not people available to hire; say so beside it.
- When the worst case is Red only because of the 6-month timeframe, say that phasing, not volume, is the fix.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth).
- Job postings cover about the last 12 months unless I give dates; call them postings, not hires.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Test [Hiring lines] in [Location] at best, base and worst volumes over two timeframes: plan as % of pool, yearly supply growth and postings, plus difficulty; rate each case and show where each line turns Amber and Red.
```

### Follow-ups

- Phase the base case by quarter so every quarter stays Green on share of pool.
- For the line that breaks first, find the two largest other pools in the same country and re-run its worst case there.
- Add a fourth scenario at [Volume] and show its tipping point.
- Turn the scenario grid into a one-slide range for the planning committee: best, base and worst, with the tipping point for each line.

### Tips

- Tie each scenario to a business trigger in Context (a programme approval, a site opening) so leaders see what moves the plan between cases.
- Tipping points are usually more useful than the grid itself: they turn a debate about one number into a ceiling everyone can see.
- Short timeframes often turn a safe volume Red; phasing is usually cheaper than moving the work.

## Stress-test our hiring plan

- **id:** `planning-plan-stress-test`
- **What you get:** A line-by-line Red/Amber/Green check of your hiring plan (up to 8 role-location lines): each line as a share of its talent pool, its hiring difficulty and whether your budgeted base pay lands inside Draup's market range, plus three fixes.
- **Use it when:** At annual or quarterly planning, once the hiring plan is drafted and before it's approved, to find the lines most likely to slip. Use "Can we hire this many here?" to go deep on a single line with rival hirers and fallback locations, and "Best, base and worst hiring cases" to test volumes and timeframes rather than budgets. If you only have headcount targets, run "Turn a headcount target into hires" first.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Hiring plan (e.g. Data Scientist | Bengaluru | 40 | INR 2,600,000; Product Manager | Toronto | 6 | CAD 150,000; Data Scientist | Toronto | 10 | CAD 100,000); Timeframe (e.g. 12 months); Context (optional) (e.g. Toronto lines are backfills; Bengaluru is a new team)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring plan: [one line per role and location: Role | Location | Hires | Budgeted annual base pay (optional), e.g. "Data Scientist | Bengaluru | 40 | INR 2,600,000; Product Manager | Toronto | 6 | CAD 150,000; Data Scientist | Toronto | 10 | CAD 100,000"]
- Timeframe: [e.g. 12 months]
- Context (optional): [e.g. "Toronto lines are backfills; Bengaluru is a new team"]

STEPS
1. Resolve every role and location and list Draup's names. Group the lines by location; if the same role appears twice in one location, add the hires together. Cap the first pass at 8 lines in up to 3 locations and offer to continue.
2. For each location, one lookup per measure covering all its roles: talent size (95% range, projected growth per year), hiring difficulty with drivers, and base pay (median, 10th–90th percentile, confidence, number of salaries). If a pool looks implausibly small for a large city, say so and check the country's top locations.
3. For each line, calculate share of pool (hires ÷ talent size), the difficulty band and the budget position (vs the 10th percentile, median and the 90th percentile, local currency).
4. Rate every line, then propose three fixes, each tied to a line: move hires to a location in the plan where the role is easier, phase hires across quarters, or raise the budget to the median.

OUTPUT
- Bottom line: 2 sentences: how many lines are Red, Amber and Green, and the single biggest risk to the plan.
- Recommended next step: one action (who, what, by when) and its justification.
- "Plan check": Line (role, location, hires) | % of pool | Difficulty (0–10, band) | Budget vs market (% vs median) | Rating. Red lines first; within a colour, largest budget gap first.
- "Three fixes": each with the line it fixes and the number that justifies it.
- Gaps: your time-to-fill, offer data, approved pay bands.
- Detail: per location: Role | Talent size (95% range) | Growth/yr (projected) | Median base (10th–90th percentile, local and USD, confidence, salaries).

RULES
- Share of pool: Green up to 2%, Amber 2–5%, Red over 5% (editable defaults); halve the thresholds for timeframes under 12 months; for timeframes over 12 months test the yearly rate (hires × 12 ÷ months) and suggest "Three-year talent gap for critical roles".
- Budget: below the 10th percentile = Red; between the 10th percentile and the median = Amber (expect to lose candidates on pay); at, above or within 5% below the median = Green; above the 90th percentile = flag as possible overpay or mis-levelled role (editable defaults). No budget, no Draup pay or placeholder pay for the line = "not checked".
- Difficulty: High makes a line at least Amber; Very High makes it Red. A line's rating is the worst of pool, difficulty and budget; "not checked" never lowers it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the median or to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Stress-test my hiring plan [Hiring plan] (role | location | hires | budgeted base) over [Timeframe]: per line, plan as % of the talent pool, hiring difficulty and budget vs Draup's base-pay range; rate Red/Amber/Green and give 3 fixes.
```

### Follow-ups

- Re-run the plan check with the three fixes applied and show what changes colour.
- For every Red line, find the two easiest locations in the same country for that role.
- Add up the plan's annual base payroll at Draup's median pay, by location, in USD.
- Turn the plan check into a one-slide summary for the CHRO with the three fixes.

### Tips

- Paste the plan straight from your spreadsheet as Role | Location | Hires | Budget; one line per row works best.
- Use budgets in local currency: converting first adds exchange-rate noise to the comparison.
- Backfills and new roles have different risks; say which is which in Context so the fixes make sense.

## When to time our hiring waves

- **id:** `planning-hiring-wave-timing`
- **What you get:** A quarter-by-quarter phasing of your hiring plan for one role in one location, based on 24 months of job postings (busy and quiet quarters that repeat in both years) and when up to 3 named peers post most.
- **Use it when:** A hiring plan is approved and you need to phase it across quarters, or your drives keep colliding with competitors' peaks. Use "Is demand rising or falling?" for the overall market trend, and "Best, base and worst hiring cases" to settle the plan's size first. For a seasonal peak of frontline roles, use "Plan a seasonal frontline hiring peak".
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Embedded Software Engineer); Location (e.g. Pune); Planned hires (e.g. 40 over the next 4 quarters); Peers (optional) (e.g. fabrikammotors.com, cohoservices.com); Context (optional) (e.g. our financial year starts in April; notice periods are 90 days)

### Detailed prompt

```text
Act as my recruitment-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Embedded Software Engineer]
- Location: [one city or country, e.g. Pune]
- Planned hires: [e.g. "40 over the next 4 quarters"]
- Peers (optional): [up to 3 websites, e.g. fabrikammotors.com, cohoservices.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "our financial year starts in April; notice periods are 90 days"]

STEPS
1. Resolve the role and location to Draup's exact names and say which were used. Find each peer by website and check it is the company I meant; if it is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me.
2. Pull monthly job postings for the role in the location for the 24 most recent complete months (leave out the current part-month). Months arrive sorted by count: re-sort them by date, and treat a missing month as zero.
3. Split the series into two 12-month windows. In each, month index = the month's postings ÷ that window's monthly average × 100; a calendar quarter's index = the average of its three months' indices. A quarter is a repeat peak if its index is 110 or more in both windows and a repeat lull if it is 90 or less in both (editable defaults); otherwise "no clear pattern".
4. Trend: postings in the last 12 months vs the 12 before, to show whether the whole market is heating or cooling.
5. For each peer, pull its monthly postings for the role in the location's country over the same 24 months and find its busiest quarter in each window. Under 30: retry once with its unit in that country (often a subsidiary), saying which; still under 30 = indicative, not used for phasing.
6. Phase the plan (editable defaults): give repeat lulls up to 1.5× the even share (plan ÷ quarters), hold repeat peaks to 0.75× the even share, and avoid quarters where 2 or more peers peak in both windows. Spread what a held peak gives up evenly across the other quarters. If no quarter repeats, phase evenly and say timing gives no edge. With a notice period, apply this to the quarter offers go out, not start dates.

OUTPUT
- Bottom line: 2 sentences: the best and worst quarters to hire in and how the plan is phased.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Market rhythm": Quarter | Postings, window 1 | Postings, window 2 | Index (window 1, window 2) | Pattern.
- "Phased plan": Quarter | Planned hires | Offers out by | Why (market or peer evidence).
- Gaps: your requisition approvals, campus calendars and budget cycles; postings show demand, not hires.
- Detail: the 24-month series by month; each peer's postings by quarter.

RULES
- Use calendar quarters unless my Context gives a financial year. If it starts in January, April, July or October, relabel the quarters; otherwise rebuild them from the financial-year months.
- If I give a notice period, say when offers must go out for each wave.
- A pattern needs the same quarter in both windows; never call one busy month a pattern.
- If the market is cooling by more than 15% (editable default), say so: lulls may deepen and the plan can lean earlier.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings are counted by posting month; state the two 12-month windows you compare and call postings demand, not hires. Company postings carry no pay.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Phase [Planned hires] [Role] in [Location] by quarter: 24 months of postings to find quarters that peak or lull in both years, when [Peers] post most, and a phased plan with the reason for each quarter.
```

### Follow-ups

- Add our own past hiring by quarter from [Our numbers] and show where we hired against the market's peaks.
- Run the same rhythm for [Second role] so both campaigns don't peak in the same quarter.
- For the quietest quarter, which employers still post most for this role in the location?
- Turn the phased plan into a short note for recruiting operations with the offer dates for each wave.

### Tips

- Lulls in postings often mean less competition for the same people, but also fewer people actively looking; pair a lull quarter with direct sourcing rather than job ads alone.
- Peer patterns at city level are often too thin to read; the country view usually shows the rhythm more clearly, and a company's tech centre may post under a subsidiary name.
- Plan offers, not start dates: long notice periods push every wave a quarter later than the posting calendar suggests.

## Which cities can absorb our hiring?

- **id:** `planning-cities-absorb`
- **What you get:** A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split.
- **Use it when:** The hiring number is fixed but the city is open, for example "where in Germany can we add 60 mechanical engineers?". Use "Team cost across three locations" when you've narrowed it to 2–3 sites and need a mixed team's cost, and "Shortlist cities for a new hub" when you already have candidate cities and want cost of living in the score.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Mechanical Engineer); Country (e.g. Germany); Planned hires (e.g. 60 in 12 months); Must-include cities (optional) (e.g. Munich, Berlin); Pay ceiling (optional) (e.g. EUR 85,000 median base)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Mechanical Engineer]
- Country: [e.g. Germany]
- Planned hires: [e.g. 60 in 12 months]
- Must-include cities (optional): [e.g. Munich, Berlin]
- Pay ceiling (optional): [median annual base you can pay, e.g. EUR 85,000]

STEPS
1. Resolve the role, country and any must-include cities.
2. Pull the top 10 locations for the role in the country, ranked by talent size, with median base pay. Use the location names exactly as listed (some appear as wider areas, not cities). Ignore this ranking's own difficulty figure; it differs from the score in step 3.
3. Keep the 4 largest pools plus any must-include city (5 at most; offer the rest). For each, pull talent size with the 95% range and projected growth per year, and the hiring-difficulty score with its drivers (one location per lookup).
4. Pull base pay for the role across the shortlisted cities in one lookup (median, 10th–90th percentile, confidence).
5. Calculate the plan as a share of each pool, then score each city 0–100 on four measures, each scaled against the best city (= 100; negative growth = 0): pool size 35%, hiring difficulty 30% (lower is better), median pay 20% (lower is better), projected growth 15% (editable weights). Drop cities above my pay ceiling.
6. Recommend a primary city. If no single city keeps the plan at 2% of its pool or less, propose a split across the top 2–3.

OUTPUT
- Bottom line: 2 sentences: the best city (or split) and the trade-off it involves.
- Recommended next step: one action (who, what, by when) and its justification.
- "City shortlist": City | Talent size (growth/yr, projected) | Difficulty (0–10, band) | Median base pay (local, USD) | Plan as % of pool. Ranked by score.
- "Suggested split": City | Hires | % of its pool | Why.
- Gaps: what Draup doesn't cover here (office costs, incentives, language needs, your existing sites); offer a city profile for the winner.
- Detail: 10th–90th percentile and confidence per city; scores by measure.

RULES
- Absorption: Green up to 2% of a city's pool, Amber 2–5%, Red over 5% (editable defaults).
- A city with Very High difficulty can't be the primary city, whatever its score.
- A city missing a measure (no difficulty score, no growth figure) is scored on the others with the weights rescaled; say so; it can't be the primary city unless it also has the largest pool.
- If pay confidence is low or the 10th percentile looks implausible, mark that city's pay indicative and don't let it decide the ranking.
- If the country has fewer than 3 cities with data for the role, say so and offer to widen the role or the region.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Difficulty scores within 0.3 points are a tie: say "no meaningful difference" and decide on pool size or pay instead.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which cities in [Country] can absorb [Planned hires] [Role]? Rank the top 5 by talent pool, projected supply growth, hiring difficulty and median base pay; show the plan as % of each pool and suggest a split.
```

### Follow-ups

- Profile the top city: cost of living, corporate tax, governance and the biggest local employers.
- Which employers in the top two cities post the most jobs for this role, and are any of them shrinking?
- Run the same shortlist for [Second country] and compare the two winners.
- Cost a team of [Team mix] in the top three cities at median base pay.

### Tips

- Draup sometimes files talent under a wider area rather than a city; use the names the ranking returns rather than your own spelling.
- Weights are a judgement call: raise the difficulty weight if speed matters more than cost.
- If a broad role looks thin, try sibling roles too; Draup often splits broad occupations into several specific roles.

## Team cost across three locations

- **id:** `planning-team-cost-scenario`
- **What you get:** A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split.
- **Use it when:** You're choosing where to place a new team or capability-centre pod and finance wants base-pay cost next to hiring risk. Use "Which cities can absorb our hiring?" instead when you don't have a shortlist of locations yet.
- **Best for:** Workforce Planner & People Analytics, Total Rewards & Compensation, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Team (e.g. Data Engineer x12, Business Analyst x6, Quality Assurance Engineer x8); Locations (e.g. Pune, Manila, Krakow); Summary currency (e.g. USD); Cost loading (optional) (e.g. 1.3x base for benefits and employer taxes)

### Detailed prompt

```text
Act as my workforce-cost analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Team: [roles and headcount, up to 4 roles in the first pass (offer the rest), e.g. Data Engineer x12, Business Analyst x6, Quality Assurance Engineer x8]
- Locations: [exactly 3 cities or countries, e.g. Pune, Manila, Krakow]
- Summary currency: [e.g. USD]
- Cost loading (optional): [a multiplier on base pay for benefits and employer costs, e.g. 1.3x; default: none]

STEPS
1. Resolve every role and the 3 locations; say which names were used.
2. For each location, pull base pay for all roles in one lookup: median, 10th–90th percentile, confidence and number of salaries. If a role's confidence is low, it rests on under 30 salaries, or its 10th percentile equals its 90th percentile or looks implausible, also pull the country-level figure for that role and use whichever rests on more salaries, saying which.
3. For each location, pull talent size (95% range, projected growth per year) and the hiring-difficulty score for all roles. If a pool looks implausibly small for a large city, say so and check the country's top locations for that role.
4. Calculate per role and location: payroll = headcount × median base; plan as % of pool; difficulty band. Total each location in local currency and in the summary currency using Draup's exchange rate. Add a stretch case at the 90th percentile for a senior-heavy team.
5. Recommend the cheapest location where no role is Red. If every location has a Red role, propose a split that moves the Red role elsewhere.

OUTPUT
- Bottom line: 2 sentences: the recommended location (or split), its annual base payroll and its hiring risk.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Scenario summary": Location | Annual base payroll (summary currency) | vs cheapest | Roles at risk (Red/Amber) | Verdict. Three rows.
- "Role by role": Role | each location's cell: median base (summary currency) · % of pool · difficulty band.
- Gaps: what Draup doesn't price (bonus, benefits, employer taxes, facilities, ramp-up); apply my cost loading only if I gave one, labelled.
- Detail: per location: Role | Median base, local (10th–90th percentile) | Confidence (salaries) | Talent size (95% range) | Growth/yr (projected).

RULES
- A role is Red in a location when the plan is over 5% of its pool or difficulty is 7+; Amber at 2–5% or difficulty 5–6.9; otherwise Green (editable defaults).
- Totals are base pay only; never present them as total cost of employment.
- Treat a cost gap under 10% between locations as a tie and decide on hiring risk instead (editable default).
- Don't mix city and country pay in one total without saying which roles use which.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply vs demand, competition, demand and pool growth). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Cost [Team] in [Locations]: annual base payroll per location (local and [Summary currency]), each role's share of the local pool and hiring difficulty, and the recommended location or split. Base pay only.
```

### Follow-ups

- Re-run the scenario with [Fourth location] replacing the most expensive one.
- Show the payroll if we hire 30% juniors at Draup's modelled junior median.
- Profile the recommended location: cost of living, corporate tax, governance and the biggest local employers.
- Turn the scenario into a one-page cost memo for finance, clearly labelled base pay only.

### Tips

- Base pay is usually the biggest single cost line but not the only one; add your own loading for benefits and employer taxes.
- Low-confidence city pay is common in smaller markets; the country figure is often the steadier planning number.
- If one role is the only Red, consider hiring just that role in a bigger hub rather than moving the whole team.

## Critical-role risk register

- **id:** `planning-critical-role-risk`
- **What you get:** A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.
- **Use it when:** For annual workforce planning, a board or audit question on talent risk, or a succession review. Use "Build, buy or borrow a capability" to decide how to source one role this register flags, "External bench for a succession plan" when the question is whether the outside market could cover a leader's successor, and "Enterprise talent risk register" for a board-level view across the company.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Critical roles (e.g. Cloud Architect, Data Scientist, Actuarial Analyst); Location (e.g. London); Talent competitors (optional) (e.g. Amazon Web Services, Contoso Services); Internal data (optional) (e.g. Cloud Architect: 6 in role, 18% attrition; Data Scientist: 22 in role, 9% attrition)

### Detailed prompt

```text
Act as my workforce-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Critical roles: [up to 6, e.g. Cloud Architect, Data Scientist, Actuarial Analyst]
- Location: [one city or country, e.g. London]
- Talent competitors (optional): [e.g. Amazon Web Services, Contoso Services — skip if you ran the start-here prompt]
- Internal data (optional): [incumbents and attrition per role, e.g. "Cloud Architect: 6 in role, 18% attrition"]

STEPS
1. Resolve every role (closest specific role if needed; say so) and the location. Match my talent competitors by name in step 3's lists (no lookup).
2. One lookup per measure for all roles: difficulty with drivers, talent size, base pay.
3. For the 4 roles with the highest difficulty (missing scores and ties: smallest pool first), pull the top 15 employers posting for each in the location, last 12 months; drop job boards, merge duplicates and same-group units, mark my talent competitors, staffing and IT-services or consulting firms, flag out-of-place employers "check postings" (the role may be defined differently here), and read the first 8 left.
4. Score each role (editable defaults):
   - Scarcity: difficulty Low 0, Moderate 1, High 2, Very High 3.
   - Pool depth: talent size under 500 = 2, 500–1,500 = 1, over 1,500 = 0 (city cut-offs; for a country, use 10×). A pool that comes back without a Draup profile count, or with a 95% range wider than ±15% of the size, has little profile support: score it at least 1 and say so.
   - Supply momentum: projected growth per year under 3% (including negative) = 2, 3–5% = 1, over 5% = 0.
   - Rival pull, within the 8: 2+ of my talent competitors with 3+ postings each, or 3+ in-house employers with 10+ postings = 2; one such competitor or 1–2 such employers = 1; none = 0; not pulled or no in-house employer left = "not checked", never 0.
   - Internal exposure (only if I gave data): 3 or fewer incumbents = 1; attrition above 15% = 1.
   Total: Red 6+, Amber 3–5, Green 0–2. Show an incomplete total as a range (adding its missing measures' maximum, e.g. "4–6"): rank by the top, colour by the bottom, marked "at least"; with pool depth 2 it is at least Amber.
5. One mitigation per Red or Amber role: build (reskill), buy (recruit from step 3's employers), borrow (contract), retain (pay at or above median) or relocate.

OUTPUT
- Bottom line: 2 sentences: count of Red roles; the biggest risk.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Risk register": Role | Difficulty (0–10, band) | Talent size | Growth/yr (projected) | Market score | Total (R/A/G). Highest risk first.
- "Mitigations": Role | Action | Why (one number).
- Gaps: succession cover, retirement eligibility, time-to-fill.
- Detail: Role | Score by measure | Median base pay (10th–90th percentile, confidence, salaries) | Top 3 posting employers (last 12 months).

RULES
- Rank and rate on the market score (first four measures) unless internal data covers every role.
- Never treat a missing figure as low risk: score that measure "Not in Draup" and mark the total "incomplete".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country, labelled "country"), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low confidence or a 10th percentile equal to the 90th means placeholder pay: say so; never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Risk register for [Critical roles] in [Location]: hiring difficulty, pool size, projected supply growth, pay and rival posting employers (flag [Talent competitors]); add [Internal data]; score Red/Amber/Green with one mitigation per role.
```

### Follow-ups

- For the highest-risk role, run "Build, buy or borrow a capability" with our current bench as context.
- Check the same roles in [Second location] and show which ones are easier there.
- Which employers are hiring my Red roles fastest, and what base pay do they face in this location?
- Turn the register into a board-ready slide: one table, three mitigations, one ask.

### Tips

- Paste incumbents and attrition per role: market data shows how hard a role is to replace, your data shows how exposed you are.
- Name your real talent competitors; the rival-pull score is far more useful when it tracks the employers you actually lose people to.
- Give internal data for every role, or none, so the totals compare like with like.
- Re-run it every quarter with the same roles; a role moving from Amber to Red is often the earliest warning you'll get.

## How fast are peers growing this function?

- **id:** `planning-peer-function-growth`
- **What you get:** A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.
- **Use it when:** A leader asks "are we growing our AI and data team as fast as our peers?", or you need an outside benchmark for a function's growth target or a shift in workforce mix. Use "What a company's strategy means for talent" to read one company's stated priorities and hiring mix, "Talent flow for one function" to see where one function's people come from and go, and "Hiring and attrition rates vs rivals" for exit rates to set an attrition assumption.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Our company website (e.g. northwindhealth.com); Peers (e.g. tailspinbio.com, lamnapharma.com, relebio.com); Function (job family) (e.g. Artificial Intelligence & Data Science); Country (optional) (e.g. United States of America)

### Detailed prompt

```text
Act as my people-analytics benchmarker. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company website: [e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Peers: [up to 3 websites, e.g. tailspinbio.com, lamnapharma.com, relebio.com]
- Function (job family): [e.g. Artificial Intelligence & Data Science]
- Country (optional): [e.g. United States of America; default: global]

STEPS
1. Find each company by website and check it is the company I meant; if it is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent. If our company isn't in Draup, say so and benchmark the peers only.
2. Resolve the function to Draup's exact job-family names: list the job families Draup tracks at the first peer and pick the closest one, or up to three that together make up the function (e.g. Cyber Security and IT Security), and use the same set for every company; if none fits, search Draup's job-family list by keyword. Say which families were used.
3. For each company, pull the monthly talent-flow table for that job family (and country, if given) over the default window, the 12 months ending about 3 months ago. Add up hires and exits; net = hires − exits; starting workforce = the first month's tracked workforce minus that month's net; growth % = net ÷ starting workforce.
4. For each company, pull the same monthly table with no job-family filter, for the same window and country: company-wide growth % (same method), and the function's share of the tracked workforce at the start and end of the window.
5. Rank companies by function growth and compare ours with the peer median; say how many peers it rests on.

OUTPUT
- Bottom line: 2 sentences: where we rank and the gap to the peer median (percentage points).
- Recommended next step: one action (who, what, by when) and its justification.
- "Function growth benchmark": Company | Hires | Exits | Net (growth %) | Company-wide growth %. Our company first, then peers by growth.
- "Mix shift": Company | Function share of tracked workforce, start → end | Change (points).
- "What it means": 3 bullets: fact → implication → action (e.g. growing the function while shrinking overall = a deliberate shift).
- Gaps: what talent flow can't show (open roles, contractors, people Draup doesn't track); offer to check the function's job postings.
- Detail: tracked function and company workforce, start and end, per company; the full window.

RULES
- If a company's hires plus exits for the function are under 30, show the counts only, with no growth %.
- Treat a growth gap under 3 percentage points, or a share change under 0.5 points, as "in line with peers" (editable defaults).
- If one month's function hires or exits are several times a normal month, or people tracked move 10%+ in one month (likely an acquisition, spin-off or transfer), say so and show growth with and without that month.
- If a company's function base looks small for a company of its size, say so and offer to run its main subsidiaries. Without a country filter, also show what share of reported headcount Draup tracks; never set a country figure against global headcount.
- Don't report months after the window end; recent months are still filling in. If the last two months show zero or near-zero exits while hires continue, say exits are likely still being recorded and that growth may be overstated.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and the job family came back in each answer. A missing row means Draup didn't match the name or has no data there, not zero growth: say which, retry once with Draup's closest name, and if it is still missing write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people Draup tracks at the whole company ÷ reported headcount; warn if it is under 30%. No percentages on fewer than 30 moves.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Benchmark how fast [Our company website] and [Peers] grew [Function (job family)] over the latest 12 months of job moves: hires, exits, net and growth %, versus overall growth and the function's share of staff. Ahead or behind?
```

### Follow-ups

- Which companies did the fastest-growing peer hire this function from, and where did its leavers go?
- Show the same benchmark for [Second job family] so we can compare where peers are investing.
- Repeat it for [Country] only, so the comparison matches our footprint.
- Show these peers' exit rates for this job family, as in "Hiring and attrition rates vs rivals", so we can set the attrition line in our plan.
- Turn the benchmark into a three-bullet note for the function head.

### Tips

- Benchmark growth rates, not raw counts: a large peer will always hire more people in absolute terms.
- Use the same country filter for every company, otherwise a peer's offshore build-out can look like overall growth.
- Job-family names are Draup's own taxonomy; if your function spans two families, run both and add them up.

## What a company's strategy means for talent

- **id:** `planning-strategy-talent-impact`
- **What you get:** One company's stated priorities (yours, a client's or a rival's) turned into workforce implications: the functions and workloads each priority needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
- **Use it when:** After a strategy announcement or earnings call, or before a planning session with a business unit; staffing and search firms can use it to anticipate a client's needs. Use "How fast are peers growing this function?" instead to benchmark one function's growth across several companies.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Company website (e.g. cohoindustrial.com); Function focus (optional) (e.g. ER&D); Context (optional) (e.g. we support the industrial software business unit)

### Detailed prompt

```text
Act as my HR business partner for strategy. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company website: [a talent competitor, a client or your own company, e.g. cohoindustrial.com]
- Function focus (optional): [e.g. ER&D, IT, Human Resources; default: all functions]
- Context (optional): [e.g. "we support the industrial software business unit"]

STEPS
1. Find the company by website and check it is the company I meant; if it is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent and Draup's exact name.
2. Pull its stated priorities, up to 8, newest first (filtered to the function focus if I gave one): name, function, workloads involved, source (earnings call or news) and quarter or month. Use the priority names, functions and workloads; ignore the use cases, tech products and vendors attached to them.
3. Pull the company's job postings in the last 12 months by workload (top 10). Then pull postings for the workloads named in the priorities in one lookup; read only the rows for those workloads (other rows are co-tagged on the same postings). Trend: compare the latest 3 full months with the 3 before, ignoring the partial first and last months.
4. Pull the company's talent-flow headline for the 12 months ending about 3 months ago: hires, exits and net workforce change, to show whether it is growing or shrinking overall.
5. For each priority, decide: Backed by hiring (its workloads have 100+ postings and aren't down more than 15%), Partly, or No visible hiring yet (editable thresholds). Then label the workforce move: Grow, Hold, Retrain (when the priority promises output "without proportional headcount growth" or leans on automation), or Watch.

OUTPUT
- Bottom line: 2 sentences: the company's direction and the biggest talent implication.
- Recommended next step: one action (who, what, by when), e.g. "HRBP adds an AI-skills reskilling line to next year's plan", and the data point behind it.
- "Priority → workforce map": Priority (source, quarter) | Function / workloads | Postings, last 12 months (3-month trend) | Move. Up to 8.
- "Roles to plan for": 3–5 workloads or roles to grow, retrain or watch, each with its evidence.
- Gaps: what Draup can't show (the internal plan, budgets, internal moves); priorities are Draup's summaries of earnings calls and news.
- Detail: top 10 workloads by postings with trend; talent-flow headline with its window.

RULES
- Under 30 postings for a priority's workloads means "no visible hiring yet", not "not a priority".
- A priority with heavy hiring while the company shrinks overall signals redeployment: say so.
- If I focus on one function, still list any Human Resources priority, since it shapes how the plan will be delivered.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that the company came back in every answer; a missing row means no data there, not zero.
- Company priority labels follow the company's fiscal calendar; say so when the quarter runs ahead of the calendar year.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Company job postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Show coverage (people Draup tracks at the whole company ÷ reported headcount) and warn if it is under 30%. No percentages on fewer than 30 moves.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Read [Company website]'s stated priorities (focus: [Function focus]) and tell me what they mean for talent: workloads each needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
```

### Follow-ups

- For the top "Grow" workload, which roles does the company post most, and what skills do those postings ask for?
- Compare these priorities with [Peer website]'s and show where their talent bets differ.
- Draft talking points for my planning session with the [Business unit] leader based on this map.
- Turn this into a short client briefing on likely hiring needs. Check your Draup licence before publishing Draup data externally.

### Tips

- Earnings-call priorities usually carry more weight than news-based ones; check the source column before acting on a priority.
- Watch for priorities that promise growth without more headcount: they usually mean reskilling and redeployment, not hiring.
- Run it on your own company before a planning cycle; it's a quick way to show leaders that the hiring plan matches the strategy.

## Industry shifts that change our plan

- **id:** `planning-industry-shifts`
- **What you get:** The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.
- **Use it when:** Before annual planning, a leadership offsite or a board talent update, when you need the outside view on your industry turned into plan changes. Use "Critical-role risk register" for a role-by-role risk score in one location, and "Which industries are hiring more" or "Layoff tracker for an industry or region" when you only need the market view without plan adjustments.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Our industry (e.g. Automotive); Critical roles (e.g. Embedded Software Engineer); Region for news (optional) (e.g. Germany); Context (optional) (e.g. we are Fabrikam Manufacturing, a tier-1 supplier hiring in Germany and India)

### Detailed prompt

```text
Act as my workforce strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our industry: [e.g. Automotive]
- Critical roles: [up to 3, e.g. Embedded Software Engineer]
- Region for news (optional): [a country or region, e.g. Germany; default: global]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, a tier-1 supplier hiring in Germany and India"]

STEPS
1. Resolve the industry and roles to Draup's exact names and say which were used.
2. For each role, pull job postings by industry for two explicit 12-month windows (the last 12 full months and the 12 before). Add up every industry, including unclassified, for the totals. Work out the role's overall growth, our industry's postings, share and growth, and the 3 industries gaining the most postings (outside rivals for the same talent).
3. Pull Draup's lists of companies in our industry with the fastest headcount growth and the fastest decline. Keep the top 8 of each; flag spin-offs, mergers, defunct names and implausible entries before reading a drop as cuts.
4. Pull layoff news in our industry for the last 90 days (narrowed to my region if given). Merge duplicate stories, keep items where the company is the actor, and note the job numbers as reported.
5. Turn the findings into 3–5 plan adjustments, each labelled tailwind or headwind, e.g. "talent released by a named company's cuts → targeted sourcing campaign", or "another industry's postings up sharply → expect pay pressure".

OUTPUT
- Bottom line: 2 sentences: whether the outside picture makes our plan easier or harder, and why.
- Recommended next step: one action (who, what, by when) and the data point that justifies it.
- "Demand shift for our roles": Industry | Postings, last 12 months | Previous 12 months | Change | Share now. Our industry plus the top 5 by postings.
- "Signals in our industry": Signal (growing, shrinking, layoff) | Company | Figure and date | Plan impact. Up to 8 rows.
- "Plan adjustments": 3–5 bullets, tailwind or headwind.
- Gaps: what Draup doesn't cover (your own attrition to these companies, union or works-council constraints, offer data).
- Detail: full industry table per role; the growing and shrinking lists.

RULES
- Unclassified postings are often the biggest bucket: include them in totals, never in the industry ranking.
- Call an industry a rising rival for the talent only if its postings grew 15% or more and it holds at least 5% of the role's postings (editable defaults).
- A layoff is a sourcing opportunity only if the story names functions or sites that match our roles; otherwise list it as context.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Industry shifts for [Our industry] and [Critical roles]: which industries take more of these roles' postings (this year vs last), who in our industry is growing or shrinking, 90-day layoffs, and 3–5 plan adjustments.
```

### Follow-ups

- For the biggest layoff in the list, which cities are affected and how large is the pool for our roles there?
- Which employers in the fastest-rising rival industry post most for our roles, and in which cities?
- Add the industry's stated priorities for Human Resources and for the function our critical roles sit in.
- Turn the plan adjustments into a one-slide outside-in view for the leadership offsite.

### Tips

- Postings show demand, not hires; a fast-rising rival industry usually shows up in your offers and counter-offers a few months later.
- Industry growth lists lean towards small and mid-size firms, so the big names you know may not appear even when they are hiring.
- Pair this with your own exit data: if leavers are going to one of the rising industries, that's your headwind confirmed.

## Contract or full-time for this role?

- **id:** `planning-contract-or-fulltime`
- **What you get:** A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.
- **Use it when:** A hiring manager asks for contractors (or permanent staff) and you want to test that against the market before approving. Use "Build, buy or borrow a capability" instead when you're still deciding whether to develop, hire or outsource the capability as a whole.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Quality Assurance Engineer); Location (e.g. London); Headcount (e.g. 12); Duration of need (e.g. 9 months, then 4 ongoing); Our company website (e.g. northwindhealth.com)

### Detailed prompt

```text
Act as my contingent-workforce advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Quality Assurance Engineer]
- Location: [city or country, e.g. London]
- Headcount: [e.g. 12]
- Duration of need: [e.g. "9 months, then 4 ongoing"]
- Our company website: [e.g. northwindhealth.com — skip if you ran the start-here prompt]

STEPS
1. Resolve the role and location to Draup's exact names and find our company by website; check the name returned is our company (a different organisation, subsidiary or loose name match: retry once by name, show both and ask me; not in Draup: say so and skip step 4). Map the role to Draup's nearest workload (e.g. Software Testing for QA, Application Development & Maintenance for developers); say which.
2. Pull the work-type mix of job postings for the role in the location over about the last 12 months: Full-Time, Contract, Temporary, Freelancer, Part-Time, Intern and unstated. Calculate the contract share (Contract + Temporary + Freelancer) of postings that state a work type, and the unstated share of all postings.
3. Pull the top 15 employers posting contract or temporary roles for this role in the location. Leave out job boards and aggregators, flag likely staffing firms, consultancies and IT-services firms by name, and keep the top 8.
4. Pull our company's vendors with active engagements in that workload: vendor, engagements, delivery locations, relationship type. Pull up to 2 pages; sort by engagements yourself.
5. Pull permanent base pay for the role in the location (median, 10th–90th percentile, confidence, salaries) as the permanent benchmark.
6. Recommend a split using the rules below, with a conversion plan for any ongoing need.

OUTPUT
- Bottom line: 2 sentences: the recommended split and the market fact behind it.
- Recommended next step: one action (who, what, by when) and its justification.
- "Market evidence": Measure | Value | What it means. Rows: contract share of typed postings, unstated share, top contract suppliers, our vendors in this workload, permanent median base pay.
- "Recommended split": Type | Headcount | Route (vendor, agency or direct) | Why.
- Gaps: what Draup doesn't have (contractor day rates, tax and co-employment rules, your time-to-fill and contractor spend).
- Detail: full work-type table; vendor table (top 10 by engagements).

RULES
- The contract share is a share of postings that state a work type, not of the workforce; always show the unstated share beside it.
- Lean contract when the need lasts under 12 months or the contract share is 40% or more; lean permanent when the need is ongoing and the contract share is under 20%; otherwise split by duration (editable defaults). Apply this separately to fixed-term and ongoing parts of a need.
- With 2 or more active vendors in the workload, route contract demand through them before adding agencies.
- Draup has no contractor rates: never estimate a day rate from base pay.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Contract or permanent for [Headcount] [Role] in [Location] over [Duration of need]? Show the contract share of postings, top contract suppliers, our vendors for this work and permanent base pay; recommend a split.
```

### Follow-ups

- Which of our vendors in this workload deliver from [Location] or a cheaper nearby hub?
- Compare the contract share for this role in [Second location] and [Third location].
- Draft the business case for converting the ongoing contractors to permanent hires after 9 months, using permanent median base pay.
- Write a short note for the hiring manager (or your client) recommending the contract/permanent mix for this role. Check your Draup licence before publishing Draup data externally.

### Tips

- Many postings don't state a work type; treat the contract share as a direction, not a precise figure. If your need is part fixed-term and part ongoing, give both parts in Duration.
- Staffing firms at the top of the contract-posting list usually mean a liquid contractor market you can tap quickly.
- If the need will outlast a year, plan the conversion to permanent up front; it's usually cheaper than renewing contracts.

## Hire junior and train, or experienced?

- **id:** `planning-junior-or-experienced`
- **What you get:** An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.
- **Use it when:** You set the seniority mix of a hiring plan or a new team, or decide whether to fund an academy or graduate programme. Use "Build, buy or borrow a capability" instead when reskilling people from other roles is part of the answer.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Role (e.g. UI/UX Designer); Location (e.g. Toronto); Planned hires (e.g. 15); Experience bands (optional) (e.g. Junior 0–2, Mid 3–7, Senior 8+ years); Context (optional) (e.g. we can mentor up to 4 juniors per senior)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. UI/UX Designer]
- Location: [one city or country, e.g. Toronto]
- Planned hires: [e.g. 15]
- Experience bands (optional): [e.g. Junior 0–2, Mid 3–7, Senior 8+ years; default: Junior 0–3, Mid 4–8, Senior 9+]
- Context (optional): [e.g. "we can mentor up to 4 juniors per senior"]

STEPS
1. Resolve the role and location to Draup's exact names and say which were used.
2. Use my experience bands, else the default (editable); show Draup's own band cut-offs for the role and location for reference. Pull the experience mix of profiles: share by years, median experience and median tenure at current employer.
3. Pull talent size for all experience levels (95% range, projected growth per year), then for each band (filtered sizes have no growth figure).
4. Pull base pay: the all-experience median with 10th–90th percentile and confidence, and the modelled median for each band.
5. Pull the minimum experience that job postings for the role in the location ask for, over about the last 12 months: the distribution and median. Calculate the share of postings in each band.
6. Compare per band: a bigger share of the pool than of postings means under-hired (easier to win); the reverse means crowded.
7. Recommend a mix for the planned hires with its annual base cost (hires × band median), next to the cost of an all-mid or all-senior team.

OUTPUT
- Bottom line: 2 sentences: the recommended mix and the cost or speed advantage it brings.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Experience bands": Band (years) | Talent size | Share of postings | Modelled median base (local, USD) | Crowded or under-hired.
- "Recommended mix": Band | Hires | Annual base cost | Why.
- Gaps: your training capacity, ramp-up time, mentoring load and graduate pipeline; offer to check campus supply for the role.
- Detail: experience mix of profiles by year; all-experience pay with 10th–90th percentile and confidence.

RULES
- Keep at least one mid or senior hire for every 4 juniors so someone can mentor them (editable default).
- Junior medians can be pinned to the bottom of the overall pay range; treat them as indicative, not as an offer floor.
- Ignore postings asking for more than 20 years' experience; they are often parsing errors.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Experience filters shrink the pool and remove the growth figure: say which were applied.
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings cover about the last 12 months unless I give dates; call them postings, not hires.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Junior or experienced for [Planned hires] [Role] in [Location]? Show the pool by experience band, modelled base pay per band, what postings ask for, and a recommended mix with its annual base cost.
```

### Follow-ups

- Which universities near [Location] produce the most graduates in fields that feed this role?
- Build a 6-month ramp-up plan for the junior hires: the skills postings ask for most, in learning order.
- Show the same experience bands for [Second location] and compare the junior pool and pay.
- What happens to the cost if we shift two senior hires to mid and add one more junior?

### Tips

- Postings often cluster in the mid band, so junior hiring can mean less competition, if you can carry the training load.
- Set your own bands if your levelling framework differs from the default; Draup's own cut-offs are shown for reference.
- Median tenure hints at retention: a short tenure in the market means you should budget for replacing juniors once they're trained.

## Turn a headcount target into hires

- **id:** `planning-headcount-to-hires`
- **What you get:** From today's and target headcount per role, the hires you actually need (growth plus backfill for attrition), a first Green/Amber/Red check of each line against its talent pool and hiring difficulty, the base-pay cost at market median, and plan lines ready to paste into a stress test.
- **Use it when:** Finance or a business leader gives you headcount targets ("customer service flat at 120, data analysts from 40 to 55") and you must turn them into a hiring number before anyone can test it. Use "Stress-test our hiring plan" once you already have hires and budgets per line, and "Best, base and worst hiring cases" to see how far each line can stretch.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Headcount plan (e.g. Data Analyst | Minneapolis | 40 | 55 | 12%; Customer Service Representative | Minneapolis | 120 | 120 | 30%; Data Engineer | Bengaluru | 20 | 45); Timeframe (e.g. 12 months); Our company website (optional) (e.g. contosoretail.com); Context (optional) (e.g. customer service target may fall 10% if the new self-service channel launches)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Headcount plan: [Role | Location | Today | Target | Attrition % (optional), e.g. "Data Analyst | Minneapolis | 40 | 55 | 12%; Customer Service Representative | Minneapolis | 120 | 120 | 30%"]
- Timeframe: [e.g. 12 months]
- Our company website (optional): [e.g. contosoretail.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "service target may fall 10%"]

STEPS
1. Resolve every role and location; say which names were used. First pass: 4 lines, up to 2 locations.
2. Attrition: use mine. Lines without it: if I gave our website, find our company (not ours, a subsidiary or a loose name match: retry once by name, show both, ask me) and use its company-wide exit rate from Draup's talent-flow data, labelled "Draup proxy"; else backfill is "not calculated". A proxy above 25% a year (editable default) or driven by a spin-off, sale or layoff wave is likely distorted: show it, don't use it, ask me.
3. Per line: backfill = average of today and target × attrition × months ÷ 12. Total = (target − today) + backfill, rounded up, never below 0 (on a shrinking line leavers absorb the cut first).
4. Per location, one lookup per measure for its roles: talent size, difficulty with drivers, base pay.
5. Rate each line (editable defaults; first match wins): Red = over 5% of pool or Very High difficulty; Amber = over 2% of pool or High difficulty; Green = everything else. Scale pool cut-offs by months ÷ 12 (18 months: ×1.5) and say so. A missing measure: rate on the rest, adding "(difficulty not checked)" or similar. No hires: "No hiring".

OUTPUT
- Bottom line: 2 sentences: total hires (growth vs backfill), riskiest line.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Hires needed": Line | Today → target | Growth | Backfill (attrition, source) | Total.
- "First check": Line | % of pool | Difficulty (0–10, band) | Base cost = hires × median (local, USD) | Rating. Red first.
- Lines to paste into "Stress-test our hiring plan": Role | Location | Total hires | Draup median as budget.
- Gaps: your attrition by role, internal moves, time-to-fill.
- Detail: per role: size range, growth/yr (projected), pay 10th–90th percentile, confidence, salaries.

RULES
- Shrinking line: also show the months attrition takes to absorb the cut: (today − target) ÷ (today × attrition ÷ 12).
- Backfill over half the total: say the plan is mostly replacement, so retention moves it most.
- Never guess attrition. The Draup proxy covers people Draup tracks and often under-represents frontline staff: say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "hires, next 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Exit rates count job moves over the 12 months ending about 3 months ago: print the window; no percentage on under 30 moves.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Turn my [Headcount plan] (role | location | today | target | attrition %) over [Timeframe] into hires (growth plus backfill), check each line against pool and difficulty, cost it at median base pay, and give paste-ready plan lines.
```

### Follow-ups

- Re-run the hires calculation with attrition 5 points higher and 5 points lower for every line, and show which lines change colour.
- Pull our exit rate in [Location] only, from Draup's talent-flow data, and redo the backfill for the lines there.
- Take the paste-ready lines and run "Stress-test our hiring plan" with our approved budgets: [Budgets].
- Turn the hires-needed table into a one-slide summary for finance: growth vs backfill hires and the base-pay cost by location.

### Tips

- Backfill is often the bigger number, even in a growth year; showing it separately helps leaders see why a flat headcount still needs recruiters.
- Give your own attrition per role where you have it: company-wide rates hide the gap between frontline and corporate roles.
- Count internal promotions as exits from the role you are planning; each one opens a backfill.

## Grow, hold or reshape our roles

- **id:** `planning-grow-hold-reshape`
- **What you get:** A Grow, Hold, Watch or Reshape call for up to 4 of your current roles in one location, built from 24 months of job postings, projected talent supply, Draup's automation label and base pay, with what to do about each role's backfills next year.
- **Use it when:** At annual planning, when leaders ask which roles to keep backfilling, which to grow and which to redesign rather than replace. Use "Vet a backfill or new-hire request" for a single vacancy this week, "Automation exposure for a role mix" when you only need the automation picture, and "Map our shift to future roles" once you know which roles shrink and need a reskilling plan.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Current roles (e.g. Accounts Payable Administrator, Customer Service Representative, Data Analyst, Store Manager); Location (e.g. Minneapolis); Context (optional) (e.g. deciding which roles to stop backfilling in 2027; 35 in accounts payable, 120 in customer service)

### Detailed prompt

```text
Act as my strategic workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Current roles: [up to 4 in the first pass, e.g. Accounts Payable Administrator, Customer Service Representative, Data Analyst, Store Manager]
- Location: [one city or country, e.g. Minneapolis]
- Context (optional): [e.g. "deciding which roles to stop backfilling in 2027; 35 in accounts payable, 120 in customer service"]

STEPS
1. Resolve every role and the location; a common title may not be a Draup role: use the nearest and say so. First pass: 4 roles; offer the rest.
2. One lookup for all roles: talent size (95% range, projected growth per year). One lookup: base pay (median, 10th–90th percentile, confidence, salaries).
3. Per role, monthly job postings in the location for the 24 most recent complete months. Months arrive sorted by count: re-sort by date; a missing month is zero. Change = latest 12 months vs the 12 before. If the latest 12 months are under 5% of talent size, retry once by the role's common job titles, say which count you used and mark it "by title" (titles can pull in neighbouring roles). Under 30 postings in either window = trend "unknown".
4. Per role, Draup's automation label (label only, matched regardless of capital letters; missing = "not labelled"). Labels from least to most exposed: Digital Natives, Digitally Influenced, Digitally Disrupted, Highly Automated.
5. Call each role (editable defaults; first match wins):
   - Unknown: trend unknown and not labelled.
   - Reshape: postings down 10% or more and labelled "Digitally Disrupted" or "Highly Automated".
   - Watch: postings down 10% or more, or labelled "Digitally Disrupted" or "Highly Automated", or trend unknown.
   - Grow: postings up 10% or more.
   - Hold: everything else.
6. Backfill stance: Grow = keep hiring, build a pipeline; Hold = backfill like for like; Watch = backfill with approval, review in 6 months; Reshape = pause automatic backfill, redesign or redeploy the work; Unknown = check internal data first.

OUTPUT
- Bottom line: 2 sentences: which roles to grow and which to redesign, and why.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Role calls": Role | Postings, last 12 months (change) | Automation label | Growth/yr (projected) | Call. Reshape and Watch first.
- "Backfill stance": Role | Stance for next year | Why (one number).
- Gaps: your attrition, automation roadmap, consultation obligations.
- Detail: per role: talent size range, median base pay (10th–90th percentile, local, USD, confidence, salaries), postings by quarter.

RULES
- A call is about the role, never the people in it; Reshape means review the work, not a redundancy decision.
- Projected supply growth of 3%+ a year (editable) on a Hold or Watch role: say backfills should get easier; below 0%: harder; no growth figure: write "not given" and draw no conclusion.
- A "by title" trend may support a call, but say so beside it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings are counted by posting month; state the two 12-month windows you compare and call postings demand, not hires. Growth = the latest 12 months vs the previous 12.
- Take a role's automation label as a label, never as a ranking number.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Current roles] in [Location], compare 24 months of job postings, projected supply growth, Draup's automation label and base pay, call each role Grow, Hold, Watch or Reshape, and say how to handle next year's backfills.
```

### Follow-ups

- For every Reshape or Watch role, find the two nearest growing roles and run "Map our shift to future roles" for them.
- Compare each role's postings change with the change in all job postings in [Location] over the same two windows, so we can tell a role trend from a market trend.
- Run the same calls for our next four roles: [Roles].
- Turn the role calls into a one-page note for the CHRO with the backfill stance for each role.

### Tips

- Run it on roles with many incumbents first: a change in backfill stance there moves the plan most.
- Draup often splits a broad job into several specific roles; if a pool looks small, add the sibling roles before you read the trend.
- Treat a Reshape call as the start of a role-design conversation with the business, not the end of one.

## Plan a seasonal frontline hiring peak

- **id:** `planning-seasonal-peak`
- **What you get:** For high-volume frontline roles (store, warehouse, contact centre), the months the market's hiring peaks in both of the last two years, how much temporary and part-time hiring the market uses, your peak as a share of the pool and of peak postings, base pay with an hourly estimate, and a month-by-month hiring calendar.
- **Use it when:** Before a seasonal or event-driven peak (holiday trading, a distribution-centre launch, open enrolment) when you must hire frontline staff in volume and on time. Use "When to time our hiring waves" to phase a professional hiring plan across a year, and "Hourly equivalents for frontline roles" when you only need the pay.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Roles and locations (e.g. Warehouse Associate | Columbus, Ohio; Customer Service Representative | Columbus, Ohio); Peak hires (e.g. Warehouse Associate 300, Customer Service Representative 80, starting by 1 November); Context (optional) (e.g. people need 2 weeks of training before the peak; we use seasonal temporary contracts)

### Detailed prompt

```text
Act as my high-volume recruiting planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles and locations: [Role | Location, up to 2 lines, e.g. "Warehouse Associate | Columbus, Ohio; Customer Service Representative | Columbus, Ohio"]
- Peak hires: [per line, with the date people must start, e.g. "Warehouse Associate 300, Customer Service Representative 80, starting by 1 November"]
- Context (optional): [e.g. "2 weeks' training before the peak; seasonal temporary contracts"]

STEPS
1. Resolve every role and location; say which names were used. First pass: 2 lines; offer the rest.
2. Per line, monthly job postings for the 24 most recent complete months. Months arrive sorted by count: re-sort by date; a missing month is zero. Month index = postings ÷ that 12-month window's monthly average × 100. A peak month scores 120+ in both windows; the ramp starts at the first earlier month scoring 110+ in both (editable defaults). No repeat = no clear season: say so.
3. Per line, the work-type mix of postings, last 12 months: temporary-plus-contract and part-time shares of postings that state a type, plus the unstated share of all postings.
4. Per location, one lookup per measure: talent size (95% range, projected growth per year) and base pay (median, 10th–90th percentile, confidence, salaries). Hourly estimate = annual median ÷ 2,080 (editable), labelled an estimate.
5. Per line: peak hires as % of pool, and as % of peak-quarter postings (the 3 consecutive months with most postings in the latest window).
6. Rate (editable defaults; first match wins): Red = over 5% of pool or over 50% of peak-quarter postings; Amber = over 2% of pool or over 20%; Green = everything else. Missing measures are "not checked", never greener.
7. Calendar back from my start date: offers before my training lead time; sourcing a month before the market's ramp.

OUTPUT
- Bottom line: 2 sentences: when to start and whether each peak is realistic.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Peak readiness": Line | Peak months (both years) | Ramp starts | % of pool / of peak-quarter postings | Rating.
- "Hiring calendar": Month | Action (source, offer, train, start) | Why.
- Gaps: your past fill rates, no-shows and early quits, shift premiums, agency capacity.
- Detail: monthly postings; work-type mix; pay 10th–90th percentile, confidence, salaries.

RULES
- Temporary-plus-contract at 25%+ of typed postings (editable): recommend an agency partner for part of the peak.
- Check each role is frontline work: if its pay or Draup role looks like office or business-to-business work, say so and offer a nearer role before rating.
- Postings count ads, not people: read peak shares as pressure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name first and say which was used; never silently drop an item. Check that each one came back in every answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, October, last 2 years"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings are counted by posting month; state both 12-month windows. Leave out job boards and aggregators and flag staffing firms. Treat work-type shares as shares of postings that state a type, with the unstated share beside them.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low pay confidence, a 10th percentile equal to the 90th, or identical medians across places mean a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Plan [Peak hires] for [Roles and locations]: the market's repeat peak months from 24 months of postings, temporary and part-time share, peak as % of pool and of peak postings, base pay with an hourly estimate, and a hiring calendar.
```

### Follow-ups

- Which employers post most for [Role] in [Location] during the peak months, and which of them are staffing firms?
- Run the same peak check for [Second location] and show which site should take more of the peak.
- What shift premiums and sign-on terms do job ads for [Role] in [Location] mention most?
- Write a short brief for our staffing agency with the peak volumes, start dates and market pay. Check your Draup licence before publishing Draup data externally.

### Tips

- Open sourcing before the market ramps: once the big employers start their peak drives, frontline candidates often take the first offer they get.
- Plan for no-shows and early quits on top of the peak number; your own past seasons are the best guide.
- A high part-time share in postings often means candidates expect flexible shifts; say what you offer in the ad.

## Our hiring plan against rivals' hiring

- **id:** `planning-plan-vs-rivals`
- **What you get:** For up to 2 lines of your hiring plan, how your planned hires compare with the employers posting most for the same role and city, how fast up to 3 named rivals' postings are changing, and where you would be the most visible hirer in the market.
- **Use it when:** A hiring plan is close to final and leaders ask "will we stand out or get lost, and is anyone scaling faster than us?". Use "Who is hiring this role most" for a sourcing view of competing employers without your plan, and "Which rivals are growing in our city" for rivals' overall workforce growth from talent flow.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Hiring plan (e.g. Warehouse Associate | Columbus, Ohio | 300; Data Engineer | Dallas | 30); Rivals (e.g. fourthcoffee.com, northwindtraders.com, litwaregoods.com); Context (optional) (e.g. we are Contoso Retail; the Columbus hires are for a new distribution centre)

### Detailed prompt

```text
Act as my competitive workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring plan: [up to 2 lines in the first pass, Role | Location | Planned hires in the next 12 months, e.g. "Warehouse Associate | Columbus, Ohio | 300; Data Engineer | Dallas | 30"]
- Rivals: [up to 3 websites, e.g. fourthcoffee.com, northwindtraders.com, litwaregoods.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we are Contoso Retail; the Columbus hires are for a new distribution centre"]

STEPS
1. Resolve every role and location. Find each rival by website; if the name returned is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 2 lines.
2. Windows: window 2 = the 12 most recent complete months, window 1 = the 12 before.
3. Per line, the top 15 employers posting for the role in the location in window 2, no job boards. Merge duplicates, flag likely staffing and IT-services or consulting firms by name (some carry no industry tag); the largest in-house poster is the market leader.
4. Per line, the rivals' postings in one lookup per window, so rivals outside the top 15 still appear. A rival with no row has no matching postings: write 0 and say so.
5. Calculate per line: our plan as a multiple of the leader's window-2 postings, where our plan would rank if counted as postings, and each rival's change = (window 2 − window 1) ÷ window 1. Change is "thin" when the larger window has fewer than 30 postings; window 1 of 0 with window 2 at 30+ = "new".
6. Flag each line (editable defaults; check in this order, first match wins):
   - Most visible: our plan equals or exceeds the leader's postings.
   - Crowded: 3 or more in-house employers each posted at least as many as our plan.
   - Room to hire: everything else.
   Separately, Rival move per line: the fastest named rival whose postings rose 25% or more (not thin) or are "new"; else "none".

OUTPUT
- Bottom line: 2 sentences: where our plan stands out or gets lost; the fastest-moving rival.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Plan vs market": Line | Our plan (next 12 months) vs market leader (postings, window 2) | Our rank if counted as postings | Flag | Rival move.
- "Rivals": Rival | Line | Postings, window 1 | Postings, window 2 | Change.
- Gaps: rivals' actual hires and attrition, their pay and offer terms, your employer-brand pull; offer to check who we lose people to.
- Detail: the cleaned top-15 list per line with type (in-house, staffing, IT services).

RULES
- Postings are job ads, not hires: one ad can fill many frontline openings and several ads can chase one specialist. Read comparisons as visibility and pressure, never as market share of hires.
- Staffing and IT-services firms never count as the market leader or towards Crowded; list them separately.
- If a rival's postings look thin for its size, or drop to 0 in window 2 after a non-zero window 1, say they may now sit under a subsidiary, unit or brand name and offer one retry.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings: state both windows. Leave out job boards and aggregators, flag staffing firms, merge duplicate company names before ranking, and separate IT-services and consulting employers from in-house employers. Growth = window 2 vs window 1. Company postings carry no pay.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare my [Hiring plan] (role | location | hires) with the top employers posting for each role and city, show how [Rivals]' postings changed over two 12-month windows, and flag where we'd be the most visible hirer.
```

### Follow-ups

- For the line flagged Most visible, what base pay and benefits should we lead with so our volume doesn't push pay up across the market?
- Run "Can we hire this many here?" for the line where a rival is scaling fastest.
- Show each rival's postings for [Role] by month over the last 24 months, so we can see when they hire most.
- Turn the comparison into a short note for the CHRO on where our plan will be most visible to candidates and rivals.

### Tips

- Being the most visible hirer is not always bad: it can build a local employer brand fast, but it also invites rivals to recruit from your new team.
- Rival names often post under subsidiaries or brand names; if a big rival shows few postings, check its other units.
- Use the same rival list as your talent-competitor list so every planning prompt compares like with like.

## Recruiter capacity for our hiring plan

- **id:** `planning-recruiter-capacity`
- **What you get:** The number of recruiters your hiring plan needs each quarter, with every plan line weighted by Draup's hiring difficulty, pool pressure and competing employers, the gap against your team today, and where to add sourcing or agency support.
- **Use it when:** At annual or quarterly planning once the hiring plan is set, or when TA leadership has to justify more recruiters or contract support. Use "Stress-test our hiring plan" first to check whether each line is achievable at all, and "When to time our hiring waves" to shift hires into quieter months and flatten the peak.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Hiring plan (e.g. Registered Nurse, Phoenix, 10/10/10/10; Pharmacy Technician, Tucson, 12/6/6/0; Data Analyst, Phoenix, 2/2/2/2); Recruiters today (optional) (e.g. Phoenix: 3 at 80%; Tucson: 1 at 50%); Hires per recruiter per quarter (e.g. Low 18, Moderate 12, High 8, Very High 5 (editable defaults)); Line overrides (optional) (e.g. Pharmacy Technician: 15 per quarter); Context (optional) (e.g. plan starts in January; one sourcer shared with another region)

### Detailed prompt

```text
Act as my recruiting-capacity planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring plan: [up to 6 lines in up to 2 locations: role, location, hires per quarter, e.g. "Registered Nurse, Phoenix, 10/10/10/10; Pharmacy Technician, Tucson, 12/6/6/0"]
- Recruiters today (optional): [per location, e.g. "Phoenix: 3 at 80%; Tucson: 1 at 50%"]
- Hires per recruiter per quarter: [Low 18, Moderate 12, High 8, Very High 5 by difficulty band (editable defaults)]
- Line overrides (optional): [e.g. "Pharmacy Technician: 15"]
- Context (optional): [e.g. "one shared sourcer"]

STEPS
1. Resolve every role and location (nearest specific role if needed). Spread a total evenly by quarter. Over 6 lines: take the 6 largest.
2. Per location, one lookup for all its roles: hiring difficulty with drivers; then one for talent size.
3. For up to 4 lines (High or Very High difficulty or pool pressure first, then the largest), the top 15 employers posting for the role in the location, last 12 months; others: competition "not checked". Drop job boards, merge duplicates and same-group units (firms since split apart stay separate); tag the rest in-house, IT-services or staffing (flag untagged names that look like agencies). Competing postings = in-house plus IT-services postings among the 15; staffing share = staffing postings ÷ all postings left.
4. Adjusted throughput = band default (or my override), then (editable defaults):
   - Heavy competition, competing postings at 20%+ of talent size: ×0.8.
   - Pool pressure, the line's yearly hires above 2% of talent size: ×0.8.
   - No difficulty score: use the High default, marked "assumed". No size or postings: skip that factor, marked "not checked".
5. Load per line per quarter = hires ÷ adjusted throughput. Sum per location per quarter, rounding up to the nearest 0.5 FTE. Available = that location's recruiters × share of time; gap = load − available. A surplus in one location never covers another's gap.
6. Support route per line, first match wins:
   a. Very High difficulty and talent size under 50× yearly hires → search or agency partner.
   b. Staffing share 15%+ on 30+ postings left → agency bench (the market already uses agencies here).
   c. High difficulty, heavy competition or pool pressure → add sourcing support.
   d. Otherwise → recruiter only.

OUTPUT
- Bottom line: 2 sentences: recruiters needed per location in the peak quarter vs today; the lines driving it.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Load by quarter": Location | Quarter | Hires | Recruiters needed (FTE) | Gap (vs available).
- "Lines driving the load": Role (location) | Difficulty (0–10, band) | Adjusted hires per recruiter | Peak-quarter FTE | Support route. Highest load first.
- Gaps: your hires per recruiter and time-to-fill (not in Draup).
- Detail: Line | Talent size (95% range) | Growth/yr (projected) | Competing postings (% of size) | Staffing share | Top 3 in-house employers.

RULES
- Throughput figures are assumptions, not Draup data: label each "(editable default)" or "(your figure)".
- Competing postings cover the top 15 employers only: a floor, not the whole market.
- No in-house employer left after filtering = "competition not checked", never "none".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country, labelled "country"), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings: also leave out aggregators; count consulting firms with IT-services firms.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
How many recruiters does [Hiring plan] need each quarter? Weight each line by hiring difficulty, pool pressure and competing employers, compare with [Recruiters today], and say where to add sourcing or agency support.
```

### Follow-ups

- Re-run it with our own hires per recruiter from last year by role family: [paste figures].
- For the agency-bench lines, list the staffing firms posting most for each role in [Location] over the last 12 months.
- Move [Role]'s hires one quarter later and show how the peak-quarter gap changes.
- Turn this into a one-page request for contract recruiters: the quarterly gap, the three lines behind it and the cost of waiting.

### Tips

- Your own hires per recruiter from last year usually beat any default; paste them by role family and the plan becomes far easier to defend.
- High-volume frontline roles often run at two to three times the professional defaults; set a line override rather than changing the band defaults for everyone.
- A one-quarter peak is often cheaper to cover with contract recruiters or a short RPO burst than with a permanent hire.

## Where can our affected staff find work?

- **id:** `planning-outplacement-map`
- **What you get:** An outplacement map for up to 4 roles being cut in up to 2 cities: how many openings exist for each role now and whether demand is rising or falling, the in-house employers hiring it, adjacent roles worth pointing people to, and the local base-pay range, with a Tight/Workable/Absorbable outlook per role and city.
- **Use it when:** Roles are being cut or a site is closing and HR needs an external job-market picture for the people affected: for outplacement providers, consultation packs or exit support. Use "Redeployment memo for roles at risk" to make the case for moving people internally first, and "Grow, hold or reshape our roles" to decide which roles shrink in the first place.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Affected roles and people (e.g. Customer Service Representative: Dallas 120, Phoenix 40; Accounts Payable Administrator: Dallas 25); Cities (e.g. Dallas, Phoenix); Our company (optional) (e.g. contosoretail.com); Context (optional) (e.g. exits end of March; many bilingual staff)

### Detailed prompt

```text
Act as my outplacement analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Affected roles and people: [up to 4 roles with headcount per city, e.g. "Customer Service Representative: Dallas 120, Phoenix 40; Accounts Payable Administrator: Dallas 25"]
- Cities: [up to 2, e.g. Dallas, Phoenix]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "exits end of March; many bilingual staff"]

STEPS
1. Resolve each role, city and my company (nearest specific role if needed; doubtful company match: ask me). First pass: the 4 pairs with most affected people.
2. Per pair, monthly postings, last 24 full months: latest 6 months (current openings); latest 12 vs previous 12 (trend, %). Either 12-month window under 30 postings: trend "thin".
3. Per pair, the top 20 employers posting for the role in the city, latest 6 months. Drop job boards and my company, merge duplicates and same-group units, list staffing firms separately as temporary routes, flag out-of-place employers "check postings", and keep the top 8 in-house.
4. Adjacent roles, only for roles with a pair not Absorbable (step 6): up to 3 of Draup's peer roles at the same level (no Manager, Director, Head or Vice President titles unless the affected role is one).
5. Per city with adjacent roles, one lookup for affected and adjacent roles together: hiring difficulty with drivers (higher = good for job seekers); then one for base pay.
6. Outlook per pair, first match wins (editable defaults):
   a. No postings in the latest 6 months → Thin: lead with adjacent roles.
   b. Affected people 10%+ of current openings, or trend below −20% → Tight.
   c. 3–10%, or trend −5% to −20% → Workable with support.
   d. Otherwise → Absorbable. No trend or thin trend: judge on the share, marked "trend unknown".
7. Adjacent role, first match wins: pay missing, placeholder or indicative → "pay not checked"; no city difficulty score for either role → "difficulty not checked" (never compare country with city scores); difficulty at least the affected role's (within 0.3 = equal) and median pay 90–130% of its → "Promote"; same but over 130% → "Promote (step up)", a different job; else "Fallback".

OUTPUT
- Bottom line: 2 sentences: people facing Tight or Thin markets; the best route.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Outlook": Role | City | Affected | Openings (latest 6 months) | Trend (12 months) | Outlook.
- "Where to look": City | Role | Top 5 in-house employers (postings, latest 6 months) | Promote roles.
- Gaps: Draup shows openings, not who will hire your people; check licences, skills and commute.
- Detail: Adjacent role | Difficulty (0–10, band) | Median base pay vs affected role | Verdict; staffing routes.

RULES
- Openings include agency postings: the share is a pressure gauge, not a placement forecast.
- Work from role and city headcounts; never name individual employees.
- Employer lists are leads, never promises of hiring.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Postings: also leave out aggregators, and separate IT-services firms from in-house employers.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Low confidence or a 10th percentile equal to the 90th means a placeholder: say so and never rank on it.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Affected roles and people] in [Cities]: openings in the last 6 months and the 12-month trend, in-house employers hiring now, adjacent roles worth pointing people to, local base pay, and a Tight/Workable/Absorbable outlook per role and city.
```

### Follow-ups

- For [Adjacent role] in [City], list the top 10 in-house employers posting in the latest 6 months.
- Run the same check for [Third city], where some staff could relocate.
- Write a one-page job-search guide for affected staff with the employers, adjacent roles and pay ranges. Check your Draup licence before publishing Draup data externally.
- Build the learning plan from [Affected role] to the best Promote role, as in "Reskilling path between two roles".

### Tips

- Share the employer list with your outplacement provider early: openings from the last 6 months turn over quickly, so refresh it before each exit wave.
- Adjacent roles that pay about the same and are harder to hire for are often the fastest landings; employers there are already competing for people.
- Run "Redeployment memo for roles at risk" alongside this: leaders usually want to see the internal options before the external ones.

## Are peers shifting work mix faster?

- **id:** `planning-peer-work-mix-shift`
- **What you get:** For you and up to two peers, how the balance between a growing group of job families (e.g. software and embedded engineering) and a legacy group (e.g. mechanical and manufacturing engineering) moved over 24 months, with spin-offs and acquisitions taken out, a label per company and your gap to the peer median.
- **Use it when:** Leadership asks whether competitors are moving from old work to new work faster than you (hardware to software, branch to digital, field to remote service), or before setting a mix target in a strategic workforce plan. Use "How fast are peers growing this function?" to benchmark one job family's growth, "How a company's job mix is shifting" for every family at one company, and "Map our shift to future roles" to plan your own reskill-or-hire moves.
- **Best for:** HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership, L&D & Skills
- **Time:** 4–6 min
- **Inputs:** Companies (e.g. fabrikam.com, litwareindustrial.com, contosomotors.com); Growing group (e.g. software and embedded engineering); Legacy group (e.g. mechanical design, automobile and manufacturing engineering); Country (optional) (e.g. United States of America); Context (optional) (e.g. "our plan moves 15% of engineering to software by 2028")

### Detailed prompt

```text
Act as my workforce-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [our website first, then up to 2 peers, e.g. fabrikam.com, litwareindustrial.com, contosomotors.com — skip ours if you ran the start-here prompt]
- Growing group: [the work you expect to grow, in plain words, e.g. software and embedded engineering]
- Legacy group: [the work you expect to shrink, e.g. mechanical design, automobile and manufacturing engineering]
- Country (optional): [e.g. United States of America; default: worldwide]
- Context (optional): [e.g. "our plan moves 15% of engineering to software by 2028"]

STEPS (first pass: 3 companies, about 12 lookups; then offer a fourth)
1. Find each company by website; if the match is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent. If ours isn't in Draup, compare the peers only.
2. Map each group to 1–4 of Draup's exact job-family names: list the job families Draup tracks at the first peer and search Draup's job-family names for the words in each group. Use the same names for every company and say which you used; a family in both groups is not allowed.
3. For each company, pull the monthly count of people Draup tracks in the growing group over the 24 months ending about 3 months ago (one lookup), then the same for the legacy group (one lookup), with my country if given.
4. Structural breaks: if either series moves 10% or more in a single month, treat it as a likely spin-off, divestiture or acquisition. Pull that company's top 5 destinations or sources by moves over the window to name it, and measure that company from the month after the break, saying so.
5. Per company: growing-group change and legacy-group change (start, end, %); growing share = growing ÷ (growing + legacy), at start and end; shift = end share minus start share, in percentage points.
6. Label each company (editable defaults; first match wins):
   - "Small base": under 200 people tracked in the two groups at the start; show counts, no label.
   - "Shifting fast": shift +3 points or more.
   - "Shifting": +1 to under +3 points.
   - "Steady": above −1 and below +1 point.
   - "Shifting back": −1 point or less.
7. Compare our shift with the peers' median and say how many peers it rests on.

OUTPUT
- Bottom line: 2 sentences: whether peers are moving their work mix faster than we are and what that means for our reskill and hiring plan.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Mix shift": Company | Growing group (start → end) | Legacy group (start → end) | Growing share (start → end) | Shift (points, label). Ours first.
- "What it tells us": three lines: the fastest mover and how (growing the new work or shrinking the old), our gap to the peer median, any break that changes the picture.
- Gaps: people Draup tracks per job family, not headcount or org-chart functions; no internal transfers, contractors or open roles. Check our HR data for the same groups.
- Detail: family names used, window, quarterly points per series (start, every third month, end), breaks found and how they were handled.

RULES
- Families group profile titles, not our org chart: name them first in Detail.
- Never set a country-filtered count against global headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "people tracked, Sep 2024 to Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves and tracked profiles, not headcount: print the window. Don't report months after the window end; recent months are still filling in. No percentages on fewer than 30 people.
- Keep to about 450 words including tables, with at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Companies] (ours first, then up to 2 peers): people Draup tracks in [Growing group] vs [Legacy group] over 24 months, growing share start→end, spin-offs removed, label per company, our gap to the peer median.
```

### Follow-ups

- Add a fourth company and rerun the table.
- Run the same comparison for our main country only.
- For the fastest-moving peer, run "How a company's job mix is shifting" to see which families drove it.
- Turn this into one slide for the strategy review.
- Run "Map our shift to future roles" for the families where we lag the peers.

### Tips

- Pick families that clearly belong to one side; a mixed family such as systems engineering often blurs the result, so leave it out or test it separately.
- Supplier and manufacturer groups often spin off or buy units; check the break line before drawing a conclusion.
- Shares are of tracked profiles; they are best for direction and comparison, less for absolute headcount.

## Three-year talent gap for critical roles

- **id:** `planning-three-year-gap`
- **What you get:** For up to 8 role-location lines of a multi-year plan, each line's planned hires against today's talent pool and against the new talent Draup projects the pool will add each year, with hiring difficulty, a Red/Amber/Green gap rating and one lever per stretched line.
- **Use it when:** You build a two- or three-year strategic workforce plan (for example sizing the cyber and data talent gap for 2027–2029) and need to know which lines outrun the market over the whole horizon, not just next year. Use "Stress-test our hiring plan" for a 12-month plan with budgets, "Best, base and worst hiring cases" to test volumes for one location, and "Turn a headcount target into hires" first if you only have headcount targets.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Plan lines (e.g. Data Engineer | London | 25 | 30 | 35; Cyber Security Analyst | Krakow | 20 | 20 | 20); Plan years (e.g. 2027–2029); Context (optional) (e.g. hires include backfill; Krakow is our lower-cost hub)

### Detailed prompt

```text
Act as my strategic workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Plan lines: [Role | Location | hires per year, e.g. "Data Engineer | London | 25 | 30 | 35; Cyber Security Analyst | Krakow | 20 | 20 | 20"]
- Plan years: [e.g. 2027–2029]
- Context (optional): [e.g. "hires include backfill; Krakow is our lower-cost hub"]

STEPS
1. Resolve roles and locations to Draup's names (nearest role for a common title; say so). First pass: 4 roles in up to 2 locations; offer the rest.
2. Per location, one lookup for all its roles: talent size (95% range, projected growth per year); then one lookup per location for hiring difficulty with drivers.
3. Per role, one postings lookup across the plan locations. Draup gives average monthly postings over the last 12 months: × 12. Postings per 100 people = yearly postings ÷ talent size × 100.
4. Project each pool: end of plan year n = today's size × (1 + growth)^n. Net new supply in year n = end of year n − end of year n−1. No growth figure: "projection unknown"; hold the size flat, skip the new-supply test.
5. Per line: 3-year share of pool = all plan hires ÷ today's size; share of new supply = each year's hires ÷ that year's net new supply (show the highest); postings per 100 people vs the average of the other plan lines in the same country (skip this test, and say so, when a country has only one line).
6. Rate each line (editable defaults; first match wins):
   - Red: 3-year share of pool over 15%, share of new supply over 100% in any year, or Very High difficulty.
   - Amber: 3-year share of pool over 6%, share of new supply over 50%, High difficulty, or postings per 100 people at least 1.25× the same-country average.
   - Green: the rest; "Green (partly checked)" if a measure is missing. For a 2-year plan use 4% and 10%.
7. Per Amber or Red line, the first lever that fits, with its number: phase hires later (only when the share of new supply set the rating); move to the other location (Green there); build via reskilling or graduates (pool growing 5%+ a year); borrow via contractors or a partner (difficulty drives it).

OUTPUT
- Bottom line: 2 sentences: Red/Amber/Green counts and the line most likely to break the plan.
- Recommended next step: one action (who, what, by when) and its number.
- "Three-year gap check": Line | Plan hires, 3 years | 3-year share of pool | Peak share of new supply | Difficulty (0–10, band) · Rating. Red first.
- "Levers": Line | Lever | Number behind it.
- Gaps: growth is a modelled forecast for the whole pool, not people open to a move; check your time-to-fill, internal fill rate and attrition by role.
- Detail: per line: size (95% range), growth/yr (projected), pool and net new supply per plan year, yearly postings.

RULES
- Hires include backfill; if Context says net growth, say the gap is understated.
- Growth is a yearly average for the next 3 years: never past growth or a 3-year total; years beyond it are "outside Draup's forecast".
- A pool under 300, a 95% range wider than ±20% of the estimate, or a size Draup shows only as a band such as "< 50" (editable defaults) is "thin data": say so and never rate it Green on pool tests alone. For a banded size, skip the share calculations, write "pool under 50", rate the line Red if it plans 5 or more hires a year, and suggest the country or the nearest broader role.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check every role and place came back in each answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role (a missing difficulty score: the country), else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers. Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Postings (last 12 months) are demand, not hires.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For my plan [Plan lines] (role | location | hires per year) over [Plan years]: each line's 3-year share of the talent pool, share of projected new supply per year and hiring difficulty; rate Red/Amber/Green with one lever each.
```

### Follow-ups

- Re-run the gap check with the Red lines moved to the other plan location and show what changes colour.
- Re-run the check using the lower end of each pool's 95% range as a stress case.
- For the Red lines, find the two easiest cities in the same country for each role.
- Turn the gap check into a one-slide summary for the workforce planning committee, with the levers.

### Tips

- Run it once with total hires and once with growth-only hires: the difference shows how much of your gap is replacement.
- Small pools that grow fast often favour a graduate or reskilling route over buying in year 1.
- Keep the same role names and locations every year so you can compare this year's check with last year's.

## Market assumptions for our workforce model

- **id:** `planning-model-assumptions`
- **What you get:** A paste-ready assumptions sheet for up to 4 role-location lines: talent pool and projected supply growth, two-window posting trend, base-pay median and range with a data-strength flag, plus Draup's exit rate for your function and company against one peer.
- **Use it when:** Once a year when you refresh the external drivers in your workforce-plan model or spreadsheet, or when finance asks where your supply, demand, pay and attrition assumptions come from. Use "Track our critical pools quarter on quarter" to check whether pools moved since last quarter, "Hiring and attrition rates vs rivals" for a deeper attrition benchmark across several rivals, and "Three-year talent gap for critical roles" to test the plan itself against these numbers.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Role-location lines (e.g. Data Engineer | London; Cyber Security Analyst | Krakow); Our company website (e.g. woodgrovebank.com — skip if you ran the start-here prompt); Peer website (optional) (e.g. humongousbank.com); Function for exit rates (optional) (e.g. Cyber Security, IT Security); Context (optional) (e.g. feeds our 2027–2029 plan model)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role-location lines: [up to 3 in the first pass, Role | Location, e.g. "Data Engineer | London; Cyber Security Analyst | Krakow"]
- Our company website: [e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peer website (optional): [one, e.g. humongousbank.com]
- Function for exit rates (optional): [job families that make up the function, e.g. "Cyber Security, IT Security"; default: company-wide only]
- Context (optional): [e.g. "feeds our 2027–2029 model"]

STEPS
1. Resolve roles and locations to Draup's names (nearest role for a common title; say so). First pass: up to 3 lines in up to 2 locations; offer the rest.
2. Find each company by website; if the match is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
3. Per location, one lookup for all its roles: talent size (95% range, projected growth per year). Per location, one lookup for all its roles: base pay (median, 10th–90th percentile, confidence, salaries).
4. Per line, monthly postings in its location for the 24 most recent complete months; re-sort by date; a missing month is zero. Window A = latest 12 months, B = the 12 before; change in %.
5. Exit rates: if I named a function, list the job families Draup tracks at our company and pick the matching ones; say which. For our company, pull Draup's exit rate over the 12 months ending about 3 months ago, once for the function (all its families together) and once company-wide; for the peer, pull the company-wide rate and offer its function rate as a follow-up. Tracked base = exits ÷ exit rate × 100.
6. Demand trend (editable defaults; first match wins): Unknown = under 30 postings in either window; Rising = up 10%+; Cooling = down 10%+; Flat = the rest.

OUTPUT
- Bottom line: 2 sentences: the assumption most likely to move the plan and what to change.
- Recommended next step: one action (who, what, by when) and its number.
- "Assumptions sheet": Line | Talent pool (95% range) · growth/yr (projected) | Postings, window A (change vs B) · trend | Median base (10th–90th percentile, local) | Data strength.
- "Exit-rate benchmarks": Company | Scope (function or company-wide) | Exits, tracked 12 months | Exit rate | Tracked base.
- Model flags: up to 3 weak assumptions and the safer value to use.
- Gaps: Draup gives today's pay, not last year's: take pay inflation from your surveys; no time-to-fill or internal mobility.
- Detail: one paste-ready comma-separated block: Role, Location, Pool, Pool low, Pool high, Growth % per year, Postings A, Postings B, Change %, Trend, Median base, P10, P90, Currency, USD median, Confidence, Salaries, Window A, Window B.

RULES
- Compare like with like: never a function rate against a company-wide rate.
- Under 30 moves: counts only. A company-wide rate above 25% a year, or a function tracked base under 300 people (editable defaults), is flagged, not offered as a planning value.
- No growth figure: write "not given" and suggest 0% as the stress case; never guess.
- Data strength (first match wins): Placeholder = Low pay confidence, a 10th percentile equal to the median or the 90th, or identical medians across places; Thin = pool under 300 or no growth figure; Indicative = under 30 salaries; OK = the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check every role, place and company came back in each answer: a missing row means an unrecognised name or no data there, never zero. Say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay: local currency, USD at Draup's rate, 10th–90th percentile, confidence and salary count. Base pay only: not bonus, equity or total compensation.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role-location lines], give model-ready assumptions: talent pool and projected growth, postings this 12 months vs last, median base pay with range, and exit rates at [Our company website] (for [Function for exit rates] and company-wide) and [Peer website].
```

### Follow-ups

- Add a stress-case column: growth 0%, postings at the latest 6 months' run rate and our exit rate plus 2 points.
- Add hiring difficulty for each line so the model can weight time-to-fill.
- Repeat the exit-rate benchmark for our company and the peer in each plan country.
- Turn the assumptions sheet into a one-page appendix for the finance review.

### Tips

- Save the paste-ready block with its windows each year: next year's refresh then shows how your assumptions moved.
- Exit rates from Draup are a proxy built from public profiles; they often run below HR-system attrition for frontline roles, so use them for direction and peer gaps.
- Where a line is flagged thin or placeholder, put your own data in the model and note Draup as a sense-check only.

## Roles to exempt from a hiring freeze

- **id:** `planning-freeze-exemptions`
- **What you get:** An Exempt, Exempt critical vacancies only or Pause call for up to 6 roles under a hiring freeze, based on how much market demand presses on each talent pool, hiring difficulty and the postings trend, with the in-house employers that would take the candidates and the base-pay cost of the exemptions.
- **Use it when:** The executive committee announces a hiring freeze or cost programme and HR must say which roles cannot wait without becoming much harder to refill later. Use "Grow, hold or reshape our roles" for the structural, annual decision on which roles to keep backfilling, and "Critical-role risk register" for a full risk score per role with your own bench and attrition.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Roles under the freeze (e.g. Actuarial Analyst, Claims Adjuster, Data Scientist, Customer Service Representative); Location (e.g. United States of America); Our open roles (optional) (e.g. Actuarial Analyst 12, Claims Adjuster 40); Context (optional) (e.g. six-month external freeze from January)

### Detailed prompt

```text
Act as my workforce planner advising the executive committee on a hiring freeze. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles under the freeze: [up to 6, e.g. Actuarial Analyst, Claims Adjuster, Data Scientist, Customer Service Representative]
- Location: [one country or city, e.g. United States of America]
- Our open roles (optional): [requisitions per role, e.g. "Actuarial Analyst 12, Claims Adjuster 40"]
- Context (optional): [e.g. "six-month external freeze from January"]

STEPS
1. Resolve the roles and location; a common title may not be a Draup role: use the nearest and say so. More than 6 roles: do 6, offer the rest.
2. One lookup: talent size (95% range, projected supply growth per year).
3. One lookup: hiring difficulty in the location, with band and top two drivers.
4. Per role, monthly postings in the location, 24 latest complete months, re-sorted by date (missing month = zero). Change = latest 12 months vs the 12 before. "Cooling now" = the role's latest-3-months change vs a year earlier is 15 points or more below the market's change over the same months. Under 30 postings in either window: trend "unknown".
5. One lookup: monthly postings for all jobs in the location over the same 24 months (the market baseline); work out its 12-month change and its latest-3-months change the same way. Market pressure = postings in the latest 12 months ÷ talent size; show both numbers.
6. One lookup: median base pay, 10th–90th percentile, confidence, salary count; with open roles, their annual base cost at the median.
7. For each role you call Exempt, one lookup: top 20 employers posting for it in the location, last 12 months, without job boards or staffing firms. Name up to 5 of the biggest in-house hirers (consultancies listed apart); if fewer than 5 remain after removing job boards and staffing firms, say so and give the staffing firms' share of the top 20's postings. Flag any firm with over 20% of postings (bulk posting inflates pressure). First pass: at most 2 Exempt roles.
8. Call each role (editable defaults; first match wins):
   - Unknown: two or more measures missing.
   - Exempt: pressure 0.5+ and (difficulty High or Very High, or a 12-month postings change 10+ points above the market's), and not Cooling now.
   - Pause: pressure under 0.3, or a 12-month postings change 5+ points below the market's, unless difficulty is Very High.
   - Exempt critical vacancies only: everything else.
   If my open roles for a role exceed 2% of its talent size, raise it one step and say so.

OUTPUT
- Bottom line: 2 sentences: which roles to exempt, which can pause, and the exemptions' base cost.
- Recommended next step: who decides what, by when, and the number behind it.
- "Freeze calls": Role | Pressure (postings ÷ pool) | Difficulty (0–10, band) | Postings change, 12 months, vs market (Cooling now?) | Call. Exempt first.
- "Why it can't wait": per Exempt role, the number that makes refilling slow and the in-house employers competing for candidates.
- "Cost of exemptions" (with open roles): Role | Open roles | Median base pay (local, USD) | Annual base cost.
- Gaps: vacancy cost, time to fill, minimum staffing rules and internal mobility aren't in Draup; check them internally. A market-wide fall in postings can reflect the economy or changes in Draup's posting sources, so read each role's trend against the market line. A market-wide fall in postings can reflect the economy or changes in Draup's posting sources, so read each role's trend against the market line.
- Detail: size ranges, pay ranges, quarterly postings, top employers.

RULES
- Difficulty scores within 0.3 are a tie: never rank on them; let pressure and trend decide.
- A call rates how hard the role is to refill after the freeze, never the people in it; business criticality is my call.
- Pay on under 30 salaries, Low confidence, or a 10th percentile equal to the 90th is indicative only: show it, don't cost on it.
- A missing measure is "unknown", never low pressure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Say which Draup names were used. A role missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup"; never fill gaps from memory or outside sources; if a step comes back empty or odd, say so and try one fallback.
- Talent size is Draup's modelled estimate with a 95% range; growth is projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Job postings: leave out job boards, flag staffing firms, merge duplicate names.
- Pay is annual base pay in local currency, with USD at Draup's exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles under the freeze] in [Location], compare 12 months of postings with each talent pool, hiring difficulty and the postings trend against the whole market, and call each role Exempt, Exempt critical vacancies only or Pause, with the exemptions' base-pay cost.
```

### Follow-ups

- For every Exempt role, run "Build, buy or borrow a capability" so the exemption comes with a cheaper route where one exists.
- Re-run the calls for [Second location] and show which roles change call.
- For the Pause roles, show the monthly postings trend for the last 24 months so we can set a date to review the freeze.
- Turn the freeze calls into one slide for the executive committee, with the exemptions and their cost as the ask.

### Tips

- Run it before the freeze list is fixed: an exemption argued with market data in week one is easier than a reversal three months later.
- Large countries often give similar difficulty scores across roles; market pressure and the trend usually separate them better.
- Pair each Exempt call with your own time to fill and vacancy cost; the market shows how hard refilling will be, only your data shows what waiting costs.
- Revisit Pause calls monthly: a paused role whose postings start rising again may need to come off the freeze list.

## Experience mix of a role at peers

- **id:** `planning-peer-experience-mix`
- **What you get:** For one role, how peers' people split by years of experience and by time at their current employer, set against the whole market in your country, with a shape verdict per company you can use to design your own pyramid.
- **Use it when:** You design or defend the target seniority mix for a critical role (for example whether your data engineering population is too junior or too senior) and want evidence from named peers, not just the market. Use "Junior, mid and senior availability" for the market's mix alone, "Career stages peers hire into a function" to see how peers hire rather than how they are shaped today, and "Hire junior and train, or experienced?" to cost a mix for one location.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Engineer); Peers (e.g. contosobank.com, woodgrovebank.com); Our company (optional) (e.g. woodgrovebank.com — skip if you ran the start-here prompt); Market baseline (e.g. United States of America); Our own mix (optional) (e.g. 0–5 yrs 30%, 6–14 yrs 50%, 15+ yrs 20%; median tenure 4 yrs); Context (optional) (e.g. redesigning our data engineering pyramid)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job title as people write it on their profiles, e.g. Data Engineer]
- Peers: [2 websites, e.g. contosobank.com, woodgrovebank.com — skip if you saved talent competitors]
- Our company (optional): [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Market baseline: [a country, e.g. United States of America]
- Our own mix (optional): [from our HR system, e.g. "0–5 yrs 30%, 6–14 yrs 50%, 15+ yrs 20%; median tenure 4 yrs"]
- Context (optional): [e.g. "redesigning our data engineering pyramid"]

STEPS
1. Find each company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 3 companies; offer the rest. Resolve the country.
2. Title check: pull the current job titles that match the role at the first company. Titles match on words, not the exact phrase: list any of the top 30 that are clearly a different job (e.g. "data protection engineer", "data center engineer"). If they add up to more than 5% of the count (editable default), exclude those phrases in every later lookup and say which.
3. For each company and for the market (the role in the country): the spread of total years of experience with its median, and the spread of years at the current employer with its median.
4. Group experience into 0–5, 6–14 and 15+ years (Draup's top value means 20 or more). Group tenure into under 3 years, 3–4 and 5+. Shares use each lookup's own total; the Profiles column shows the experience lookup's total.
5. Shape verdict per company against the market (editable defaults; first match wins): "Thin evidence" = under 200 profiles (still show the shape it would get, e.g. "Thin evidence (reads Senior-heavy)"); "Senior-heavy" = 15+ share at least 5 points and at least a fifth above the market's; "Early-heavy" = 0–5 share passing the same test; "Senior-light" = 15+ share at least 5 points and a fifth below; "In line" = the rest.
6. Tenure read (same tests on the under-3-years share; first match wins): "Thin evidence" under 200 profiles; "Newer team" if above the market; "Settled team" if below; else "In line".
7. If I gave our own mix, compare it with the peers' average and name the band that differs most.

OUTPUT
- Bottom line: 2 sentences: how peers shape this role against the market and what it means for our pyramid.
- Recommended next step: one action (who, what, by when) and the single share that justifies it.
- "Experience mix": Company | Profiles | 0–5 · 6–14 · 15+ yrs (%) | Median yrs | Shape verdict. Market row last.
- "Tenure at current employer": Company | Under 3 yrs % | 5+ yrs % | Median tenure | Read.
- Gaps: profiles, not headcount, so juniors are often under-represented; no grades, spans, layers or pay by band; take our pyramid from the HR system.
- Detail: 0–2, 3–5, 6–9, 10–14 and 15+ shares per company and market; titles excluded; names Draup used.

RULES
- Shares only: never compare profile counts across companies as team sizes, and never divide one lookup's count by another's.
- Experience is total years today; never treat it as age or retirement eligibility.
- Early-career shares often read low everywhere: compare each company with the market, never with an ideal pyramid.
- A company under 200 profiles stays in the table with its "Thin evidence" verdict and never justifies the next step on its own.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company, title and place came back in each answer: a missing row means an unrecognised name or no data there, not zero. Say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only: counts by employer, title or experience. Never output individuals' names, profiles or contact details; never infer age or other protected traits.
- Experience and tenure figures are shares of Draup profiles, not of the estimated talent pool; never mix them with talent size.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] at [Peers] versus the [Market baseline] market: share of people with 0–5, 6–14 and 15+ years' experience, median experience and time at current employer, and a shape verdict per company.
```

### Follow-ups

- Repeat the comparison for our three other critical roles and put the shape verdicts in one table.
- Add one more peer and re-rank the shape verdicts.
- Show the same experience mix for the role in our two hub cities instead of the whole country.
- Turn this into one slide for the workforce planning committee with the pyramid we propose.

### Tips

- Compare with the market row first: early-career profiles are often sparse on public profiles, so a 'low' junior share may be normal.
- Run the title check on each peer's own titles if they use house titles (for example level suffixes or 'vice president' in tech titles).
- Keep the role title and country the same each year so next year's run shows whether peers moved.

## Career stages peers hire into a function

- **id:** `planning-peer-hiring-stage`
- **What you get:** For one function, the share of each peer's hires over the latest tracked year that were early career, mid career or senior, against the share of their current workforce in each stage, with net change by stage, graduate-intake months and a build-or-buy verdict per company.
- **Use it when:** You set the early-careers versus experienced-hire split of a multi-year plan and leadership asks what peers do. Use "Experience mix of a role at peers" to see how a peer's population is shaped today, "Hire junior and train, or experienced?" for the market cost of a mix in one location, and "Which career stage we lose to rivals" for exits to rivals by stage.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner, L&D & Skills
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. woodgrovebank.com — skip if you ran the start-here prompt); Peers (e.g. contosobank.com, woodgrovebank.com); Function (e.g. technology: software engineering, tech management and systems); Career-stage bands (optional) (e.g. early = 0–4 years, senior = 15+ years); Our hiring mix (optional) (e.g. 18% of last year's tech hires were early career); Context (optional) (e.g. setting the early-careers share of our tech plan)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peers: [2 websites, e.g. contosobank.com, woodgrovebank.com — skip if you saved talent competitors]
- Function: [in plain words, e.g. "technology: software engineering, tech management and systems"]
- Career-stage bands (optional): [default early = 0–4 years of experience, senior = 15+ years]
- Our hiring mix (optional): [e.g. "18% of last year's tech hires were early career"]
- Context (optional): [e.g. "setting the early-careers share of our tech plan"]

STEPS
1. Find each company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: us plus 2 peers (about 19 short lookups; say so before starting). Note reported headcount, and pull each company's tracked people in the last month of the window with no family or experience filter: that is the coverage numerator.
2. Job families: list the 15 job families Draup tracks most at our company and pick those that make up the function; say which. Never pick families by name search: it returns Draup's general list, which may hold nobody here. Use the same set for every company; if a peer shows no tracked people in it, show that peer's top 15 and ask me.
3. Per company, three month-by-month talent-flow lookups for the family set over the default window (12 months ending about 3 months ago): all experience, early band only, senior band only. Mid = all minus early minus senior.
4. Per company and band: hires, exits and net, and tracked workforce in the last month. Early share of hires = early hires ÷ all hires; early share of workforce = early workforce ÷ all workforce; same for senior. Build ratio = early share of hires ÷ early share of workforce.
5. A month with early-band hires over twice the company's median month is probably a graduate or intern intake: name it; keep it in totals. A month with all-band exits over twice the median month may be a restructuring or layoff: name it and say it drives that company's net change. A month with all-band exits over twice the median month may be a restructuring or layoff: name it and say it drives that company's net change.
6. Verdict per company against the set (editable defaults; first match wins): "Thin" = under 100 function hires in the window (counts only); "Partly checked" = any band missing or under 30 hires; "Building early careers" = early share of hires at least 5 points and a fifth above the average of the non-Thin companies shown; "Buying experience" = senior share of hires passing the same test; "Lighter on early careers" = early share of hires at least 5 points and a fifth below that average; "In line with peers" = the rest. Hires nearly always skew younger than the existing workforce, so a build ratio above 1 is normal: show it, never base a verdict on it alone.

OUTPUT
- Bottom line: 2 sentences: how peers split this function's hiring by career stage and what it means for our build-versus-buy mix.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Hiring by career stage": Company | Function hires, 12 months | Early % of hires (% of workforce) | Senior % of hires (% of workforce) | Verdict vs peers.
- "Net change by stage": Company | Early net | Mid net | Senior net | Intake month(s).
- Gaps: experience is total years today, not at hire, so some hires sit one band higher; internal moves and contractors aren't shown; exits are recorded later than hires, so recent net growth is overstated; compare with our HR-system mix.
- Detail: hires, exits and workforce by band per company; families used; coverage; window.

RULES
- Coverage = people Draup tracks at the whole company ÷ reported headcount; under 30%, call that company "directional". Never divide the function's tracked people by company headcount.
- Under 30 moves in a band: counts only, no percentages.
- Keep families and bands identical across companies and quarters; flag any change.
- Never compare build ratios across different functions.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company came back in each answer: a missing row means an unrecognised name or no data, not zero. Say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "hires (job moves), Sep 2025–Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Show coverage and warn if it is under 30%.
- Company headcount comes in two forms (reported vs people Draup tracks): label each figure and use the pair only for coverage.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Function] at [Our company] and [Peers]: share of hires in the latest tracked year that were early career (0–4 yrs) and senior (15+) versus their share of the workforce, net change by stage, intake months and a build-or-buy verdict.
```

### Follow-ups

- Repeat the split for our cyber security job families with the same peers.
- Narrow the comparison to one country where we and the peers all have large teams.
- Show the month-by-month early-career hires for each peer so we can time our own graduate intake.
- Turn the result into one slide for the workforce planning committee with our proposed early-careers share.

### Tips

- Pick the job families from your own company's list first and reuse the exact set every quarter; changing families changes every number.
- Peers with large graduate programmes often show one or two intake months: plan your own offers to land before theirs.
- A high build ratio usually means a peer is renewing its pyramid; check its senior net change before copying it.

## Surge claims staffing after a catastrophe

- **id:** `planning-catastrophe-surge`
- **What you get:** For a storm, wildfire or flood surge in one to three metros, the local talent pool for up to two roles, your surge as a share of it, which local employers are claims-services or staffing suppliers versus insurers competing for the same people, base pay in backup metros and a Local, Blend or Vendor-led source mix.
- **Use it when:** In the first days after a catastrophe event, when claims or service volumes jump and you must decide how many extra people to find, from where and through whom. Use "Plan a seasonal frontline hiring peak" for a peak that repeats every year, "Agency or direct for this role?" for a standing sourcing choice, and "Can we hire this many here?" for a planned, non-urgent hiring target.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Event area (e.g. Tampa, Orlando and Jacksonville, Florida); Surge roles (e.g. Claims Adjuster, Customer Service Representative); Extra people needed (e.g. Claims Adjuster 150 within 3 weeks); Backup metros (e.g. Atlanta, Dallas–Fort Worth); Context (optional) (e.g. we have 400 adjusters in-house)

### Detailed prompt

```text
Act as my workforce planner for a claims surge after a catastrophe. Use Draup for Talent for every fact.

INPUTS (edit these)
- Event area: [the metros hit, e.g. Tampa, Orlando and Jacksonville, Florida]
- Surge roles: [up to 2 job titles, e.g. Claims Adjuster, Customer Service Representative]
- Extra people needed: [per role and by when, e.g. "Claims Adjuster 150 within 3 weeks"]
- Backup metros: [up to 3 metros we could deploy from, e.g. Atlanta, Dallas–Fort Worth]
- Context (optional): [e.g. "we have 400 adjusters in-house"]

STEPS
1. Resolve every metro and role (nearest role if needed; say so). First pass: 2 roles, 3 event and 3 backup metros (about 12 lookups); offer the rest.
2. Pool: per role, Draup's talent estimate for every event and backup metro in one lookup. Sum the event metros into an event-area pool.
3. Local employers: top 15 by postings for each role across the event metros, last 12 months, job portals excluded. Type each: claims-services firm (independent adjusters, third-party administrators), staffing firm, insurer, or other. The first two are suppliers you could call; insurers compete for the same people. For a general role such as customer service, where the list fills with retail and food chains, pull a second list limited to insurance employers and use it for the table. For a general role such as customer service, where the list fills with retail and food chains, pull a second list limited to insurance employers and use it for the table.
4. Pay: base pay per role in the largest event metro and each backup metro.
5. Recent pressure: postings per role across the event metros, last 3 complete months vs the same months a year earlier; under 50 in either window = "too few to read". Posting data trails by a few weeks: say whether the latest month is before or after the event; a pre-event change says nothing about post-event demand. Posting data trails by a few weeks: say whether the latest month is before or after the event; a pre-event change says nothing about post-event demand.
6. Per role (editable defaults): surge share = extra people ÷ event-area pool. Source mix, in order, first match wins: "Vendor and redeployment led" if the pool is "Not in Draup" or the share is 5%+; "Blend: local plus vendors" if 2% to under 5%; otherwise "Local hiring can carry it". Pay gap: each backup metro's median vs the event metro's, in %; under 3% (editable default) is "no meaningful gap".

OUTPUT
- Bottom line: 2 sentences: local hiring, vendors or redeployment, what that means this month, and whether local postings were rising or falling going into the event.
- Recommended next step: one action (owner, what, by when, e.g. "claims VP calls two claims-services firms by Friday") and the number behind it.
- "Surge plan": Role | Extra needed | Event-area pool | Surge share | Source mix.
- "Who to call and who we compete with": Employer | Postings (12 months) | Type. Top 8, suppliers first.
- "Backup bench and pay": Metro | Pool | Median base pay | Gap vs event metro.
- Gaps: no licensing, catastrophe-team rosters, vendor rates or availability, or your in-house bench in Draup; postings are demand, not hires; pay excludes per diem.
- Detail: all pools, the full employer list with types, recent-pressure counts, names used.

RULES
- Surge shares are planning signals, not capacity limits: claims-services firms often deploy staff from elsewhere.
- Never add pools of different roles.
- A firm you cannot place stays "other", never "insurer"; law firms and public adjusters posting for the role are "other" (they act for claimants).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and metro came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate; here sizes only, with no range or growth.
- Job postings: leave out job boards and aggregators, flag staffing firms, merge duplicate company names before ranking. Postings carry no pay.
- Pay is annual base pay in local currency with USD at Draup's rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Identical medians across metros, or Low confidence, mark a placeholder: never rank on it.
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
After a catastrophe in [Event area], size the local pool for [Surge roles], our [Extra people needed] as a share of it, local suppliers vs competing insurers, backup-metro pay in [Backup metros], and a source-mix call.
```

### Follow-ups

- For the top two claims-services firms in this list, what other insurers do they already work with in our market?
- Compare the hiring difficulty of [Surge role] in the event metros and our backup metros.
- What shift, overtime and sign-on terms do job ads for [Surge role] in [Event area] mention most?
- Draft a one-page surge update for the executive committee with the plan, the source mix and the pay gaps.

### Tips

- Pre-agree surge terms with two or three claims-services firms before the season; in the first week after an event, every insurer calls the same firms.
- Redeploying your own staff is often fastest for desk adjusting and customer service; field adjusting usually needs local licences, so check reciprocity before counting backup metros.
- Re-run it 30 days after the event to see whether local postings are still elevated before you release surge staff.

## Vet a backfill or new-hire request

- **id:** `planning-vet-headcount-request`
- **What you get:** A Backfill as is, Reshape, Move, Borrow or Hold recommendation for one vacancy or new headcount request, comparing the requested role with up to two alternative roles and one lower-cost site on demand trend, hiring difficulty, talent pool and base pay, plus three questions to put to the manager.
- **Use it when:** Weekly, when a manager asks to backfill a leaver or add a head and you want to challenge or support the request before approval. Use "Grow, hold or reshape our roles" for the annual call across several roles, "Contract or full-time for this role?" when the only question is the contract/permanent split, and "Recommend an offer range for a req" once the request is approved.
- **Best for:** HR Business Partner, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Requested role (e.g. Powertrain Design Engineer); Location (e.g. Detroit); Request type (e.g. backfill of a leaver); Alternative roles (optional) (e.g. Electric Vehicle Engineer, Vehicle Integration Engineer); Alternative site (optional) (e.g. Pune); Context (optional) (e.g. leaver had 9 years; programme runs to 2028; team of 5)

### Detailed prompt

```text
Act as my HR analyst for one headcount request. Use Draup for Talent for every fact.

INPUTS (edit these)
- Requested role: [as the manager wrote it, e.g. Powertrain Design Engineer]
- Location: [city of the vacancy, e.g. Detroit]
- Request type: [backfill of a leaver, or new headcount]
- Alternative roles (optional): [up to 2 the work could shift to, e.g. Electric Vehicle Engineer, Vehicle Integration Engineer]
- Alternative site (optional): [one lower-cost site where we have a team, e.g. Pune]
- Context (optional): [e.g. "programme runs to 2028"]

STEPS
1. Resolve the role, alternatives and places; a manager's title may not be a Draup role: use the nearest and say so.
2. Pull Draup's role record for the requested role: automation label and peer roles. No alternatives given: pick up to 2 same-level peers where the work is heading, one line on why.
3. One lookup each, all roles together, in the location: talent pool (95% range, projected growth per year); hiring difficulty with the two drivers that push it up most, in plain words (e.g. strong competition from other employers, fast demand growth); median base pay.
4. Thin-role check: if the requested role's pool is under 200 (editable default), has no growth figure, or its pay rests on under 30 salaries, add Draup's closest broader role (e.g. Automotive Engineer) as a reference row (the requested role is a narrow slice of it).
5. Demand trend, requested role and first alternative: monthly postings in the location, last 24 full months; latest 12 vs previous 12 (%). Under 30 postings in either window = "thin".
6. Contract signal: the requested role's postings by work type, last 12 months: "at least X% explicitly contract or temporary" = contract plus temporary ÷ ALL postings including untyped (a floor); also show the share of typed postings and the untyped count.
7. Alternative site (if given): difficulty and median base pay for the requested role; pay gap as % of the location's median.
8. Recommend, first match wins (editable defaults):
   a. Requested role's postings fell over 20% while an alternative's rose or held → Reshape to that alternative.
   b. Requested role Very High (7+) or pool under 200, and the site is 2+ points easier with usable pay 30%+ lower → Move to the site.
   c. At least 30% explicitly contract or temporary (the floor over all postings) and Context says the need is time-limited → Borrow (contract). If only the typed share passes 30%, say "contract common, unconfirmed" and go to the next rule.
   d. New headcount, trend thin or down over 10% → Hold: ask for the work volume.
   e. Otherwise → Backfill as is, with the expected pay and difficulty.
   Missing, thin or placeholder measures can't trigger a rule: say so. If b fails only on site pay, add "Move worth checking: pay unverified".

OUTPUT
- Bottom line: 2 sentences: the recommendation and the number that decides it.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Options": Option | Talent pool (growth/yr, projected) | Difficulty (0–10, band) | Median base pay (USD) | Postings trend (12 vs 12). Rows: requested role, alternatives, site, reference role.
- "Questions for the manager": 3 questions the data raises.
- Gaps: the leaver's real scope, internal candidates, time-to-fill, offer declines.
- Detail: monthly postings; work-type counts; pay ranges.

RULES
- Difficulty scores within 0.3 points are equal.
- "Reshape" is about the work, never the leaver; never name individuals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base in local currency with USD at Draup's rate, 10th–90th percentile, confidence and salary count (under 30 = indicative; Low confidence or 10th = 90th = placeholder, never ranked). Base pay only: not bonus, equity or total compensation.
- Job postings: leave out job boards and aggregators.
- Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For a [Request type] [Requested role] request in [Location], compare it with [Alternative roles] and [Alternative site] on postings trend, difficulty, talent pool and base pay, and recommend Backfill, Reshape, Move, Borrow or Hold.
```

### Follow-ups

- Write the three manager questions as a short email I can send before our approval meeting.
- Run the same check for the second open request in this team and tell me if the answers conflict.
- If we reshape to the alternative role, which skills does the current team already have? Use "Reskilling path between two roles".
- Show the pay and difficulty for the alternative site at 8-12 years of experience only.
- Turn this into a one-slide approval note for the division head.

### Tips

- Niche titles often come back with small pools and thin pay; the broader reference role usually gives a steadier read on cost.
- A rising postings trend for both the old and the new role often means the market is short of both, so backfilling now can be cheaper than waiting.
- Contract share in postings is a market signal, not a policy: check your own contractor rules before choosing Borrow.
- Run it before the req is opened; once a candidate is in process, the conversation shifts to offer range.

## External bench for a succession plan

- **id:** `planning-succession-external-bench`
- **What you get:** A succession-cover verdict (Build internally, Build with an external pipeline, Plan an external search, or Critical on both sides) for up to 3 key positions, setting your internal bench against the outside market's experienced pool, hiring difficulty, settledness, leader pay and the employers recruiting that layer now.
- **Use it when:** At the annual talent review or succession calibration, or when a key leader resigns and you need to know whether the outside market could cover the gap. Use "Critical-role risk register" for the wider risk across engineer-level roles, and "Market map for a leadership search" once you have decided to run an external search and need the employer-by-employer map.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Key positions (e.g. Embedded Software Manager, Powertrain Engineering Manager); Title words on profiles (optional) (e.g. embedded software manager, director embedded software, head of embedded software); Feeder role (optional) (e.g. Embedded Software Engineer); Place (e.g. Detroit); Minimum experience (optional) (e.g. 12 years); Internal bench (optional) (e.g. Embedded Software Manager: 0 now, 2 in 1–2 years); Context (optional) (e.g. incumbent retires in 2028)

### Detailed prompt

```text
Act as my succession-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Key positions: [up to 3, e.g. Embedded Software Manager, Powertrain Engineering Manager]
- Title words on profiles (optional): [per position, e.g. "embedded software manager, director embedded software, head of embedded software"]
- Feeder role (optional): [where successors usually come from, e.g. Embedded Software Engineer]
- Place: [city or country where the successor must sit, e.g. Detroit]
- Minimum experience (optional): [total years; default 12]
- Internal bench (optional): [per position, ready now and in 1–2 years, e.g. "Embedded Software Manager: 0 now, 2 in 1–2 years"]
- Context (optional): [e.g. "retiring 2028"]

STEPS
1. Resolve each position to Draup's closest role (search the title's core words), the feeder role and the place; say which names were used.
2. One lookup, all positions: talent pool in the place, all experience (95% range, projected growth per year); then again with the minimum-experience band (your minimum up to Draup's top band of 20+ years): the experienced pool.
3. One lookup: hiring difficulty with top two drivers.
4. One lookup, positions and feeder role together: median base pay. A leader median at or below the feeder role's median is a placeholder: say so.
5. How settled: years at current employer for profiles with the title words (none given: the position's name plus "director" and "head of" with its core words), place and minimum experience: median; counts under 2, 2–5, 6–8 and over 8 years.
6. Who is recruiting this layer: top 15 employers posting the role in the place, last 12 months; drop job boards and "confidential" posters, merge duplicates, mark staffing and engineering-services firms, flag out-of-place names "check postings"; keep 5 in-house.
7. Verdict per position, first match wins (editable defaults):
   a. Ready now 1+ and ready in 1–2 years 1+ → Build internally; the market is the fallback.
   b. Ready now 0, and experienced pool under 50 or difficulty Very High (7+) → Critical on both sides: start development now and keep an external watch.
   c. Ready now 0, ready in 1–2 years 0 and experienced pool 50+ → Plan an external search; name step 6's in-house employers.
   d. Otherwise → Build with an external pipeline.
   No bench given: rate the market only (experienced pool 200+ Deep, 50–199 Workable, under 50 Thin). A missing measure can't trigger a rule: write "not checked".

OUTPUT
- Bottom line: 2 sentences: positions covered and the biggest exposure.
- Recommended next step: one action (who, what, by when) and its number.
- "Succession cover": Position | Internal bench | Experienced pool (95% range) | Difficulty (0–10, band) | Verdict.
- "Outside market": Position | Median base pay (USD, salaries) | Median years at employer | Top 3 in-house employers recruiting.
- Gaps: no readiness, performance, mobility or intent-to-move data; profiles are a sample.
- Detail: all-experience pools with growth; tenure counts; staffing and services firms posting.

RULES
- Experienced pools are modelled and profile counts are a sample: never divide one by the other.
- Counts, not percentages, on fewer than 30 profiles or postings; say the sample is thin.
- Difficulty scores within 0.3 points are a tie, even across a band line: say "no meaningful difference" rather than ranking the positions.
- Difficulty scores within 0.3 points are a tie, even across a band line: say "no meaningful difference" rather than ranking the positions.
- No names and no single-profile titles that could identify someone.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Pay is annual base in local currency with USD at Draup's rate, 10th–90th percentile, confidence and salary count (under 30 = indicative; Low confidence or 10th = 90th = placeholder, never ranked). Base pay only: not bonus, equity or total compensation.
- People data is aggregate only; never infer ethnicity, nationality, age or other protected traits.
- Job postings cover about the last 12 months; leave out job boards and aggregators and flag staffing firms.
- Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Key positions] (up to 3) in [Place], size the experienced outside pool ([Minimum experience], default 12+ years), difficulty, leader pay, tenure and who is recruiting that layer, then set it against my [Internal bench] for a succession-cover verdict.
```

### Follow-ups

- For the position rated Critical, list the development moves that would make one internal candidate ready in 18 months, using "Skills by level for one role".
- Repeat the outside-market check in our second site and tell me where an external successor is easier to find.
- Which of the in-house employers recruiting this layer are also where our engineers go? Use "Who we lose to and hire from".
- Turn the succession cover table into one slide for the talent review.

### Tips

- Leader pay often rests on a handful of salaries; treat it as a direction and check your own grade data before quoting it.
- A long median time at the current employer usually means a settled market: plan longer external searches and earlier internal development.
- Run it a few months before the talent review so verdicts can shape development plans, not just record them.
- Use the same title words each year so the tenure counts stay comparable.

## Peer location mix for one function

- **id:** `planning-peer-location-mix`
- **What you get:** For you and up to two peers, what share of one function's people sits in each lower-cost country you test, how that share moved over 24 months, where each company hired the function last year, and your gap to the peer median.
- **Use it when:** You set the location mix in a multi-year workforce plan (for example how much of technology should sit in India or Poland by 2029) and leadership asks what comparable companies do. Use "Where a company's people are, by country" for every function at one company, "Is a company moving work offshore?" to test one peer's offshoring with news and postings, and "How fast are peers growing this function?" for how fast a function grows rather than where it sits.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Our company website (e.g. woodgrovebank.com — skip if you ran the start-here prompt); Peers (e.g. proseware-bank.com, fabrikampay.com); Function (e.g. technology (software development and technology management)); Countries to test (e.g. India, Poland); Our target (optional) (e.g. 60% of technology in India and Poland by 2029); Context (optional) (e.g. our HR system shows 38% of technology staff in India today)

### Detailed prompt

```text
Act as my workforce-location benchmarker. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company website: [e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites, e.g. proseware-bank.com, fabrikampay.com]
- Function: [plain words, e.g. technology]
- Countries to test: [1–2 lower-cost or offshore countries, e.g. India, Poland]
- Our target (optional): [e.g. "60% of technology in India by 2029"]
- Context (optional): [e.g. "38% of our technology staff are in India"]

STEPS (first pass: 3 companies × 1 country or 2 × 2, about 13 lookups; then offer the rest)
1. Find each company by website; if the match is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent; if ours isn't in Draup, compare the peers with my target.
2. Map the function to 1–3 exact job-family names: list the families Draup tracks at the first peer and search family names for the function's words (e.g. technology → Software Developers, Software & Technology Management). Use the same set everywhere; say which.
3. Per company: people Draup tracks in the function worldwide, monthly, over the 24 months ending about 3 months ago (one lookup); then the same per tested country (one lookup each). Share = country ÷ worldwide, same month, at start and end; change in points.
4. Per company: the function's hires by metro in the latest 12 months, all metros up to 100 (one lookup; if more exist, say so). Group metros by country (the last part of each name); hires share = the country's hires ÷ all hires returned.
5. Breaks: if a worldwide or country series of 100+ people moves 5% or more and by 20+ people in one month (editable defaults), treat it as a likely transfer, acquisition or re-tagging: name the month and measure that company from the month after, saying so.
6. Direction per company and country (first match wins; editable defaults): "Thin data" under 100 tracked in the function worldwide or under 30 in the country at the end, or under 30 listed hires; "Shifting there" share up 1+ point, or hires share 5+ points above the end share; "Shifting away" share down 1+ point, or hires share 5+ points below it; else "Steady".
7. Peer median end share per country (2 peers = their average; say so; include Thin peers but mark the median "rests on thin data"). Our gap = ours − median, in points; within 3 points = "in line" (editable default). Say whether my target sits inside, above or below the peers' range.

OUTPUT
- Bottom line: 2 sentences: where peers hold this function, which way they move, and where we or our target sit.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Location mix": Company | Function tracked, end | Country share, start → end | Hires share, latest 12 months | Direction. Ours first.
- "Against peers": Country | Peer median share | Ours (or target) | Gap (points) | Read.
- Gaps: shares are of people Draup tracks in these families (from profiles), not headcount; no contractors or vendor staff. Check your HR system's split.
- Detail: monthly series; metros by country; families used; break months.

RULES
- Shares use the company's tracked function in the same month as the base; never reported headcount, and never countries added up to make that base. A target that spans several countries is compared with the same countries' shares added together, labelled "combined". Compare companies on shares, not raw counts.
- If a company's function looks small for its size, say so and offer its largest subsidiaries.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, country and job family to Draup's exact name and say which was used. Check each came back: a missing row means Draup didn't recognise the name or has no data there, not zero. Retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "hires, Sep 2025–Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Where you check coverage (people tracked at the whole company ÷ reported headcount), warn under 30%. No percentages on under 30 moves; no months after the window end.
- Aggregate counts only; never output individuals' names or profiles.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Our company website] and [Peers], show what share of the [Function] workforce sits in [Countries to test] now vs 24 months ago, where each hired it last year, and our gap to the peer median.
```

### Follow-ups

- Run the same comparison for [second country] and add our third peer.
- For each peer, show the 3 metros in [country] where the function hired most in the latest 12 months, with exits and net.
- Turn the peer range into a 2029 location-mix target for us, with a year-by-year path from today's share.
- Check the last 365 days of news for centre openings or job cuts at [peer] that explain its shift.
- Run "Which cities can absorb our hiring?" for the country where our gap to peers is largest.

### Tips

- Pick job families from the peer's own list rather than by name search alone; a family name can exist in Draup but hold few people at a given company.
- A one-month jump in a country often reflects a unit transfer or re-tagging, so measuring from the month after usually gives a fairer trend.
- When a peer's hires share runs well ahead of its current share, it is often an early sign that work is moving, before the headcount split shows it.
- Set your target as a range around the peer median rather than one number; each peer's mix also reflects its own history and regulators.

## Which plan assumptions moved this quarter?

- **id:** `planning-assumption-drift`
- **What you get:** A quarterly drift check of the market assumptions behind your workforce plan: for up to 4 role-location lines, whether talent supply, its growth forecast, posting demand and base pay moved enough since your last sheet to reopen a plan line, with refreshed lines to paste next quarter.
- **Use it when:** Every quarter, when you re-forecast a multi-year workforce plan and need to know which market assumptions moved enough to reopen hire volumes, timing or budgets. Use "Market assumptions for our workforce model" for the annual first pull (including exit rates), "Track our critical pools quarter on quarter" for a deeper look at talent pools alone, and "Market pay movement since our last review" for pay ranges in the annual pay cycle.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Last assumptions (e.g. Machine Learning Engineer | Bengaluru | 6,900 (6,540–7,260) | 8.2%/yr | 2,400 | INR 2,600,000 | 30 Aug 2026); Plan lines that depend on them (optional) (e.g. Bengaluru ML: 60 hires in 2027, budget at median); Context (optional) (e.g. the re-forecast goes to finance on 15 December)

### Detailed prompt

```text
Act as my workforce-planning analyst running the quarterly re-forecast. Use Draup for Talent for every fact.

INPUTS (edit these)
- Last assumptions: [the sheet from "Market assumptions for our workforce model", or per line: Role | Location | talent size (95% range) | growth/yr (projected) | postings, 12 months | median base pay | run date, e.g. "Machine Learning Engineer | Bengaluru | 6,900 (6,540–7,260) | 8.2%/yr | 2,400 | INR 2,600,000 | 30 Aug 2026"]
- Plan lines that depend on them (optional): [e.g. "Bengaluru ML: 60 hires in 2027, budget at median"]
- Context (optional): [e.g. "the re-forecast goes to finance on 15 December"]

STEPS (first pass: 4 lines in up to 2 locations, about 10–14 lookups; then offer the rest)
1. Resolve each role and location to Draup's exact names; say which (a name pasted from last quarter's "Paste next quarter" block is already exact: just check it comes back). A line now resolving to a different name is "not comparable": today's figures, no drift call.
2. Per location, one lookup each for all its roles: talent size (95% range, projected growth, refresh dates) and base pay (median, 10th–90th percentile, confidence, salaries, date updated).
3. Per line, monthly postings in its location for the 24 latest complete months; re-sort by date, a missing month is zero. Latest 12 months vs the 12 before, in %.
4. One call per measure (first match wins; editable defaults):
   - Supply: "Not sized" ("< 50" or masked); "No refresh" (unchanged and refresh date no later than the run date); "Moved" (outside the old 95% range, or 10%+ change with no old range); else "Held".
   - Growth: "Missing" (no figure now or then); "Revised" (moved 1+ point or changed sign); else "Held".
   - Demand: "Unknown" (under 30 postings in either window); "Moved" (12-month postings 15%+ off the pasted figure, or the trend call changed: Rising up 10%+, Cooling down 10%+, Flat between); else "Held".
   - Pay: "Indicative" (Low confidence, 10th percentile equal to the median or the 90th, 10th percentile under a third of the median, or under 30 salaries); "Moved" (median changed 3%+); else "Held".
5. Per line: "Reopen" if any measure is Moved or Revised; "Watch" if any is Not sized, Missing, Unknown or Indicative; else "Keep". Name the measure behind each Reopen.
6. For each Reopen line with a plan line, say which figure it touches (volume, timing or budget) and by how much.

OUTPUT
- Bottom line: 2 sentences: how many lines to reopen, the biggest move and what it does to the plan.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Assumption drift": Line | Supply | Growth/yr (projected) | Demand | Pay | Call. Reopen first; each cell: old → new and the call.
- "What to change": one line per Reopen.
- "Paste next quarter": one line per role and location in the input format, dated today.
- Gaps: market figures only; attrition, acceptance and time-to-fill come from your systems.
- Detail: 24-month postings per line; refresh dates; pay ranges.

RULES
- A change inside last quarter's 95% range is noise, never a trend; an "Indicative" pay figure never triggers Reopen.
- A pasted experience-band pay median is compared only with the same band, never the all-experience median.
- Never average changes across lines into one drift figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. Check each came back: a missing row means Draup didn't recognise the name or has no data there, not zero. Retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th percentile range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Job postings: state both 12-month windows; call postings demand, not hires.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare my last workforce-plan assumptions [Last assumptions] (role, location, pool, growth, postings, median pay, date) with Draup today: which supply, growth, demand or pay figures moved enough to reopen a plan line?
```

### Follow-ups

- Rerun "Three-year talent gap for critical roles" for the Reopen lines with today's figures.
- For the lines whose demand moved, show which employers drove the change: top 10 posters in each window.
- Add hiring difficulty to each line and flag any that changed band since last quarter.
- Write a 150-word re-forecast note for finance listing what changed and why.

### Tips

- Keep the "Paste next quarter" block with your plan file; the check is only as good as the baseline you paste back in.
- Talent-size figures often move only when Draup refreshes them, so read the refresh date before treating "Held" as stability.
- Pay drift of a few percent often matters more for a multi-year budget than for this year's offers; carry it into the out-years too.
- Where a line keeps coming back "Watch", put your own data in the model for it and use Draup as a sense-check only.
