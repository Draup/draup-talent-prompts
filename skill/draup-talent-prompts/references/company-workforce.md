# Company workforce

The talent profile of any company: hiring, sites, function headcount, HR priorities and HR tech, plus acquisitions and restructuring, and client briefs for staffing and RPO firms.

## One-page company talent profile

- **id:** `company-talent-profile`
- **What you get:** A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.
- **Use it when:** Before a business review, a client meeting or a talent-competitor discussion, when you need the whole picture of one employer in two minutes. Use "What a company is hiring for now" when you only need its open roles, "Who we lose to and hire from" for talent-flow detail, and "Workforce moves at two peer companies" to set two employers side by side.
- **Best for:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Company (e.g. relebio.com); Why I'm looking (e.g. a business unit I support benchmarks against them); Location (optional) (e.g. Switzerland); Context (optional) (e.g. we compete with them for clinical data talent)

### Detailed prompt

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. relebio.com]
- Why I'm looking: [e.g. "a business unit I support benchmarks against them"]
- Location (optional): [country or metro, e.g. Switzerland; default: global]
- Context (optional): [e.g. "we compete with them for clinical data talent"]

STEPS
1. Find the company by website. If the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Location set? Filter steps 4, 6 and 8 to it; the rest stays company-wide.
3. Profile: reported headcount, HQ, industry and Draup's Talent Opportunity Index (0-10).
4. Hiring: postings and metro areas, last 12 months; then postings by business function (top 6) with monthly counts. Direction = last 3 complete months vs the first 3 complete months (±15% = rising or falling; editable default).
5. Workforce: month-by-month talent flow for the latest window (12 months ending about 3 months ago): hires, exits, net change and people Draup tracks at the start (first month less its net change) and end. Coverage = people tracked at the end ÷ reported headcount.
6. Where it adds people: talent flow by metro, same window, top 6 by hires, with exits and net.
7. HR agenda: pull up to 8 Human Resources priorities, re-sort by date (earnings-call items come first; date a fiscal quarter by its last calendar month) and keep the newest 3, with source and date.
8. Employer brand: employer-brand score, review count, and the strongest and weakest sub-pillar, skipping thin sub-pillars.

OUTPUT
- Bottom line: 2 sentences: growing, steady or shrinking; hiring for what, where; what it means for my reason for looking.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "At a glance": Measure | Value | Window or basis. Rows: reported headcount; people Draup tracks (coverage %); postings and metros (12 months); hires / exits / net (flow window); Talent Opportunity Index; employer-brand score (reviews).
- "Where the hiring is": Function | Postings (12 months) | Direction. Top 6, then one line giving their share of all postings (many postings carry no function).
- "Where it adds people": one line, top 6 metros as hires / exits / net.
- "HR agenda": up to 3 bullets: priority, source, date.
- Gaps: no pay, internal transfers or unposted roles; what to check internally.
- Detail: monthly hires and exits.

RULES
- Growing = net change above +2% of people tracked at the start; shrinking = below -2%; otherwise steady (editable defaults).
- Under 50 postings in 12 months for a function is "light hiring", not a trend (editable default).
- If postings and talent flow point different ways, say so in the Bottom line; postings are the more recent signal.
- Coverage under 30%: name subsidiaries that may hold the rest; offer to run the largest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks; use the pair only for coverage. Company job postings carry no pay; they cover about the last 12 months and the first and last months are partial.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window and never report months after it. If the last one or two months show hires under half the window's monthly average, they are still filling in: mark them incomplete and keep them out of the growing, steady or shrinking call. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0-10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
One-page Draup talent profile of [Company] (optionally in [Location]): reported vs tracked headcount, postings by function (12 months), hires, exits and top metros (latest flow window), 3 HR priorities, employer-brand score with reviews, one action for [Why I'm looking].
```

### Follow-ups

- Now run "What a company is hiring for now" for [Company], narrowed to the function with the most postings.
- Run "Workforce moves at two peer companies" for [Company] and [Rival company] so I can brief on both at once.
- Which metros did [Company] lose the most people in over the same window, and to which companies?
- Turn this profile into a five-bullet briefing for my business-unit leader. Check your Draup licence before publishing Draup data externally.

### Tips

- Use the company website rather than its name; it is the surest way to land on the parent company rather than a brand or subsidiary.
- Groups that run units as separate companies often show low coverage: the people usually sit in subsidiaries, so run the largest one before drawing conclusions.
- Read hiring and talent flow together: postings show intent over the last 12 months, while flow shows moves that actually happened up to about 3 months ago.
- Direction compares the first and last 3 complete months of the 12-month window, so a holiday dip or a seasonal hiring burst at either end can make it read "rising" or "falling" for seasonal reasons; glance at the monthly counts before quoting it.

## Workforce moves at two peer companies

- **id:** `company-peer-moves`
- **What you get:** A side-by-side brief on two (optionally three) peer companies: net talent flow and data coverage, which functions' postings are rising or falling, the newest HR priority and reported cuts or openings, a verdict for each and what it means for you.
- **Use it when:** A leader asks what two peers are doing with their workforces, before a people-strategy review or a briefing on a sector's moves. Use "One-page company talent profile" for one company in more depth, "Quarterly talent report on rivals" for a recurring quarter-close report that includes moves between each rival and you, and "Hiring and attrition rates vs rivals" for a rates-only benchmark.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Companies (e.g. proseware-bank.com, fabrikambank.com); Why I'm looking (e.g. briefing HR leadership on peers); News window (optional) (e.g. 90 days); Context (optional) (e.g. we compete with both in Pune)

### Detailed prompt

```text
Act as my HR business-partnering analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [2 websites, e.g. proseware-bank.com, fabrikambank.com]
- Why I'm looking: [e.g. "briefing HR leadership on peers"]
- News window (optional): [default 90 days]
- Context (optional): [e.g. "we compete with both in Pune"]

STEPS (first pass: 2 companies, about 13 lookups; then offer the third)
1. Find each company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. For each: reported headcount and monthly talent flow for the latest window: hires, exits, net change, people Draup tracks at the start and end. Net % = net change ÷ tracked at the start. Coverage = tracked at the end ÷ reported headcount.
3. For each: postings by business function, last 12 months (top 6), with monthly counts. Direction = last 3 complete months vs the first 3: Rising at +15% or more, Falling at -15% or less, else Flat. Under 50 postings = "light hiring", no direction.
4. For each: up to 8 Human Resources priorities; re-sort by date (earnings-call items are listed first); keep the newest, with source and date.
5. News in my window, company as actor: one cuts search per company, one openings search for both. Empty? Retry without the company filter, keeping stories naming it. Count a repeated story once; drop stories about another company and openings that add no jobs (customer hubs, office moves).
6. Verdict per company (first match wins; material cuts = a reported number of 1%+ of headcount, or naming a top-6 function):
   - "Cutting": material cuts in the window and more than half of the top 6 functions Falling.
   - "Growing but slowing": net % above +2% and half or more of the top 6 Falling.
   - "Growing": net % above +2%; under 30% coverage, more than half of the top 6 Rising or openings reported, with no material cuts.
   - "Shrinking": net % below -2%.
   - "Steady": everything else.
   Under 30% coverage, skip net % tests. Add "with cuts" for any other reported cut.

OUTPUT
- Bottom line: 2 sentences: each company's verdict and the one difference that matters for me.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Side by side": Measure | one column per company. Rows: verdict; people tracked (coverage %); hires / exits / net (flow window); net %; top 3 functions with direction; newest HR priority (source, date); cuts reported (date, as reported).
- "What it means for us": 3 bullets, each tied to one number.
- Gaps: flow lags recent cuts; check your own exit data.
- Detail: function and flow tables; news kept and dropped.

RULES
- All thresholds above are editable defaults.
- If postings and flow disagree, say so in the verdict; postings are more recent.
- Compare percentages and directions, not raw counts, and only functions in both top 6 lists.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and function to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks; use the pair only for coverage.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window and never report months after it. If the last one or two months show hires under half the window's monthly average, they are still filling in: mark them incomplete and keep them out of the growing, steady or shrinking call. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Company postings cover about 12 months; edge months are partial; no pay.
- News: state the window; job-cut numbers are "as reported".
- Priority quarters follow the fiscal calendar; date a quarter by its last month.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare workforce moves at [Companies]: hires, exits and net (latest flow window) with coverage, postings direction by top function (12 months), newest HR priority, cuts or openings in the news, a verdict each, one action, for [Why I'm looking].
```

### Follow-ups

- Add [Third company] to the side-by-side and re-check which functions all three are cutting.
- For the function both companies are cutting, which metros are they posting less in? Compare the last 3 complete months with the first 3.
- Run "Who we lose to and hire from" for our company, limited to these two peers.
- Turn this into a five-bullet briefing for our HR leadership team. Check your Draup licence before publishing Draup data externally.

### Tips

- Read the verdict and the flow numbers together: a company can still show net growth in talent flow months after it has announced cuts, because flow lags about 3 months.
- Coverage often differs a lot between peers; directions and percentages travel better than raw counts.
- A function that both peers are cutting is often your best near-term source of experienced candidates.
- Frontline-heavy employers (retail, hospitality, care) are thinly covered in talent flow, so their verdict leans on postings and news; announced openings are often the clearest signal.

## What a company is hiring for now

- **id:** `company-hiring-now`
- **What you get:** The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.
- **Use it when:** A company's job ads are suddenly everywhere, before targeting its people, or to understand a client's or rival's open roles. Use "Spot a hiring freeze or spike" to judge whether its hiring is speeding up or stopping, and "Decode a company's job ads" to read the ads for one role in depth.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Company (e.g. fabrikamgoods.com); Country (optional) (e.g. India); Function (optional) (e.g. IT); Context (optional) (e.g. they opened a tech hub near our office)

### Detailed prompt

```text
Act as my recruiting-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikamgoods.com]
- Country (optional): [e.g. India; default: all countries]
- Function (optional): [e.g. IT, Sales & Marketing, Supply Chain; default: all]
- Context (optional): [e.g. "they opened a tech hub near our office"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name from then on.
2. Pull job postings and metro areas for the last 12 months, globally and, if I gave one, in my country; apply my country to every later step.
3. Pull postings by business function (top 8) and by work area (top 8), each with monthly counts. Compare the last 3 complete months with the monthly average, leaving the partial first and last months out.
4. Pull the top 25 job titles, narrowed to my function if given. Clean them: merge seniority and grade variants (senior, lead, I, II, 1, 2) and store- or shift-level variants into one role; drop junk titles (department lists, locations, "job description summary"). Label each role "frontline or hourly" or "professional".
5. Give each role a pattern from its monthly counts: "burst" if more than half its postings fall in one month (bulk or seasonal requisitions), "rising" if the last 3 complete months run 20% or more above its monthly average, otherwise "steady" (editable defaults).
6. Pull the company's sites for my function (none given: the top function from step 3 that Draup's site list covers, since the all-functions list repeats metros and misses big ones): one row per metro, ranked by postings in the last 12 months, with the site tag (HQ, capability centre, new site) and Draup-tracked site workforce.
7. Pull the top 12 skills in the company's postings, narrowed to my function if given.

OUTPUT
- Bottom line: 2 sentences: what they are hiring for right now and where, and what it means for my recruiting (competition for the same people, or a window while they slow down).
- Recommended next step: one action with an owner and a date, and the number behind it.
- "What they're hiring for": Role | Type | Postings (12 months) | Last 3 months vs average | Pattern. Top 10, professional roles first unless I asked for frontline roles.
- "Where": Metro | Postings (12 months) | Site tag | Tracked site workforce. Top 8.
- "Skills they ask for": one line, top 10 skills with posting counts.
- Gaps: postings show intent, not hires; unposted roles are invisible; one opening can be posted many times.
- Detail: function and work-area tables; country totals; the exact windows.

RULES
- A role needs at least 20 postings in 12 months to get a pattern label (editable default); smaller roles go in Detail.
- If more than half of the top titles are frontline or hourly, say so in the Bottom line and pull the top 15 titles in the largest professional function to show separately.
- Site workforce is Draup-tracked and often undercounts the HQ; use it to label sites, never as headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 3 complete months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates; the first and last months are partial. Merge duplicate titles before ranking. Company job postings carry no pay.
- Site figures are Draup-tracked site workforce, not official headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
What is [Company] hiring for now (optional [Country], [Function])? Top 10 merged roles with 12-month and last-3-month postings and a pattern (burst, rising, steady), top 8 hiring metros with site tags, top skills, one recruiting action.
```

### Follow-ups

- Show the top 10 roles for [Country] only and tell me which ones differ from the global list.
- For the top professional role, run "Decode a company's job ads" so I can see how they describe it.
- Which of these roles are also being hired by [Rival company], and who posts more?
- Draft a 120-word outreach message to people in the top role at [Company], using the skills their ads stress. Check your Draup licence before publishing Draup data externally.

### Tips

- Retailers, hospitals and logistics firms post frontline roles in seasonal waves; the burst label stops one busy month from looking like a trend.
- Add a function to cut through frontline volume: corporate and technology roles are often a small share of a large employer's postings.
- Titles come back as Draup's cleaned lowercase versions; merging grades (I, II, senior) usually reveals that a few core roles drive most of the demand.

## Spot a hiring freeze or spike

- **id:** `company-freeze-or-spike`
- **What you get:** A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.
- **Use it when:** You hear a company has paused hiring or is on a hiring spree, or before planning a campaign around a rival's slowdown. Use "What a company is hiring for now" for the roles and places behind its hiring, "What's behind a rival's hiring surge" for one surge, "Is a rival growing or shrinking?" for a 24-month hires-and-exits view, and "What a peer's restructuring really cuts" when cuts have already been announced.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Company (e.g. adatum.com); Function (optional) (e.g. ER&D (engineering and R&D)); Country (optional) (e.g. United States of America); News window (optional) (e.g. 12 months); Context (optional) (e.g. we want to know whether to keep sourcing from them this quarter)

### Detailed prompt

```text
Act as my workforce-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. adatum.com]
- Function (optional): [e.g. ER&D (engineering and R&D); default: all]
- Country (optional): [e.g. United States of America; default: all]
- News window (optional): [default 12 months]
- Context (optional): [e.g. "offers put on hold"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Monthly postings, last 12 months, my filters, with the complete months' average and standard deviation. Flag spikes (above average + 1 SD; strong above + 2 SD) and dips (below average - 1 SD). Skip the partial first and last months.
3. Year on year: postings in the last 12 complete months vs the 12 before (two explicit date windows).
4. By function: postings by business function (top 6, country filter only), monthly; flag any whose last 3 complete months moved 25%+ vs the 3 before.
5. Hires and exits: monthly talent flow, 24 months ending about 3 months ago (my country if given; flow covers all functions, so say so). Compare the latest 6 months with the same 6 a year earlier (hires, exits, net); note tracked people at both ends.
6. News in my window, company as actor: layoffs, freezes, restructuring (empty? retry without the company filter, keeping stories that name it). Count a repeated story once, at its earliest date; drop roundups and opinion pieces; keep date and job numbers as reported.
7. Verdict (editable defaults; first match wins; add "with cuts" if there is layoff news in the last 6 months and it isn't the verdict):
   - Freeze: last 3 months of postings 25%+ below the 12-month average and hires down year on year, or a reported freeze.
   - Spike: a strong spike month, or the last 3 months 25%+ above average with hires up year on year.
   - Cutting while hiring: material layoff news (with job numbers, or naming my function or country) in the last 6 months while postings hold within 25% of average.
   - Recovering: postings up year on year and net change turned positive after a negative year.
   - Steady: none of the above.

OUTPUT
- Bottom line: 2 sentences: the verdict and what it means for us (a window, harder competition or a wait).
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Signal check": Signal | Reading | Evidence and window. Rows: monthly postings, year-on-year postings, functions moving, hires and exits vs a year ago, news.
- "Functions on the move": Function | Last 3 months | Previous 3 | Change %. Moves of 25%+ only.
- Gaps: postings are intent, not headcount; flow lags.
- Detail: monthly postings with flags; 24-month flow; deduplicated news.

RULES
- Under 30 hires a month is too thin for a year-on-year call: write "thin data". Under 20 postings a month on average, call any spike or dip "small base".
- If postings and flow disagree, name the conflict in the verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Company job postings carry no pay.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- News: state the window (12 months unless I change it); drop duplicates, re-dated and mis-tagged items; job-cut numbers are "as reported"; flag conflicts.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Company] freezing or spiking its hiring (optional [Function], [Country])? Monthly postings with spikes and dips, year-on-year postings, functions moving, hires and exits vs a year ago, 12 months of layoff news, one verdict and one action.
```

### Follow-ups

- Which job titles fell the most in the function with the biggest drop? Compare the last 3 months with the same months last year.
- Where are the people who left in the last 6 months going? Top 10 destinations, own subsidiaries removed.
- Run the same check for [Rival 1] and [Rival 2] and rank the three by hiring momentum.
- Turn the verdict into a 100-word note for our recruiting team with the one action to take this month.

### Tips

- A company can announce layoffs and still post steadily: cuts often hit one unit while another keeps hiring, which is why "cutting while hiring" is a separate verdict.
- Add a function or country when the company is large; a freeze in one division is easily hidden in the company-wide total.
- Postings react within weeks, while talent flow lags about 3 months: a fresh freeze shows up in postings first.

## How a company's job mix is shifting

- **id:** `company-job-mix`
- **What you get:** Which job families at a company gained or lost share of its workforce over 24 months, measured against the company's own growth, with a check against what its postings say now, so you can see (for example) operations shrinking while technology and data grow.
- **Use it when:** A leader asks how AI or a strategy shift is changing a company's workforce, or before planning your own shift in job mix. Use "How fast are peers growing this function?" to compare one job family across several companies, "What's on a company's HR agenda" for what the company says it is doing, and "Map our shift to future roles" to plan your own reskill-or-hire moves.
- **Best for:** Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership, L&D & Skills
- **Time:** 4–6 min
- **Inputs:** Company (e.g. fabrikambank.com); Job families to include (optional) (e.g. AI and data, operations); Why I'm looking (e.g. leadership wants to know how AI is changing a peer's workforce); Context (optional) (e.g. we are planning our own operations-to-technology shift)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikambank.com]
- Job families to include (optional): [e.g. "AI and data", "operations"; default: 8 from Draup's list]
- Why I'm looking: [e.g. "how AI is changing a peer"]
- Context (optional): [e.g. "planning our own operations-to-technology shift"]

STEPS (about 12 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Company-wide: reported headcount, and change in people Draup tracks over the 24 months ending about 3 months ago (start, end, % change). Coverage = tracked at the end ÷ reported headcount. If people tracked fall or rise 10%+ in a single month, treat it as a likely spin-off, divestiture or acquisition: name the month, check where that month's leavers went (a one-way flow of hundreds), and measure the company and every family from the month after, saying so.
3. Job families: the first 10 families Draup lists for the company (listed by job moves in the latest year, not by size, so check each family's tracked count before calling it large), plus any I named, matched to Draup's family names; for a named theme (e.g. technology), search Draup's family names and keep the matches the company actually has. Keep up to 8.
4. Per family, same window: tracked at start and end, change and % change.
5. Mix shift = family % change minus company % change, in points. Label (first match wins; editable defaults):
   - "Small base": under 100 tracked at start; no other label.
   - "Growing share": 5 points or more above the company.
   - "Losing share": 5 points or more below the company.
   - "In line": everything else.
   Add "shrinking" if its own change is negative.
6. Postings by work area, last 12 months (top 10), monthly. Direction = last 3 vs first 3 complete months: Rising at +15% or more, Falling at -15% or less, else Flat (editable defaults).
7. Match each family to its closest work area (e.g. software developers ↔ application development) and say if postings confirm the shift: "confirmed" (growing share with Rising or Flat postings, or losing share with Falling), "slowing" (growing share, Falling postings), "reversing" (losing share, Rising postings) or "no posting match".

OUTPUT
- Bottom line: 2 sentences: families gaining and losing share, and what it means for my reason.
- Recommended next step: one action, owner, date, and the number behind it.
- "Job mix shift": Job family | Tracked start → end | Change % | vs company (points) | Label. Up to 8, sorted by points.
- "Postings check": one line per family: work area, postings (12 months), direction, verdict.
- Gaps: families come from profiles, not the company's job architecture; postings are intent, not hires. Check your HRIS for your own mix.
- Detail: company figures and coverage; families not shown; monthly work-area counts.

RULES
- Compare each family with the company's % change, not raw counts.
- Shares use tracked people for both numbers, same month; never reported headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and job family to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Label headcount as reported or people Draup tracks; use the pair only for coverage.
- Company postings cover about the last 12 months (first and last months partial) and carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
How is [Company]'s job mix shifting? For 8 main job families: tracked people 24 months ago vs now, change vs company growth, a gaining or losing label, and whether postings by work area (12 months) confirm it, for [Why I'm looking].
```

### Follow-ups

- Run the same view for [Peer company] and show which families move the same way at both.
- For the family losing the most share, where did its leavers go? Top 10 destinations, own subsidiaries removed.
- Which job titles is [Company] posting for the family gaining the most share? Top 10, last 12 months.
- Turn this into a one-slide summary on how the company's workforce is changing. Check your Draup licence before publishing Draup data externally.

### Tips

- A family can grow in headcount and still lose share if the whole company grows faster; the points column shows the real shift.
- "Slowing" is worth a closer look: the family grew over two years but the company is now posting less for that kind of work.
- Name the families you care about (for example AI and data, or operations); Draup's default family list is ranked by job moves, not size, and can hide a small but fast-growing one.

## Where a company's function team sits

- **id:** `company-function-footprint`
- **What you get:** How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.
- **Use it when:** Benchmarking how a peer organises one function across sites, or designing a shared-service or capability centre. Use "Map a company's sites and new locations" for all functions together, and "Compare HR teams across peers" to compare HR across several companies.
- **Best for:** HR Business Partner, Workforce Planner & People Analytics, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Company (e.g. lamnapharma.com); Function (e.g. Finance & Accounting); Context (optional) (e.g. we're designing a finance shared-service centre)

### Detailed prompt

```text
Act as my HR business-partnering analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. lamnapharma.com]
- Function: [one of IT, R&D, Sales & Marketing, Customer Support & Service, Finance & Accounting, Human Resources, Supply Chain, Procurement, Legal; e.g. Finance & Accounting]
- Context (optional): [e.g. "we're designing a finance shared-service centre"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use the function name exactly as listed above ("Human Resources", never "HR"); R&D may come back labelled ER&D.
2. The function's summary: Draup-tracked headcount, number of sites and globalization index (0-10; higher = more countries).
3. Pull the function's sites: top 10 metros by site workforce, with the workforce range, site tag (HQ, capability centre, new site), the function's postings in the last 12 months and the growth index (postings per tracked site employee), plus the high and low growth bands Draup returns.
4. Pull the work areas this function is hiring for (top 6, last 12 months) with monthly counts.
5. Pull outside vendors with active engagements in the function's main work areas from step 4: total count, and the top 5 by engagement count with delivery locations.
6. Work out (editable defaults):
   - Concentration: share of the function's headcount in the top 3 sites; if it tops 100%, the bases differ: say so and skip it.
   - Model (first match wins): "capability-centre led" if tagged capability-centre sites hold 30% or more of the top-10 workforce; "hub-based" if a non-HQ site is larger than the HQ; otherwise "HQ-centred". If the HQ has far more postings than tracked staff, call the label tentative.
   - Growing sites: growth index above Draup's high band, with at least 10 postings.
   - Quiet sites: more than 100 tracked people and no postings in 12 months.

OUTPUT
- Bottom line: 2 sentences: how this function is organised geographically and where it is adding roles, and what that means for my benchmark or plan.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Where the team sits": Metro | Site workforce (range) | Tag | Postings (12 months) | Status (growing, quiet, steady). Top 10.
- "Footprint": one line: headcount, sites, top-3 share, model, globalization index.
- "What they're hiring for": one line, top work areas with posting counts.
- "Outside help": one line: vendor count and top 3 names with delivery locations.
- Gaps: headcount is Draup's site-tracked estimate, not HR records; an untagged large site may still be a shared-service centre; Draup doesn't measure vendor headcount.
- Detail: full site, work-area and vendor tables.

RULES
- Sites with fewer than 25 tracked people drop out of the ranking (editable default).
- Never divide the function's headcount by the company's reported headcount; they are different bases.
- If the function returns no sites, try the closest function name once (e.g. R&D vs ER&D) and stop if it is still empty.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "tracked site workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount. Company job postings carry no pay.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Label every location figure city or country; if a source names only a country, say so.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where does [Company]'s [Function] team sit? Tracked headcount, sites and globalization index; top 10 sites with range, tag, postings and growth; top-3 concentration and operating model; work areas hiring; outside vendors; one action.
```

### Follow-ups

- Run the same view for [Peer company] and compare the two footprints in one table.
- Repeat this for Human Resources at [Company] and tell me whether HR and finance share the same hubs.
- For the growing sites, which roles are they posting? Top 10 titles per site.
- Write a one-page benchmark note on this function's operating model for our design workshop. Check your Draup licence before publishing Draup data externally.

### Tips

- Large untagged sites outside the HQ country are often shared-service hubs; check the site's postings and work areas before labelling it.
- Compare the function's postings with its site workforce: a small site with many postings is usually being built up.
- Function names must match Draup's list exactly; "Human Resources" works where "HR" does not.

## Map a company's sites and new locations

- **id:** `company-site-map`
- **What you get:** The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities.
- **Use it when:** Quarterly, or when a company's or rival's expansion makes the news. Use "Where a company's function team sits" for one function's sites with headcount, "Which cities a rival is growing in" for hires and exits by metro only, "Who I'd compete with in a city" when you start from a city rather than from companies, and "Is a company moving work offshore?" for a country-level shift.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Companies (e.g. proseware-industrial.com, adventure-works.com); Function (optional) (e.g. ER&D (engineering and R&D)); Region (optional) (e.g. India); Our cities (optional) (e.g. Bengaluru, Barcelona, Nashville); News window (optional) (e.g. 12 months)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [1–3 websites, e.g. proseware-industrial.com, adventure-works.com]
- Function (optional): [e.g. IT, ER&D, Finance & Accounting; default all]
- Region (optional): [country or region, e.g. India; default: worldwide]
- Our cities (optional): [e.g. Bengaluru, Barcelona — skip if you ran the start-here prompt]
- News window (optional): [default 12 months; up to 365 days]

STEPS (3 companies: about 10 lookups)
1. Find each company by website (parent if one is named); if it isn't the company I meant, retry by name, show both and ask me. With a region, narrow steps 2 and 4 to it; if a subsidiary (e.g. a technology arm) may hold the region's people, offer to run it.
2. Talent flow by metro, per company (all functions; say so): top 10 metros by hires with exits and net, the metro count, then up to 3 metros with a net loss of 10+ (none: say so).
3. Sites per company: up to 50 site rows for the Function (all if none), collapsed to one row per metro with tag (HQ, capability centre, new site), postings (12 months) and, without a Function, top 2 functions; never add up site workforce. The list ignores my region, so for up to 3 core metros missing from it, pull the company's postings in that metro directly.
4. News: one search for all companies over my window: openings, expansions, relocations, closures, with date, place, type and job numbers.
5. Statuses per company–metro (editable defaults; show all that apply):
   - Core hub: top 5 by hires with at least 100 hires (or 5% of the company's hires in my region, if lower), or tagged HQ.
   - Growing: net gain of 20+ moves and hires at least 1.3 times exits.
   - New or emerging: an opening announced in my window, or 25+ postings with no tracked site workforce and under 50 hires.
   - Shrinking: net loss of 20+ moves and exits at least 1.3 times hires, or a reported closure.
   - Stable: the rest.
6. Our cities: which companies are present in each, with status and net moves.

OUTPUT
- Bottom line: 2 sentences: where these companies build and pull back, and what it means for us.
- Recommended next step: action, owner, date, supporting data point.
- "Site map": Company · Metro | Status | Hires / exits (flow window) | Postings (12 months) | Tag or news. Top 10 (top 4 per company with 2–3), Growing and New first, our cities marked.
- "Against our cities" (if given): Our city | Companies present | Status each | Net moves (flow window).
- "Announced": up to 5 bullets: company, date, place, what.
- Gaps: sites are inferred and site workforce often undercounts; an announcement doesn't prove a site is open.
- Detail: all metros; news dropped, with reasons.

RULES
- Count only company-confirmed openings, expansions or relocations; government invitations, MoUs, training partnerships, client or CSR facilities and roadshow "hubs" are not sites.
- Hundreds of hires with almost no exits in a metro (or the reverse) usually mean an acquisition, transfer or layoff wave: flag it and keep it out of Growing and Shrinking.
- A company with fewer than 300 hires in the window (in my region, if given) has a partial site picture: say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once, else write "Not in Draup"; never drop an item silently.
- Window and unit on every number. Empty or odd step: say so, try one fallback; never fill gaps from memory or outside sources, never a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Moves within the company's own group don't count. No percentages under 30 moves.
- Site figures are Draup-tracked site workforce, not official headcount; never compare the two.
- News: state the window. The company must be the actor and the place in the text must match the tag; drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported"; flag conflicts.
- Keep to about 450 words (550 for 3 companies), 2 tables up front; top results first, then offer more.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Map the sites of [Companies] (1–3; optional [Function], [Region]): top metros by hires, exits and net, site tags and postings, openings announced in 12 months, each metro rated core, growing, new, shrinking or stable, set against [Our cities].
```

### Follow-ups

- For the growing metros, which functions and titles is each company hiring for? Top 5 per metro.
- Which companies is [Company] recruiting from in [City]? Top 10, own subsidiaries removed.
- Add [Company] and refresh the map, showing only Growing or New rows that changed since [Date].
- Turn the site map into a one-slide summary for our location-strategy review. Check your Draup licence before publishing Draup data externally.

### Tips

- Hires and exits by metro come from people's profiles, so they often reveal sites a company never announces, such as engineering pods inside a sales office.
- Pick a function when comparing rivals: all-function site lists mix branches and sales offices with technology hubs.
- A rival's growing site in one of your cities usually means rising offer pressure; add your cities to see overlaps at a glance.
- Large groups often run their technology or capability centres as separate companies; if a region looks thin, run that unit too.

## Is a company moving work offshore?

- **id:** `company-offshore-shift`
- **What you get:** Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you.
- **Use it when:** A bank, insurer or other peer is rumoured to be moving roles to India, Poland or Mexico, or before a location or retention review. Use "Map a company's sites and new locations" for the metro-level footprint of up to 3 companies against your cities, "Where a company's people are, by country" if you don't yet know which countries to test, and "Nearshore options for a high-cost home team" to choose where your own team should go.
- **Best for:** HR Business Partner, Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Company (e.g. fabrikambank.com); Home country (e.g. United Kingdom); Offshore countries (e.g. India, Poland); News window (optional) (e.g. 12 months); Context (optional) (e.g. our operations analysts keep getting offers from their India centres)

### Detailed prompt

```text
Act as my workforce-location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikambank.com]
- Home country: [e.g. United Kingdom]
- Offshore countries: [1-2, e.g. India, Poland]
- News window (optional): [default 12 months]
- Context (optional): [e.g. "their India centres keep hiring our analysts"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use full country names.
2. For each country: month-by-month talent flow filtered to that country, for the 24 months ending about 3 months ago: hires, exits and people Draup tracks. Split into the earlier 12 months (A) and the latest 12 months (B).
3. Each country's share of hires among my countries in A and in B (change in points), and its change in people tracked from the end of A to the end of B.
4. Postings: monthly postings for each country, last 12 months. Each country's share of postings among my countries in the first 3 complete months vs the last 3 complete months.
5. News in my window, company as actor: centre setups, openings and expansions in my offshore countries; job cuts, closures or relocations in my home country. Count a repeated story once; if a country filter returns nothing, retry once without it and keep stories naming the country.
6. Verdict (first match wins; editable defaults):
   - "Moving offshore": offshore share of hires up 5 points or more from A to B, and offshore share of postings up or home tracked people falling.
   - "Moving toward home": offshore share of hires down 5 points or more.
   - "Growing in both": tracked people up in every country, shares within 5 points.
   - "No clear shift": everything else.
   If the news points the other way, say so: announcements lead, flow lags about 3 months.

OUTPUT
- Bottom line: 2 sentences: the verdict with its biggest number, and what it means for us.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Country shift": Country | Hires A → B | Share of hires A → B | People tracked, end A → end B | Postings share, first 3 → last 3 months. One row per country.
- "Announcements": up to 4 dated bullets, as reported.
- Gaps: shares are among the countries I named only; flow can't be split by business function; Draup can't see work moved to vendors.
- Detail: monthly hires, exits and postings per country; news kept and dropped.

RULES
- Under 30 hires in either window for a country: write "thin data" and leave its share out of the verdict.
- Never add tracked people across countries or compare them with reported or announced headcount.
- Judge the shift on hires and postings together; a change in exits alone is not a move.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and country to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print both windows and never report months after them. No percentages on fewer than 30 moves.
- Company job postings cover about the last 12 months; the first and last months are partial; they carry no pay.
- News: state the window (12 months unless I change it). The company must be the actor and the place in the text must match the tag; drop duplicates, re-dated stories and mis-tagged items. Job numbers are "as reported"; if sources conflict, say so.
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Company] moving work from [Home country] to [Offshore countries]? Share of hires per country over two 12-month flow windows, people tracked, share of postings (first vs last 3 months), centre and job-cut news, a verdict and one action.
```

### Follow-ups

- Which metros in [Offshore country] gained the most hires for [Company] in the latest window? Top 8 with exits and net.
- Run the same check for [Peer company] and tell me whether both are moving the same way.
- Which job families grew fastest in [Offshore country] at [Company] over 24 months?
- Write a 120-word note for our location-strategy team on what this means for our own sites. Check your Draup licence before publishing Draup data externally.

### Tips

- Announcements usually run ahead of the data: a new offshore centre shows in news months before its hires appear in talent flow.
- Shares only compare the countries you name; add a third country if you suspect work is moving somewhere else.
- A falling offshore share alongside home-country cuts is unusual; check whether work is moving to vendors instead.

## A company's HR tech stack

- **id:** `company-hr-tech-stack`
- **What you get:** The HR systems Draup detects at a company, cleaned and grouped by area (core HR, recruiting, learning, payroll, rewards, engagement, service delivery), with the likely main platform per area, recent additions, checks on named products and its recruiting vendors.
- **Use it when:** Before an HR technology selection, when benchmarking a peer's HR systems, or when an HR-tech, RPO or staffing firm prepares for an account. Use "What's on a company's HR agenda" for what the HR team is trying to achieve, and "Compare HR teams across peers" for HR team size and sites.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoconsumer.com); Focus area (optional) (e.g. recruiting); Products to check (optional) (e.g. Workday, SAP SuccessFactors, Eightfold); Context (optional) (e.g. we're replacing our ATS and want to see what peers run)

### Detailed prompt

```text
Act as my HR technology analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. contosoconsumer.com]
- Focus area (optional): [core HR, recruiting, learning, payroll and time, pay and benefits, engagement; default: all]
- Products to check (optional): [vendor or product names, e.g. Workday, SAP SuccessFactors, Eightfold]
- Context (optional): [e.g. "we're replacing our ATS and want to see what peers run"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name.
2. Pull the HR technology products Draup has detected (the human capital management category), up to 80 products in two batches of 40; with a focus area, narrow to its sub-categories.
3. Clean the list:
   - Move products with no usage label, or last evidence more than 18 months ago, to "Past or retired".
   - Mark one-off sightings (first and last evidence on the same day).
   - Flag products that don't fit the company: staffing-agency software at a company that isn't a staffing firm, unrelated software filed under HR, generic "applicant tracking system" entries from integrators.
   - Note products seen in only one country: they may belong to a local entity or franchise partner.
   - Ignore the confidence score.
4. Group what's left by area, reading the product name, not only Draup's sub-category (some products are filed oddly): core HR and HRIS; recruiting (ATS, recruiting CRM and automation, assessments, job advertising); learning; payroll and time; pay and benefits; engagement, recognition and wellbeing; HR service delivery and analytics.
5. For each area, name the likely main platform: the High-usage product, else Medium. Two different suites both at High or Medium in one area = "dual stack or migration under way".
6. New in the last 12 months: first evidence within 12 months and usage Medium or High, or seen more than once.
7. If I named products, check the whole stack (any category) by developer and report each as detected (usage, last seen) or not detected.
8. Count recruiting vendors with active talent-acquisition engagements and list the top 5 by engagement count (Draup lists vendors alphabetically: pull up to 40 and sort).

OUTPUT
- Bottom line: 2 sentences: the core platforms Draup detects and the one change worth knowing about, and what it means for me.
- Recommended next step: one action with an owner and a date (e.g. "HR systems lead asks the peer's HRIS team about their recruiting platform at next month's forum") and the evidence behind it.
- "Core systems": Area | Likely main platform | Usage | Last seen | Others detected. Up to 7 rows.
- "Recent additions and checks": up to 5 bullets: new products, my named products, dual stacks.
- "Recruiting vendors": one line: count and top names.
- Gaps: Draup infers products from public evidence (job ads, case studies, partner pages); it can't confirm contracts, licensed modules, seat counts or renewal dates.
- Detail: the full cleaned list by area; "Past or retired"; flagged misfits.

RULES
- Usage labels: High = broad, active use; Medium = in use somewhere; Low = mentioned or possible. Write "detected", never "uses", for Low products.
- The 18-month cut-off and the 12-month "new" window are editable defaults.
- Don't infer a product from a vendor's name alone (e.g. a payroll vendor's consulting arm).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, product and vendor to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "last seen Nov [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Map [Company]'s HR tech stack (optional [Focus area]): likely main platform per area with usage and last seen, products added in 12 months, dual stacks, whether [Products to check] are detected, recruiting vendor count, one action.
```

### Follow-ups

- Run the same check for [Peer 1] and [Peer 2] and show which core HR and recruiting platforms we share.
- List every recruiting product Draup detects at [Company], with sub-category, usage and last seen.
- Which HR priorities did [Company] announce that line up with the products added in the last 12 months?
- Draft five discovery questions for a call with [Company]'s HR systems team, based on the gaps above.

### Tips

- Treat this as a map of evidence, not an inventory: a product with Low usage may be a pilot, one country's tool or a past project.
- Name the platforms you care about in Products to check; an absence is often as useful as a hit.
- Two core HR suites at Medium or High often mean a migration or a merged business; worth asking about before you benchmark.

## What's on a company's HR agenda

- **id:** `company-hr-agenda`
- **What you get:** A company's HR priorities from earnings calls and news, tagged by theme and dated, checked against its hiring, and compared with the HR priorities typical of its industry.
- **Use it when:** Before a people-strategy offsite, when a peer announces an HR programme, or to anticipate a client's HR needs. Use "A company's HR tech stack" for the systems behind the agenda, "What a company's strategy means for talent" for the whole business strategy, not just HR, and "How a company's job mix is shifting" to see which job families are actually growing or shrinking.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoconsumer.com); Lens (optional) (e.g. retention); Why I'm looking (optional) (e.g. benchmark for our people strategy); Context (optional) (e.g. they compete with us for store managers)

### Detailed prompt

```text
Act as my HR strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. contosoconsumer.com]
- Lens (optional): [e.g. retention, reskilling, talent acquisition, rewards; default: all]
- Why I'm looking (optional): [e.g. "benchmark for our people strategy"]
- Context (optional): [e.g. "they compete with us for store managers"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name. Note its primary industry.
2. Pull all its Human Resources priorities (up to 10): name, what it aims to achieve (one line), HR work areas, source (earnings call or news) and quarter or month. Earnings-call priorities come first in Draup's list even when older, so re-sort by date, dating a fiscal quarter by its last calendar month.
3. Pull Draup's priorities for the company's primary industry and keep only the Human Resources ones.
4. Evidence check, last 12 months: the company's postings by business function (top 6) and Human Resources postings by work area (top 6), each with monthly counts, plus the spread of minimum experience across its postings. Match each priority to the function or role group it names (e.g. AI hires → IT postings; entry-level programmes → the share of postings stating experience that ask for 0-1 years; HR operations → HR work areas), not to HR's own hiring by default.
5. Tag each company priority with one theme: retention and engagement; reskilling and internal mobility; talent acquisition and expansion; pay and rewards; leadership and succession; workforce reduction or realignment; HR operations and technology. With a lens, keep matching priorities first.
6. Give each priority one evidence label from step 4 (first match wins; editable defaults): "contradicted" (an expansion priority while related postings fell 25% or more, last 3 complete months vs the 3 before); "reduction not yet visible" (a cut or realignment priority while the affected function's postings hold or rise); "backed by hiring" (related postings exist and are flat or rising); otherwise "not visible in postings".
7. Compare with the industry list: themes shared, themes unique to the company, industry themes missing from its agenda.

OUTPUT
- Bottom line: 2 sentences: the 2-3 themes that dominate the agenda and what they mean for my reason for looking.
- Recommended next step: one action with an owner and a date (e.g. "Rewards lead reviews our store-manager incentive against theirs before the pay round"), tied to one dated priority.
- "HR agenda": Priority (short) | Theme | Source and date | Evidence. Up to 8: priorities matching my lens first, then newest first.
- "Versus the industry": three lines: shared, unique, missing.
- Gaps: priorities are Draup's summaries of earnings calls and news, not internal plans; check the original call or article before quoting; Draup has no budget or headcount behind each priority.
- Detail: industry HR priorities; function and HR work-area postings with monthly counts; the experience spread.

RULES
- A news-only priority older than 12 months is "may be stale" (editable default).
- Never show the technology use cases Draup attaches to priorities; they are generic.
- Label workforce reduction or realignment priorities plainly, and give any job numbers as reported.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and industry to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "earnings call, [fiscal quarter]"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Priority quarters follow the company's fiscal calendar; say when a quarter label runs ahead of the calendar year.
- Job postings cover about the last 12 months; the first and last months are partial. Company job postings carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
What's on [Company]'s HR agenda (optional [Lens])? Up to 8 HR priorities with theme, source and date, whether hiring backs each one, and how the agenda compares with its industry's HR priorities; one action for [Why I'm looking].
```

### Follow-ups

- Run the same agenda for [Peer 1] and [Peer 2] and show which themes all three share.
- For the top priority, which roles and locations is [Company] hiring for that support it?
- Which HR systems does [Company] use for the areas in its top two priorities? Run "A company's HR tech stack" focused on them.
- Turn this into a one-page peer benchmark for our people-strategy offsite. Check your Draup licence before publishing Draup data externally.

### Tips

- Earnings-call priorities carry more weight than single news stories: leaders said them to investors.
- "Not visible in postings" is common for retention, rewards and HR-operations priorities, because they rarely need new hires; it is not proof the work isn't happening.
- The industry comparison is most useful for spotting what peers talk about that this company doesn't.

## Compare HR teams across peers

- **id:** `company-hr-team-benchmark`
- **What you get:** A side-by-side view of 2-4 companies' HR functions: tracked HR headcount and sites, largest HR sites and where they sit, HR share of postings, recruiting vendors, and an operating-model label for each.
- **Use it when:** Redesigning your HR operating model, building a case for HR shared services or a capability centre, or benchmarking recruiting outsourcing. Use "Where a company's function team sits" to look at one company's HR footprint in more depth.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Companies (e.g. tailspinbank.com, litwarebank.com, proseware-bank.com); Focus (optional) (e.g. where HR shared services sit); Context (optional) (e.g. we're moving HR operations to a capability centre)

### Detailed prompt

```text
Act as my HR operating-model analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [2-4 websites, e.g. tailspinbank.com, litwarebank.com, proseware-bank.com; add your own company if Draup covers it]
- Focus (optional): [e.g. "where HR shared services sit", "recruiting outsourcing"; default: all]
- Context (optional): [e.g. "we're moving HR operations to a capability centre"]

STEPS (first pass: up to 3 companies, about 5 lookups each, so about 16 in all; with 4 companies, run 3 and offer the fourth)
1. Find each company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact names.
2. For each: Human Resources headcount (Draup-tracked), number of HR sites and globalization index.
3. For each: top 5 HR sites by site workforce, with workforce range, tag (HQ, capability centre) and HR postings in the last 12 months.
4. For each: HR postings and all postings in the last 12 months; HR share of postings = HR ÷ all (same source, same window).
5. For each: number of recruiting vendors with active talent-acquisition engagements, and the top 3 by engagement count (Draup lists vendors alphabetically: pull up to 40 and sort).
6. Work out per company (editable defaults):
   - Top-3 concentration: share of HR headcount in the top 3 HR sites; if it tops 100%, the bases differ: say so and skip it.
   - Model (first match wins): "capability-centre led" if tagged capability-centre sites hold 30% or more of the top-5 HR workforce; "shared-service hub" if a non-HQ, untagged site is larger than the HQ; otherwise "HQ-centred". If a second rule also fits, name it (e.g. "capability-centre led, with a shared-service hub").
   - Hiring stance: HR share of postings above 2% = "building HR capacity"; under 1% = "holding"; in between = "steady".

OUTPUT
- Bottom line: 2 sentences: how the HR operating models differ and what that means for our own HR design.
- Recommended next step: one action with an owner and a date (e.g. "HR operations lead visits the peer model closest to our plan before the business case is signed off") and the comparison that justifies it.
- "HR teams side by side": Company | HR headcount (tracked) | HR sites | Largest HR site | HR postings (% of all). One row per company.
- "Operating model": one line per company: model, top-3 concentration, recruiting vendors.
- Gaps: HR headcount is Draup's site-tracked estimate, not HR records; HR-to-employee ratios need your own HR data or survey benchmarks (don't build them from Draup's reported headcount); vendor engagements are not contracts.
- Detail: per company, the top 5 HR sites; the vendor lists.

RULES
- Never divide HR headcount by reported company headcount: they are different bases.
- When the companies differ hugely in size, compare HR headcount only as an order of magnitude and say so.
- Use "Human Resources" exactly as the function name.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "tracked HR headcount, current"; "HR postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Site figures are Draup-tracked site workforce, not official headcount. Company job postings carry no pay.
- Job postings cover about the last 12 months.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare HR teams at [Companies]: tracked HR headcount, HR sites, top 5 HR sites with tags, HR share of postings (12 months), recruiting vendors, operating model per company (HQ-centred, shared-service hub, capability-centre led), one action.
```

### Follow-ups

- For the company with a shared-service hub, what HR work areas is that site hiring for?
- Add [Fourth company] to the comparison and re-rank the operating models.
- Which recruiting vendors appear at two or more of these companies, and where do they deliver from?
- Write a one-page benchmark summary for our HR leadership team. Check your Draup licence before publishing Draup data externally.

### Tips

- The largest HR site is often not the HQ: shared-service hubs and capability centres frequently hold more HR staff than head office.
- HR share of postings is a like-for-like signal across companies because both numbers come from the same postings data.
- Use your own HRIS for HR-to-employee ratios; Draup's tracked HR headcount and reported company headcount are measured differently.

## People due diligence for a deal

- **id:** `company-deal-diligence`
- **What you get:** An integration-risk scorecard for an acquirer and a target: momentum, capability overlap, location overlap, culture gap, HR systems and the employers already recruiting the target's people, rated Low, Medium or High with the evidence.
- **Use it when:** A deal is rumoured or announced, before integration planning, or when a partner company is up for sale. Use "Is a deal's integration under way?" in the first 12 months after closing, "Talent risk after a rival's acquisition" 6-24 months after a deal closes to track whether the target's people are leaving, and "A company's acquisitions and talent impact" to screen all of an acquirer's recent deals.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Acquirer (e.g. relebio.com); Target (e.g. adatumbio.com); Deal stage (optional) (e.g. closed); Context (optional) (e.g. a peer's deal; which of the target's people may come to market?)

### Detailed prompt

```text
Act as my M&A people-integration analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Acquirer: [website, e.g. relebio.com]
- Target: [website or name, e.g. adatumbio.com]
- Deal stage (optional): [e.g. closed]
- Context (optional): [e.g. "a peer's deal; which of the target's people may come to market?"]

STEPS (first pass: steps 1-4 and 7, about 11 lookups; then offer steps 5-6)
1. Find both companies by website; if an acquirer's country unit made the deal, use it and say so. If the target's website lands on the acquirer, the profiles are merged: retry by name and say so. If the target lists the acquirer as parent, the deal has closed: say so up front; if it lists another parent, say so and don't infer. If a name isn't the company I meant, show both and ask me.
2. Scale, for both: reported headcount, people Draup tracks, hires, exits and net change (flow window).
3. Capabilities: postings by business function, last 12 months, top 5 each. Overlap = in both top 5; target-only = in the target's top 5 only.
4. Locations: the target's top 6 metros by hires, then the acquirer's hires and exits in those metros. Target-only = no acquirer moves there.
5. Culture, for both: employer-brand score, review count, 5 pillar scores and the 3 largest sub-pillar gaps (skip low-weight ones).
6. HR systems, for both: core HR, applicant tracking and payroll products at High or Medium usage, seen in 18 months.
7. Who recruits from the target: top 15 destinations by exits (flow window); remove the acquirer and its units, flagged parents or subsidiaries, and one-way bulk moves (flag them); keep the top 8; plus moves between the two.

OUTPUT
- Bottom line: 2 sentences: overall risk (Low, Medium, High) and the biggest driver.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Risk scorecard": Area | Rating | Evidence. Rows: momentum, capability overlap, locations, culture gap, HR systems, competing employers.
- "Side by side": Measure | Acquirer | Target. Rows: headcount (reported, tracked), net change, EVP (reviews), top function, core HR platform.
- Gaps: no pay, retention terms or org charts.
- Detail: function, metro, destination and product tables.

RULES (editable defaults)
- Momentum: High if the target's net change is below -5% of people tracked at the start; Medium from -5% to 0%.
- Capability: High if 2+ of the target's top 5 functions are target-only; Medium if 1.
- Locations (metros with 10+ target hires): High if 3+ are target-only; Medium if 1-2.
- Culture: High if the EVP gap is 0.7+, or compensation, career advancement or leadership differ by 1.0+.
- HR systems: Medium if core HR platforms differ; High if each runs a different suite at High usage.
- Competing employers: High if one destination took 15%+ of the target's exits; Medium at 8-15%.
- Overall: High with 2+ Highs; Medium with 1 High or 3+ Mediums; otherwise Low. An area with no data is "unknown", never Low.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks; use the pair only for coverage. Company job postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if coverage (tracked ÷ reported) is under 30%. No percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0-10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
People due diligence for [Acquirer] buying [Target]: momentum, capability and location overlap, EVP gap, core HR and recruiting systems, who recruits the target's people; each rated Low, Medium or High, overall risk and one action.
```

### Follow-ups

- For the target-only metros, how many of the target's people sit there and how long have they been at the company?
- Which roles is the target still hiring for, and do any of them duplicate open roles at the acquirer?
- Run "Talent risk after a rival's acquisition" for this deal once 6 months have passed since closing.
- Turn the scorecard into a one-page integration briefing for the steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it before the deal closes if you can: once Draup merges the profiles, pre-deal comparisons get harder.
- Small targets often have few employee reviews, so treat their employer-brand score as a direction to probe in interviews, not a verdict.
- The "competing employers" row is your retention watch-list: those companies already know how to recruit the target's people. If the target's job ads stop while the acquirer's jump, hiring has often already been merged.

## A company's acquisitions and talent impact

- **id:** `company-acquisitions`
- **What you get:** Every acquisition a company made in the last 1-3 years with size and intent, and for the largest deals Draup can track, hires and exits before and after the deal, where the acquired team's leavers went and a talent-impact label for each.
- **Use it when:** A peer or client keeps buying companies whose people you hire, before a talent-competitor review, or to see whether an acquirer keeps or loses acquired teams. Use "Talent risk after a rival's acquisition" for a deep before-and-after on one deal, "Deals that move talent in my market" for deals across an industry, "People due diligence for a deal" before a deal closes, and "Is a deal's integration under way?" for one deal closed in the last 12 months.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Company (e.g. relebio.com); Period (e.g. 3 years); Why I'm looking (e.g. a peer keeps buying firms we recruit from); Context (optional) (e.g. we hire RNA scientists)

### Detailed prompt

```text
Act as my M&A talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website of the acquirer, e.g. relebio.com]
- Period: [1 year or 3 years; default 3 years]
- Why I'm looking: [e.g. "a peer keeps buying firms we recruit from"]
- Context (optional): [e.g. "we hire RNA scientists"]

STEPS (first pass: profile up to 3 deals, about 12 lookups; then offer the next 3)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Its acquisitions in my period: date, company, intent, location, size (USD) and whether it has its own Draup profile. Write "not stated" for any missing field; never shift values between columns.
3. Pick up to 3 deals with a Draup profile, dated 6+ months before the flow window ends: largest disclosed size first, then newest. Mark newer deals "too recent", the rest "not profiled".
4. For each picked deal: note whether the acquired company's profile now names the acquirer as parent (if another, say the field disagrees and go by where its people moved). Pull its monthly talent flow from 6 months before the deal month to about 3 months ago (hires, exits, people tracked) and compare the 6 months before the deal month with the latest 6. Under 50 tracked: take the next eligible deal (at most 2 swaps).
5. For each: where its leavers went (latest flow window, top 15 by exits), split into the acquirer and its units (match by name), spin-outs or one-way bulk moves, and outside employers (keep the top 5).
6. Talent-impact label per deal (first match wins; editable defaults):
   - "Not trackable": no Draup profile, or under 50 people tracked before the deal.
   - "Integrated": tracked people fell and most leavers went to the acquirer.
   - "Restructured": a spin-out or one-way bulk move took the largest share of leavers.
   - "Talent leaking": exits per month after the deal at least double the before rate, and outside employers took most leavers.
   - "Hiring frozen": hires per month after the deal under half the before rate.
   - "Stable": everything else.
   Under 20 exits since the deal: add "tentative".

OUTPUT
- Bottom line: 2 sentences: how much the company bought, which deal moved the most talent, and what it means for me.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Deals": Date | Company | Size (USD) | Intent | Talent impact. Up to 10, newest first.
- "Before and after": per profiled deal: hires and exits a month, before → after; people tracked before → latest; top 3 outside destinations.
- Gaps: small or undisclosed deals may be missing; the deal month may be the announcement; Draup can't show retention terms.
- Detail: monthly flow and destinations per profiled deal.

RULES
- Total disclosed value covers sized deals only; say how many have none.
- If exits jump months after the deal month, closing may be later: split there.
- Moves to the acquirer are integration, not attrition.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- A flow of hundreds one way and almost none back is usually a transfer, spin-out or layoff wave: flag it and keep it out of the outside-employer list.
- Label headcount as reported or people Draup tracks; never compare across them.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
List [Company]'s acquisitions in the last [Period] with size and intent; for the 3 largest Draup tracks, compare hires and exits before and after the deal, show where leavers went, label each deal's talent impact, one action for [Why I'm looking].
```

### Follow-ups

- Profile the next 3 deals on the list the same way.
- For the deal labelled "Talent leaking", which metros are its leavers in? Top 5 by exits.
- Run "Talent risk after a rival's acquisition" for the deal with the most exits since closing.
- Write a 150-word note for our sourcing team on which acquired teams are worth approaching. Check your Draup licence before publishing Draup data externally.

### Tips

- Small acquired companies often have too few profiles to read; the deal list is still useful as a map of what capabilities the acquirer is adding.
- Exits that spike well after the announcement often mark the real closing or integration date.
- A spin-out that takes a block of the acquired team usually reads as a bulk move, not as a rival recruiting them.

## Decode a company's job ads

- **id:** `company-job-ads`
- **What you get:** How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.
- **Use it when:** Before writing outreach to a company's people, calibrating your own job description against a rival, or briefing a hiring manager. Use "Recruit from one target company" (profile-only mode) for who already does the role there, and "Compare our role with rivals' postings" to compare several companies at once.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Company (e.g. relecloudbank.com); Role (e.g. Data Engineer); Location (optional) (e.g. India); Context (optional) (e.g. we compete with them for lakehouse engineers in Bengaluru)

### Detailed prompt

```text
Act as my recruiting researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. relecloudbank.com]
- Role: [e.g. Data Engineer]
- Location (optional): [country or metro, e.g. India; default: all]
- Context (optional): [e.g. "we compete with them for lakehouse engineers in Bengaluru"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name. Match the role to Draup's role list (exact name) and the location to Draup's place name; say which were used.
2. Count the company's postings for the role in the last 12 months (total, including postings with no industry tag), with my location if given.
3. Pull the top 10 job titles for those postings. Read them for levels (e.g. analyst, associate, vice president; I, II, III) and team or platform names.
4. Pull the top 15 skills in the company's postings for the role, with counts; share = postings with the skill ÷ the step-2 total.
5. Pull the same role across the company's primary industry: total postings and the top 40 skills, to compute industry shares the same way.
6. Read the 3 newest full job ads for the role at the company. For each, note: location, team, minimum years of experience, must-have skills, named tools and platforms, what the work is (2-3 short phrases) and any stated working pattern. Ads carry no pay.
7. Compare: skills where the company's share is at least 15 points above or below its industry; typical minimum years; levels used.

OUTPUT
- Bottom line: 2 sentences: how this company frames the role differently from its industry and what that means for recruiting against it or from it.
- Recommended next step: one action with an owner and a date (e.g. "Recruiter rewrites outreach around the two platforms their ads stress, this week") and the evidence behind it.
- "How they write the role": Element | Their ads | Industry. Rows: levels and titles, minimum experience, core stack, distinctive skills, teams named, main locations.
- "Skills vs industry": Skill | Company share | Industry share | Gap (points). Top 8 gaps.
- "Pitch angles": 3 bullets: fact, then the angle (for outreach to their people, or for our own job description).
- Gaps: no pay; ads are templates and may overstate requirements; postings show intent, not hires.
- Detail: title list; one-paragraph summary per ad; the windows.

RULES
- Skill gaps need at least 20 company postings for the role (editable default); with fewer, describe the ads instead of computing shares.
- Quote at most 10 words from any ad; summarise the rest.
- Leave out equal-opportunity statements and other boilerplate when summarising ads.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, role and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of the company's postings for the role"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Company job postings carry no pay.
- Take a role's skills from job postings (counted); never from a role description's skill list.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Decode [Company]'s job ads for [Role] (optional [Location]): postings and titles (12 months), levels and teams named, minimum experience, top skills vs its industry (share gaps), summaries of the 3 newest ads, three pitch angles.
```

### Follow-ups

- Run the same decode for [Rival company] and show where the two companies' ads differ most.
- Rewrite our job description for [Role] so it competes with theirs, keeping our real requirements. Check your Draup licence before publishing Draup data externally.
- Which locations do their ads for this role name most often, and how has that changed in the last 6 months?
- Run "Recruit from one target company" in profile-only mode for the same company and title.

### Tips

- Team and platform names in titles (a "lakehouse" or "payments platform" team) make strong hooks for outreach to that company's people.
- Industry shares are computed the same way as the company's, so a 20-point gap is a real difference in emphasis, not a volume effect.
- Large firms reuse JD templates; reading three recent ads usually shows which parts are boilerplate and which are specific.

## Client hiring brief for a staffing pitch

- **id:** `company-client-brief`
- **What you get:** An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- **Use it when:** Before a pitch, proposal or account plan for a client you don't yet serve. Use "Grow an existing client account" for a client you already recruit for, "A client's hardest roles to fill" for difficulty scores, "Which prospect to pitch first" to choose between several prospects, "Recruiting vendors across my target accounts" to compare vendor benches across targets, and "One-page company talent profile" for a neutral overview of the employer.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Target client (e.g. wingtiphealth.com); What we place (e.g. field service engineers and biomedical technicians); Pitch type (e.g. project RPO); Our delivery countries (optional) (e.g. United States of America, India); Our firm (optional) (e.g. Tailspin Talent Partners); Context (optional) (e.g. we have a warm contact in their service operations team)

### Detailed prompt

```text
Act as my business-development researcher at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target client: [website, e.g. wingtiphealth.com]
- What we place: [e.g. field service engineers — skip if you ran the start-here prompt]
- Pitch type: [staffing (default), project RPO or full RPO]
- Our delivery countries (optional): [e.g. United States of America, India]
- Our firm (optional): [e.g. Tailspin Talent Partners]
- Context (optional): [e.g. "a warm contact in their service team"]

STEPS (about 10 lookups; RPO 12)
1. Find the company by website (parent if one is named); if it isn't the company I meant, retry by name, show both and ask me.
2. Volume: postings and metros, globally and per delivery country.
3. What they hire: top 6 business functions by postings, with monthly counts; then the top 25 titles in the function closest to What we place (none fits, or under 50 matching postings: titles containing its key words). Merge grade variants (I, II, senior), drop junk, flag temp or contract titles, mark matching roles (full RPO: all hiring).
4. Momentum: matching titles' monthly counts (re-query exact titles if needed); last 3 full months vs their monthly average; note bursts (over half a role's postings in one month).
5. Where: its sites for that function, ranked by postings, with tags (not in the site list? use the closest listed function and say so).
6. Incumbents: talent-acquisition vendors: pull up to 40, sort by engagements yourself; total, top 5, how many have 1–2 engagements, any RPO-scale recruiting partner (10+ recruiting engagements), our firm if listed; do they deliver our roles? Then Draup's estimated contingent workforce and top contingent-labour providers.
7. Why now: up to 8 Human Resources priorities re-sorted by date (date a fiscal quarter by its last month); keep the newest 3 hiring-related; layoff news.
8. RPO only: (a) each top-6 function's peak month and its ratio to its median month (full months); (b) count director-and-above hires, exits and promotions in 12 months with talent-acquisition or recruiting titles.
9. Fit (editable; first match wins): Weak under 50 matching postings; Moderate if an HR priority says the client builds these roles in-house; Strong at 200+ postings and no vendor at 20%+ of engagements; else Moderate.
10. RPO angle (editable; first match wins; for project RPO, test Scalable capacity before Consolidation): RPO-scale partner present → complement it; Consolidation: 8+ vendors, most on 1–2 engagements; Scalable capacity: a peak of 2× the median month or more; In-house support: under 8 vendors (pitch a project); else volume.

OUTPUT
- Bottom line: 2 sentences: the fit and the opening (volume, momentum, vendor bench; RPO: the angle).
- Recommended next step: action, owner, date, supporting data point; name a function and title, never a person.
- "Where we fit": Role | Postings (12 mo) | Last 3 months vs average | Top metros. Up to 8 (full RPO: functions with peak ratio).
- "Who's already there": Vendor | Engagements | Delivery locations | Type. Top 5, plus total.
- "Why now": up to 3 dated bullets (RPO: plus leader moves).
- "Talking points": 3 bullets: fact → our offer.
- Gaps: no supplier lists, rate cards, requisitions or renewal dates.
- Detail: raw titles; site and vendor tables.

RULES
- The client's subsidiaries and in-house recruiting arms aren't vendors.
- Leave out Draup's vendor-directory hiring and attrition percentages.
- Layoffs in functions we place lead the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once, else write "Not in Draup"; never drop an item silently.
- Window and unit on every number. Empty or odd step: say so, try one fallback; never fill gaps from memory or outside sources, never a blank template.
- Postings cover about 12 months; edge months are partial; postings carry no pay.
- Outsourcing engagements are Draup-derived records, not contracts: use counts and vendor names, not headcount; contingent workforce size is "estimated".
- Leadership moves are counts only: no names or profiles.
- News: last 90 days, company as actor (empty? retry without the company filter), no duplicates or re-dated stories; cuts "as reported".
- Keep to about 450 words (RPO 500), 2 tables up front; top results first, then offer more.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
[Pitch type] brief on [Target client] for [What we place]: matching roles and momentum, top metros, recruiting vendors and fragmentation, contingent workforce, dated why-now, fit rating; for RPO add peak months, talent-acquisition leader changes and the pitch angle.
```

### Follow-ups

- Run "A client's hardest roles to fill" for [Target client], limited to the roles that match what we place.
- Run "When a client's hiring peaks" for the top 3 matching roles so we time the proposal before the busy season.
- List every recruiting vendor at [Target client] with engagements, delivery locations and relationship type, and show which also supply its three closest competitors.
- Draft a 150-word pitch email to the client's head of talent acquisition based on the talking points. Check your Draup licence before publishing Draup data externally.
- Turn this into a three-slide pitch outline: their recruiting model today, the gap, our offer. Check your Draup licence before publishing Draup data externally.

### Tips

- A long list of vendors with one or two engagements each usually signals an open, fragmented bench (a consolidation or managed-service opening); one vendor with many engagements means a displacement play.
- Seasonal peaks show clearly in monthly postings for retail, logistics and hospitality; time outreach two to three months before the peak.
- If Draup shows your own firm in the vendor list, open with the existing relationship and its engagement count.
- If the client says it is training its own people into the roles you place, pitch surge or launch capacity rather than a standing replacement for its pipeline.

## Grow an existing client account

- **id:** `company-grow-account`
- **What you get:** For a client you already recruit for: the role groups it posts most that your desk doesn't yet fill, ranked by volume, growth and hiring difficulty, the sites behind them, the recruiting vendors already there, your coverage share and an upsell pitch.
- **Use it when:** Before a quarterly business review, account plan or renewal with a client you already serve. Use "Client hiring brief for a staffing pitch" to win a client you don't serve yet, "Is a client bringing recruiting in-house?" when the account's volume is falling, "When a client's hiring peaks" to time the ask, and "A client's hardest roles to fill" for difficulty scores alone.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Client (e.g. fabrikam.com); Roles we already fill (e.g. warehouse associate, delivery driver (illustrative)); What our desk can place (optional) (e.g. supervisors, drivers, technicians); Territory (optional) (e.g. United States of America); Our firm (optional) (e.g. Tailspin Talent Partners)

### Detailed prompt

```text
Act as my account-growth analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. fabrikam.com]
- Roles we already fill: [titles as the client posts them, e.g. warehouse associate, delivery driver (illustrative)]
- What our desk can place (optional): [e.g. supervisors, drivers, technicians; default: any role]
- Territory (optional): [country or metro, e.g. United States of America; default: global]
- Our firm (optional): [e.g. Tailspin Talent Partners]

STEPS (about 11 lookups)
1. Find the client by website (parent if one is named); if it isn't the company I meant, retry by name, show both and ask me.
2. The client's top 25 job titles in the territory, last 12 months, with monthly counts. Merge level and part-time variants (II, senior, "pt") into role groups; keep seasonal titles separate; drop non-jobs.
3. Label groups "ours" (roles we fill), "out of scope" (outside our desk) or "open". Coverage = "ours" postings ÷ all 25 titles' postings.
4. Growth: the same titles, previous 12 months, both from the client-filtered postings search; a title missing from a full earlier top-25 list is "unknown". Under 30 postings in both windows: "too few"; none earlier: "new".
5. Map the top 5 open groups to Draup roles (flag suggested near matches); pull their hiring difficulty in one lookup (country level if the metro is empty).
6. Where: the client's sites for the function holding most open postings (up to 25, re-ranked by postings); then the top titles at the top 2 sites.
7. Incumbents: talent-acquisition vendors: pull up to 40, sort by engagements yourself; total, top 5, how many have 1–2 engagements, our firm if listed. Flag broad outsourcing partners: their count may include non-recruiting work.
8. Score each open group (editable defaults): Volume 2/1/0 by rank third of postings; Growth 2 at +20% or more, 1 from −20% to +20%, 0 below; Difficulty 2 High or Very High, 1 Moderate, 0 Low. Unknowns score 0 (marked); two unknowns can't rank first. First match wins: Lead with (5–6), Pitch next (3–4), Watch (0–2). Ties: more postings first.
9. Angle, first match wins: our firm in the top 5 vendors → extend scope; one vendor with 30%+ of engagements → complement it; 8+ vendors, most on 1–2 engagements, none with 20% → consolidate; a top-5 open group at Very High difficulty → specialist; an open group with over half its postings in 3 months → surge capacity; else → volume.

OUTPUT
- Bottom line: 2 sentences: biggest open group, our coverage share, the angle.
- Recommended next step: one action, owner, date and the data point behind it; name a function or title, never a person.
- "Open roles ranked": Role group | Postings (12 mo) | Growth vs prior 12 mo | Difficulty (band) | Verdict. Top 5.
- "Who's already there": Vendor | Engagements | Delivery locations | Type. Top 5 plus total.
- "Where": up to 3 sites with postings and open groups seen.
- "Upsell pitch": the angle, then 3 talking points (fact, number, window → our offer).
- Gaps: no requisitions, fill rates, supplier lists or rate cards.
- Detail: all groups with labels; full vendor list.

RULES
- Never claim a vendor fills a particular role; the client's subsidiaries and in-house recruiting arms aren't vendors.
- If "ours" plus the top 5 open groups fell over 30% year on year (editable default), lead with that and pitch fewer, harder roles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, role and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: retry once with the nearest name, else write "Not in Draup"; never drop an item silently.
- Put the window and unit on every number. If a step is empty or odd, say so and try one fallback; never fill gaps from memory or outside sources.
- Postings cover about 12 months; edge months are partial; they carry no pay.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, with its main driver; one location per lookup.
- Outsourcing engagements are Draup-derived records, not contracts: use counts and vendor names, not headcount.
- Keep to about 500 words, 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Grow [Client]: its top 25 posted titles in [Territory], which we already fill ([Roles we already fill]), the open role groups ranked by postings, growth and difficulty, sites behind them, incumbent recruiting vendors, our coverage share and an upsell pitch.
```

### Follow-ups

- For [role group], which other employers post it in [client's top site]? Top 10, staffing firms flagged, so we can reuse the same talent pool.
- Run "When a client's hiring peaks" for the top 3 open role groups so we time the ask before their busy season.
- What base pay should we quote for [role group] in [site]? Show the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Draft a 150-word note to our sponsor proposing a pilot on the top open role group. Check your Draup licence before publishing Draup data externally.

### Tips

- Clients often post one job under several titles (part-time, shift, level); merge them before judging volume, or the biggest opening can hide in the long tail.
- Opening a business review with your coverage share frames the conversation around the roles you don't yet fill.
- Roles next to the ones you already fill (supervisors over the handlers you place) are often the easiest upsell: the client already trusts your sourcing in that pool.
- A bench of many one-engagement suppliers is often the easiest place to win extra scope; one large partner usually means pitching a complement, not a replacement.

## Which prospect to pitch first

- **id:** `company-prospect-rank`
- **What you get:** A ranked shortlist of 2–3 named prospects for a staffing or RPO desk, scored on postings for the roles you place, recent momentum, how open the recruiting-vendor bench is, in-house build signals and a dated why-now, with the one to call first.
- **Use it when:** You have a short list of named prospects and must choose where to spend the next pitch. Use "Find clients for my staffing desk" to discover prospects across a territory, and "Client hiring brief for a staffing pitch" once you have picked one.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Prospects (e.g. vanarsdel.com, fabrikamgoods.com, wideworldimporters.com); What we place (e.g. maintenance technicians and warehouse supervisors); Territory (optional) (e.g. United States of America); Context (optional) (e.g. we already place drivers in the Midwest)

### Detailed prompt

```text
Act as my business-development analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Prospects: [2–3 websites, e.g. vanarsdel.com, fabrikamgoods.com, wideworldimporters.com]
- What we place: [e.g. maintenance technicians and warehouse supervisors — skip if you ran the start-here prompt]
- Territory (optional): [e.g. United States of America; default: all]
- Context (optional): [e.g. "we already place drivers in the Midwest"]

STEPS (first pass: 3 prospects, about 13 lookups; then offer more)
1. Find each company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Say if a country unit or technology arm may hold my territory.
2. Turn What we place into 2–5 title key words; check the top 10 matching titles at the largest prospect and drop words pulling in roles we don't place.
3. Matching postings (titles containing the key words, in my territory) for all prospects: last 12 months, then the last 3 complete months. Momentum = last 3 months vs a quarter of the 12-month total.
4. For each: recruiting vendors with active talent-acquisition engagements: count and the largest vendor's share (listed alphabetically: pull up to 40 and sort); do the top vendors deliver roles like ours?
5. For each: up to 8 Human Resources priorities on talent acquisition, re-sorted newest first (earnings-call items are listed first; date a fiscal quarter by its last month). Flag "in-house build" if one converts its own people into our roles or cuts agency or contractor use.
6. News, last 90 days, company as actor: openings, expansions, cuts. One search for all; if one company fills over half the rows, rerun the others. Keep each one's newest dated item.
7. Score (editable defaults):
   - Volume (matching postings only, 12 months): 3 points at 200+, 2 at 50–199, 1 at 10–49, 0 under 10.
   - Momentum: +1 at 10%+ above the 12-month pace, -1 at 25%+ below, else 0.
   - Bench: +1 if no vendor holds 20%+ of engagements, -1 if one holds 40%+, else 0.
   - Why now: +1 for a dated opening or expansion.
   - In-house build: -2.
   A missing measure scores "unknown", never 0; a prospect with 2+ unknowns can't rank first. Scores within 1 point tie: break on matching postings and say so.

OUTPUT
- Bottom line: 2 sentences: who to pitch first, why, and who to park.
- Recommended next step: one action with an owner and a date, and the number behind it. Name a function and title to approach, never a person.
- "Ranking": Prospect | Matching postings (12 months) | Last 3 months vs pace | Vendors (largest share) | Score. Ties marked.
- "Why now": one dated bullet each, or "nothing in 90 days".
- "Watch-outs": in-house build, cuts to our roles, a separate local profile.
- Gaps: Draup can't see preferred-supplier lists, rate cards or contract end dates.
- Detail: key words, titles, vendors, news kept.

RULES
- A prospect's own subsidiaries or in-house recruiting units aren't vendors.
- If every prospect has under 10 matching postings, show the largest prospect's 10 most common titles and ask me to fix the key words.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months and carry no pay.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- News: state the window (90 days here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported".
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables; at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank [Prospects] for [What we place] in [Territory]: matching-title postings (12 months and last 3), recruiting-vendor fragmentation, in-house build signals in HR priorities, dated 90-day why-now. Score, mark ties, name who to pitch first.
```

### Follow-ups

- Run "Client hiring brief for a staffing pitch" for the top-ranked prospect, using the same key words.
- List every recruiting vendor at the top two prospects with engagements, delivery places and whether they deliver roles like ours.
- Show monthly postings for our matching titles at the top prospect over the last 24 months, with peak months marked.
- Draft a 120-word opening email to the top prospect's talent-acquisition function built on the why-now item. Check your Draup licence before publishing Draup data externally.

### Tips

- Agree the key words with the desk lead first: one broad word ("technician", "associate") can swamp the count with roles you don't place.
- A fragmented vendor bench is often easier to enter than a large one; a single dominant vendor usually means a displacement pitch with a longer cycle.
- An in-house build priority rarely closes the door; it usually changes the pitch to surge, launch or hard-to-fill support.

## Staff a client's new site launch

- **id:** `company-site-launch`
- **What you get:** A launch-hiring plan for a client's announced store, warehouse, plant or office: the roles it posts for that kind of site, who else hires those roles in the metro, local base pay to quote and a dated work-back timeline for your pitch.
- **Use it when:** A client or prospect announces a new site and you want to pitch launch hiring. Use "Map a company's sites and new locations" to find announced sites first, "Trigger events that create staffing demand" to scan many companies for openings, and "Can this city staff our new centre?" when the centre is your own company's.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Client (e.g. contosoretail.com); Site (e.g. new store near Savannah, Georgia (illustrative)); Roles we place (optional) (e.g. store leaders and department leads); Context (optional) (e.g. we staffed two store openings for another grocer)

### Detailed prompt

```text
Act as my launch-hiring planner at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. contosoretail.com]
- Site: [type, place and opening date if known, e.g. "new store near Savannah, Georgia (illustrative)"; or "latest announced"]
- Roles we place (optional): [e.g. store leaders and department leads; default: all]
- Context (optional): [e.g. "we staffed two store openings for another grocer"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Announcement: openings news, last 12 months. Keep the story matching my site ("latest announced": the newest with a place and job number): date, place, type, job numbers. No match: use my description.
3. Roles: the client's top 15 titles, last 12 months with monthly counts, in the function running this site type (store: Retail Operations; warehouse: Supply Chain; plant: Manufacturing; office: the function I name). Merge grade and shift variants, drop junk, mark roles we place and note launch bursts (over a third of a title's postings in 1–2 months).
4. Local competition: top 15 employers posting those title key words in the launch metro, last 12 months, minus the client's name variants.
5. Pay to quote: match the top 4 titles to Draup roles, then local base pay for each; if the metro has no data, use the country and say so.
6. HR context: up to 8 Human Resources priorities on talent acquisition, newest first (date a fiscal quarter by its last month). Flag local hiring events, transfers or redeployment filling launch roles in-house.
7. Work-back timeline from the opening date (editable defaults): leaders 16 weeks out, supervisors and specialists 10, hourly roles 6, a final surge 2. No date: weeks before opening.

OUTPUT
- Bottom line: 2 sentences: the launch's size and timing, and our pitch.
- Recommended next step: one action with an owner and a date, and the number behind it. Name a function and title to approach, never a person.
- "Roles to staff": Role | Client postings (12 months) | Burst months | Local base pay (median, 10th–90th) | We place? Up to 8.
- "Local competition": top 5 local employers for these titles, staffing firms flagged.
- "Timeline": 4 dated rows.
- Gaps: Draup shows the client's posting mix across similar sites, not one site's role split.
- Detail: raw titles, employer list, pay sample sizes.

RULES
- If the announcement gives a job number, size the plan to it; never invent a split by role: show the posting mix.
- If an HR priority says launch roles are filled internally, lead the Bottom line with it and pitch surge capacity.
- Pay on under 30 salaries or Low confidence is indicative only; identical medians across roles, or a 10th percentile equal to the 90th, are placeholders, not rates.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, role and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range, how many salaries it rests on and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Job postings cover about the last 12 months and carry no pay. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- News: state the window (12 months here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported".
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables; at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Launch-hiring plan for [Client]'s new [Site]: the announcement, roles it posts for this site type with burst months, top local employers for those roles, local base pay to quote, HR in-house signals and a work-back timeline.
```

### Follow-ups

- Convert the pay table into hourly equivalents for the frontline roles, using the client's usual weekly hours.
- Which staffing firms post the same titles in the launch metro? Top 10 with posting counts.
- Run "When a client's hiring peaks" for the top 3 roles so the launch plan avoids the client's busiest months.
- Draft a one-page launch-support proposal outline from this plan. Check your Draup licence before publishing Draup data externally.

### Tips

- Announcements often come 9–18 months before opening; the earlier you pitch, the more likely you staff leaders, not just the final surge.
- The client's posting mix across similar sites is a better guide to the role split than a guess from the announced job number.
- If local competitors for hourly roles are fuel, convenience and quick-service chains, pitch speed and shift flexibility rather than pay alone.

## Is a client bringing recruiting in-house?

- **id:** `company-recruiting-insourcing`
- **What you get:** A renewal-risk read for an RPO or staffing account: whether the client's own recruiting team is growing (recruiter postings, HR team movement, HR sites), what its HR priorities say about internal hiring, how many recruiting vendors it still uses, and a verdict with the evidence.
- **Use it when:** Before a renewal or business review, when an account's volume drops, or before bidding to replace a client's recruiting partner. Use "Client hiring brief for a staffing pitch" to win a new account, "Grow an existing client account" to expand a healthy one, "Compare HR teams across peers" for an employer's HR benchmark, and "Leader moves in my function at rivals" to track leadership changes.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Client (e.g. contosoretail.com); Roles we recruit for them (optional) (e.g. store leaders and supply-chain supervisors (illustrative)); Context (optional) (e.g. their renewal is due next quarter)

### Detailed prompt

```text
Act as my account-risk analyst at an RPO firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. contosoretail.com]
- Roles we recruit for them (optional): [e.g. store leaders and supply-chain supervisors (illustrative)]
- Context (optional): [e.g. "their renewal is due next quarter"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Recruiter postings: titles containing recruiter, recruiting, talent acquisition or sourcer, last 12 complete months vs the 12 before, with the top 5 titles. Under 20 postings in both windows: "too few to read".
3. HR team: people Draup tracks in the client's human-resources job families (Draup's names for the company): net change and net % over the flow window, beside the whole company's net %.
4. HR footprint: Human Resources headcount, site count and top 5 HR sites with tags (a capability centre may host shared recruiting).
5. Priorities: up to 10 Human Resources priorities on talent acquisition, newest first (date a fiscal quarter by its last month). Flag "insourcing" for building internal recruiting, filling roles mainly by internal mobility, or cutting agency or contractor use.
6. Vendors: recruiting vendors with active talent-acquisition engagements: count, total engagements, top 5 (listed alphabetically: pull up to 40 and sort) and relationship type.
7. News, last 12 months: recruiting centres, recruiting or staffing contracts, hiring-process changes, HR cuts.
8. Verdict (editable defaults; first match wins). Growth signal: recruiter postings up 25%+, or HR net % 2+ points above the company's. Shrink signal: postings down 25%+, or HR net % 2+ points below.
   - "Insourcing": an insourcing priority and a growth signal.
   - "Insourcing intent": an insourcing priority, no growth signal.
   - "Building alongside vendors": a growth signal, no insourcing priority.
   - "Leaning on vendors": a shrink signal and 10+ active recruiting vendors.
   - "Too thin to call": postings "too few to read" and HR movement under 30 moves.
   - "No clear shift": everything else.
   A missing measure counts as "not met": name it. Flag mixed signals.

OUTPUT
- Bottom line: 2 sentences: the verdict and what it means for our account.
- Recommended next step: one action with an owner and a date, and the number behind it. Name a role to approach, never a person.
- "Signals": Signal | Value (window) | Points to. Rows: recruiter postings; HR net % vs company; HR sites; insourcing priority (date); recruiting vendors; news (date).
- "What to say at the review": 3 bullets tied to signals.
- Gaps: Draup shows only current vendor engagements, not past ones.
- Detail: recruiter titles, HR sites, vendors, priorities, news.

RULES
- HR team and company: same window, both people Draup tracks; never divide by reported headcount.
- If Roles we recruit for them is given, say if any insourcing signal touches them.
- Don't count the client's own subsidiaries or in-house recruiting units as vendors.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and function to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Headcount comes as reported or as people Draup tracks: say which; never compare across them. Site figures are Draup-tracked, not official headcount.
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount.
- News: state the window (12 months here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items.
- Priority quarters follow the company's fiscal calendar.
- Keep to about 450 words including tables; at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Client] bringing recruiting in-house? Recruiter postings (12 months vs prior 12), HR team movement vs the company, HR sites, insourcing priorities, active recruiting vendors, 12-month news, and a first-match verdict with evidence.
```

### Follow-ups

- Show the client's recruiter and talent-acquisition postings by month for the last 24 months.
- Which metros hold the client's recruiter postings, and is any of them a capability centre?
- Run "Leader moves in my function at rivals" for [Client], with the function set to talent acquisition.
- Draft three talking points for our renewal meeting that answer the strongest insourcing signal. Check your Draup licence before publishing Draup data externally.

### Tips

- A growing internal team doesn't always mean less vendor work: many clients build a core team and keep partners for volume peaks and hard roles.
- Recruiter postings are a small base at most companies; read the direction together with the HR team's movement rather than alone.
- Priorities about internal mobility or redeployment usually hit high-volume, entry-level roles first; specialist searches tend to stay external longer.

## When a client's hiring peaks

- **id:** `company-hiring-peaks`
- **What you get:** A 24-month posting calendar for up to 4 roles you fill at one client: repeating peak months, one-off bursts with their likely cause, quiet months and a surge factor, so you can time a pitch and plan recruiter capacity.
- **Use it when:** Planning recruiter capacity for an account, timing a proposal before the client's busy season, or explaining a volume swing. Use "When to time our hiring waves" for a market-wide calendar for one role and place, "Spot a hiring freeze or spike" for a company's overall hiring direction, and "Client hiring brief for a staffing pitch" for a full pitch pack.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Client (e.g. contosoretail.com); Roles (e.g. grocery clerk, assistant store leader, warehouse supervisor); Country (optional) (e.g. United States of America); Context (optional) (e.g. we are pitching their seasonal store hiring)

### Detailed prompt

```text
Act as my account-planning analyst at a staffing and RPO firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Client: [website, e.g. contosoretail.com]
- Roles: [up to 4 job titles as the client posts them, e.g. grocery clerk, assistant store leader, warehouse supervisor]
- Country (optional): [e.g. United States of America; default: all]
- Context (optional): [e.g. "we are pitching their seasonal store hiring"]

STEPS (first pass: 4 roles, about 8 lookups; then offer more)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Check the titles: pull the client's top titles containing each role's key words (last 12 months) and show which titles each role covers; drop titles that are clearly a different job. No match: say so and offer the client's 10 most common titles.
3. For each role: monthly postings at the client for the last 24 complete months (the 12 months to last month and the 12 before), in my country if given. Re-sort by month; a month with no row counts as 0.
4. The client's monthly postings overall for the same 24 months, as the baseline.
5. For each role and year: the monthly average. A "peak month" runs 30%+ above that year's average, a "quiet month" 30%+ below (editable defaults). A peak in the same calendar month (give or take one) in both years is a "repeating peak"; in one year only, a "one-off burst". Under 10 postings a month on average: "too few to read", no labels.
6. Compare each role with the baseline: if the client's overall postings peak in the same months, call it company-wide seasonality; if not, the role has its own cycle.
7. For each one-off burst in the last 12 months, check news (company as actor, openings and expansions, last 12 months) for a cause such as new sites or a hiring drive; otherwise say "no cause found".
8. Capacity: for each role, the peak-month postings ÷ the average month = the surge factor for recruiter capacity. Ramp month = the month before the next repeating peak (editable default).

OUTPUT
- Bottom line: 2 sentences: when this client's hiring for my roles peaks and what to do before it.
- Recommended next step: one action with an owner and a date (before the next ramp month), and the number behind it.
- "Hiring calendar": Role | Repeating peaks | One-off bursts | Quiet months | Surge factor. One row per role.
- "Ramp plan": the next 12 months, quarter by quarter: pitch, build pipeline, add recruiters or hold.
- Gaps: two years can't fully separate a habit from a coincidence; postings are requisitions, not hires; check your own fill data and the client's forecast.
- Detail: monthly counts per role and overall (24 months); titles covered; news kept.

RULES
- One base per series: never put counts from title matching and company totals in one ratio; step 6 compares months, not counts.
- Leave out the partial current month.
- If a role's two years differ by more than half in total volume, say so: the trend then matters more than the peaks.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, title and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings a month, Nov 2024 – Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings carry no pay; seasonality comes from explicit date windows.
- News: state the window (12 months here). The company must be the actor (empty? retry unfiltered); drop duplicates, re-dated and mis-tagged items. Job numbers are "as reported".
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
24-month hiring calendar for [Roles] at [Client] in [Country]: monthly postings per role vs the company baseline, repeating peaks, one-off bursts with news causes, quiet months, surge factor and a quarter-by-quarter ramp plan.
```

### Follow-ups

- Split the busiest role's monthly postings by the client's top 5 metros.
- Compare the client's peak months with two competitors' postings for the same titles.
- Turn the ramp plan into a recruiter-capacity table: recruiters needed per month at our usual requisitions per recruiter.
- Draft a short note to the client's talent-acquisition lead proposing support before the next peak. Check your Draup licence before publishing Draup data externally.

### Tips

- Two years show a pattern, not a law; confirm a repeating peak with the client's own forecast before committing recruiters.
- One-off bursts often come from new sites or a hiring drive; they make good pitch openers even when they won't repeat.
- Pitch a month or two before the ramp month: budgets and partner choices are usually set before the volume arrives.

## What a peer's restructuring really cuts

- **id:** `company-restructuring-decode`
- **What you get:** What a company's announced job cuts actually hit: reported numbers and dates, which functions' postings fell, which job families and metros lost people, where the leavers are going, and which of your roles are exposed.
- **Use it when:** A peer or rival announces job cuts or a restructuring and a leader asks what it really means for your people and hiring. Use "Spot a hiring freeze or spike" to test whether a company has paused or ramped hiring without a known announcement, "Workforce moves at two peer companies" to set two peers side by side, and "Is a deal's integration under way?" when the cuts follow an acquisition.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Company (e.g. litwarelabs.com); Announced cut (optional) (e.g. management layers cut (illustrative)); Our roles (optional) (e.g. sales managers, regulatory affairs specialists); News window (optional) (e.g. 12 months); Context (optional) (e.g. leaders ask if their people will come to market)

### Detailed prompt

```text
Act as my restructuring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. litwarelabs.com]
- Announced cut (optional): [with the month, e.g. "management layers cut (illustrative)"; default: latest in the news]
- Our roles (optional): [e.g. sales managers, regulatory affairs specialists]
- News window (optional): [default 12 months]
- Context (optional): [e.g. "leaders ask if their people will come to market"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. The announcement: news in my window, company as actor: layoffs, restructuring, closures (empty? retry without the company filter, keeping stories naming it). Per story: date, jobs as reported, functions, places. Reference month = my announced cut's month, else the largest reported cut, else the newest; none: say so; use 6 months ago.
3. Postings by business function (top 8, monthly, last 12 months). Per function: average per complete month before vs after the reference month (skip partial edge months). Under 3 complete months on a side: first 3 vs last 3, and say so.
4. People tracked: monthly talent flow, 24 months ending about 3 months ago: hires, exits, people tracked. Compare the 6 months before the reference month with the latest 6.
5. Job families: for the company's top 3, people tracked at the start and end of the 24 months.
6. Places: talent flow by metro, latest window, the 8 with the largest net loss.
7. Where leavers go: destinations by exits, latest window, top 15, minus its own units and parent (flagged or same brand) and flagged one-way bulk moves (hundreds out, almost none back); keep the top 8.
8. Cut profile per function (first match wins; editable defaults):
   - "Cut": postings down 25%+ and its closest job family fell 3%+.
   - "Paused": postings down 25%+, no family fall yet.
   - "Growing": postings up 25%+.
   - "Protected": everything else.
   Under 20 postings a month on average: add "small base".
9. Our exposure: per role I named, "Exposed" if its function is Cut or Paused and its family or metro lost people; "Watch" if one; else "Not visible".

OUTPUT
- Bottom line: 2 sentences: what the cut really hits versus what was announced, and what it means for us.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Announced vs visible": Function | Postings a month, before → after | Cut profile | Closest family, tracked start → end. Top 8.
- "Leaving and going": 3 lines: biggest metro losses; top 5 outside destinations; my roles' exposure.
- Gaps: a recent cut may not show in flow yet; Draup can't see severance, voluntary exits or work moved to vendors.
- Detail: monthly postings and flow; destinations; news kept and dropped.

RULES
- Compare reported job numbers only with each other, never with people Draup tracks.
- Postings that fell before the reference month: say when (earlier cut or seasonal).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings cover about the last 12 months; the first and last months are partial; they carry no pay.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- News: state the window (12 months here). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Decode [Company]'s announced cuts: reported jobs and dates, function postings before vs after, job families and metros losing people, where leavers go, which of [Our roles] are exposed, and one action.
```

### Follow-ups

- For the function marked "Cut", which job titles fell most in postings? Top 8, before vs after the reference month.
- Which metros near our sites lost the most of [Company]'s people? Top 5 with hires, exits and net.
- Run "Recruit from one target company" for [Company] in profile-only mode for our most exposed role.
- Write a 120-word note for our business leaders on what this restructuring means for our hiring and retention. Check your Draup licence before publishing Draup data externally.

### Tips

- Announcements often run months ahead of the data: if postings already fell but people tracked hasn't, the exits are usually still to come.
- Leavers going to one or two outside employers in bulk often mark a sale or spin-out, not a market of available talent.
- A cut that spares a function's postings is often a reshaping, not a retreat: check which titles are still advertised.

## Where a company's people are, by country

- **id:** `company-country-footprint`
- **What you get:** A company's top countries by the people Draup tracks: each country's share now vs 24 months ago, growth, hires and exits, and whether the company is building, holding or shrinking there.
- **Use it when:** You need to know where a peer or client's workforce sits and which countries it is building in, before a location review or a GCC benchmark. Use "Is a company moving work offshore?" once you know which home and offshore countries to test, "Map a company's sites and new locations" for metro-level sites against your cities, and "Where a company's function team sits" for one function's sites.
- **Best for:** Location Strategy & GCC, HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Company (e.g. adatumgoods.com); Countries to watch (optional) (e.g. India, Poland); Context (optional) (e.g. we are choosing a second hub and want to see where peers are building)

### Detailed prompt

```text
Act as my workforce-location analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. adatumgoods.com]
- Countries to watch (optional): [e.g. India, Poland; default: the company's top countries]
- Context (optional): [e.g. "choosing a second hub; where are peers building?"]

STEPS (first pass: 5 countries plus any I named, about 10 lookups; then offer the next 3)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Note reported headcount.
2. Talent flow by metro, 12 months ending about 3 months ago: top 40 metros by hires, with exits and net. Group the metros by country (the last part of each metro name) and rank countries by hires. Keep the top 5 plus any country I named (at most 8).
3. Whole company: month-by-month talent flow for the 24 months ending about 3 months ago: hires, exits and people Draup tracks. Coverage = people tracked at the end ÷ reported headcount. If the 40 metros hold under 60% of the latest 12 months' hires, say the country ranking is partial.
4. Per country (one pull each): month-by-month flow for that country, same 24 months: hires, exits, people tracked at start and end.
5. Per country: share of the company's tracked people at start and end (country ÷ whole company, same month), change in points; change in tracked people (%); hires and exits in the latest 12 months.
6. Direction (first match wins; editable defaults):
   - "Thin data": under 30 hires in the latest 12 months.
   - "Building": tracked people up 5%+ and share up 0.5 points or more.
   - "Shrinking": tracked people down 5%+, or share down 0.5 points or more.
   - "Holding": everything else.

OUTPUT
- Bottom line: 2 sentences: where its tracked people are concentrated, where it is building fastest, and what it means for us.
- Recommended next step: one action, owner, date, and the number behind it.
- "Country footprint": Country | Share of tracked people, 24 months ago → now | Change in tracked people % | Hires / exits, latest 12 months | Direction. Up to 8 rows, sorted by share now.
- "Top metros": one line per Building country: its 2 biggest metros by hires, with net.
- Gaps: shares are of people Draup tracks, not headcount; countries with many small sites may be missing; all functions; no contractors or vendor staff.
- Detail: metros by country; monthly people tracked per country.

RULES
- Every share uses the same base: whole-company people tracked in the same month. Never divide by reported headcount, and never add countries to make a total.
- If coverage is under 30%, warn that the country mix may reflect where Draup sees profiles, and offer to run the largest subsidiaries.
- A country I named that has no flow: write "Not in Draup" for it, not zero.
- If a country's people tracked move 10% or more in a single month, treat it as a likely transfer, acquisition or re-tagging: name the month, and measure that country from the month after, saying so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and country to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print both 12-month windows and never report months after them. Warn if coverage is under 30%. No percentages on fewer than 30 moves.
- Label headcount as reported or people Draup tracks; never compare across them.
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where are [Company]'s people by country? Top 5 countries by hires, each one's share of tracked people now vs 24 months ago, growth, hires and exits, a Building / Holding / Shrinking call, and one action.
```

### Follow-ups

- Show the next 3 countries the same way.
- Run "Is a company moving work offshore?" for [Company] with [home country] as home and the fastest-building country as offshore.
- Which job families grew most in [Building country] at [Company] over the same 24 months? Top 5 with people tracked at start and end.
- Write a 120-word note for our location-strategy team on where [Company] is building. Check your Draup licence before publishing Draup data externally.

### Tips

- A country can gain share while shrinking in people if the rest of the company shrinks faster; read the share and the change together.
- Large companies often record some sites under separate subsidiary profiles, so a missing country may sit in a unit rather than nowhere.
- Pair a Building country with news of a centre opening before acting: the data lags announcements by a few months.

## Is a deal's integration under way?

- **id:** `company-deal-integration`
- **What you get:** For a deal closed in the last 12 months: whether the target's job ads are winding down, how many of its people have moved to the acquirer, talent-acquisition leader moves (counts only), integration news and an integration stage.
- **Use it when:** A peer or client closed an acquisition in the last year and you want to know whether the target's hiring and people are being folded into the acquirer, before targeting its people or pitching integration support. Use "People due diligence for a deal" before the deal closes, "Talent risk after a rival's acquisition" 6-24 months on for a full leaver analysis, and "A company's acquisitions and talent impact" to screen all of an acquirer's deals.
- **Best for:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Acquirer (e.g. cohosoftware.com); Target (e.g. litwareinc.com); Deal month (e.g. Nov 2025); Our angle (optional) (e.g. we recruit from the target's engineering team); Context (optional) (e.g. we want to time outreach to the target's engineers)

### Detailed prompt

```text
Act as my integration-watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Acquirer: [website, e.g. cohosoftware.com]
- Target: [website, e.g. litwareinc.com]
- Deal month: [closing month, else announcement month, e.g. Nov 2025]
- Our angle (optional): [e.g. "we recruit from the target's engineering team"]
- Context (optional): [e.g. "we want to time outreach to the target's engineers"]

STEPS (about 9 lookups)
1. Find both companies by website; if a name isn't the company I meant, retry by name, show both and ask me. Say if the target's profile names the acquirer as parent.
2. Timing: under 2 months since the deal month, run step 6 only and stop; over 12, suggest "Talent risk after a rival's acquisition" and carry on.
3. Target's job ads: monthly postings, complete months. Average a month before vs since the deal month (deal month before the window: first 3 vs last 3 complete months). Flag any month above twice the average: often a bulk re-post.
4. Target's people: monthly talent flow from 6 months before the deal month to about 3 months ago: hires, exits, people tracked.
5. Where they went: destinations by exits, deal month to flow-window end, top 10. Split into the acquirer and its units (flagged parent or same brand) and outside employers; share of exits to the acquirer.
6. News since the deal month, acquirer or target as actor: integration, cuts, site consolidation (empty? retry without the company filter, keeping stories naming the target).
7. Leadership: talent-acquisition leader moves at the target since the deal month, counted by type (hires, exits, promotions) and destination (acquirer, other).
8. Stage (first match wins; editable defaults):
   - "Too early to tell": under 3 complete flow months since the deal, or under 30 exits since.
   - "Absorbed": 40%+ of exits since the deal went to the acquirer.
   - "Leaking": outside employers took most exits and the exit rate a month since the deal is at least 1.5x the before rate (leave bulk-transfer months out).
   - "Merging": 15-40% of exits to the acquirer, or target postings since the deal under half the before average.
   - "Running separately": everything else.

OUTPUT
- Bottom line: 2 sentences: the stage, its biggest number, and what it means for us.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Integration signals": Signal | Reading | Window. Rows: target postings a month (before → since); people tracked (deal month → latest); exits to the acquirer (count, share); exits a month (before → since); leader moves; news.
- "Where leavers went": Destination | Exits since the deal | Acquirer or outside. Top 6.
- Gaps: Draup can't see retention packages, role mapping or internal transfers.
- Detail: monthly postings and flow; news kept and dropped.

RULES
- Moves to the acquirer and its units are integration, not attrition; never call them losses.
- A one-way move of hundreds in one or two months is usually a staff transfer: report its month and size.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings cover about the last 12 months; the first and last months are partial; they carry no pay.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- People data is aggregate only: never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits.
- News: state the window (deal month to today). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Acquirer]'s integration of [Target] under way since [Deal month]? Target postings before vs since, moves to the acquirer, exits, talent-acquisition leader moves (counts), news, an integration stage and one action.
```

### Follow-ups

- Which outside employers took the target's people since the deal? Top 10 by exits, with the acquirer and its units removed.
- Show the target's postings by business function before vs since the deal month: which functions stopped hiring first?
- Run "Recruit from one target company" for [Target] in profile-only mode for [role].
- Write a 120-word note for our sourcing team on whether the target's people are worth approaching now. Check your Draup licence before publishing Draup data externally.

### Tips

- When a target's job ads stop while its people move to the acquirer in one or two months, hiring and payroll have usually been merged; outreach then goes through the acquirer's teams.
- A spike in the target's postings right after the deal is often a bulk re-post or a system move, not new hiring.
- Leavers who skip the acquirer and go to rivals in rising numbers are often the best moment to approach the target's specialists.

## Which of my clients are slowing?

- **id:** `company-client-book-health`
- **What you get:** A monthly health check of up to 6 clients you already serve: their postings for the roles you place against the prior quarter, a year ago and the whole market, dated news that explains the moves, and an At risk, Slowing, Steady or Growing call for each.
- **Use it when:** Monthly or before a revenue forecast, renewal round or account-planning day, across the clients you already recruit for. Use "Is a client bringing recruiting in-house?" to dig into one At-risk account, "Grow an existing client account" for the top Growing one, and "Hiring pace alerts for my watch-list" for all-function hiring at rivals or prospects.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Clients (e.g. northwindhealth.com, contosoretail.com, fabrikam.com); Roles we place for them (e.g. Nursing desk: Registered Nurse, Licensed Practical Nurse; IT desk: java, data engineer, business analyst); Territory (optional) (e.g. United States of America); Share of our revenue (optional) (e.g. Northwind Health 30%, Contoso Retail 15%); Context (optional) (e.g. two renewals due next quarter)

### Detailed prompt

```text
Act as my account-management analyst at a staffing and RPO firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Clients: [up to 6 websites, e.g. northwindhealth.com, contosoretail.com — skip if you ran the start-here prompt]
- Roles we place for them: [per desk, e.g. "Nursing desk: Registered Nurse, Licensed Practical Nurse"; "IT desk: java, data engineer, business analyst"]
- Territory (optional): [a country or metro, e.g. United States of America; default all]
- Share of our revenue (optional): [per client, e.g. "Northwind Health 30%"]
- Context (optional): [e.g. "two renewals next quarter"]

STEPS (first pass: 6 clients, 1 desk, about 12 lookups; then offer the next desk)
1. Find each client by website. If the name returned is a subsidiary, another organisation or a loose name match, retry once by name, show both and ask me. Merge regional brands and units of one group.
2. Per desk, use 2–4 title key words, not Draup role names (role names undercount at one employer); check the 10 most common matching titles at the client with the most postings for the desk (the first client if you can't tell yet) and drop words pulling in roles we don't place.
3. Per desk, three lookups covering all its clients (territory applied): matching postings for the last 3 complete months, the 3 before, and the same 3 months a year earlier. Print the windows.
4. Market baseline per desk: all matching postings in the territory, job boards excluded, latest and year-earlier windows (add every industry row, including the unassigned one). Market change = latest ÷ year-earlier − 1.
5. News, last 90 days: one search naming all clients (if empty, retry once without filters). The search returns at most 20 items and large clients can crowd out small ones: list any client with no item as "no qualifying news found", and if that client is At risk or Slowing, run one search for it alone. Keep workforce items with a client as actor: cuts, freezes, closures or sales of a business, in-house or automated work, new sites, mergers.
6. Per client: change vs prior 3 months, vs a year earlier, and the gap to the market change (points).
7. Verdict, first match wins (editable defaults):
   - Thin = under 30 postings in both the latest and year-earlier windows: counts only. If most clients are Thin, say so in the Bottom line and offer to rerun with 6-month windows (last 6 complete months vs the same 6 a year earlier).
   - At risk = down 30%+ on a year earlier and 20%+ on the prior 3 months, or a dated cut, freeze or in-house move touching our roles while year-on-year change trails the market.
   - Slowing = year-on-year change 15+ points below the market's.
   - Growing = 15+ points above the market's and not down 20%+ on the prior 3 months.
   - Steady = the rest.
   Missing window = "unknown", never Growing; a found client missing from a count has 0 matching postings.
8. If I gave revenue shares: revenue at risk = shares of At risk plus Slowing clients.

OUTPUT
- Bottom line: 2 sentences: the book against the market and the client to act on first.
- Recommended next step: one action, owner and date (e.g. "the account lead books a review with the At-risk client before renewal") and the number behind it. Name a function, never a person.
- "Book health": Client | Postings, last 3 months (vs prior 3) | vs same months last year | Gap to market (points) | Verdict. At risk first.
- "Why": one dated line per At risk or Slowing client.
- "Where to grow": Growing clients; suggest "Grow an existing client account" for the top one.
- Gaps: postings are not orders released to agencies; Draup can't see supplier lists, MSP programmes or your fill rates.
- Detail: windows, key words, market totals, news dropped.

RULES
- Never compare one desk's counts with another's.
- Postings show demand, not your share of it: never call a fall lost business without checking your own orders.
- Never name individuals from news items; describe the role instead (e.g. "head of the client's capability centre resigned").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and company to Draup's exact name and say which was used. A missing client row means an unrecognised name or no data, not zero: retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- Leave out job boards and merge duplicate company names before counting.
- News: state the window (90 days here). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job-cut numbers are "as reported".
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For my clients [Clients], compare postings for [Roles we place for them] in the last 3 months with the prior 3, a year ago and the market; add 90 days of news; call each At risk, Slowing, Steady or Growing.
```

### Follow-ups

- Dig into the At-risk client: is it bringing recruiting in-house?
- For the top Growing client, which roles does it post that our desk doesn't yet fill?
- Show the At-risk client's monthly postings for our roles over 12 months so I can see when the drop started.
- Rerun the check with our second desk's roles for the same clients.
- Turn this into a half-page note for our leadership meeting. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it on the same day each month with the same key words so changes are comparable.
- A client falling with the market is a market story; one falling while the market holds is an account story worth a call.
- Seasonal clients (retail, flu season in hospitals) read best against the same months last year rather than the prior quarter.
- Keep desks separate: nursing and IT postings move on different cycles.

## How peers invest in learning

- **id:** `company-learning-investments`
- **What you get:** A dated, side-by-side view of what up to three peers are investing in for learning: their learning and reskilling priorities, the learning platforms Draup detects and the learning partners they work with, grouped into shared themes for your academy plan.
- **Use it when:** At the annual academy or L&D strategy refresh, before choosing a learning platform or delivery partner, or when leadership asks what peers are doing on reskilling. Use "What's on a company's HR agenda" for one company's full HR priorities, "A company's HR tech stack" for every HR system at one company, and "How our people rate learning vs peers" for employees' view of learning.
- **Best for:** L&D & Skills, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Peers (e.g. contosotelecom.com, thephonecompany.com, thephonecompany.net); Our company (optional) (e.g. contosotelecom.com); Focus (optional) (e.g. reskilling for cloud and AI); Context (optional) (e.g. choosing a learning platform next year)

### Detailed prompt

```text
Act as my learning-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Peers: [up to 3 company websites, e.g. contosotelecom.com, thephonecompany.com, thephonecompany.net — skip if you ran the start-here prompt]
- Our company (optional): [website, e.g. contosotelecom.com, to set us beside the peers]
- Focus (optional): [e.g. reskilling for cloud and AI; default: all learning]
- Context (optional): [e.g. "choosing a learning platform next year"]

STEPS
1. Find each company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Say which names were used.
2. Priorities: pull each company's Human Resources priorities that list Learning & Development as a work area (up to 10). Draup attaches that work area to most HR priorities, so keep only those whose name or description is about reskilling, upskilling, training, academies, education partnerships or certifications; list the rest under Detail as "hiring or leadership priorities with a learning tag". For each kept one give: name, one-line summary in your words, source (earnings call or news) and calendar month. Newest first; drop items over 18 months old (editable default) and say how many. Focus matches first.
3. Technology: pull each company's tech-stack products for the Learning & Development work area (up to 50; the list is sorted by product type, so a shorter pull silently cuts off content libraries, virtual classrooms and simulators). If exactly 50 come back, say the list may be cut and offer the rest. Keep High or Medium usage with last evidence within 18 months (the rest under Detail). Group: learning platform (learning management or experience platform), content library, course authoring, virtual classroom, coaching, digital adoption, language learning, other (put science or engineering software tagged as learning, such as simulation tools, here and never call it a learning platform). Ignore the confidence score.
4. Partners: pull each company's vendors with active Learning & Development engagements (up to 10): name, engagement count, delivery locations, relationship type. Mark Specialist if Learning & Development is its only work area with this company, otherwise Generalist (it delivers other kinds of work too).
5. Use cases, tools and providers attached to a priority are linked by work area, not confirmed parts of it: never report a use case as a company programme; name a provider only if step 4 lists it.
6. Group kept priorities into up to 4 themes (e.g. cloud and AI reskilling; network skills; leadership; redeployment). Status, first match wins: Shared (2+ companies), Fading (newest evidence over 12 months old), Single.
7. If I gave our company, repeat steps 2–4 for us (4 more lookups; with 3 peers, offer this as a second pass to stay near 12): platforms in common, and Shared themes where we show no priority.

OUTPUT
- Bottom line: 2 sentences: what peers invest in for learning and what it means for our academy plan.
- Recommended next step: one action (who, what, by when) and the dated evidence behind it.
- "Peer learning moves": Company | Newest learning priority (month, source) | Main learning platforms (usage) | Learning partners (count; top 2, Specialist or Generalist). One row per company.
- "Shared themes": Theme | Companies | Newest evidence (month) | What it means for our academy. Up to 4 rows, Shared first.
- Us vs peers (if asked): one line each for platforms in common and themes we lack.
- Gaps: no learning budgets, hours, completion, catalogues or contract values; quiet programmes never reach earnings calls or news; a detected product shows use, not a contract. Check vendor references before shortlisting.
- Detail: every kept priority, the grouped product list, the partner list and what you dropped.

RULES
- No learning priority in Draup means "no learning priority found in earnings calls or news", never "does not invest in learning".
- For each type, first match wins: two or more products at High or Medium usage = "dual stack or migration under way" (name them); exactly one at High or Medium = "main platform" (give its usage); none at High or Medium = "no main platform detected".
- Count a vendor once per company.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data, and say which name was used.
- Date every item (e.g. "news, Sep 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Outsourcing engagements are Draup-derived records of work with vendors, not contracts: use engagement counts and vendor names, not headcount or spend.
- Company financial and priority labels follow the company's fiscal calendar: translate fiscal quarters to calendar months.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Peers], show dated learning and reskilling priorities, learning platforms Draup detects (by usage) and learning partners with active engagements, grouped into shared themes; focus on [Focus] and compare with [Our company] if given.
```

### Follow-ups

- Show the full learning technology list for the peer whose platform choice looks most like ours, with first and last evidence dates.
- Run "How our people rate learning vs peers" for the same companies.
- Vet the top Specialist learning partner with "Vet a staffing, RPO or IT vendor".
- Turn the shared themes into a one-page benchmark for our L&D steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Priorities announced on earnings calls usually signal funded programmes; news items can be lighter announcements.
- Generalist vendors often deliver learning inside a wider outsourcing deal, so they rarely make a good benchmark for a specialist academy partner.
- Ask your peer network which platform carries their technical academies: usage data shows what is used, not what it is used for.

## A company's capability centres

- **id:** `company-gcc-profile`
- **What you get:** A profile of one company's capability centres: which metros host them, which functions sit where with Draup-tracked workforce, hiring and exits by site, and the kind of work each centre appears to do.
- **Use it when:** You are benchmarking a peer's global capability centres, briefing a client on a rival's offshore footprint, or checking who you would compete with before opening your own centre. Use "Where a company's function team sits" for one function in depth, "Map a company's sites and new locations" for all sites and announced openings across up to three companies, "What peers run from their centres" to compare several peers, and "Is a company moving work offshore?" for the shift over time.
- **Best for:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Company (e.g. woodgrovebank.com); Country (optional) (e.g. India); Functions (optional) (e.g. IT, Finance & Accounting, Customer Support & Service); Context (optional) (e.g. we are sizing our own centre in Hyderabad)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. woodgrovebank.com]
- Country (optional): [one country to focus on, e.g. India; default: all countries]
- Functions (optional): [up to 3 of R&D, IT, Finance & Accounting, Human Resources, Procurement, Customer Support & Service, Supply Chain, Sales & Marketing, Legal; default: IT, Finance & Accounting, Customer Support & Service]
- Context (optional): [e.g. "we are sizing our own centre in Hyderabad"]

STEPS (about 10 lookups)
1. Find the company by website. Check the name returned is the company I meant; if it is a subsidiary, another organisation or a loose match, retry once by name, show both and ask me.
2. Profile: reported headcount, headquarters and industry.
3. Sites, one lookup per function: the top 25 sites for that function with Draup-tracked workforce, job postings in the last 12 months and site tag (headquarters, capability centre, new site). A function that returns nothing has no tracked sites: say so, don't show zero.
4. Build the centre list: sites tagged capability centre (in my Country, if given). If none is tagged, use sites outside the headquarters country with tracked workforce in at least one function and label them "untagged offshore site". One row per metro.
5. Hiring and exits by site: the company's talent flow by metro (in my Country, if given), top 10 by hires, with exits and net.
6. What work is done: for the 2 largest centres, pull the company's job postings there by type of work, top 8, last 12 months.
7. Read each centre, first match wins (editable defaults): "Winding down" = exits at least 3 times hires and 50+ exits; "Growing" = net gain of 20+ moves and hires at least 1.3 times exits; "New" = tagged new site, or postings but no tracked workforce; "Steady" = the rest.

OUTPUT
- Bottom line: 2 sentences: where this company's centres are, what they do, and whether they are growing.
- Recommended next step: who does what, by when, and the number behind it.
- "Centres" table: Metro (country) | Tag | Tracked workforce by function | Hires / exits (flow window) | Read. Largest first, up to 10.
- "Functions by site" table: Function | Top 3 centres with tracked workforce | Postings there (12 months) | Largest non-centre site.
- "Work done there": one line per centre: top 5 types of work with posting counts.
- Gaps: site figures are Draup-tracked, not official headcount, and often undercount; functions I did not ask for are not shown; no cost, lease or legal-entity data; postings show hiring intent, not current work.
- Detail: all sites per function; centres left out; flow for metros 6–10.

RULES
- Say in the first table's caption that site figures are Draup-tracked people, not official headcount.
- Never add function figures into a site total, and never divide a site figure by reported headcount.
- Work type comes from postings: write "appears to", and call under 50 postings at a centre "light evidence" (editable default).
- A subsidiary such as a technology or services arm may hold a country's people: if the profile or flow hints at one, name it and offer to run it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Label headcount as reported or people Draup tracks. Site figures are Draup-tracked site workforce, not official headcount; never compare the two. Company job postings carry no pay; they cover about the last 12 months.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Moves within the company's own group don't count; flag large one-way flows as likely transfers, divestitures or layoff waves. No percentages on fewer than 30 moves.
- Label every location figure city or country.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
From Draup, profile [Company]'s capability centres (optionally in [Country]): the metros tagged as centres, Draup-tracked workforce there for [Functions], job postings in the last 12 months, hires and exits by site over the latest talent-flow window, and the types of work its postings at the two largest centres point to. Say clearly that site figures are Draup-tracked, not official headcount.
```

### Follow-ups

- Run the same profile for [Second company] and line the two companies' centres up by metro.
- For the largest centre, show the 10 job titles posted most in the last 12 months.
- Where do people leaving the [Metro] centre go? List the top 10 destination companies with counts.
- Rerun with Functions set to R&D, Human Resources and Procurement to see the rest of the footprint.

### Tips

- Pick the functions that match the company: add R&D for product and engineering companies, and Customer Support & Service for banks, insurers and telecoms.
- Treat tracked workforce as a floor and a way to rank sites, not as headcount; pair it with hires and postings before quoting it.
- If a centre runs as a separately named subsidiary, run that subsidiary's website too; its people may sit there.
