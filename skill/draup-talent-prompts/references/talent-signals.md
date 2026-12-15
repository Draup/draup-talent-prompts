# Talent signals

Layoffs, centre openings, leadership moves and M&A, with a weekly sweep and signal-to-action plans.

## Weekly talent sweep of my competitors

- **id:** `signals-weekly-sweep`
- **What you get:** A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- **Use it when:** Every Monday, or before a TA leadership stand-up. Use the full sweep for every item across up to 8 competitors, and phone-screen mode when you track up to 4 rivals and want news and hiring numbers in one read. Use "What's new since last week" once you have last week's sweep, "Hiring pace alerts for my watch-list" for a monthly, function-level pace check, "Talent news on one company" for a deeper 90-day read of one company, "Leadership shake-ups at my watch-list" for a quarter's pattern of leadership changes, and "This week's talent moves in my city" when you watch one metro rather than a list of companies.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Competitors (e.g. relebio.com, lamnapharma.com, southridgebio.com, tailspinbio.com); Mode (optional) (e.g. phone screen, hiring pace in United States of America, Sales & Marketing); Window (optional) (e.g. last 14 days); Our locations (optional) (e.g. Boston, Hyderabad, Barcelona); Context (optional) (e.g. we are Northwind Health, competing for clinical research talent)

### Detailed prompt

```text
Act as my talent-market intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Competitors: [up to 8 websites, e.g. relebio.com, lamnapharma.com, southridgebio.com, tailspinbio.com — skip if you ran the start-here prompt]
- Mode (optional): [full sweep (default), or phone screen with hiring pace in a place and function, e.g. United States of America, Sales & Marketing]
- Window (optional): [default last 14 days; up to 30]
- Our locations (optional): [e.g. Boston, Hyderabad, Barcelona]
- Context (optional): [e.g. "we are Northwind Health, competing for clinical research talent"]

STEPS
1. Find each competitor by website and pick the parent, not a subsidiary or sister company. If the name returned isn't the company I meant, retry once by name.
2. Search Draup news for the window in two passes, naming the competitors in each question: (a) layoffs, centre setups and expansions; (b) leadership changes, mergers and acquisitions (5 companies per batch). Rephrase once if a pass is empty or brings back nothing of its own kind (for example no leadership or deal item in pass b).
3. Keep items where the competitor is the actor, named in the headline or highlights. Drop roundups, commentary, product launches, interviews, board seats and re-reported events; re-tag mis-filed items; merge outlets (earliest capture date). Under 3 items left (editable default): widen once to 30 days and say so.
4. Tag each item: Talent release (layoffs, restructuring, closures), Talent competition (new site, hiring plan), Leadership change (VP, function, business-unit or country head) or Deal (acquisitions and outsourcing contracts, including staff transfers: state the talent effect; property or financing: "no talent effect"). Status: confirmed (company or filing), reported (unnamed sources) or unverified (anonymous posts). Mark the last 7 days "New". An item "touches us" when it names one of Our locations or a function we hire for (editable default).
5. Phone screen only: pick each rival's top item (touching us first, then confirmed release or site, talent deal, leadership change). Hiring pace: monthly job postings (last 12 complete months), last 3 months vs the 3 before: Rising +15% or more, Falling −15% or less, else Steady (editable defaults); "spike" if the latest month tops the average plus one standard deviation; a fall after an earlier spike month is "back to normal", not Falling. Watch level, first match wins: Act = a confirmed release or new site that touches us; Watch = any other release or site, Falling, a C-level change or a deal; Quiet = the rest.

OUTPUT
- Bottom line: 2 sentences: the most important move and what it means for our hiring.
- Recommended next step: one action with an owner and a date and the item behind it.
- Full sweep: "Signals this period": Date | Competitor | Type | What happened (as reported) | So what for us; up to 6, releases and competition first. Then leadership counts (competitor, level, direction) and "Quiet" competitors.
- Phone screen: "This week's brief": Rival | Top item (date, status) | Hiring pace | Leaders hired/promoted/left | Watch level, Act first; then up to 2 "Act on this week" bullets.
- Gaps: news shows announced moves only; postings are ads, not hires.
- Detail: other and unverified items, denials, monthly counts, drops by reason.

RULES
- Reported and unverified items never set Act or the bottom line; show any denial.
- Under 30 postings a month: counts only, "too few to call"; no postings: "unknown".
- Multi-year targets carry their year.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and function to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling, else write "Not in Draup".
- Put the window and unit on every number (e.g. "jobs cut, as reported, captured 16 Nov"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (14 days here, up to 365). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job cuts are "as reported"; if sources conflict, say so.
- Leadership news is counts only; never output individuals' names, profiles or contact details.
- Keep to about 450 words (350 in phone screen) including tables, at most 2 tables up front (5 columns, 10 rows). Show top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Weekly Draup sweep of [Competitors], last [14] days: layoffs, new sites, leadership changes (counts only) and deals, deduplicated, with a 'so what' for [Our locations]. Phone-screen mode: up to 4 rivals, hiring pace, watch level.
```

### Follow-ups

- Now run "Turn a news item into actions" for the most important item in this sweep.
- Run this again in phone-screen mode for our top 4 rivals, with hiring pace for Sales & Marketing in the United States of America.
- Check the unverified items in this sweep with "Is this layoff rumour real?".
- Next Monday, paste this sweep into "What's new since last week" so I only see what changed.
- Turn this sweep into five bullets for our TA leadership email. Check your Draup licence before publishing Draup data externally.

### Tips

- Save your talent competitors once with the start-here prompt, then this runs every Monday with no edits.
- A quiet fortnight is common for any one company; the value is in the pattern over several weeks.
- Phone-screen mode works best with four rivals; at technology companies most engineers sit under ER&D rather than IT, so pick the function where your competition really is.
- Rumours travel fast in big-company news; an item marked unverified is worth watching, not a campaign, until the company or an official filing confirms it.

## Hiring pace alerts for my watch-list

- **id:** `signals-hiring-pace-alerts`
- **What you get:** For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it.
- **Use it when:** Monthly, in the first week of the month, for your talent competitors or key clients. Use "What's behind a rival's hiring surge" for a deep dive on one company, and "Weekly talent sweep of my competitors" for weekly news (its phone-screen mode adds a quick pace read for up to 4 rivals).
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Companies (e.g. lamnapharma.com, relebio.com, litwareservices.com); Location (optional) (e.g. India); Function (optional) (e.g. Sales & Marketing); Context (optional) (e.g. we hire field sales staff in the US)

### Detailed prompt

```text
Act as my hiring-market monitor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [up to 6 websites (the first pass checks 4, then offers the rest), e.g. lamnapharma.com, relebio.com, litwareservices.com — skip if you saved a watch-list with the start-here prompt]
- Location (optional): [a country or metro, e.g. India; default all locations]
- Function (optional): [e.g. Sales & Marketing, ER&D (engineering and research, where most software engineers sit), IT, Finance & Accounting, Human Resources; default all]
- Context (optional): [e.g. "we hire field sales staff in the US"]

STEPS
1. Find each company by website, pick the parent and use Draup's exact name; if the name returned is not the company I meant, retry once by name. Resolve Location and Function to Draup's exact names. Say which names were used.
2. For each company, pull its monthly job postings for the last 12 months (narrowed to Location and Function if given), with the company's own monthly average and spread (standard deviation). Use complete calendar months only; never compare the part-months at each end.
3. Set an alert for each company:
   - Surge: the latest complete month is above the 12-month average plus one standard deviation.
   - Slowdown: it is below the average minus one standard deviation.
   - Trend: the last 3 complete months against the 3 before: Rising at +15% or more, Falling at −15% or less, otherwise Steady. If the earlier 3 months include a month above average plus one standard deviation, call a fall "back to normal", not Falling.
4. For every company with a Surge, Slowdown, Rising or Falling flag, pull its postings by business function (Location only, not Function) with the monthly trend, and name the 1–2 functions whose last 3 months moved most against the 3 before (count and %).
5. For flagged companies only, run one news search over the last 90 days (layoffs, centre setups and expansions, mergers and acquisitions) to find a likely reason. Keep items where the company is the actor; merge duplicates.
6. Write one line per company: the alert, the driver and the likely reason (or "no reason found in Draup news").

OUTPUT
- Bottom line: 2 sentences: which companies changed pace and what that means for competition for our talent.
- Recommended next step: one action with an owner and a date (e.g. "Sourcing lead targets the slowing company's sellers") and the number that justifies it.
- "Pace alerts": Company | Latest month postings (vs monthly average) | Alert | 3-month trend | Driver (function or news). All companies, flagged first.
- "What's behind the moves": up to 4 bullets, each fact → implication for us.
- Gaps: postings are job ads, not hires; reposts inflate counts; check offer declines and applicants from these companies.
- Detail: each flagged company's monthly counts, average, spread and function table; the current month to date.

RULES
- Thresholds are editable defaults: one standard deviation for Surge and Slowdown, ±15% for the 3-month trend.
- A single-month spike that reverses the next month is noise unless the 3-month trend agrees; say so.
- Under 30 postings a month on average, show counts only: no percentages, no Surge, Slowdown or trend label; write "too few to call".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Oct 2026"; "postings, Aug–Oct vs May–Jul"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings cover the last 12 months, carry no pay and are not headcount. Growth uses complete months from two explicit windows.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Monthly Draup pace check for [Companies] (optional [Location], [Function]): last complete month's postings vs each company's 12-month normal, 3-month trend, the function driving it and any news explaining it; flag surges and slowdowns.
```

### Follow-ups

- For the company with the biggest slowdown, run "Turn a news item into actions" on its most recent layoff story.
- Show the same alerts for India only and tell me which companies behave differently there.
- Which job titles is the surging company posting most in the last 90 days?
- Turn the pace table into a one-slide summary for our monthly talent review. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it on the same watch-list every month; a company's own normal is a better yardstick than comparing big and small employers.
- Add a Function when you only compete for one kind of talent; whole-company totals can hide a sharp drop in, say, sales hiring.
- A slowdown alongside layoff news often marks a good moment to recruit from that company; a surge often means you'll meet them on candidates' shortlists.
- At technology companies most engineers sit under ER&D rather than IT; check ER&D before concluding a rival has stopped hiring engineers.

## New roles my rivals started posting

- **id:** `signals-new-rival-roles`
- **What you get:** For up to 4 rivals: the role themes that appeared in the last 30 days' job postings but not in the 90 days before, or that suddenly doubled, with example titles and any news that explains them.
- **Use it when:** Monthly, or when you sense a rival is building something new, because new job titles often show up before any news story. Use "Hiring pace alerts for my watch-list" for overall posting volume against each rival's normal, and "Weekly talent sweep of my competitors" for announced events such as cuts, sites and deals.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Rivals (e.g. contosocloud.com, proseware.com, cohosoftware.com); Place (optional) (e.g. India); Function (optional) (e.g. ER&D); Windows (optional) (e.g. last 30 days vs the 90 days before); Context (optional) (e.g. we are building a cloud security team in Hyderabad)

### Detailed prompt

```text
Act as my competitor-hiring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 4 websites, e.g. contosocloud.com, proseware.com, cohosoftware.com — skip if you saved a watch-list with the start-here prompt]
- Place (optional): [one country or metro, e.g. India or Bengaluru; default all locations]
- Function (optional): [e.g. ER&D (engineering and research), Sales & Marketing, IT; default all]
- Windows (optional): [new = last 30 days, compared with the 90 days before; editable default]
- Context (optional): [e.g. "we are building a cloud security team in Hyderabad"]

STEPS
1. Find each rival by website, pick the parent and use Draup's exact name; if the name returned is not the company I meant, retry once by name. Resolve Place and Function to Draup's exact names. Say which names were used.
2. For each rival, pull the top 25 job titles in its postings over the last 30 days, narrowed to Place and Function if given.
3. Group near-identical titles into themes: keep the core role words and drop level codes, team names and product suffixes. Keep themes with at least 3 postings in the 30 days (2 for a metro); single postings never count.
4. For each rival, run one check of the previous 90 days with up to 10 theme phrases as the title filter (same Place and Function). Earlier titles containing those words come back. Label each theme, first match wins:
   - New: no earlier title contains the theme's words.
   - Stepped up: earlier titles exist, but the 30-day count is at least double the earlier monthly average (90-day count ÷ 3).
   - Otherwise routine: drop it.
   Themes past the first 10 are "not checked"; say so.
5. One news search over the last 90 days for the rivals with at least one New theme (centre setups, acquisitions, new units), to find a likely reason.
6. Read across rivals: any theme New or Stepped up at 2 or more rivals is a market move, not one company's plan.

OUTPUT
- Bottom line: 2 sentences: what our rivals started hiring for and what it means for our hiring plan.
- Recommended next step: one action with an owner and a date and the count that justifies it.
- "New roles by rival": Rival | Theme (New or Stepped up) | Postings (last 30 days vs previous 90) | Example title | Likely reason (news, or "no reason found in Draup news"). New first, up to 10 rows.
- "Across rivals": up to 3 bullets on shared themes, each fact → implication for us; write "No shared themes" if none.
- Gaps: postings are job ads, not hires; a title can be new because its wording changed; check recruiter intelligence.
- Detail: each rival's 30-day title list with counts and the routine themes.

RULES
- The theme and Stepped-up thresholds are editable defaults.
- If the same role appears earlier under different wording, it is not New; when unsure, label it "possibly new" and give both titles.
- Under 10 postings for a rival in the 30 days, show the titles only and write "too few to call" for that rival.
- Never turn posting counts into a headcount or team-size estimate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company, place and function I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, 30 Oct–28 Nov 2026"; "postings, previous 90 days"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings carry no pay and are not headcount.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Rivals] (optional [Place], [Function]), find role themes in Draup job postings from the last 30 days that weren't posted in the 90 days before, or that doubled; give example titles, counts and any news explaining them.
```

### Follow-ups

- For the biggest New theme, run "Talent news on one company" on that rival to see what it is building.
- Show the same check for Bengaluru only and tell me which themes are local to that city.
- Which skills do the postings in the top New theme ask for, compared with our own job description for the closest role?
- Turn the across-rivals themes into three bullets for our monthly talent review. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it on the same rivals each month and keep last month's list; a theme that stays New-then-Stepped-up for two months is usually a real build-out.
- Add a Function when you only compete for one kind of talent; whole-company title lists are dominated by sales and engineering.
- Metro-level title counts are often thin; start with the country, then narrow to a city for the themes that matter.
- Titles at large companies carry team names and level codes; group them by role before deciding something is new.

## Layoff tracker for an industry or region

- **id:** `signals-layoff-tracker`
- **What you get:** A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.
- **Use it when:** Monthly, or when layoff headlines in your sector pile up and leadership asks what is going on. Use "Talent affected by recent layoffs" instead when you are filling a specific role and want sourcing targets or the timing of each release, and "Industry shifts that change our plan" for a full planning view.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Industry (optional) (e.g. IT Services); Place (optional) (e.g. India); Window (optional) (e.g. last 90 days); Our company (optional) (e.g. Contoso Retail); Context (optional) (e.g. we run a technology centre in Bengaluru)

### Detailed prompt

```text
Act as my labour-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry (optional): [e.g. IT Services; give an Industry, a Place or both]
- Place (optional): [a country, region or metro, e.g. India]
- Window (optional): [default the last 90 days; up to 365]
- Our company (optional): [e.g. Contoso Retail; its own news is left out]
- Context (optional): [e.g. "we run a technology centre in Bengaluru"]

STEPS
1. Resolve Industry and Place to Draup's exact names and say which were used.
2. Search Draup news for layoffs in the window, filtered by Industry and Place (up to 20 items), phrased as single-company job cuts or layoff notices. If roundups fill half the rows, run one more search phrased as a company filing a layoff notice at a named site. If fewer than 5 events survive step 3 (editable default), widen once (drop the Industry, or extend the window to 180 days) and say which.
3. Clean before counting. One event = one company's announcement: merge outlets, keeping the earliest capture date. Drop multi-company roundups and "layoff tracker" articles (list the companies they name as uncounted "leads to check"), recaps of earlier-year cuts, stories where the tagged company is not the one cutting, and commentary. List performance-improvement plans, hiring freezes and redeployment-only stories separately as "soft signals".
4. For each event note: jobs cut as reported (number or % of staff), functions, sites, timing (immediate, phased to a stated year, voluntary), reason (cost, AI, restructuring, closure, deal) and capture date. If outlets differ, show the range.
5. For the 4 biggest cutters (rank undisclosed cuts by company size), find the company (parent; if the name returned differs, retry by name) and pull its monthly job postings in Place (or globally), complete months only. Compare the latest month with the average: "still hiring" (at or above average), "holding" (up to 20% below), "hiring slowed" (more than 20% below; editable default), or "no postings data". If one month is above average plus one standard deviation, say it inflates the average.
6. Themes: functions cut most, most common reasons, cities named.

OUTPUT
- Bottom line: 2 sentences: how heavy the cutting is in this market and what it means for our hiring and retention.
- Recommended next step: one action with an owner and a date (e.g. "TA lead opens a talent community for affected engineers") and the event that justifies it.
- "Layoff ledger": Date | Company | Jobs cut, as reported | Functions and sites | Timing. Top 10 by size.
- "Cutting but still hiring?": Company | Postings, latest month vs monthly average | Read.
- "Themes": 3 bullets (functions, reasons, cities).
- "What it means for us": 2 bullets: talent becoming available, and any retention or brand risk for our staff.
- Gaps: news gives no structured layoff counts; announced cuts are plans, not exits; check applications from these companies and our attrition.
- Detail: soft signals; leads to check; dropped items by reason (counts); window and filters.

RULES
- Never add events up into a market total unless every figure is distinct and confirmed; label any sum "sum of reported figures".
- Voluntary schemes and multi-year plans release people slowly: mark them "slow release" (editable default: phased beyond 6 months).
- Use respectful wording ("affected employees").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, industry and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs cut, as reported, captured Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup layoff tracker for [Industry] in [Place], last [90] days: deduplicated ledger with jobs cut as reported, functions, sites and timing, whether the top cutters are still hiring, themes, and what it means for our plan.
```

### Follow-ups

- Run "Talent affected by recent layoffs" for Data Engineer in the same place, using the top three cutters.
- Extend the ledger to the last 12 months and show which companies cut more than once.
- Which functions in our own company overlap with the functions being cut here?
- Turn the ledger and themes into a half-page note for our CHRO. Check your Draup licence before publishing Draup data externally.

### Tips

- Give both an industry and a place when you can; a place alone pulls in every sector and makes the ledger noisy.
- Cutting and hiring at the same time is common: companies often cut one skill set while recruiting another, so read the functions, not just the totals.
- Phased programmes mean most affected employees may still be in post for months; time outreach to the phases, not the headline.

## Centre openings by industry or place

- **id:** `signals-industry-centres`
- **What you get:** New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise.
- **Use it when:** Quarterly, or before a site-strategy or GCC review; monthly for a country or city where you hire or plan to. Give an industry, a place or both. Use "Map a company's sites and new locations" instead to follow 2–3 named competitors in depth, "Industry peers with centres in a city" for who already runs a centre there, "Monthly watch on our candidate cities" to track 2–4 shortlisted cities each month, and "Newly funded companies near my hubs" for smaller local employers.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Industry (optional if you give a place) (e.g. Banking & Financial Services); Place (optional if you give an industry) (e.g. India, or a city such as Hyderabad); Window (optional) (e.g. last 6 months); Centre types (optional) (e.g. technology, engineering, delivery, shared services); Our cities (optional) (e.g. Hyderabad, Manila); Our company (optional) (e.g. Contoso Retail); Context (optional) (e.g. we plan a second centre in 2027)

### Detailed prompt

```text
Act as my location-signals analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry (optional if you give a place): [e.g. Banking & Financial Services]
- Place (optional if you give an industry): [a country or city, e.g. India or Hyderabad; default worldwide]
- Window (optional): [default 6 months, as openings are sparse; up to 12]
- Centre types (optional): [default capability, technology, engineering, delivery, shared-services and contact centres, and hiring regional headquarters]
- Our cities (optional): [e.g. Hyderabad, Manila]
- Our company (optional): [e.g. Contoso Retail; left out]
- Context (optional): [e.g. "we plan a second centre in 2027"]

STEPS
1. Resolve Industry and Place to Draup's exact names and say which were used.
2. Search Draup news for centre setups and expansions in the window, filtered by Industry, Place or both. Fallbacks, once each, said aloud: a narrow industry with no results → its broader industry; a city with no results → its country, keeping that city's items; under 5 kept after step 3 → one broader search (centres in Place without the industry filter, keeping Industry companies; or any office opening in Place).
3. Keep only Centre types. Drop factories and manufacturing expansions, warehouses, branches, sales-only offices, client and training centres, clinics, showrooms, unstaffed data centres, community hubs, treasury or licence-only offices, job-ad stories with no new site, and earlier-year stories. List renamed centres as "rebrands".
4. Note company (the actor, in the headline or highlights), city, type, seats or jobs as reported (with target year), skills named and capture date; merge outlets, keeping the earliest date.
5. Ramp check, up to 4 largest: find the parent company (retry by name if the match differs); pull its monthly job postings in that city, last 12 months, complete months only. First match wins: Not yet visible = under 5 in total; Started = none before the last 6 months; Ramping = last-6-month average at least double the earlier one and at least 5 a month; Slowing = under half the earlier average; Steady = the rest. If it already had a site there, say Steady can't separate the new centre.
6. For the 2 biggest Ramping or Started centres (else the 2 largest), pull the top 8 titles posted there (last 12 months).
7. Count kept centres by city, flagging Our cities. With a Place, also count layoff stories there (talent coming onto the market).

OUTPUT
- Bottom line: 2 sentences: who is building where and what it means for talent competition in our cities.
- Recommended next step: one action with an owner and a date and the number behind it.
- "New and expanded centres": Date | Company | City | Type and size (as reported) | Ramp. Up to 10, newest first.
- "City heat": City | Centres | Companies | Overlap with our cities. One city: 3 "What it means" bullets instead.
- Gaps: no leases, incentives or plans beyond the article; announced seats are capacity, not hires.
- Detail: top titles for the biggest ramps; rebrands; layoff count; filtered-out counts by reason.

RULES
- Ramp thresholds are editable defaults; under 30 postings in total, show counts, not percentages.
- Multi-year targets carry their year (e.g. "1,000 seats by 2030"); one-outlet numbers are "single source".
- A Ramping centre in one of Our cities that names skills we hire for is "direct competition".
- Never name people quoted in articles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, industry and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling, else write "Not in Draup".
- Put the window and unit on every number (e.g. "job postings in Hyderabad, monthly average, May–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (6 months here, up to 365 days). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Seat and job numbers are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup scan of new or expanded capability, technology and shared-services centres by [Industry] companies and/or in [Place], last [6] months: seats as reported, whether hiring there has started, city heat vs [Our cities].
```

### Follow-ups

- For the hottest city, run "One-page city talent profile" and tell me how much room is left in the talent pool.
- Repeat the scan for Life Sciences and show which cities appear in both industries.
- Run the same scan for a second country and compare the two on centres announced and ramps.
- Which of these companies' new centres post the same job titles we hire for in our own centre?
- Turn the centre table into a one-slide market update for our site leadership. Check your Draup licence before publishing Draup data externally.

### Tips

- News on new centres is mixed with branches, factories, warehouses and showrooms; the filter step matters more than the search, and the filtered-out counts show how much noise there was.
- The hiring check tells you whether an announcement is real yet: postings often start months before or after the press release.
- Run it for your own industry and one neighbouring industry; centres from adjacent sectors compete for the same engineers and analysts.
- Use a 6-month window for momentum and 12 months for a market-entry review; search a city rather than the country when you care about one metro.

## Talent news on one company

- **id:** `signals-company-news`
- **What you get:** A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- **Use it when:** Before you pitch candidates from or to a company (or your own employer before a hiring push, to see what candidates are reading), brief a hiring manager about a rival, or prepare for an executive interview. Use "Weekly talent sweep of my competitors" to scan several companies at once, and "Recruit from one target company" for a full sourcing plan.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Company (e.g. wingtipservices.com); Window (optional) (e.g. last 90 days); Focus (optional) (e.g. engineering talent in Hyderabad); Context (optional) (e.g. we are recruiting senior delivery managers from IT services firms)

### Detailed prompt

```text
Act as my talent-intelligence researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. wingtipservices.com]
- Window (optional): [default the last 90 days; up to 365]
- Focus (optional): [a function, skill or city, e.g. engineering talent in Hyderabad]
- Context (optional): [e.g. "we are recruiting senior delivery managers from IT services firms"]

STEPS
1. Find the company by website, pick the parent (not a subsidiary, brand or sister company) and use Draup's exact name; if the name returned is not the company I meant, retry once by name. Say which name was used.
2. Pull the company's trending news (up to 10 items from the last 90 days) and run one talent-news search for the window: layoffs, centre setups and expansions, leadership changes, mergers and acquisitions (up to 20 items; if all 20 come back, say older items may be missing).
3. Clean: keep items where the company is the actor and appears in the headline or highlights. Drop roundups naming many firms, charity programmes, rankings and awards, stock commentary, former executives' opinions, stories about another company filed under this one, and earlier-year figures presented as new. Merge the same story from several outlets. Flag sister companies, joint ventures and separately listed units.
4. Sort kept items into: Hiring and growth (hiring targets, campus plans, new or expanded sites); Cuts and restructuring; Leadership (level + function + direction: hired, promoted or left; not board seats; never names); Deals; Workforce policy (skills shifts, visas, return to office, pay) if any. If I gave a Focus, put items that touch it first and mark the rest "outside Focus".
5. Pull the company's monthly job postings for the last 12 months, complete months only (in the Focus city if given), and compare the latest complete month with their average.

OUTPUT
- Bottom line: 2 sentences: what is changing at this company and what it means for recruiting from it or competing with it.
- Recommended next step: one action with an owner and a date (e.g. "Recruiter leads outreach to its delivery managers this month") and the item that justifies it.
- "What changed": Date captured | Type | What happened (figures as reported) | Talent implication. Up to 8, Focus items first.
- "Hiring pace": one line: latest complete month's postings vs the monthly average, with the months; under 30 a month, counts only.
- "Talking points": 3 bullets for a candidate conversation or a leadership update, each fact → implication.
- Gaps: news covers announced moves only; ask candidates about morale, pay and unannounced team changes.
- Detail: dropped items by reason (counts); window; trending items kept.

RULES
- Company-reported headcount, attrition and hiring targets quoted in news are "as reported by the company", not Draup measurements.
- Show multi-year targets with their year.
- A hiring target paired with cuts in another area is a skills shift, not a contradiction: say which skills are rising and which falling.
- An item based only on anonymous forum or social-media posts is "unverified": label it, keep it out of the bottom line, and show any company denial beside it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Oct 2026"; "seats, as reported"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Leadership news is reported as counts by level, function and direction only. Never output individuals' names, profiles or contact details; never infer gender, ethnicity, age or other protected traits.
- Company job postings carry no pay and are not headcount.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup 90-day talent news digest for [Company] (focus: [Focus]): hiring plans, new sites, cuts, leadership changes (counts only) and deals, noise removed, against its current hiring pace, plus three talking points.
```

### Follow-ups

- Run "Turn a news item into actions" on the most important item for our hiring.
- Now do the same digest for its two closest rivals and compare the hiring signals side by side.
- Draft a 90-word outreach message to engineers at this company that uses the talking points without mentioning layoffs. Check your Draup licence before publishing Draup data externally.
- Which job titles is this company posting most in the Focus city over the last 90 days?

### Tips

- Large companies generate a lot of noise (rankings, charity, stock notes); expect half the raw items to be dropped, and check the Detail section if something you expected is missing.
- Add a Focus city or function to bring the items that matter for your search to the top.
- In candidate conversations, lead with growth and scope rather than with a company's cuts; candidates often know more about their employer's news than you do.

## Turn a news item into actions

- **id:** `signals-signal-to-action`
- **What you get:** For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners.
- **Use it when:** The day a headline lands that could help or hurt your hiring. Use "Is this layoff rumour real?" first when the item is a forum or social post, "Talent affected by recent layoffs" when you start from a role and want every recent cut, and "Talent news on one company" for the full picture before deciding what to act on.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** News item (e.g. A large pharma rival cuts 300 US field sales roles in respiratory and immunology); Our roles (e.g. pharmaceutical sales representative, sales specialist, key account manager); Place (optional) (e.g. United States of America); Our position (optional) (e.g. we recruit from them); Context (optional) (e.g. we are Northwind Health, hiring 40 field sales staff)

### Detailed prompt

```text
Act as my talent-strategy adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- News item: [paste the headline, e.g. "A large pharma rival cuts 300 US field sales roles in respiratory and immunology"]
- Our roles: [up to 3 roles, written as the job titles people hold, with variants, e.g. pharmaceutical sales representative, sales specialist, key account manager]
- Place (optional): [default the place named in the news]
- Our position (optional): [we recruit from them / we compete with them / both; default both]
- Context (optional): [e.g. "we are Northwind Health, hiring 40 field sales staff"]

STEPS
1. Identify the company (by website or name; pick the parent and check the name returned is the company in the news), the event type and the place.
2. Confirm the item: search Draup news for the company and event type over the last 90 days (up to 365 if older). Report Confirmed, Confirmed with different numbers (show the range) or Not found (carry on, labelling the plan "unverified"). Note timing, functions, sites and any reassignments.
3. Classify: Talent release (layoff, closure, restructuring), Talent competition (new site, hiring plan, funding), Leadership change, or Deal.
4. Size the talent at stake, as counts only:
   - Release: people currently holding Our roles' titles at the company in Place (Draup's talent-pool profiles; total only, no gender split) and the top 5 metros where they sit.
   - Competition: the company's monthly postings in Place (last 12 complete months) and top 8 posting titles, marking overlaps with Our roles.
   - Leadership or Deal: the posting trend in the affected function.
5. Hiring context: the company's postings by function; compare the last 3 complete months with the 3 before for the affected function; say if a spike in the earlier 3 months (above average plus one standard deviation) inflates the fall.
6. Build a 30-day plan of 3–5 actions, each with an owner, a timing and the number behind it. Release: targeted outreach and a talent community timed to the phases. Competition: retention and pay checks for exposed teams, faster offers. Leadership: watch for a strategy reset. Deal: plan for a recruiting window after close.

OUTPUT
- Bottom line: 2 sentences: the event and whether it is an opportunity or a threat for our hiring.
- Recommended next step: one action with an owner and a date, and the number that justifies it.
- "Signal check": Status | Event | Numbers, as reported | Timing | Sources.
- "Talent at stake": Measure | Figure | Window and unit.
- "30-day plan": Action | Owner | When | Why (data point).
- Gaps: Draup can't show who is affected or when people leave; profile counts are current staff, not those affected.
- Detail: top metros, posting titles, function trend.

RULES
- A figure from one outlet that is far above the others is "single source, unconfirmed" and stays out of the bottom line.
- Use respectful wording ("affected employees"); lead outreach with the opportunity.
- Under 30 matching profiles at the company in Place, say the pool is thin (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, title, company and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details; never infer gender, ethnicity, nationality, age or other protected traits. Never divide a count from one list by a count from another.
- Company job postings carry no pay and are not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Turn this news into actions with Draup: [News item]. Confirm it, classify it, size the talent at stake for [Our roles] in [Place] (counts only), check the company's hiring in that function, and give a dated 30-day plan with owners.
```

### Follow-ups

- Draft a 90-word outreach message for affected employees that leads with our opportunity and never mentions the layoff. Check your Draup licence before publishing Draup data externally.
- Run "Pay range for one role and city" for our main role in the top metro so the offer is ready.
- Add the company to my watch-list and include it in next Monday's "Weekly talent sweep of my competitors".
- What other companies employ people with these titles in the same metros?

### Tips

- Paste the headline exactly; the confirmation step will tell you if Draup's sources carry different numbers.
- Give job titles people actually hold (several variants help); the talent count is only as good as the titles you give.
- Rival openings are threats as much as layoffs are opportunities: a new centre in your city often shows up in your attrition a few months later.

## Deals that move talent in my market

- **id:** `signals-deals-that-move-talent`
- **What you get:** Recent acquisitions, mergers and take-privates in your industry or watch-list ranked by talent impact, with the acquired company's size and hiring trend, the deal type and the likely recruiting window or retention risk for you.
- **Use it when:** Monthly, or when a big deal hits your sector. Use "Talent risk after a rival's acquisition" instead for a deep, before-and-after look at one deal that closed at least 6 months ago.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Industry or watch-list (e.g. Life Sciences, or southridgebio.com, tailspinbio.com, relebio.com); Window (optional) (e.g. last 90 days); Talent we want (optional) (e.g. clinical development and medical affairs); Context (optional) (e.g. we are Northwind Health, a mid-size specialty pharma)

### Detailed prompt

```text
Act as my M&A talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry or watch-list: [an industry, e.g. Life Sciences, or up to 5 company websites, e.g. southridgebio.com, tailspinbio.com, relebio.com]
- Window (optional): [default the last 90 days; up to 365]
- Talent we want (optional): [e.g. clinical development and medical affairs]
- Context (optional): [e.g. "we are Northwind Health, a mid-size specialty pharma"]

STEPS
1. Resolve the industry, or find each watch-list company by website (parent; if the name returned differs, retry by name).
2. Find deals: search Draup news for mergers and acquisitions in the window, filtered to the industry or to the watch-list companies (up to 20 items). For a watch-list, also pull the first 3 companies' acquisitions from the last year in Draup's deals table (date, target, intent, size; may include unclosed deals).
3. Clean to one row per deal: merge outlets; drop roundups, adviser and law-firm stories, investor commentary, licensing or research partnerships filed as deals, property, financing and asset-only deals (e.g. sale-leasebacks, land, spectrum), mergers of a company's own subsidiaries (list as "internal reorganisation"), and old deals re-reported. Note the status: announced, pending approval or completed.
4. Find each target's Draup company profile and check it is the company in the story (business, headquarters); if not, write "target not in Draup" and use none of its figures. Rank deals by target size (reported headcount), then by deal value as reported. Keep the top 6.
5. For the top 3 targets with a matching profile: reported headcount, headquarters, and its top 3 functions in postings with the last 3 complete months vs the 3 before.
6. Type each deal and read the talent effect:
   - Capability buy (smaller specialist target): key people are retention-sensitive; recruiting window opens as integration starts. An acqui-hire (whole team hired) opens a window when retention terms end.
   - Scale or consolidation (overlapping businesses): duplicated roles are at risk, often 6–18 months after close.
   - Private-equity take-private: cost focus; watch support functions.
   - Divestiture or spin-off: a new employer brand and uncertainty.
   Then give our likely recruiting window and the retention risk if the buyer is a talent competitor.

OUTPUT
- Bottom line: 2 sentences: which deal matters most for our talent and why.
- Recommended next step: one action with an owner and a date (e.g. "TA lead builds a pipeline of the target's medical affairs staff before integration") and the figure that justifies it.
- "Deals with talent impact": Date | Buyer → Target | Size, as reported | Target headcount (reported) | Type and status. Up to 6.
- "Talent read": Target | Postings, last 3 months vs previous 3 | Main functions hiring | Window for us | Risk. Top 3.
- Gaps: Draup can't show retention bonuses, integration plans or which teams will be cut; announced deals can fail.
- Detail: all deals found, internal reorganisations, dropped items by reason; window.

RULES
- Windows are directional, editable defaults; never present them as dates.
- Deal values are as reported, in the currency reported; leave missing sizes blank.
- Mark announced-only deals in every row.
- Never name advisers, executives or other people from articles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and industry to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Aug–Oct vs May–Jul 2026"; "deal value, USD, as reported"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them. Company job postings carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup scan of deals in [Industry or watch-list], last [90] days: ranked by talent impact, with acquired company size and hiring trend, deal type, recruiting window and retention risk for [Talent we want].
```

### Follow-ups

- In 6 months, run "Talent risk after a rival's acquisition" on the biggest deal here to see whether people are leaving.
- Which job titles does the top target post most, and where?
- Add the buyers to next Monday's "Weekly talent sweep of my competitors".
- Write a short briefing for our CHRO on the top deal and our recruiting window. Check your Draup licence before publishing Draup data externally.

### Tips

- Industry-wide scans surface many small deals; a watch-list of your talent competitors and target companies gives a tighter, more useful list.
- The acquired company's hiring often keeps going until integration starts; a sudden drop in its postings can be the first visible sign.
- Watch for deals among your own talent competitors as well as targets: consolidation can unsettle their staff and open a recruiting window.
- Draup sometimes links a deal story to a different company with a similar name; the profile check in the steps catches it, so trust "target not in Draup" over a mismatched figure.

## What changed this month for my role

- **id:** `signals-role-market-monthly`
- **What you get:** A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.
- **Use it when:** At the start of each month for your top 2–3 roles, or before a monthly hiring review. Use "Is demand rising or falling?" instead for a 12-month trend without the employer moves, and "Who is hiring this role most" for a full ranked list of hirers.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. United Kingdom); Month (optional) (e.g. last complete month); Context (optional) (e.g. we are hiring 12 data analysts in Manchester and London)

### Detailed prompt

```text
Act as my recruiting-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Analyst]
- Place: [a country or metro, e.g. United Kingdom]
- Month (optional): [default the last complete month]
- Context (optional): [e.g. "we are hiring 12 data analysts in Manchester and London"]

STEPS
1. Resolve Role to Draup's role name and Place to Draup's place name, and say which were used.
2. Pull monthly job postings for the role in Place for the last 15 complete months and put them in month order. Work out: the Month vs the month before; the Month vs the same month a year earlier; and the last 3 months vs the same 3 months a year earlier.
3. Pull the top 25 posting companies for two windows: the last 90 days and the 90 days before. Remove job boards, aggregators and community job sites; set staffing, search and recruitment firms aside in their own line; merge duplicate names and units of one group. From the in-house employers left, find (editable defaults): new entrants (in the top 10 now, not in the earlier top 25), climbers (+30% or more), fallers (−30% or more) and drop-outs (in the earlier top 10, not in the current top 25). If no in-house employer reaches 20 postings in either window, skip these labels and rank in-house employers by combined count; say what share of all postings the top 25 holds.
4. Staffing share: staffing and search firms' share of top-25 postings in each window.
5. Run one news search over the last 90 days (layoffs, centre setups and expansions, mergers and acquisitions) for up to 5 companies (top in-house hirers, then fallers) to explain the moves. Keep items where the company is the actor; merge duplicates.

OUTPUT
- Bottom line: 2 sentences: is the market for this role heating up or cooling, and what it means for our time to hire.
- Recommended next step: one action with an owner and a date (e.g. "Recruiter targets the falling employer's analysts") and the number that justifies it.
- "The numbers": Measure | Value | Change. Rows: postings in the Month; vs the month before; vs a year earlier; last 3 months vs a year earlier.
- "Employers on the move": Company | Postings, last 90 days | Previous 90 days | Change | Why (news, if any). Up to 8 in-house employers.
- "Staffing and search firms": one line with their share in both windows and the top 3 names.
- Gaps: postings are ads, not hires; Draup has no applicant volumes or time-to-fill.
- Detail: the 15-month series; both top-25 lists before cleaning.

RULES
- Under 20 postings in either window, show the counts and no % change (editable default).
- The current part-month is never compared; say "to date" if you show it.
- A company that appears in only one window's top 25 is shown as "not in top 25" in the other, never as zero.
- A layoff at a hirer explains a fall only if dated inside the windows.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings, Oct 2026"; "postings, 30 Aug–27 Nov 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth comes from two explicit windows.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Monthly Draup brief for [Role] in [Place]: postings last month vs prior month and a year ago, in-house employers stepping up or pulling back (last 90 vs previous 90 days), staffing-firm share, and the news behind the moves.
```

### Follow-ups

- Run the same brief for London only and tell me whether it differs from the national picture.
- For the biggest climber, run "Talent news on one company".
- Which skills are the climbers asking for that the fallers were not?
- Turn this into a four-line update for our hiring managers. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it on the same day each month so the windows line up and the changes are comparable.
- In many markets job boards and staffing firms fill the top of the list; that's why the brief pulls 25 companies and cleans them before ranking.
- A big employer pulling back is often your best recruiting moment for that role; pair this with an outreach campaign in the same week.

## Trigger events that create staffing demand

- **id:** `signals-agency-triggers`
- **What you get:** For staffing, RPO and search firms: a scored list of prospect companies in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with the evidence, an opening angle and the rival suppliers already posting for those roles.
- **Use it when:** Weekly or monthly for business development planning. Use "What changed this month for my role" instead when you want the market picture for one role rather than prospects, and "A client's hardest roles to fill" once you have a client to pitch. In-house teams watching new local employers should use "Newly funded companies near my hubs".
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Market (e.g. Toronto); Roles we place (e.g. Software Development Engineer, Data Engineer); Industry focus (optional) (e.g. Banking & Financial Services); News window (optional) (e.g. last 60 days); Our firm (optional) (e.g. Tailspin Talent Partners); Context (optional) (e.g. we place contract developers)

### Detailed prompt

```text
Act as my business-development analyst for a staffing and recruitment firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market: [a metro or country, e.g. Toronto]
- Roles we place: [up to 2 roles on the first pass, e.g. Software Development Engineer, Data Engineer]
- Industry focus (optional): [e.g. Banking & Financial Services]
- News window (optional): [default the last 60 days; up to 365]
- Our firm (optional): [e.g. Tailspin Talent Partners; left out of all lists]
- Context (optional): [e.g. "we place contract developers"]

STEPS
1. Resolve Market and each role to Draup's exact names.
2. Demand triggers: pull the top 25 companies posting for the roles in Market for the last 90 days and the 90 days before. Remove job boards and aggregators; merge units and regional brands of one group (a health system's regional hospital brand counts as the parent). Set staffing, RPO, recruitment, travel-nurse and IT-services vendors and job marketplaces aside as "rival suppliers". From the employers left find (editable defaults): Rising (+25% or more, at least 20 postings now), New entrants (top 15 now, not in the earlier top 25) and Fallers (−30% or more; watch only).
3. News triggers: one search in Market over the News window for funding rounds, centre setups and expansions, and deals (narrowed to Industry focus if given; up to 20 items). Read the headline for who is announcing. Keep only items where a named company announces a new or expanded site, a hiring target or growth funding. Drop grants, charity, commentary and duplicates.
4. Merge both lists into prospects. For the top 5, find each company (if the name returned is not the employer meant, retry once by name, skipping suggested look-alikes) and pull its monthly postings in Market, all roles (last 12 complete months) and compare the last 3 months with the 3 before.
5. Score (editable defaults): Hot = a demand trigger (step 2, or a step-4 rise of 25%+ on 30+ postings) plus news, or Rising by 50% or more; Warm = one trigger confirmed by postings; Watch = news without postings yet, or a Faller.
6. For each Hot or Warm prospect write the opening angle: what changed, the roles needed and why a partner helps now.

OUTPUT
- Bottom line: 2 sentences: where demand for our roles is building and the best prospects to call.
- Recommended next step: one action with an owner, a date and the evidence behind it.
- "Prospects": Company | Trigger | Evidence (postings change or news, with date) | Score | Opening angle. Up to 10, Hot first.
- "Rival suppliers": top 5 by postings, last 90 days; for nursing roles, rank postings titled "travel nurse" or "travel RN" instead, as travel agencies often post untagged to the role.
- Gaps: postings don't show whether a company already uses agencies; check our CRM.
- Detail: both raw top-25 lists, news dropped (counts by reason), windows.

RULES
- Never contact, list or name individuals.
- Multi-year hiring targets make a prospect Watch, not Hot, unless postings have started.
- Rival suppliers are never shown as prospects.
- Check your Draup licence before using Draup figures in client-facing material.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, company and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role; if still missing, write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth comes from two explicit windows.
- News: state the window (60 days by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup prospect list for our staffing firm in [Market] for [Roles we place]: companies with rising postings (last 90 vs previous 90 days) or new funding, sites or deals; scored Hot/Warm/Watch with evidence, opening angle and rival suppliers.
```

### Follow-ups

- For the top Hot prospect, run "A client's hardest roles to fill" so we can lead with their toughest roles.
- Draft a 100-word outreach email to the top prospect's talent acquisition team based on the opening angle. Check your Draup licence before publishing Draup data externally.
- Repeat this for Data Engineer only in Montreal and compare the prospect lists.
- Which job titles are the Rising companies posting most in this market?

### Tips

- In many markets a large share of postings for technical roles comes from other agencies and IT-services vendors; they are listed separately so you can see who you are up against.
- Run it on the same day each week or month and track which prospects move from Watch to Warm.
- Use Draup's exact role names; a common title that isn't in Draup's list returns nothing, so the prompt retries with the closest role.

## Leadership shake-ups at my watch-list

- **id:** `signals-leadership-shakeups`
- **What you get:** Counts of senior leadership appointments, promotions and departures announced at up to 8 companies over the last quarter, by function and level, with the patterns worth acting on (for example a new technology or HR head) and what each may mean for their hiring. No names.
- **Use it when:** Quarterly, or before a talent strategy review. Use "Leader moves in my function at rivals" instead to count leader moves in one function (HR and talent acquisition, for example) from Draup's leadership-profile data, and "Weekly talent sweep of my competitors" for this week's items across all signal types.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Companies (e.g. southridgeservices.com, wingtipservices.com, treyservices.com, litwareservices.com, proseware-services.com); Window (optional) (e.g. last 90 days); Functions to watch (optional) (e.g. technology, HR, finance and business-unit heads); Context (optional) (e.g. we compete with these firms for delivery and engineering talent)

### Detailed prompt

```text
Act as my leadership-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [up to 8 websites, e.g. southridgeservices.com, wingtipservices.com, treyservices.com, litwareservices.com, proseware-services.com — skip if you saved talent competitors with the start-here prompt]
- Window (optional): [default the last 90 days; up to 365]
- Functions to watch (optional): [default C-level, technology, HR and talent, finance, sales, and business-unit or country heads]
- Context (optional): [e.g. "we compete with these firms for delivery and engineering talent"]

STEPS
1. Find each company by website, pick the parent and use Draup's exact name; if the name returned is not the company I meant, retry once by name. List any you could not match.
2. Search Draup news for leadership changes at the companies over the window, in batches of 5 companies (up to 20 items per batch). If a batch returns the full 20, split it once and say so; any company still without a kept item gets one search of its own.
3. Clean: merge the same appointment from several outlets; drop posts below vice-president or function-head level (directors only if they head a business, country or function); drop items where the watch-list company is only mentioned (e.g. a former employee joining an unrelated firm) and check each move's direction; keep sister companies, joint ventures and separately listed units out of the parent's counts; drop re-reported announcements, interviews, commentary, speaker lists and board (non-executive) appointments.
4. Code each kept change: company, level (C-level; function, business-unit or country head; vice-president), function, direction (hired from outside, promoted internally, departed, executive-committee reshuffle, not stated), interim or permanent, capture date. Note any new unit created (e.g. a new capability-centre or AI business line).
5. Count by company and by function, and flag patterns: two or more senior changes in one function at one company; a C-level change; a new HR, talent or learning head; a new unit; several outside hires from the same industry, or several senior departures to one company.
6. For each pattern add a short reading labelled "interpretation" (e.g. a new technology head often precedes a reorganisation or hiring push; a finance-led change alongside cost programmes can precede cuts; a new HR head often changes recruiting partners).

OUTPUT
- Bottom line: 2 sentences: where leadership is changing most and what that may mean for competition for our talent.
- Recommended next step: one action with an owner and a date (e.g. "TA lead tracks this company's technology postings for 8 weeks") and the count behind it.
- "Leadership changes": Company | Senior changes | Hired from outside | Promoted | Departed. One row per company, window totals.
- "Patterns worth acting on": Company | Pattern | Date(s) | What it may mean (interpretation). Up to 5, Functions to watch first.
- Gaps: news covers announced moves only.
- Detail: changes by function per company; sister-unit and joint-venture items kept apart; dropped items with counts by reason.

RULES
- The pattern thresholds in step 5 are editable defaults.
- Promotions are internal mobility, not turnover; keep them out of departure counts.
- If any search hit the 20-item cap, call that company's counts "at least".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "senior changes, 30 Aug–28 Nov 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A company with no items is listed as "no announced changes found", not dropped.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. If sources conflict, say so.
- Leadership news is aggregate only: counts by level, function and direction. Never output individuals' names, profiles or contact details; never infer gender, ethnicity, age or other protected traits.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup count of senior leadership changes at [Companies], last [90] days: appointments, promotions and departures by function and level (no names), patterns worth acting on, and what each may mean for their hiring.
```

### Follow-ups

- Run "Leader moves in my function at rivals" for HR and talent acquisition at the two companies with the most HR changes.
- For the company with a new technology leader, run "Hiring pace alerts for my watch-list" next month to see whether postings move.
- Repeat this for the last 12 months and show which companies changed leadership in the same function twice.
- Summarise the patterns in three bullets for our CHRO. Check your Draup licence before publishing Draup data externally.

### Tips

- Leadership news is full of repeats from different outlets; the counts are only meaningful after duplicates are merged.
- Big groups have many separately listed units and joint ventures that share the parent's name; keeping them apart avoids overstating churn.
- A pattern is a prompt to watch, not a conclusion: check the company's postings over the following months before acting.

## What's new since last week

- **id:** `signals-whats-new`
- **What you get:** Paste last week's sweep or brief and get only what changed: new items, updates on open items (rumours confirmed or denied, cuts sized, deals closed) and items to retire, so the weekly read stays short.
- **Use it when:** Every Monday after your first sweep, when you already have last week's "Weekly talent sweep of my competitors" (either mode). Use that prompt instead for a fresh full list, and "Is this layoff rumour real?" to dig into one disputed item.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Last week's sweep (e.g. the signals table from last Monday's sweep, pasted); Competitors (optional) (e.g. contosocloud.com, proseware.com, relecloud.com, cohosoftware.com); Since (optional) (e.g. the date of last week's sweep); Our locations (optional) (e.g. Seattle, Dublin, Bengaluru); Context (optional) (e.g. we compete for cloud engineers and enterprise sellers)

### Detailed prompt

```text
Act as my talent-market intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Last week's sweep: [paste last week's answer from "Weekly talent sweep of my competitors" (either mode), or its signals table]
- Competitors (optional): [up to 8 websites, e.g. contosocloud.com, proseware.com, relecloud.com, cohosoftware.com; default the companies in the pasted sweep]
- Since (optional): [default the date of the pasted sweep, or 7 days ago]
- Our locations (optional): [e.g. Seattle, Dublin, Bengaluru]
- Context (optional): [e.g. "we compete for cloud engineers and enterprise sellers"]

STEPS
1. Read the pasted sweep into an open-items list: company, type, what happened, figure as reported, status (read labels in the text if there is no status column) and date. Say how many items you found; if nothing is pasted, ask for it.
2. Use the company names in the pasted sweep; look up only new companies by website, picking the parent; if the name returned is not the company I meant, retry once by name.
3. Search Draup news from Since to today in two passes, naming the companies in each search question: (a) layoffs plus centre setups and expansions; (b) leadership changes plus mergers and acquisitions (up to 20 items each; batches of 5 companies). Rephrase once if empty.
4. Clean: keep items where the company is the actor; merge outlets; drop roundups, stock commentary, interviews, property and financing deals, and earlier events re-reported.
5. Match every kept item to the open-items list:
   - Repeat: the same event with nothing new (drop it, count it).
   - Update: the same event with a new fact: a company confirmation or denial, a new number, sites or functions named, a date set, a deal closed or blocked, exit terms.
   - New: an event not on the list. A same-week claim and denial: one New row, "disputed".
6. Mark open items to retire, first match wins: an unverified item the company has denied with no confirming report; a property or financing deal, or a closed deal with no people effect; any item with no new coverage for 30 days (editable default).
7. Flag items touching Our locations or a function we hire for.

OUTPUT
- Bottom line: 2 sentences: what changed since last week and whether it changes any action we took.
- Recommended next step: one action with an owner and a date, and the update or new item behind it.
- "New this week": Date captured | Company | Type | What happened (as reported) | So what for us. Up to 6, items touching us first.
- "Updates to open items": Company | Item | Last week | Now | Change to our action. Up to 6; if none, write "No updates".
- "Retire": one line each, with the reason.
- Gaps: news shows announced moves only; silence is not confirmation.
- Detail: repeats dropped (count), other drops by reason, window, companies.

RULES
- An update needs a new fact, not a new outlet.
- Anonymous-post items stay "unverified" until a company statement, an official filing or an outlet citing its own sources confirms them; show any company denial.
- A figure carried by one outlet only is "single source".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used; list companies with no new items as "nothing new". A missing row means Draup didn't recognise the name, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs cut, as reported, captured 24 Nov"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (since the pasted sweep; 7 days by default here). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Leadership news is reported as counts by level, function and direction only. Never output individuals' names, profiles or contact details.
- Keep to about 350 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Here is last week's talent sweep: [Last week's sweep]. Using Draup news since then, show only new items, updates to open items (rumours confirmed or denied, cuts sized, deals closed) and items to retire.
```

### Follow-ups

- Run "Is this layoff rumour real?" on the most important unverified item that is still open.
- Run "Turn a news item into actions" on the most important new item.
- Merge this week's changes into a clean open-items list I can paste next Monday.
- Write three bullets on this week's changes for our TA leadership channel. Check your Draup licence before publishing Draup data externally.

### Tips

- Paste the whole answer, including Detail and any "unverified" or "single source" labels; the update check depends on knowing what was unverified last week.
- Run it on the same weekday each week so the windows neither overlap nor leave gaps.
- A quiet week is useful information: it often means last week's stories are settling, not that nothing is happening.

## Is this layoff rumour real?

- **id:** `signals-rumour-check`
- **What you get:** For one layoff claim from a forum, a social post or the grapevine: a Confirmed, Partly confirmed, Disputed or Unverified verdict from Draup news and any company statement, the company's hiring trend in that team and place, and what would settle it.
- **Use it when:** A forum post, social claim or candidate rumour about cuts at a rival lands and someone asks whether to act. Use "Turn a news item into actions" instead once the news is confirmed, and "Talent news on one company" for the full 90-day picture of the company.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Claim (e.g. Anonymous post claims cuts in a rival's platform engineering teams); Company (e.g. contosocloud.com); Function or team (optional) (e.g. ER&D); Place (optional) (e.g. Seattle); Window (optional) (e.g. last 30 days); Context (optional) (e.g. we hire platform engineers in Seattle)

### Detailed prompt

```text
Act as my talent-intelligence fact-checker. Use Draup for Talent for every fact.

INPUTS (edit these)
- Claim: [paste it, e.g. "Anonymous post claims cuts in a rival's platform engineering teams"]
- Company: [website, e.g. contosocloud.com]
- Function or team (optional): [e.g. ER&D (engineering and research), Sales & Marketing; default all]
- Place (optional): [a metro or country, e.g. Seattle; default all locations]
- Window (optional): [default the last 30 days, as rumours are recent; up to 365]
- Context (optional): [e.g. "we hire platform engineers in Seattle"]

STEPS
1. Find the company by website and pick the parent; if the name returned is not the company I meant, retry once by name. Resolve Function and Place; if the team isn't a Draup function, use all functions and say so.
2. Search Draup news for the company's layoff news over the Window, with a search question restating the claim (company, team, place, timing). If nothing relevant returns, search once more over 90 days for the company's job cuts.
3. Drop multi-company roundups (keep named moves as leads). Sort every relevant item by source type: (a) the original claim (anonymous forum or social post); (b) outlets repeating the claim; (c) outlets citing their own sources or internal documents; (d) a company statement (confirmation, denial or clarification); (e) an official filing (layoff notice, redundancy consultation, regulator filing). Note each one's size, teams, places and timing.
4. List confirmed related moves at the company in the last 90 days (announced cuts, exit programmes, closures).
5. Pull the company's monthly job postings for the last 12 months in Function and Place, complete months only. Compare the last 3 complete months with the 3 before (falling = −15% or less, editable default). If the earlier 3 months include a month above average plus one standard deviation, call a fall "back to normal".
6. Verdict, first match wins:
   - Confirmed: a company statement or official filing matches the claim's scope.
   - Partly confirmed: the company confirms a smaller or different action (fewer roles, another team).
   - Disputed: the company denies it, or an outlet citing its own sources contradicts it, and nothing confirms it.
   - Unverified: only (a) and (b) sources, or no trace of the claim in Draup news (say so).
   Postings are context: they never upgrade a verdict.

OUTPUT
- Bottom line: 2 sentences: the verdict and whether to act on it now.
- Recommended next step: one action with an owner and a date (e.g. "Sourcing lead prepares a talent community; recheck in two weeks") and the source behind it.
- "Evidence": Date captured | Source type | What it says (as reported) | Supports or contradicts. Up to 8, strongest first.
- "Context": confirmed related moves; postings in Function and Place, last 3 complete months vs the 3 before.
- "What would settle it": 2–3 signals to watch (e.g. an official layoff notice, a company statement, a posting drop) and when to recheck.
- Gaps: Draup can't see internal plans or private forums.
- Detail: dropped items by reason; windows; monthly counts.

RULES
- Never present an Unverified or Disputed claim as fact; quote its size as "claimed".
- On Unverified or Disputed, prepare (talent community, saved searches) but don't launch outreach that mentions cuts.
- Never name the poster, journalists or employees.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve the company, place and function to Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "roles, claimed"; "job postings, Aug–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (30 days by default here, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Check this layoff claim with Draup: [Claim] at [Company]. Sort the evidence by source, check for a company statement and the hiring trend in [Function or team] in [Place], give a verdict and what would settle it.
```

### Follow-ups

- Recheck this claim in two weeks and tell me whether the verdict changed.
- If it is confirmed, run "Turn a news item into actions" for our engineering roles in the same city.
- Check the other unverified items from this week's "Weekly talent sweep of my competitors" the same way.
- Draft a two-line note for hiring managers on what we know and don't know. Check your Draup licence before publishing Draup data externally.

### Tips

- Anonymous posts often mix a real programme (an exit offer, a small cut) with an exaggerated size; the Partly confirmed verdict exists for exactly that.
- Official layoff notices often lag the first rumour by weeks; a recheck date is more useful than a guess.
- If the rival's postings in the rumoured team are holding steady, that is a good reason to wait before planning a campaign.

## Workforce policy moves at my rivals

- **id:** `signals-policy-moves`
- **What you get:** A 90-day read of rivals' people policies (office attendance, hiring or pay freezes, campus pauses, exit programmes, visa sponsorship, AI rules for staff), each with its status and what it means for your retention, recruiting pitch and employer brand.
- **Use it when:** Quarterly, before an EVP or retention review, or when candidates start citing a rival's policy. Use "Weekly talent sweep of my competitors" instead for layoffs, sites, leaders and deals, and "Turn brand strengths into recruiting messages" to turn the result into messaging.
- **Best for:** CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Rivals (e.g. contosocloud.com, proseware.com, relecloud.com, cohosoftware.com); Window (optional) (e.g. last 90 days); Our policies (optional) (e.g. hybrid, 3 office days; campus hiring steady; visa sponsorship offered); Context (optional) (e.g. we hire cloud engineers in Seattle and Bengaluru)

### Detailed prompt

```text
Act as my people-policy intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 5 company websites, e.g. contosocloud.com, proseware.com, relecloud.com, cohosoftware.com — skip if you saved talent competitors with the start-here prompt]
- Window (optional): [default the last 90 days; up to 180 for office-attendance rules]
- Our policies (optional): [e.g. "hybrid, 3 office days; campus hiring steady; visa sponsorship offered"]
- Context (optional): [e.g. "we hire cloud engineers in Seattle and Bengaluru"]

STEPS
1. Find each rival by website and pick the parent (not a subsidiary or sister company); if the name returned is not the company I meant, retry once by name.
2. Search Draup news in two passes, without a category filter (policy stories often have none), naming the rivals in each search question: (a) hiring and pay: hiring, pay or promotion freezes, campus hiring pauses or withdrawn offers, voluntary exit or retirement programmes, visa sponsorship changes, rehiring former staff; (b) ways of working: office-attendance rules, remote-work changes, rules tying AI use to roles or performance reviews, fewer management layers. Up to 20 items each.
3. Clean: keep only a rival's own policy for its own employees. Drop products sold to customers (e.g. attendance-tracking software), research or policy papers, pure layoff stories with no policy element, roundups and opinion. Keep a government action only when it changes the rival's practice (e.g. sponsorship suspended) and label it "external". Merge outlets; flag older policies re-reported now.
4. Code each item: rival, policy, direction for employees (tighter, looser, neutral), scope (countries, levels, teams), effective date and status: in effect, announced, reported (outlets citing their own sources) or unverified (anonymous posts only; show any clarification).
5. Write the implication for us; default readings: a tighter office rule → recruit people who want flexibility; a campus pause → less competition for graduates there; an exit programme → experienced, often senior, talent coming to market; sponsorship cut → candidates who need sponsorship look elsewhere; AI-linked performance rules → staff worried about job security; rehiring former staff → our own alumni are being approached.
6. If I gave Our policies, compare each rival move with ours: Advantage (ours is more attractive to the same candidates), Parity or Exposure.

OUTPUT
- Bottom line: 2 sentences: the policy move that matters most and what it means for our retention or recruiting pitch.
- Recommended next step: one action with an owner and a date (e.g. "Employer-brand lead adds a flexibility message to Seattle engineering ads this month") and the item behind it.
- "Policy moves": Date captured | Rival | Policy (scope) | Status | What it means for us. Up to 8, in effect and announced first.
- "Where we stand" (only if Our policies given): Policy area | Rivals' direction | Us | Advantage, Parity or Exposure.
- Gaps: news shows public policies only; team-level rules and quiet freezes are often missing.
- Detail: unverified items with any clarification; re-reported older policies; dropped items by reason.

RULES
- Unverified items stay out of the bottom line and never drive the next step.
- A policy for one team, level or country is not company-wide; say who it covers.
- Use neutral wording; never call a rival's staff unhappy on the strength of one article.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name and say which was used; list rivals with no kept item as "no policy news found". A missing row means Draup didn't recognise the name, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "office days per week, as reported, captured 21 Nov 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Never output individuals' names, quotes or profiles from articles.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup read of [Rivals]' workforce policy moves, last [90] days: office rules, hiring or pay freezes, campus pauses, exit programmes, visa sponsorship, AI rules for staff; status, implication for us, compared with [Our policies].
```

### Follow-ups

- Turn the Advantage rows into three recruiting messages with "Turn brand strengths into recruiting messages".
- Repeat this for office-attendance rules only, over the last 180 days.
- Which of these rivals are also cutting jobs? Run "Weekly talent sweep of my competitors" for them.
- Draft a half-page note for our CHRO on rivals' policy moves and where we are exposed. Check your Draup licence before publishing Draup data externally.

### Tips

- Policy stories rarely carry a news category, which is why the search runs without one; expect to drop product and opinion pieces.
- Office-attendance rules are often announced once and re-reported for months; check the first-announced date before treating one as new.
- A rival's exit programme can be the best senior-hiring window of the year, but outreach usually works better when it leads with your offer, not their programme.

## Newly funded companies near my hubs

- **id:** `signals-funded-near-hubs`
- **What you get:** Companies that raised money or opened or expanded offices in your hub cities in the last 90 days, whether they have started posting jobs in your function there, and which of your teams they are most likely to recruit from.
- **Use it when:** Quarterly, or when attrition to smaller local employers starts rising. Use "Trigger events that create staffing demand" instead if you are a staffing firm looking for clients, "Centre openings by industry or place" for large capability centres across a region, and "This week's talent moves in my city" for a weekly view of cuts and openings in one metro.
- **Best for:** Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Our hubs (e.g. Austin, Seattle); Function (e.g. ER&D); Window (optional) (e.g. last 90 days); Our company (optional) (e.g. Northwind Health); Context (optional) (e.g. we run a 600-person engineering hub in Austin)

### Detailed prompt

```text
Act as my local talent-market watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our hubs: [up to 3 cities where we employ people, e.g. Austin, Seattle]
- Function: [the function our people work in, e.g. ER&D (engineering and research), Sales & Marketing, IT]
- Window (optional): [default the last 90 days; up to 365]
- Our company (optional): [e.g. Northwind Health; its own news is left out]
- Context (optional): [e.g. "we run a 600-person engineering hub in Austin"]

STEPS
1. Resolve each hub and Function to Draup's exact names and say which were used.
2. For each hub, search Draup news over the window for funding rounds plus centre setups and expansions located in that hub, phrased as a company raising money or opening or expanding an office and hiring there (up to 20 items per hub).
3. Clean hard; most items are not new employers. Read the headline to find who is raising or opening: the tagged company is often the investor, the landlord or a mis-tag. Keep funding rounds for companies based or hiring in the hub, and new or expanded headquarters, offices, R&D or engineering centres. Drop co-working and real-estate deals, lease renewals, public agencies, housing or community investments, small-business grants, debt or factoring facilities, plants and warehouses with no office hiring, and earlier-year stories. Merge outlets.
4. Find each kept company in Draup by name (pick the parent). Check the match: if the name, location or business differs from the story, use none of its figures and list it as a lead "not matched in Draup".
5. For the top 4 matched companies (largest round or site first), pull monthly job postings in that hub and Function for the last 12 months, complete months only. Read: Posting now (5 or more postings in the last 3 complete months), Early (1–4), Not yet visible (none) (editable defaults).
6. Rank, first match wins: Watch closely = Posting now; Early warning = Early, or Not yet visible with a hiring plan in the story; Background = the rest. Leads not matched in Draup are listed, never ranked.

OUTPUT
- Bottom line: 2 sentences: which new employers could start recruiting our people, and how soon.
- Recommended next step: one action with an owner and a date (e.g. "Austin site HR lead holds stay conversations with senior engineers this month") and the data point behind it.
- "New employers near our hubs": Date captured | Company | Hub | Trigger (round or site, as reported) | Postings in Function, last 3 months. Up to 8, Watch closely first.
- "Retention watch": up to 3 bullets: which of our teams overlap and what to check.
- Gaps: news captures announced rounds and sites only; small companies post few jobs; check exit interviews and referrals for these names.
- Detail: leads not matched in Draup; monthly counts; dropped items by reason; windows used.

RULES
- Postings from small companies are small: under 30 in total, show counts only, no percentages.
- Funding amounts are as reported, in the currency reported; a round is not a hiring plan unless the story says so.
- Show multi-year job targets with their year, never as immediate hiring.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every hub, function and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "job postings in Austin, Aug–Oct 2026"; "round size, USD, as reported"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup scan of companies that raised funding or opened offices in [Our hubs], last [90] days: real employers only, whether they now post [Function] jobs there, ranked as Watch closely, Early warning or Background.
```

### Follow-ups

- Run "Talent news on one company" for the top Watch closely company.
- Which job titles is the top company posting in our hub over the last 90 days?
- Repeat this for Sales & Marketing in the same hubs.
- Write a short retention note for our Austin site leaders. Check your Draup licence before publishing Draup data externally.

### Tips

- Expect most raw items to be dropped: office leases, grants and investor news fill these categories, so the cleaning step is where the value is.
- A newly funded company often posts its first senior roles quietly; the Early warning group is where stay conversations pay off.
- Run it each quarter for the same hubs and watch which companies move from Early warning to Watch closely.

## This week's talent moves in my city

- **id:** `signals-city-week`
- **What you get:** A weekly read of one metro: which companies are releasing people and which are opening or growing teams there, each tagged release, demand or capacity, with recent postings for the biggest movers and the one event that matters most for you.
- **Use it when:** Every Monday when you hire in one metro and want both sides of the local market: who is releasing people and who is starting to hire. Use "Weekly talent sweep of my competitors" instead when you track a named list of companies, "Layoff tracker for an industry or region" for a 90-day view of cuts only, and "Newly funded companies near my hubs" for a quarterly retention scan of new local employers.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** City (e.g. Bengaluru); Functions we hire (optional) (e.g. ER&D, IT); Window (optional) (e.g. last 7 days); Our company (optional) (e.g. Contoso Retail); Context (optional) (e.g. we run a 900-person technology centre in Bengaluru)

### Detailed prompt

```text
Act as my local talent-market watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one metro, e.g. Bengaluru]
- Functions we hire (optional): [e.g. ER&D (engineering and research), IT; default all]
- Window (optional): [default the last 7 days; up to 14]
- Our company (optional): [e.g. Contoso Retail; its own news is left out]
- Context (optional): [e.g. "we run a 900-person technology centre in Bengaluru"]

STEPS
1. Resolve City (and Functions) to Draup's exact names. If a search returns nothing for City, rerun it once for the country, keeping City items, and say so.
2. Run two news searches in City over the Window (up to 20 items each): (a) layoffs, phrased as a company cutting jobs or closing a site in City; (b) centre setups and expansions plus funding rounds, phrased as a company opening an office or raising money and hiring in City. If a search returns 20, say items may be missing.
3. Clean hard. Read the headline for who acts; tags can be wrong. One row per event (merge outlets). Drop hotel and shop openings, property and infrastructure tenders, government visits or "interest in expanding", temporary shutdowns where staff return, roundups (list named companies as "leads to check") and earlier-year stories.
4. Tag each kept event, first match wins:
   - Release: job cuts, a closure or an exit programme affecting staff in City; if the story names only the country, mark "city share not stated".
   - Demand: a new or expanded office or centre with stated hiring or functions, or a funding round to grow a team in City; work moving into City counts, even if the company cuts elsewhere.
   - Capacity: an office lease or site with no hiring stated.
5. For the biggest Release and up to 3 Demand events, find the company in Draup (pick the parent; if the name returned is not the company in the story, retry once by name; if still different, mark it "not matched" and use none of its figures). Pull its monthly postings in City (complete months): last 3 vs the 3 before. Say if postings lag the story's stated plan.
6. Flag events that name a function we hire for.

OUTPUT
- Bottom line: 2 sentences: whether talent pressure in City rose or eased, and the event that matters most for us.
- Recommended next step: one action with an owner and a date and the event behind it.
- "This week in City": Date captured | Company | Tag | What happened (jobs or seats, as reported) | Postings in City, last 3 vs prior 3 months. Up to 10; our functions first.
- "Net read": one line: Release, Demand and Capacity counts, with reported jobs.
- "Watch next week": up to 3 bullets.
- Gaps: news captures announced moves only; small cuts and quiet openings are often missing.
- Detail: leads to check; not matched; drops by reason (counts); window and searches.

RULES
- A story mentioning City only as background is not an event.
- Under 30 postings in either 3-month window: counts only, no percentages; write "too few to call" (editable default).
- Multi-year job targets are not this week's hiring; show them with their year.
- Use respectful wording ("affected employees").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every place, function and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling; if still missing, write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs, as reported, captured 14–28 Nov 2026"; "postings in Bengaluru, Aug–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window (7 days by default here, up to 14). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Figures are "as reported"; if sources conflict, say so.
- Company job postings carry no pay and are not headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup weekly sweep of [City], last [7] days: layoffs, new or expanded centres and funding rounds, each tagged release, demand or capacity, with recent postings for the top movers and what matters for our [Functions we hire] hiring.
```

### Follow-ups

- Run "Talent affected by recent layoffs" for Software Development Engineer in the same city's country, so we know when this week's affected employees are likely to be free.
- Run "Talent news on one company" for the top Demand company, focused on this city.
- Repeat this sweep for Hyderabad and show which events affect both cities.
- Write a short weekly note for our site leadership from this sweep. Check your Draup licence before publishing Draup data externally.

### Tips

- Expect many raw items to be dropped: leases, hotels and government announcements fill these categories, so the cleaning step is where the value is.
- Run it on the same day each week and paste last week's answer if you want only what is new.
- A big opening next to your site is often a retention signal as much as a hiring one; share it with the site HR lead.

## Strike and contract talks to watch

- **id:** `signals-labour-watch`
- **What you get:** A dated watch-list of strike votes, strike notices, lockouts and new contracts at employers in your market for a unionised role you place, each with its status, the employer's recent postings and an opening, plus any new contract that limits agency or travel staff and so puts your volume at risk.
- **Use it when:** Weekly or monthly on a nursing, allied-health or other unionised desk, and before a client review at a unionised employer. Use "Trigger events that create staffing demand" for growth triggers such as funding and new sites, and "Which of my clients are slowing?" for a postings-based health check of your book.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Market (states, provinces or country) (e.g. California, Massachusetts, Ontario); Role (e.g. Registered Nurse); Industry (e.g. hospitals and health systems); News window (optional) (e.g. 90 days (up to 365)); Our clients (optional) (e.g. northwindhealth.com); Context (optional) (e.g. we supply travel and per-diem nurses)

### Detailed prompt

```text
Act as my business-development analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market (states, provinces or country): [states, provinces or a country, e.g. California, Massachusetts, Ontario]
- Role: [the unionised role we place, e.g. Registered Nurse]
- Industry: [e.g. hospitals and health systems]
- News window (optional): [default 90 days; up to 365, as bargaining often runs for a year]
- Our clients (optional): [up to 5 websites, e.g. northwindhealth.com]
- Context (optional): [e.g. "we supply travel and per-diem nurses"]

STEPS (about 12 lookups)
1. Resolve Role to Draup's exact role name and say which was used. For news, use each state, province or country in Market as its plain full name (e.g. "New York", "Oregon", "British Columbia", "United States of America"). Don't swap a state for its largest metro or widen it to the whole country. For postings, use the employer's metro area or country. Say which place names were used.
2. News, two searches over the window, each up to 20 items, limited to the Market places from step 1: (a) strike votes, strike notices, walkouts and lockouts at Industry employers involving Role; (b) tentative agreements and ratified contracts at the same employers, including limits on temporary, agency or travel staff. If both together return fewer than 3 relevant items, run search (a) once more across the whole country and keep only the Market items.
3. Read each item. Keep it only if a named employer in Market is a party. Judge the place from the headline and text, not the location tags, which can be wrong; drop other countries. News categories are unreliable here (a strike can be tagged as a deal or a layoff): classify from the text. Merge items about one employer, or its hospitals, into one timeline.
4. Status per employer from its latest dated item, first match wins: Live = strike or lockout under way, or notice served with a start date still ahead; Notice passed = notice served, start date passed, outcome not reported; Building = strike vote, authorisation, pickets, stalled talks without notice, or a strike that has ended with no agreement reported; Settled = tentative or ratified agreement in the window; Background = anything else (commentary, staffing-law disputes, union drives).
5. Agency-limit flag: any Settled item that mentions limits on temporary, agency or travel staff, or targets to reduce them = "Agency-limit clause".
6. For up to 3 employers (Our clients first), from Live, Notice passed or Building, or Settled with an Agency-limit clause if it is one of Our clients: find each by website or name. If the name returned is a different organisation, a sister hospital or a loose name match, retry once the other way. If it is still not the employer meant, show both names, ask me which to use, and meanwhile write "Not in Draup" for its postings; never use a sister hospital's postings or the parent's postings across all sites. If only the parent system matches, use the parent's postings for Role limited to the employer's metro area and say so. Count postings for Role in the last 90 days and the 90 before.
7. Opening per employer, first match wins: Agency-limit clause and one of Our clients = "Protect volume"; Live or Notice passed = "Contingency talk, existing clients only, after a legal check"; Building = "Offer a contingency plan"; Agency-limit clause, not one of Our clients = "Watch: less agency demand here; target nearby employers"; Settled without a clause = "Watch: wage rises can lift local pay"; Background = "No action".

OUTPUT
- Bottom line: 2 sentences: where labour action could change staffing demand in the window, and the one client risk to act on.
- Recommended next step: one action, owner and date, and the item or figure behind it.
- "Labour watch": Employer | Status (date of latest item) | What happened, one line | Postings for Role, last 90 days vs 90 before | Opening. Up to 10 rows, Live first.
- "Agency-limit clauses": employer, date, and the clause in plain words (no quotes from articles).
- Gaps: Draup news is a sample of public reporting, not a full list of bargaining units or contract expiry dates; check union and employer notices and your own client agreements.
- Detail: items kept and dropped (with reason), windows.

RULES
- Never name individuals, union officials or employees; employers and unions only.
- Strike staffing raises legal and reputational questions; some jurisdictions restrict replacement workers. Every Live or Notice passed opening says "check local labour law and client terms first".
- Use neutral, respectful language about workers and unions.
- Wage figures in news are "as reported"; never treat them as Draup pay data.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window. The employer must be a party; drop duplicates, re-dated stories and mis-tagged items. If sources conflict, say so.
- Job postings: growth comes from two explicit windows; merge a group's hospital brands with the parent.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
In [Market (states, provinces or country)], list strike votes, notices, lockouts and new contracts for [Role] at [Industry] employers in the last [90] days: status, recent postings, an opening for each, and any contract that limits agency staff.
```

### Follow-ups

- Re-run with a 365-day window so we see contracts that settled earlier this year.
- For the Protect volume client, run "Which of my clients are slowing?" and show its postings trend for our roles.
- Draft an internal note for account managers on the agency-limit clauses, without naming any individual.
- Run "Contract rates for a role" for this role in the Live employer's metro so a contingency quote is ready.

### Tips

- New contracts often include wage rises that lift local pay; recheck your rate cards in those metros after a settlement.
- A contract that limits agency staff usually phases in, so the volume risk may show in postings a quarter or two later.
- Keep strike conversations to clients you already serve and involve legal early; reputation with candidates matters as much as the order.
- Union and employer bargaining pages often post dates before the news does; add them to your own watch.
