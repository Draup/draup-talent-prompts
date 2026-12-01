# Talent competitors

Who you lose people to and hire from, rival hiring and attrition, and where rivals are growing.

## Who we lose to and hire from

- **id:** `rivals-lose-to-hire-from`
- **What you get:** Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- **Use it when:** For a quarterly retention review, or before an attrition conversation with a business leader. Use "Build our talent-competitor list" instead when you want a tiered watch-list to reuse in other prompts, "Head-to-head with one rival" when one company already worries you, "Talent flow for one function" to compare one function's rates with the whole company, "Which career stage we lose to rivals" to see whether you lose juniors or senior people to them, and "Is it rivals or the whole market?" for an industry-level verdict.
- **Best for:** Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Company (e.g. contosoretail.com); Location (optional) (e.g. India); Job families (optional) (e.g. Software Developers); Experience band (optional) (e.g. 5–10 years); Context (optional) (e.g. exit interviews keep naming big tech)

### Detailed prompt

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Location (optional): [country or metro, e.g. India; default: all locations]
- Job families (optional): [1–3, e.g. Software Developers; default: all]
- Experience band (optional): [total years, e.g. 5–10; default: all]
- Context (optional): [e.g. "exit interviews keep naming big tech"]

STEPS
1. Find the company by website; if a brand or subsidiary also matches, pick the parent (ask me if unsure) and use Draup's exact name from then on.
2. Match job families to those Draup tracks at this company and a location to Draup's place name.
3. Pull the company profile (reported headcount) and the month-by-month talent flow for the default window (the 12 months ending about 3 months ago), with my filters. Sum hires and exits. Coverage = people Draup tracks in the last month ÷ reported headcount, both unfiltered; above 100%, say "about full"; under 30%, offer to add our largest flagged subsidiaries.
4. Pull our top 15 destinations by exits and top 15 sources by hires, same window and filters.
5. Clean both lists before ranking: move rows flagged as our own parent or subsidiaries, any company I confirm we acquired, and unflagged rows with our own brand or a former name, into "Internal moves" (a big one-way inflow can also be a rival cutting jobs: ask, never assume); drop "Self Employed", freelance and unnamed rows; label universities "campus hiring", outside the ranking; merge one corporate group's entries and say so; flag a recently spun-off former unit.
6. Show hires, exits and net per company kept, and the top 10 destinations' share of our exits.

OUTPUT
- Bottom line: 2 sentences: who we lose the most people to, whether we are net losers against them, and what that means for retention.
- Recommended next step: one action with an owner and a date and the single number that justifies it.
- "We lose people to": Company | Exits to them | Hires from them | Net. Top 10 by exits.
- "We hire from": Company | Hires from them | Exits to them | Net. Top 10 by hires.
- "Internal moves": one line: rows removed, with counts.
- Gaps: Draup can't see reasons or pay; check exit reasons and offer declines. Profiles may under-represent frontline and hourly staff: read the flow mainly as your professional workforce.
- Detail: window, filters, total hires and exits, people tracked, reported headcount, coverage %, top-10 share of exits.

RULES
- A company counts as a talent competitor only with 30 or more combined moves in the window (editable default); if none qualifies, still show both top 10s as counts and say the flow is spread thinly.
- Call a loss "material" when exits to a company are 30 or more and at least twice our hires from it (editable default).
- If my filters leave under 100 exits, say the picture is thin and offer to widen them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
From Draup talent flow for [Company] (found by website; if a brand or subsidiary also matches, use the parent and tell me which you used), filtered to [Location] and [Job families]: top 10 companies we lose people to and top 10 we hire from, with hires, exits and net per company. Print the 12-month window; counts are job moves, not people. Put our own parent and subsidiaries on a separate "Internal moves" line. Add coverage (people Draup tracks ÷ reported headcount). If the filters leave under 100 exits, say the list is too thin to rank and offer to widen the filters or run our largest subsidiary. End with one retention action.
```

### Follow-ups

- Now run "Head-to-head with one rival" for the company we lose the most people to.
- Repeat this for Software Developers only, in India, and tell me which destinations change.
- Which of the top 5 destinations are growing fastest overall? Show their hires, exits and net for the same window.
- Turn the bottom line and the top 5 destinations into five bullets for our CHRO. Check your Draup licence before publishing Draup data externally.
- Run "Which career stage we lose to rivals" for our top 5 destinations to see which experience band they take.

### Tips

- Run it once without filters, then by job family: the companies you lose engineers to are often different from the ones you lose sales staff to.
- After an acquisition, moves between you and the acquired company can dwarf real external flows; that is why they are listed separately as internal moves.
- If coverage is low, as it often is for frontline and hourly workforces, read the lists as a view of your professional and corporate staff.
- In engineering-heavy companies one kind of role can sit in several Draup job families (for example hardware, electronics and systems engineering); pick 1–3 together for a fuller picture.

## Hiring and attrition rates vs rivals

- **id:** `rivals-rates-vs-rivals`
- **What you get:** A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- **Use it when:** Before a board slide or business review on attrition, or when a leader asks whether your attrition is high for your industry. Use "Is a rival growing or shrinking?" for one rival's month-by-month story, "Which rivals are growing in our city" for one location, "Quarterly talent report on rivals" for a recurring quarter-close one-pager, and "Board workforce scorecard against peers" for a fixed board layout.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. northwindhealth.com); Rivals (e.g. litwarehealth.com, cityhospitalgroup.org, alpineskihealth.org); Job family (optional) (e.g. Software Developers); Location (optional) (e.g. United States of America); Context (optional) (e.g. our HR system shows 14% voluntary attrition)

### Detailed prompt

```text
Act as my people-analytics lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Rivals: [up to 3 websites, e.g. litwarehealth.com, cityhospitalgroup.org, alpineskihealth.org — skip if you saved talent competitors]
- Job family (optional): [e.g. Software Developers; default: all]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Context (optional): [e.g. "our HR system shows 14% voluntary attrition"]

STEPS
1. Find each company by website; pick the parent if a brand or subsidiary also matches. More than 3 rivals: do 3 and offer the rest.
2. For each company, pull the profile (reported headcount).
3. For each company, pull the month-by-month talent flow for the default window with my filters. Sum hires and exits. Starting workforce = the first month's tracked workforce minus that month's net change; ending workforce = the last month's tracked workforce.
4. For each company, pull its top 10 companies by total moves. Rows flagged as its parent or subsidiaries are internal moves: subtract them from the totals and say how many. Keep an unflagged one-way inflow (hundreds of hires, almost no exits) in, labelled "possible acquisition or transfer, unconfirmed": a rival cutting jobs looks the same. Flag a recently spun-off former unit.
5. Compute for each company, on external moves: hiring rate = hires ÷ average of starting and ending workforce × 100; attrition rate = exits ÷ the same base × 100; net growth = (ending − starting − net internal moves) ÷ starting × 100; coverage = whole-company tracked workforce in the last month ÷ reported headcount (with filters, pull that unfiltered figure once per company); 100–150% = "about full"; above 150% = "reported headcount looks wrong, often a local unit's figure: check it", and leave that company unranked until I confirm.
6. Note each company's peak exit and hiring months, with counts.

OUTPUT
- Bottom line: 2 sentences: where our attrition and hiring rates sit against these rivals, and what it means for our plans.
- Recommended next step: one action with an owner and a date, plus the number behind it.
- "Rates side by side": Company | Hiring rate % | Attrition rate % | Net growth % | Coverage %. Our company first, then rivals by attrition rate, highest first.
- "What stands out": 3 bullets, fact → implication (e.g. an exit spike; never call it a layoff without news).
- Gaps: rates use profiles Draup tracks, for comparing companies, not your HR system's attrition.
- Detail: (1) hires, exits, internal moves removed, peak exit and hiring months; (2) tracked workforce at start and end, reported headcount; window, filters.

RULES
- Rank companies with 30% coverage or more; show others as "low coverage, directional" (editable default). If our own coverage is under 30%, list our flagged subsidiaries from step 4 and offer to add the largest as rows.
- Call a difference meaningful only when rates differ by 2 percentage points or more (editable default); otherwise say "in line".
- Mention our HR-system rate (from Context) once, outside the table, with that caveat.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "attrition rate, % of tracked workforce, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks at the whole company ÷ reported headcount, both unfiltered and labelled ("about full" at 100–150%; above 150%, check the reported headcount); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Our company] with [Rivals] on Draup talent flow, latest tracked 12 months: hiring rate, attrition rate, net growth and coverage per company, internal moves removed, rivals sorted by attrition, plus each company's peak exit month.
```

### Follow-ups

- Now run the same comparison for Software Developers only.
- For the rival with the highest attrition rate, show its month-by-month hires and exits and any layoff news from the last 90 days.
- Repeat for our India workforce against the same rivals in India.
- Turn the table into a one-slide summary with a one-line takeaway per company. Check your Draup licence before publishing Draup data externally.

### Tips

- Compare rates between companies, not with your own HR-system attrition: Draup's base is the profiled workforce, which is defined differently.
- Acquisitions inflate hiring rates; the internal-moves step is what keeps an acquirer from looking like a hiring machine.
- A June or July hiring peak is often a graduate or analyst intake rather than a growth push.
- Each company's figures come from its own side, so one pair of companies can show slightly different counts in each view; compare rates, not individual exchanges.

## Is a rival growing or shrinking?

- **id:** `rivals-workforce-trend`
- **What you get:** A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.
- **Use it when:** You hear a rival is cutting or on a hiring spree and want to see it in the numbers. Use "Which cities a rival is growing in" for the split by metro, and "Hiring and attrition rates vs rivals" to compare several companies on one line.
- **Best for:** Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Rival (e.g. lamnapharma.com); Location (optional) (e.g. United States of America); Job family (optional) (e.g. Software Developers); Months (optional) (e.g. 24); Context (optional) (e.g. we heard they cut field sales)

### Detailed prompt

```text
Act as my competitive talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. lamnapharma.com]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Job family (optional): [e.g. Software Developers; default: all]
- Months (optional): [e.g. 24; up to 36]
- Context (optional): [e.g. "we heard they cut field sales"]

STEPS
1. Find the rival by website; confirm it is the parent; use Draup's exact name.
2. Pull its profile (reported headcount).
3. Pull its month-by-month talent flow for the [Months] ending about 3 months ago, with my filters: hires, exits, net change and tracked workforce per month. Split into the latest 12 months and the 12 before.
4. For each 12-month period compute hires, exits, net, tracked workforce at start and end, and growth %. Starting workforce = first month's tracked workforce minus that month's net change. Coverage = latest tracked workforce ÷ reported headcount, from an unfiltered pull if I set filters.
5. Flag stand-out months: exit spikes (exits at least 1.5× the median month) and hiring freezes (hires at most half the median month) (editable defaults). If one month's exits exceed 3× the median, check that period's top destinations: a spike landing mostly at a sister or parent company is an entity change, not a layoff.
6. Pull news from the last 365 days where the rival is the actor: layoffs, restructuring, closures, acquisitions.
7. Match each stand-out month with news dated within 2 months either side. News dated after the flow window has not reached the numbers yet: list it separately.

OUTPUT
- Bottom line: 2 sentences: growing, flat or shrinking, how fast, and what it means for recruiting from this rival.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Two-year view": Period | Hires | Exits | Net | Growth %. Rows: earlier 12 months, latest 12 months.
- "Months that stand out": Month | Hires | Exits | Likely cause (news match, or "no news found"). Up to 6 rows.
- "News not yet in the numbers": up to 4 bullets: date, what happened, as-reported job numbers.
- Gaps: what Draup can't see (which teams were cut) and what to check (your applicant flow from this rival).
- Detail: full month table: Month | Hires | Exits | Net | Tracked workforce; window; reported headcount; coverage.

RULES
- Call the rival "shrinking" only if tracked workforce fell 2% or more over the latest 12 months, "growing" if it rose 2% or more, otherwise "flat" (editable default).
- Never call a spike a layoff unless news supports it; otherwise write "unexplained exit spike".
- If coverage is under 30%, keep the direction but drop size claims.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, Mar [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never use months after it. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. A place filter keeps only moves with a recorded location: say what share of all exits it holds. No percentages on fewer than 30 moves.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Rival] growing or shrinking? Draup monthly hires, exits and tracked workforce for 24 months to about 3 months ago, latest year vs prior year, spike months matched to layoff news, plus news not yet in the numbers.
```

### Follow-ups

- Now run "Which cities a rival is growing in" for this rival to see where the cuts landed.
- Run "Where a rival's leavers go" for the same rival and window.
- Repeat the trend for Software Developers only and compare it with the company-wide line.
- Write a three-line note for our recruiting leads on what this means this quarter. Check your Draup licence before publishing Draup data externally.
- Add this rival to "Quarterly talent report on rivals" so the trend is tracked every quarter.

### Tips

- Talent flow lags about 3 months, so a layoff announced last month usually shows up in the next refresh; the news section bridges the gap.
- If a big exit spike lines up with a spin-off or reorganisation, check where people went before calling it a layoff.
- Low coverage is common for companies with large frontline or field workforces; the direction is still useful, the size less so.

## Which cities a rival is growing in

- **id:** `rivals-growth-by-city`
- **What you get:** The metros where a rival added or lost the most people over the latest tracked year (hires, exits, net), the shrinking metros that open a recruiting window, and any overlap with your own sites.
- **Use it when:** Planning sourcing campaigns or site decisions around a competitor's footprint. Use "Which rivals are growing in our city" to compare several rivals in one city, and "Is a rival growing or shrinking?" for the month-by-month story.
- **Best for:** Talent Acquisition Leader, Location Strategy & GCC, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Rival (e.g. adatum.com); Our sites (optional) (e.g. Portland, Bengaluru, Kraków); Job family (optional) (e.g. Computer Hardware Engineering); Country (optional) (e.g. India); Context (optional) (e.g. we're opening a design centre in Penang)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. adatum.com]
- Our sites (optional): [cities, e.g. Portland, Bengaluru, Kraków — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Computer Hardware Engineering; default: all]
- Country (optional): [e.g. India; default: all]
- Context (optional): [e.g. "we're opening a design centre in Penang"]

STEPS
1. Find the rival by website; confirm it is the parent; use Draup's exact name. If I gave a job family, check it against the families Draup tracks at this rival and use the exact name.
2. Pull the rival's profile (reported headcount) and its overall workforce change over the default window (the 12 months ending about 3 months ago), with my filters. From the change and its percentage, work out the people tracked at the start (change ÷ percentage × 100) and at the end. Work out coverage from the unfiltered change (one more lookup if I set filters): a filtered count covers only that slice.
3. Pull the rival's metros three ways, same window and filters: busiest by total moves (top 10), biggest net gains (top 8; skip if the busiest list already shows 8 net gainers), biggest net losses (top 8).
4. For each metro show hires, exits and net. Keep "Remote" as its own row. Label every place as a metro or a country.
5. If I gave our sites, resolve each to Draup's metro name and mark where the rival is growing or shrinking in the same metro.

OUTPUT
- Bottom line: 2 sentences: where the rival is building and where it is shrinking, and what that means for our recruiting or site plans.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Growing in": Metro | Hires | Exits | Net. Top 8 by net gain.
- "Shrinking in": Metro | Hires | Exits | Net. Top 8 by net loss, with "recruiting window" flags.
- "Overlap with our sites": up to 3 bullets.
- Gaps: Draup can't see site plans or why people left; check announcements and your own applicant flow.
- Detail: busiest 10 metros by total moves; window; filters; overall change; people tracked; reported headcount; coverage.

RULES
- A metro is a trend only with 30 or more total moves (editable default); mark smaller ones "minor" and keep them out of the bottom line.
- If the biggest net loss is under 30 moves, say the rival isn't shrinking meaningfully anywhere instead of listing small losses.
- Flag a "recruiting window" where exits are at least 1.5× hires and 50 or more (editable default).
- Metro figures are moves at the rival's sites in that metro, not its site headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "net change, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where is [Rival] growing and shrinking? Draup talent flow by metro, latest tracked 12 months: top 8 net gains, top 8 net losses with recruiting-window flags, overlap with [Our sites], coverage check.
```

### Follow-ups

- For the biggest shrinking metro, run "Where a rival's leavers go" filtered to that metro's country.
- Now run "Which rivals are growing in our city" for the metro where we overlap most.
- Repeat for Computer Hardware Engineering only and show which metros change.
- Draft a short brief for our location-strategy team on the rival's footprint shifts. Check your Draup licence before publishing Draup data externally.
- Run "Head-to-head with one rival" for this rival, filtered to its fastest-growing metro, to see whether it is hiring from us there.

### Tips

- Net gains in an offshore hub alongside losses at headquarters often mean work is moving, not shrinking; read both tables together.
- Shrinking metros are usually the quickest sourcing wins: people there know the work and may be open to a local move.
- Add a job family when the rival is a large conglomerate; company-wide metro moves can hide the team you care about.

## Talent flow for one function

- **id:** `rivals-function-flow`
- **What you get:** Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- **Use it when:** One function has an attrition problem that the company-wide picture hides. Use "Who we lose to and hire from" for the whole company, "Build our talent-competitor list" for a tiered watch-list to reuse, "Head-to-head with one rival" when the function keeps losing to one company, and "Is it rivals or the whole market?" when the flow is spread thinly.
- **Best for:** HR Business Partner, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Company (e.g. fabrikam.com); Function (e.g. engineering, or AI and data); Location (optional) (e.g. India); Context (optional) (e.g. engineering attrition doubled this year)

### Detailed prompt

```text
Act as my HR business partner's analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Function: [in plain words, e.g. engineering, or AI and data]
- Location (optional): [country or metro, e.g. India; default: all]
- Context (optional): [e.g. "engineering attrition doubled this year"]

STEPS
1. Find the company by website; pick the parent if a brand or subsidiary also matches; use Draup's exact name.
2. List the job families Draup tracks at this company (top 10), and search Draup's job-family names for the words in my function. Pick the 1–5 exact families that fit (e.g. AI and data → "Artificial Intelligence & Data Science"; an engineering division often spans software, embedded, systems, mechanical design and automobile engineering families). A family outside the top 10 still works if it is Draup's exact name. Say which you used; if it's ambiguous, ask me.
3. For the default window, pull hires and exits with their rates: first for those families, then for the whole company, both with my location filter. Pull the company profile (reported headcount); with no location filter, coverage = whole-company exits ÷ attrition rate × 100 ÷ reported headcount, else write "n/a, filtered".
4. Pull the companies the function loses people to (top 12 by exits) and hires from (top 12 by hires), same filters.
5. Clean both lists: move the company's own parent, subsidiaries and companies I confirm we acquired to "Internal moves" (a big one-way inflow can also be a rival cutting jobs: ask); drop "Self Employed", unnamed rows and universities; merge one group's entries.
6. Combine the two lists into one table ranked by total moves with the function. Work out the top 10 destinations' share of the function's exits.

OUTPUT
- Bottom line: 2 sentences: whether this function loses people faster than the company, to whom, and what that means for the function's hiring plan.
- Recommended next step: one action with an owner and a date (e.g. "Function HRBP and TA lead agree one retention lever for the function") and the number behind it.
- "Function vs company": Measure | Function | Whole company. Rows: hires, exits, hiring rate %, attrition rate %.
- "Who we trade this talent with": Company | Exits to them | Hires from them | Net. Top 10 by total moves.
- Gaps: what Draup can't see (team-level reasons, pay, transfers into other functions); check exit reasons and regretted leavers for this function.
- Detail: families used and the people tracked in them (exits ÷ attrition rate × 100); window; filters; top-10 share of exits; internal moves removed.

RULES
- Call the function's attrition "elevated" if its rate is at least 1.25× the company-wide rate (editable default).
- A company counts as a rival for this talent only with 30 or more moves (editable default); if none qualifies, head the table "too small to rank", say the flow is spread thinly and offer to rerun steps 3–4 over the 36 months to the same end month, labelled as such.
- Job families are Draup's grouping of profile titles, not our org chart: name the families used in the first line of Detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "attrition rate, % of tracked workforce, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = profiles tracked ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup talent flow for [Function] at [Company] ([Location] optional), latest tracked 12 months: function vs company-wide hiring and attrition rates, and the top 10 companies we trade this talent with (exits, hires, net).
```

### Follow-ups

- Repeat this for a second function and put the two side by side.
- Split the function's flow into experience bands of 0–4, 5–10 and 11+ years.
- Run "Head-to-head with one rival" for the company this function loses the most people to.
- Summarise this as five bullets for the function's leadership team. Check your Draup licence before publishing Draup data externally.

### Tips

- Name the function in plain words and let the prompt map it to Draup's job families; check the families it picked before you share the result.
- A long tail of small destinations usually means a market-wide pull (pay or remote work), not one rival targeting you.
- Run it per country when the function sits in several hubs: the rivals in each hub are often different.

## What's behind a rival's hiring surge

- **id:** `rivals-hiring-surge`
- **What you get:** Which months a rival's job postings spiked, which functions, work areas, titles and skills drove it, and whether it is real growth against the same months last year or a seasonal peak.
- **Use it when:** A rival suddenly floods the market with job ads, or before you plan a counter-campaign. Use "Is a rival growing or shrinking?" to see whether the postings turned into actual hires.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Rival (e.g. cohobank.com); Location (optional) (e.g. India); Function (optional) (e.g. ER&D); Context (optional) (e.g. their ads are everywhere in our city this month)

### Detailed prompt

```text
Act as my competitive recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. cohobank.com]
- Location (optional): [country or metro, e.g. India; default: global]
- Function (optional): [e.g. ER&D, Sales & Marketing, IT; default: all]
- Context (optional): [e.g. "their ads are everywhere in our city this month"]

STEPS
1. Find the rival by website; confirm it is the parent; use Draup's exact name (postings match only the exact name).
2. Pull its job postings by month for the last 12 months with my filters, plus the monthly average and spread. Flag surge months above the average plus 1 standard deviation (strong: plus 2) (editable default). The first and last months are partial: never call them a spike or a drop. If no month qualifies, say "no surge" and use the busiest 3 consecutive months as the surge window.
3. Pull the top 8 work areas in its postings with their monthly counts. For each, compare surge-month postings with its own monthly average to see what drove the surge.
4. For the surge window, pull the top 10 job titles and top 12 skills in its postings. Pull the top 10 titles for the same months a year earlier.
5. Pull postings by business function for the surge window and for the same window a year earlier; compute the change % for the top 6 functions and in total.
6. Pull the job titles Draup marks as rising in every quarter (top 5, with posting counts).

OUTPUT
- Bottom line: 2 sentences: is this a real increase on last year or a seasonal peak, which roles it is for, and what it means for our hiring.
- Recommended next step: one action with an owner and a date (e.g. "Recruiting lead speeds up offers for the most-contested title for the next 6 weeks") and the number behind it.
- "Surge months": Month | Postings | vs 12-month average.
- "What drove it": Function or title | Postings in surge window | Same months last year | Change %. Up to 8 rows.
- "Skills they asked for": one line, top 8 skills with posting counts.
- Gaps: postings show intent, not hires; postings carry no pay; Draup can't see roles filled without a public posting.
- Detail: full 12-month series; work areas with surge-month vs average; rising titles; the exact dates of each window.

RULES
- Call it growth only if surge-window postings beat the same window last year by 10% or more (editable default); a peak above this year's average alone is "seasonal or catch-up".
- Titles are Draup's normalised lowercase titles: merge seniority variants (senior, lead, II) when you summarise a role.
- Rising titles with fewer than 20 postings are early signals, not trends (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, function and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Jan–Mar [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this window vs the same window a year earlier, from two explicit windows. Company job postings carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Explain [Rival]'s hiring surge from Draup job postings, last 12 months: surge months vs average, the functions, work areas, titles and skills behind it, and whether postings beat the same months last year.
```

### Follow-ups

- Now run "Is a rival growing or shrinking?" for the same rival to see whether the postings became hires.
- Which metros carry most of the surge postings? Show the top 5 with counts.
- Compare the skills in their surge postings with the skills in our open roles for the same title.
- Draft a two-paragraph competitor alert for our recruiting team. Check your Draup licence before publishing Draup data externally.

### Tips

- Many companies post heavily in the first quarter; the same-months-last-year check is what separates a real push from the calendar.
- If a few senior engineering titles dominate the surge, expect competition for experienced hires rather than graduates.
- Add a location when the rival is global; a local surge can be invisible in the worldwide series.

## Build our talent-competitor list

- **id:** `rivals-competitor-list`
- **What you get:** A tiered list of the 10–15 companies you actually trade people with (feeders, destinations and two-way rivals) from real job moves, compared with the business competitors Draup lists, in a copy-ready line to reuse in other prompts.
- **Use it when:** At setup or once a year, before running other talent-competitor prompts (run "Find all our company's Draup profiles" first if you are a group with several brands), or when leadership's competitor list reflects the product market rather than the talent market. Use "Who we lose to and hire from" for a quick retention view instead, and "Talent flow for one function" when one function matters more than the whole company.
- **Best for:** Talent Acquisition Leader, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Company (e.g. contosoretail.com); Rivals we already watch (optional) (e.g. litwaregoods.com, relecloud.com, vanarsdel.com); Job family (optional) (e.g. Software Developers); Location (optional) (e.g. United States of America); Context (optional) (e.g. leadership benchmarks us against grocery chains only)

### Detailed prompt

```text
Act as my talent-intelligence lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Rivals we already watch (optional): [up to 3 websites, e.g. litwaregoods.com, relecloud.com, vanarsdel.com]
- Job family (optional): [e.g. Software Developers; default: all]
- Location (optional): [e.g. United States of America; default: all]
- Context (optional): [e.g. "leadership benchmarks us against grocery chains only"]

STEPS
1. Find the company by website; pick the parent if a brand or subsidiary also matches; use Draup's exact name.
2. Pull the profile (reported headcount) and the month-by-month talent flow for the default window to get total hires and exits, people tracked in the last month, and coverage.
3. Pull the top 25 companies by total moves (hires plus exits) with my filters.
4. Clean the list: move our parent, subsidiaries and companies I confirm we acquired to "Internal moves"; drop "Self Employed", freelance and unnamed rows; treat unflagged rows with our own brand or a former name as internal (ask); label universities "campus hiring", outside the tiers; merge one corporate group's entries; label staffing and IT-services firms "services firm" (they often supply contractors).
5. Type each company: Feeder (hires at least 2× exits), Destination (exits at least 2× hires), Two-way (in between) (editable defaults). Tier 1: the top 5 by total moves with 30 or more; Tier 2: the next 10 with 30 or more; Watch: 15–29 moves (editable defaults).
6. Pull Draup's list of our top business competitors and mark each company "talent and business", "business only" or "talent only".
7. For each watched rival not in the top 25, look up its direct exchange with us by its exact Draup name (retry once with the plain name; read only that company's row).

OUTPUT
- Bottom line: 2 sentences: how many companies we really compete with for people, and how far that list differs from the business list.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Talent competitors": Tier | Company | Hires | Exits | Type. Up to 15 rows.
- "Business vs talent competitors": one line each for overlap, business only and talent only.
- "Copy-ready list": one line with the Tier 1 and Tier 2 names in Draup's exact spelling.
- Gaps: Draup sees job moves, not offers declined or candidates lost late; check your applicant tracking data.
- Detail: window; filters; totals; coverage; internal moves removed; the Watch tier; watched rivals' exchange counts.

RULES
- Business competitor lists can include unrelated names: keep those with an obvious market overlap; say how many you dropped.
- A watched rival with fewer than 15 moves is "not a talent competitor in this window", not "no data".
- If coverage is under 30%, say the list likely misses frontline roles or business units Draup keeps as separate profiles; offer to add our largest flagged subsidiary.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "hires, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build [Company]'s talent-competitor list from Draup job moves, latest tracked 12 months: top companies by total moves, tiered and typed (feeder, destination, two-way), compared with Draup's business competitors, plus a copy-ready list.
```

### Follow-ups

- Save Tier 1 and Tier 2 as my talent competitors for the rest of this conversation.
- Now run "Hiring and attrition rates vs rivals" for our Tier 1 companies.
- Rebuild the list for Software Developers only and show which companies change tier.
- Write a short note to leadership explaining why our talent competitors differ from our business competitors. Check your Draup licence before publishing Draup data externally.

### Tips

- Expect surprises: companies from other industries often feature, because people move by skill, not by sector.
- Build one list per major job family if your workforce is mixed; one company-wide list tends to be dominated by the largest population.
- Re-run after an acquisition or a big reorganisation, when the list tends to move.

## Where a rival's leavers go

- **id:** `rivals-leaver-destinations`
- **What you get:** The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- **Use it when:** A rival is restructuring or losing people and you want to recruit from it, or as a staffing or search firm sizing a candidate pool. Use "Head-to-head with one rival" when you only care about the flow between you two, "Talent risk after a rival's acquisition" after an acquisition, and "Which rivals are cutting, and who gains" to sweep up to 3 rivals at once.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Rival (e.g. adatum.com); Our company (optional) (e.g. fabrikam.com); Job family (optional) (e.g. Computer Hardware Engineering); Location (optional) (e.g. United States of America); Context (optional) (e.g. we need 40 verification engineers this year)

### Detailed prompt

```text
Act as my recruiting-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. adatum.com]
- Our company (optional): [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Computer Hardware Engineering; default: all]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Context (optional): [e.g. "we need 40 verification engineers this year"]

STEPS
1. Find the rival (and our company) by website; pick parents, not subsidiaries; use exact Draup names. Check a job family against the families Draup tracks at the rival.
2. Pull the rival's exits and attrition rate for the default window, with my filters. Average people tracked = exits ÷ attrition rate × 100; for coverage, compare the unfiltered figure (one more lookup if I set filters) with its reported headcount.
3. Pull the rival's top 15 destinations by exits, same window and filters.
4. Clean: drop the rival's own parent and subsidiaries; flag a recently spun-off former unit (people moving there may not have changed jobs); drop "Self Employed" and unnamed rows; merge one group's entries.
5. Find our row in the rival's flow using our exact Draup name in quotes (retry once with the plain name; read only our row): their exits to us and our moves back to them. Our share = their exits to us ÷ their total exits; give our rank among destinations.
6. Group destinations: same-industry, large tech, services and consulting, other.
7. Pull news from the last 90 days (up to 365) where the rival is the actor: layoffs, restructuring, closures. Flag items dated after the flow window.

OUTPUT
- Bottom line: 2 sentences: where the rival's people go, whether we get our share, and the opening for us.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Where they go": Company | Exits from rival | Moves back to rival | Net for rival. Top 10.
- "Our share": one line: our count of their exits, our share %, our rank, and our moves to them (net for us).
- "News that widens the pool": up to 3 bullets: date, what happened, as-reported numbers.
- Gaps: Draup can't see who is open to a move now; check your applicant data.
- Detail: window; filters; total exits; attrition rate; people tracked; reported headcount; coverage; top-10 share of exits; destination groups; removed rows.

RULES
- Call a destination "out-recruiting us" when it takes at least twice our number from the rival and 30 or more (editable default).
- Give our share as a percentage only if the rival's total exits are 30 or more.
- Never present moves into a spin-off as people choosing a competitor.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where do [Rival]'s leavers go? Draup talent flow, latest tracked 12 months: top 10 destinations, our share of their exits and rank, who takes twice our number, plus layoff news from the last 90 days.
```

### Follow-ups

- Repeat this for Computer Hardware Engineering only and show how the destinations change.
- Run "Which cities a rival is growing in" for the same rival to see where its exits are concentrated.
- For the two companies out-recruiting us, show who they hire from besides this rival.
- Draft a three-bullet pitch to a hiring manager on why now is the moment to recruit from this rival. Check your Draup licence before publishing Draup data externally.

### Tips

- The companies that out-recruit you for a rival's people are your real competition for that talent; study their offers, not only the rival's.
- Use the job-family filter for big employers; company-wide destinations are often dominated by teams you don't hire.
- Counts here come from the rival's side; your own talent-flow view of the same pair can differ slightly, so quote one side consistently.
- Leave the location filter off for a rival based mainly in one country: many moves carry no location, so the filter can hide most of its leavers and change who ranks first.

## Talent risk after a rival's acquisition

- **id:** `rivals-acquisition-talent`
- **What you get:** For an acquisition a rival completed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.
- **Use it when:** 6–24 months after a competitor buys a company whose talent you want, or to check retention after your own acquisition (run it with your company as the acquirer). Use "Where a rival's leavers go" when no acquisition is involved.
- **Best for:** Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Acquirer (e.g. cohosoftware.com); Acquired company (optional) (e.g. Informatica); Job family (optional) (e.g. Software Developers); Context (optional) (e.g. we want their data-integration engineers)

### Detailed prompt

```text
Act as my M&A talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Acquirer: [website of the acquiring company, e.g. cohosoftware.com]
- Acquired company (optional): [name, e.g. Informatica; default: the largest acquisition in the last 3 years with a Draup company profile]
- Job family (optional): [e.g. Software Developers; default: all]
- Context (optional): [e.g. "we want their data-integration engineers"]

STEPS
1. Find the acquirer by website; pick the parent; use Draup's exact name.
2. Pull the acquirer's acquisitions from the last 3 years: date, company, size, stated intent. Some acquisitions are missing details; read each one in full. Show the 5 largest (newest first where size is missing).
3. Pick the acquired company I named, else the largest acquisition with a Draup company profile that closed at least 6 months before the end of the talent-flow window (about 3 months ago). Find its profile; if it has none, say so and offer the next acquisition.
4. Pull the acquired company's month-by-month talent flow from 12 months before the acquisition month to the end of the latest window (at most 36 months), with my filters.
5. Pull its destinations twice: for the 12 months before the acquisition, and for the months after it. In each, the acquirer's row (flagged as its parent) is integration transfer, not attrition: external exits = total exits − transfers to the acquirer.
6. Compute monthly averages before and after: external exits, hires under its own name, transfers to the acquirer; plus tracked workforce at the acquisition month and at the end. A one-month drop that matches a large transfer is an entity change, not a walk-out.
7. List the top 8 external destinations after the acquisition.

OUTPUT
- Bottom line: 2 sentences: are the acquired company's people leaving faster than before the acquisition, and is there a recruiting window for us.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Before vs after the acquisition": Measure | Before (monthly average) | After (monthly average). Rows: external exits, hires under its own name, transfers to the acquirer, tracked workforce (start → end).
- "Where external leavers go": Company | Exits | Net. Top 8.
- Gaps: Draup can't see retention bonuses or which teams were integrated. After integration, hiring often moves to the acquirer's name, so fewer hires under its own name is not a freeze.
- Detail: acquisition list; full monthly series; windows used; coverage of the acquired company (unfiltered tracked vs reported headcount; "not available" if no reported headcount, common after an acquisition).

RULES
- Call it a talent exodus when average monthly external exits after the acquisition are at least 1.5× the pre-acquisition average; 1.0–1.5× is "elevated"; below 1.0× is "stable" (editable defaults).
- If fewer than 6 months of post-acquisition data sit inside the window, say it is too early to judge.
- Acquisition prices are as reported, in USD; leave missing sizes blank rather than estimating.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and job family to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "external exits, job moves per month, Jun [year]–May [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never use months after it. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
After [Acquirer] acquired [Acquired company]: Draup external exits before vs after the acquisition (transfers into the acquirer removed), hires, tracked workforce, top external destinations, and whether there's a recruiting window.
```

### Follow-ups

- Run the same check for the acquirer's second-largest acquisition.
- Narrow it to Software Developers and show whether engineers leave faster than everyone else.
- For the top external destination, run "Where a rival's leavers go" to see who else recruits this talent.
- Draft a one-paragraph brief for our hiring managers on the window this acquisition opens. Check your Draup licence before publishing Draup data externally.

### Tips

- Attrition at acquired companies often rises once retention packages vest, commonly 12–24 months after close; re-run at intervals.
- A sharp drop in the acquired company's headcount right after integration usually means people moved to the acquirer's payroll, not that they quit.
- Run it on your own acquisitions too: the external-exit trend is an early retention warning.

## Head-to-head with one rival

- **id:** `rivals-head-to-head`
- **What you get:** Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- **Use it when:** One company keeps coming up in exit interviews or offer declines. Use "Who we lose to and hire from" first if you don't yet know which rival to pick, "Where a rival's leavers go" to see everyone who recruits from them, and "Which career stage we lose to rivals" to compare career stages across your top 5 rivals at once.
- **Best for:** Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. contosoretail.com); Rival (e.g. litwaregoods.com); Experience bands (optional) (e.g. 0–4, 5–10, 11+ years); Job families (optional) (e.g. Software Developers, Business Intelligence & Analytics); Context (optional) (e.g. we keep losing offer finalists to them)

### Detailed prompt

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Rival: [website, e.g. litwaregoods.com]
- Experience bands (optional): [default: 0–4, 5–10 and 11+ years of total experience]
- Job families (optional): [up to 3, e.g. Software Developers, Business Intelligence & Analytics]
- Context (optional): [e.g. "we keep losing offer finalists to them"]

STEPS
1. Find both companies by website; pick parents; use the rival's exact Draup name (e.g. "Northwind Traders Inc.") in quotes as the talent-flow filter. If nothing comes back, retry once with the plain name and say so.
2. For the default window (the 12 months ending about 3 months ago), pull our talent flow narrowed to the rival and read the rival's own row: hires from them, exits to them, net. Ignore other rows that come back (moves linked to the rival in other ways).
3. Pull our month-by-month talent flow for the same window (sum hires and exits; people tracked in the last month) and our profile (reported headcount) for coverage. Work out the rival's share of our hires and exits.
4. Repeat step 2 for each experience band.
5. Pull our metros narrowed to the rival: top 8 by total moves, with hires, exits and net.
6. If I named job families, check them against the families Draup tracks at our company and repeat step 2 for each (up to 3).

OUTPUT
- Bottom line: 2 sentences: are we winning or losing the exchange, at what level and where.
- Recommended next step: one action with an owner and a date (e.g. "Total rewards reviews mid-career offers in the metro where we lose most to this rival") and the number behind it.
- "The exchange": Slice | Hires from rival | Exits to rival | Net | Verdict. Rows: total, each experience band, each job family.
- "Where it happens": Metro | Hires | Exits | Net. Top 8.
- Gaps: Draup can't see offers, counter-offers or pay; check offer-decline reasons and exit interviews that name this rival.
- Detail: window; the rival's share of our hires and exits; band, family and metro notes.

RULES
- Verdict: "winning" when hires are at least 1.2× exits, "losing" when exits are at least 1.2× hires, otherwise "even" (editable default); any slice under 30 moves is "too small to call".
- Band, family and metro rows can add up to less than the total because some moves lack experience, family or metro data: say so rather than forcing totals to match. If my job families cover under half the moves, say so and suggest the families that hold the rest.
- Shares only when the base is 30 or more moves.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "exits to rival, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = profiles tracked ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Head-to-head talent flow between [Our company] and [Rival] in Draup, latest tracked 12 months: hires, exits and net in total, by experience band, by metro and by [Job families], with a win/lose/even verdict per slice.
```

### Follow-ups

- Run the same head-to-head for our second-biggest destination.
- Show the head-to-head for India only.
- Run "Where a rival's leavers go" for this rival to see who else recruits from them.
- Draft talking points for a hiring manager on how to compete with this rival for mid-career candidates. Check your Draup licence before publishing Draup data externally.
- Run "Does brand explain losing people to rivals?" for this rival to test whether employer brand is part of the reason.

### Tips

- Use the rival's exact name as Draup spells it; a near-miss name can return nothing or catch other companies.
- The experience split often tells the real story: you may win graduates and lose mid-career people to the same company.
- Pair the metro table with your own offer-decline data for that city before changing pay.
- These counts come from your side; the same pair viewed from the rival's side can differ slightly, so don't mix the two views.

## Which rivals are growing in our city

- **id:** `rivals-city-race`
- **What you get:** For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.
- **Use it when:** Before a local hiring push or site expansion in a city you share with competitors. Use "Which cities a rival is growing in" to see one rival across all its cities.
- **Best for:** Talent Acquisition Leader, Location Strategy & GCC, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** City (e.g. Bengaluru); Rivals (e.g. tailspinbank.com, fabrikamgoods.com, cohobank.com, litwaregoods.com); Our company (optional) (e.g. contosoretail.com); Job family (optional) (e.g. Software Developers); Context (optional) (e.g. we plan to add 200 engineers here next year)

### Detailed prompt

```text
Act as my local talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [e.g. Bengaluru]
- Rivals: [up to 4 websites, e.g. tailspinbank.com, fabrikamgoods.com, cohobank.com, litwaregoods.com — skip if you saved talent competitors]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Software Developers; default: all]
- Context (optional): [e.g. "we plan to add 200 engineers here next year"]

STEPS
1. Resolve the city to Draup's metro name (e.g. "Bengaluru Area, India") and say which name you used. Find each company by website; pick parents; use exact names. Up to 4 companies including ours in the first pass (about 3 lookups each); offer to continue with more.
2. For each company, over the default window (the 12 months ending about 3 months ago) and filtered to the city (and job family): pull its row for that metro (hires, exits, net) and its workforce change there (net and %).
3. From the change and its percentage, work out each company's tracked workforce in the city at the start (change ÷ percentage × 100) and at the end. Local hiring rate = hires ÷ average workforce × 100; local attrition rate = exits ÷ the same base × 100.
4. If a company returns nothing for the city, record "no tracked presence"; never write zero. If its change is 0%, skip its rates rather than divide by zero.
5. Rank companies by net gain.

OUTPUT
- Bottom line: 2 sentences: who is building up fastest in this city and who is losing people we could hire.
- Recommended next step: one action with an owner and a date (e.g. "Sourcing lead targets the rival with the highest local attrition in next month's campaign") and the number behind it.
- "Local race": Company | Hires | Exits | Net | Growth %. Sorted by net gain; ours marked.
- "Who to recruit from": up to 3 bullets: rivals with 50 or more local exits and a local attrition rate above ours (or above the group median if we're not included).
- Gaps: local figures are people Draup tracks at each company in the metro, not official site headcount; Draup can't see planned openings, so check news and site announcements.
- Detail: tracked workforce at start and end; local hiring and attrition rates; window; filters; metro name used.

RULES
- Rank only companies with 30 or more local moves; list the rest as "small local presence" with counts only (editable default).
- Compare companies with each other; never compare a local tracked workforce with a reported headcount.
- Call a company "building up" when local growth is 5% or more over the window (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "local net gain, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop moves between a company and its own subsidiaries or parent. City figures cover only moves with a recorded location: compare companies with each other, never with company-wide totals. No percentages on fewer than 30 moves.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
In [City], rank [Rivals] and us by net talent gain from Draup talent flow, latest tracked 12 months: hires, exits, net, local growth %, local attrition rate, and which rivals are losing people we could hire.
```

### Follow-ups

- Repeat this for Software Developers only.
- For the fastest-growing rival, run "Which cities a rival is growing in" to see whether this city is its main bet.
- For the rival losing the most people here, run "Where a rival's leavers go" filtered to this city.
- Draft a short local market note for our site leader. Check your Draup licence before publishing Draup data externally.

### Tips

- Use Draup's metro name for the city; a bare city name may not match.
- A company with a small local presence can still post a high growth percentage; the 30-move floor keeps it out of the ranking.
- Add your own company so the ranking shows where you stand, not just the rivals.

## Is a rival targeting our team?

- **id:** `rivals-targeting-our-team`
- **What you get:** An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict.
- **Use it when:** A rival's ads for your roles start appearing in your cities, or staff mention recruiter approaches, and you want to act before resignations show up. Use "Head-to-head with one rival" for the full 12-month exchange by band and metro, "What's behind a rival's hiring surge" for everything the rival is hiring, and "Who is hiring this role most" to rank every company posting your role in your city.
- **Best for:** Talent Acquisition Leader, HR Business Partner, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. fabrikam.com); Rival (e.g. adatumindustrial.com); Our key titles (e.g. controls engineer, embedded software engineer); Our metros (e.g. Atlanta, Phoenix); Context (optional) (e.g. two firmware leads resigned last month)

### Detailed prompt

```text
Act as my competitive recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Rival: [website, e.g. adatumindustrial.com]
- Our key titles: [up to 3 job titles, e.g. controls engineer, embedded software engineer]
- Our metros: [up to 3 cities, e.g. Atlanta, Phoenix — skip if you ran the start-here prompt]
- Context (optional): [e.g. "two firmware leads resigned last month"]

STEPS
1. Find both companies by website; pick parents; use Draup's exact names (postings match only the exact name) and Draup's metro names.
2. Pull postings for my titles in my metros, both companies in one view: the last 3 months, then the 9 months before. Compare each company's last 3 months with its earlier quarterly average (the 9-month count ÷ 3).
3. Repeat step 2 without the metro filter: is the push local or company-wide?
4. Pull the top 10 titles in the rival's matching postings in my metros, last 3 months: which of our roles it is after. If it has none, confirm its name with one broader title word before calling it zero.
5. Pull our moves with the rival (exact name in quotes) for the latest 6 tracked months and the 6 before; read only the rival's row: exits to it, hires from it. If both periods show under 5 moves, check our coverage; under 30%, rerun on our largest flagged subsidiary.
6. Pull our metros narrowed to the rival, latest tracked 12 months: top 5 by exits.
7. Verdicts (editable defaults). Postings: "stepping up" if the rival's last 3 months are 20%+ above its earlier quarterly average, with 10+ postings; "easing" if 20%+ below; else "steady". Flow: "rising" if latest-6-month exits to the rival are at least 1.25× the earlier 6, and 10+; else "flat" or "falling". Overall: "Act now" if postings step up and flow rises, or postings step up in a metro where we lost 10+ people to the rival; "Watch" if one moves; else "Low risk".

OUTPUT
- Bottom line: 2 sentences: the overall verdict and what it means for our teams there.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Their postings vs ours": Scope | Rival, last 3 months | Rival, earlier quarterly average | Us, last 3 months | Us, earlier quarterly average. Rows: my metros, all locations.
- "Our moves with this rival": Period | Exits to rival | Hires from rival | Net. Rows: earlier 6 months, latest 6 months.
- Gaps: postings show intent, not who is approached; moves lag about 3 months. Check resignations, reported approaches and offer declines naming this rival.
- Detail: the rival's top matching titles; metros where we lose people to it; exact windows.

RULES
- Matching postings contain my title words, so some are different roles: say which titles were counted and drop clearly different ones.
- Never call it targeting from postings alone: say "competing for the same titles" unless our exits to the rival are also rising.
- Show a change percentage only when the earlier quarterly average or 6-month count is 10 or more (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, title and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Sep–Nov [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Compare posting periods from explicit windows. Company job postings carry no pay.
- Talent flow counts job moves, not people, in windows ending about 3 months ago: print each window. Metro rows hold only located moves. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Rival] going after our [Our key titles] in [Our metros]? Compare its Draup postings for those titles, last 3 months vs before and vs ours, with our exits to it over the last two half-years; give a verdict.
```

### Follow-ups

- Run "Head-to-head with one rival" for this rival to see the full year by experience band and metro.
- Repeat the check for our second most-contested rival and put the two verdicts side by side.
- Compare the skills in the rival's matching postings with the skills in our open roles for the same titles.
- Draft a short alert for the hiring managers in the affected metro with two retention actions. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it monthly for your two or three most-contested rivals; the postings side moves months before resignations appear in job-move data.
- Use the titles your people actually hold, not internal job codes; short, common title words match more postings but also more unrelated roles.
- A rival hiring your titles in your city is often a growth plan rather than a raid; stay conversations and fair pay checks help either way.
- Enter 2–3 title variants per role (for example data analyst, reporting analyst, healthcare data analyst); one exact title often matches few postings in a single metro.

## Which career stage we lose to rivals

- **id:** `rivals-career-stage-losses`
- **What you get:** Your exits to your top 5 talent destinations split by experience band in one view, with each rival's pressure band, its net balance per band and the career stage where rivals take the biggest share of your leavers.
- **Use it when:** You suspect your retention problem sits at one career stage (graduates, mid-career or senior people) but don't know which rivals drive it. Use "Head-to-head with one rival" to go deep on a single rival by band, metro and family, and "Who we lose to and hire from" if you don't yet know your top destinations.
- **Best for:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. fabrikam.com); Rivals (optional) (e.g. cohoindustrial.com, adatumindustrial.com, adventure-works.com); Experience bands (optional) (e.g. 0–4, 5–10, 11+ years); Location (optional) (e.g. United States of America); Job families (optional) (e.g. Software Developers); Context (optional) (e.g. graduates leave after two years)

### Detailed prompt

```text
Act as my retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Rivals (optional): [up to 5 websites, e.g. cohoindustrial.com, adatumindustrial.com, adventure-works.com; default: our top 5 destinations by exits]
- Experience bands (optional): [up to 3, in total years, e.g. 0–4, 5–10, 11+]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Job families (optional): [1–3, e.g. Software Developers; default: all]
- Context (optional): [e.g. "graduates leave after two years"]

STEPS
1. Find our company and any rivals by website; pick parents; use Draup's exact names. Match job families and location to Draup's names.
2. Pull our profile (reported headcount) and unfiltered monthly talent flow for the default window: total exits, people tracked in the last month, coverage.
3. If I named no rivals, pull our top 15 destinations by exits with my filters. Clean: drop rows flagged as our parent or subsidiaries, unflagged rows with our own brand or former name, companies I confirm we acquired (ask, never assume), "Self Employed", unnamed rows and universities; merge one group's entries. Keep the top 5.
4. For each band, with my filters: pull our total exits for the band, then our flow narrowed to the 5 rivals by exact Draup names in quotes (one lookup), reading only their rows: exits to them, hires from them.
5. For each rival and band: exits, net and share of our band exits.
6. Name each rival's "pressure band", first match wins: "too small" under 10 exits; the band with half or more of the exits to it and a net loss there; "we win [band]" if that band shows a net gain; else "spread across stages" (editable defaults). Then name the band where the 5 rivals together take the biggest share.

OUTPUT
- Bottom line: 2 sentences: the career stage we lose most to these rivals, to whom, and what it means.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Exits to each rival by career stage": Rival | [band 1] | [band 2] | [band 3] | Pressure band. Exit counts, with net in brackets.
- "Where the pressure sits": Band | Our exits | Top-5 rivals' share | Biggest taker. One row per band.
- Gaps: Draup can't see pay, offers or reasons; check exit interviews in the pressure band.
- Detail: hires from each rival by band; window; filters; band totals; coverage; rows removed.

RULES
- Show a share only on a base of 30+ exits; call a cell under 10 exits "too small to read" and keep it out of the bottom line (editable defaults).
- Band rows can sum to less than the total (some profiles lack experience data): say so.
- Under 100 exits in total: say it is too thin to split and offer to drop the family filter (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Split [Our company]'s exits to our top 5 talent destinations (or [Rivals]) by experience band from Draup talent flow, latest tracked 12 months: exits and net per band, each rival's pressure band, and the stage we lose most.
```

### Follow-ups

- Run "Head-to-head with one rival" for the rival with the clearest pressure band.
- Repeat this for Software Developers only and show which pressure bands change.
- Add the companies we hire each band from, so we can see where we win back the same career stage.
- Turn the pressure-band findings into three bullets for our retention working group. Check your Draup licence before publishing Draup data externally.

### Tips

- Large technology firms often take early-career people while specialist rivals take experienced ones; the fix for each is different (development paths versus senior pay and scope).
- Run it once company-wide, then for your most critical job family: a rival can look harmless overall and still take most of your senior engineers.
- Pair the pressure band with your own tenure-at-exit data before changing pay or promotion rules.

## Leader moves in my function at rivals

- **id:** `rivals-function-leader-moves`
- **What you get:** Counts of leadership hires, exits and promotions in one function (HR and talent acquisition, engineering, product or any other) at up to 3 rivals over the last year, where departing leaders went, whether their teams followed, and what the pattern may signal. No names.
- **Use it when:** You want to know whether rivals' leadership in a function is stable, rebuilding or losing people to someone else. Pick HR and talent acquisition to read a rival's recruiting machine: a new or departing head of talent acquisition often comes before a change in how much it hires. Use "What's behind a rival's hiring surge" to check whether postings followed, "Where a rival's leavers go" for all of a rival's leavers rather than leaders, and "Leadership shake-ups at my watch-list" for announced senior changes in the news.
- **Best for:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Rivals (e.g. cohobank.com, contosocredit.com, woodgrovebank.com); Function (e.g. HR and talent acquisition, or product management); Our company (optional) (e.g. contosoretail.com); Period (optional) (e.g. last 12 months); Context (optional) (e.g. we need two TA directors)

### Detailed prompt

```text
Act as my leadership-talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 3 websites, e.g. cohobank.com, contosocredit.com, woodgrovebank.com — skip if you saved talent competitors]
- Function: [in plain words; preset: HR and talent acquisition; or e.g. product management, firmware and embedded engineering]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Period (optional): [default: last 12 months, in two halves]
- Context (optional): [e.g. "we need two TA directors"]

STEPS
1. Find each company by website; pick the parent; use Draup's exact names. Match my function to 1–2 Draup work areas and say which: HR and talent acquisition = "Talent Acquisition" + "HR Strategy & Governance" (add "Compensation & Benefits" or "Learning & Development" if I ask). If ambiguous, ask me.
2. For each rival, pull its leadership moves (hires, exits, promotions) in those work areas. Lookups are long: one rival at a time (both HR areas in one lookup; otherwise one area at a time); keep only counts.
3. Keep moves inside the period; note the latest move date (about 3 months' lag). Count by type, level (C-level, senior, mid-level leadership, director), work area and half-year.
4. Exits: the destination is the leader's current company; one with the rival's name, or a subsidiary, is "internal or re-filed". Hires: the source is the employer just before joining. Count both by company; group singles as "other".
5. For each destination taking 2+ of a rival's leaders, pull the rival's job moves to and from it, latest tracked 12 months (exact name in quotes; its row only): are teams following?
6. If I gave our company, count each rival's leaders who joined or left us.

OUTPUT
- Bottom line: 2 sentences: which rival's leadership in this function changed most and what it may mean for its hiring.
- Recommended next step: one action with an owner and a date and the count behind it.
- "Leadership moves": Rival | Hires | Exits | Promotions | Senior moves (C-level and senior leadership). Period totals.
- "Where leaders went, did teams follow": Rival to destination | Leaders moved | Job moves to it, 12 months | Moves back. 2+ leaders only, up to 6; list the rest in one line.
- "What it may signal": 2–3 bullets labelled "interpretation" (e.g. several new TA leaders = rebuilding recruiting; senior exits = strategy reset; promotions only = stable).
- Gaps: Draup sees publicly profiled leaders only; interim and unannounced changes may be missing.
- Detail: per rival: last 6 months vs the 6 before, level and work-area split, hire sources, internal moves, latest move date, moves involving us. For single moves, pair a company with the half-year only.

RULES
- Companies and counts only: never output a leader's name, an identifying title-plus-company combination, profile link or career history, even if I ask.
- A "signal" needs 3+ moves of one type at one rival within 6 months (editable default). Say "teams may be following" only when a destination took 2+ leaders and 30+ job moves from the rival (editable default); label it an interpretation.
- Promotions are internal mobility, not turnover; keep them out of exit counts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and work area to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every rival and work area came back: empty means an unrecognised name or no recorded moves, not stability; say which and retry once with a broader work area.
- Put the window and the unit on every number (e.g. "leadership exits, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Leadership data are aggregate only: counts by type, level, work area and company. Never output names, profiles or contact details; never infer gender, ethnicity, age or other protected traits.
- Talent flow counts job moves, not people: print the window. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Count leadership hires, exits and promotions in [Function] at [Rivals] in Draup, last 12 months by half-year and level: where leavers went by company, whether teams followed, and what it may signal. No names.
```

### Follow-ups

- Add a second work area (for example Compensation & Benefits) for the same rivals and show whether the pattern holds.
- For the rival with the most new talent-acquisition leaders, run "What's behind a rival's hiring surge".
- Run the same count for our own company so we can compare leadership stability.
- For the destination taking the most leaders, run "Where a rival's leavers go" to see who else recruits from this rival.
- Summarise the pattern in three bullets for our CHRO or function leadership team, without names. Check your Draup licence before publishing Draup data externally.

### Tips

- Several new talent-acquisition or HR business-partner leaders in a short period often signal a reorganisation or a recruiting push; check the rival's postings a month or two later.
- Several leadership exits to the same company within a few months often come before a wider wave of moves from the same teams; recheck job moves a quarter later.
- Small or private rivals can show few or no recorded leadership moves, and moves surface with a lag; read an empty or quiet result as unknown, not stable.
- Keep outputs to counts and companies; that is enough to spot a pattern and safe to share internally.

## Is it rivals or the whole market?

- **id:** `rivals-rival-or-market`
- **What you get:** A verdict on whether your leavers go mainly to same-industry rivals, to one other industry, or thinly across the whole market, with the industry mix of your main destinations, the shift on the year before, and the retention response that fits.
- **Use it when:** Leaders ask whether attrition is a competitor problem or a market-wide pull, before you fund a rival-specific counter-offer or retention plan. Use "Who we lose to and hire from" for the company-by-company list, "Talent flow for one function" for one function's top destinations, and "Which career stage we lose to rivals" when the rivals are already known.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Company (e.g. northwindhealth.com); Job families (optional) (e.g. Business Intelligence & Analytics); Location (optional) (e.g. United States of America); Context (optional) (e.g. leaders think two rivals take our analysts)

### Detailed prompt

```text
Act as my retention strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Job families (optional): [1–2, e.g. Business Intelligence & Analytics; default: all]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Context (optional): [e.g. "leaders think two rivals take our analysts"]

STEPS
1. Find our company by website (a group with several brands: use the profile "Find all our company's Draup profiles" recommends). Note our reported headcount and Draup's primary industry for us.
2. Pull our total exits for the default window and for the 12 months before it, with my filters.
3. Pull our top 25 destinations by exits for each window, same filters, and the number of companies our leavers went to.
4. Clean both lists: move our parent, subsidiaries and unflagged rows with our brand or a former name into "Internal moves"; drop "Self Employed" and unnamed rows; list universities as "study"; flag one-way flows of hundreds (almost no hires back) as possible transfers, outsourcing or divestitures and ask me; until I confirm, give the verdict both ways (a rival can simply be taking our people).
5. Look up Draup's primary industry for the top 6 external destinations in the latest window (editable default; reuse any already returned). Group them: same industry as ours, financial services, technology, consulting and IT services, healthcare providers, other.
6. For each window: the top 10 external destinations' share of all exits; the same-industry destinations' share; the biggest single destination's share.
7. Verdict, first match wins (editable defaults): "Too thin to call" if total exits are under 100; "Rival problem" if same-industry destinations take 10% or more of all exits, or one of them takes 5% or more; "Pull from [industry]" if the top 10 external destinations take 20% or more and one other industry holds most of that; else "Market-wide pull".

OUTPUT
- Bottom line: 2 sentences: the verdict, the share behind it, and whether a rival-specific or broad retention response fits.
- Recommended next step: one action with an owner and a date and the share that justifies it.
- "Where our leavers go": Group | Companies | Exits, latest 12 months | Share of all exits | Share, year before. Rows: each industry group, "other named destinations (not classified)", "long tail".
- "Biggest single destinations": Company | Industry | Exits | Hires back | Net. Top 6 external.
- Gaps: Draup can't see reasons or offers; check exit reasons by destination type.
- Detail: windows; filters; total exits each year; destination companies; internal moves; one-way flows flagged; coverage.

RULES
- Compare shares, not raw counts, between years: total exits often differ a lot.
- Never assign an industry from memory: use Draup's primary industry, or write "not classified" and offer to look it up.
- The "long tail" is every exit outside the top 25; say how many companies it spans.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Do [Company]'s leavers go to same-industry rivals or across the market? Draup talent flow, latest 12 tracked months vs the year before: industry mix of top destinations, shares of all exits, and a verdict.
```

### Follow-ups

- Classify the next 6 destinations by Draup's industry and update the shares.
- Repeat this for Business Intelligence & Analytics only and show how the verdict changes.
- For the biggest non-rival industry taking our people, list its top 5 companies and what we lose to each.
- Write a three-bullet note for our CHRO on whether to fund a rival-specific retention plan. Check your Draup licence before publishing Draup data externally.

### Tips

- A thin spread across hundreds of companies usually calls for broad levers (pay review, career paths, manager quality) rather than counter-offers aimed at one rival.
- Confirm big one-way flows before setting them aside: an outsourcing contract or divestiture can look like a rival taking your people, but so can a real rival push.
- Run it with and without a job-family filter; specialists often go to a narrower set of employers than the company as a whole.
- If coverage is low, the destinations still show direction, but treat the shares as indicative.

## Which rivals are cutting, and who gains

- **id:** `rivals-cutting-who-gains`
- **What you get:** One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.
- **Use it when:** As a monthly sweep of your watch-list when you want one answer to "where should we recruit this month?". Use "Where a rival's leavers go" to go deep on one rival, "Is a rival growing or shrinking?" for one rival's month-by-month trend, "Layoff tracker for an industry or region" when you only need the headlines, and "Talent affected by recent layoffs" to size the people affected by one cut.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Rivals (e.g. adatumhealth.org, alpineskihealth.org, southridgehealth.org); Our company (e.g. northwindhealth.com); Job family (optional) (e.g. Business Intelligence & Analytics); News window (optional) (e.g. last 90 days); Context (optional) (e.g. we have 25 open claims and analytics roles)

### Detailed prompt

```text
Act as my recruiting-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 3 websites, e.g. adatumhealth.org, alpineskihealth.org, southridgehealth.org — skip if you saved talent competitors]
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Job family (optional): [e.g. Business Intelligence & Analytics; default: all]
- News window (optional): [default: last 90 days; up to 365]
- Context (optional): [e.g. "we have 25 open claims and analytics roles"]

STEPS
1. Find each company by website and use Draup's exact names.
2. Pull news for all rivals in one search: layoffs, restructuring, closures and market exits in the news window. Keep items where a rival is the actor and jobs are affected; set aside plan, product or customer cuts that mention no jobs. Note dates and as-reported job numbers.
3. For each rival, with my family filter: its total exits for the default window, then its top 12 destinations by exits.
4. Clean each list: drop the rival's parent and subsidiaries, "Self Employed" and unnamed rows; flag a recently spun-off former unit. Keep one-way flows in: a rival cutting jobs loses people one way; label a flow of hundreds "possible acquisition or transfer, unconfirmed".
5. Find our row in each list; if missing, pull the rival's flow narrowed to our exact Draup name in quotes and read only our row. Record their exits to us, our moves to them, our share and rank.
6. Name each rival's top taker (largest external destination) and say whether it "out-recruits us": at least twice our number and 30 or more (editable default).
7. Rank the rivals, first match wins (editable defaults): "Too thin" if the rival has under 100 exits; "Recruit now" if step 2 kept a job-cut item; "Win back share" if a company out-recruits us; else "Watch". Within a group, order by total exits.

OUTPUT
- Bottom line: 2 sentences: where to recruit this month and who is beating us to that talent.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Where to recruit now": Rival | Verdict | Job-cut news (date, as-reported number) | Our share and rank of its exits | Top taker (exits).
- "Who gains from each rival": Rival | Top 3 destinations (exits) | Us: their exits to us / our moves to them.
- Gaps: recent cuts won't show in talent flow yet; Draup can't see who is open to a move. Check your applicant data.
- Detail: windows; filter; total exits per rival; flows labelled or flagged, news set aside, and why.

RULES
- Flag every news item dated after the flow window: its effect is not in the flow yet.
- Give our share as a percentage only when the rival's total exits are 30 or more.
- Never present a plan, product or member cut as a job cut.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and job family to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. No location filter: it keeps only moves with a recorded location. No percentages on fewer than 30 moves.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which of [Rivals] are cutting jobs (news, last 90 days), where have their leavers gone in Draup talent flow, what is our share and rank, and who out-recruits us? One ranked list of where to recruit now.
```

### Follow-ups

- For the top-ranked rival, run "Where a rival's leavers go" with the job-family filter.
- Add two more rivals from my watch-list and rerank.
- For each company that out-recruits us, show who else it hires from besides these rivals.
- Draft a three-bullet brief for hiring managers on which rival to recruit from this month and why. Check your Draup licence before publishing Draup data externally.

### Tips

- Run it on the same day each month so the ranking changes reflect the market, not the window.
- Counts come from each rival's side of the flow; your own view of the same pair can differ slightly, so quote one side consistently.
- Companies that out-recruit you for a rival's people are your real competition for that talent; compare your offer and pitch with theirs.
- Staffing and search firms can use this to pick which rival's talent to pitch to clients this month.

## Rank our teams by attrition pressure

- **id:** `rivals-team-attrition-pressure`
- **What you get:** Your 3–5 teams ranked by external pull: each team's exits and attrition rate against your local or company-wide baseline, the company taking the biggest share of its leavers, whether the market for its main role is heating up, and a High / Elevated / Normal pressure call.
- **Use it when:** For a quarterly retention review across the teams you support, when you need to decide where stay conversations and retention budget go first. Use "Talent flow for one function" to go deep on a single function, "Who we lose to and hire from" for the whole company, "Is a rival targeting our team?" when one named rival is the worry, "Is it rivals or the whole market?" when a team's leavers are spread thinly, and "Where we lose people, site by site" to rank your sites instead of teams.
- **Best for:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 6–10 min
- **Inputs:** Our company (e.g. fabrikam.com); Teams (e.g. Platform engineering: Software Development Engineer; Data science: Data Scientist; Inside sales: Sales Development Representative); Location (optional) (e.g. India); Job families (optional) (e.g. Software Developers); Context (optional) (e.g. Q3 retention review)

### Detailed prompt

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
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, job family, place and company to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every team, role, place and company came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Warn if coverage is under 30% ("about full" above 100%). No percentages on fewer than 30 moves.
- Postings: last 12 months unless I give dates; flag staffing firms and merge duplicate names.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank [Teams] at [Our company] (optional [Location]) by attrition pressure from Draup: each team's exits and rate vs our baseline, its biggest destination, demand trend for its main role, and a High / Elevated / Normal call.
```

### Follow-ups

- Run the next two teams on the same baseline and add them to the table.
- For the team under most pressure, split its exits by experience bands of 0–4, 5–10 and 11+ years.
- Run "Head-to-head with one rival" for the company taking the biggest share of our top team's leavers.
- Compare our employer-brand scores with the company taking most of our top team's leavers, and list up to 3 themes where it scores 0.5 or more higher.
- Turn this into a one-page retention brief for the business-unit leadership team, with one action per team. Check your Draup licence before publishing Draup data externally.

### Tips

- Name each team by the role most of its people hold; the prompt maps that role to Draup's job families, so check the families it picked before you share the ranking.
- A team can show high attrition while the market for its role is cooling; that often points to internal causes such as managers, workload or career paths rather than outside pull.
- The company taking most of a team's leavers is not always a big poster of jobs; many moves happen through referrals and direct approaches, so watch the flow, not just the ads.
- Run it each quarter with the same teams and location so the pressure calls can be compared over time.

## Retention brief for a team's manager

- **id:** `rivals-team-retention-brief`
- **What you get:** A one-page brief a people manager can use before stay conversations: how hard the market is pulling at the team's main role in its city, who could recruit the team, where its pay sits, where our people have gone, the brand themes we win or lose on, a High, Elevated or Normal pressure call and five talking points.
- **Use it when:** Before a manager's stay conversations, a talent review for one critical team, or after a couple of resignations in the same team. Use "Rank our teams by attrition pressure" to decide which of several teams needs this first, "Keep an employee leaving for a rival" when one person has already resigned, and "Is a rival targeting our team?" when one named rival is the worry.
- **Best for:** HR Business Partner, Talent Acquisition Leader, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. fabrikam.com); Team's main role (e.g. Embedded Software Engineer); Team's city (e.g. Detroit); Team's median base pay (optional) (e.g. USD 132,000); Context (optional) (e.g. two resignations to carmakers)

### Detailed prompt

```text
Act as my HR business partner preparing a manager for retention conversations. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Team's main role: [e.g. Embedded Software Engineer]
- Team's city: [e.g. Detroit]
- Team's median base pay (optional): [one figure for the team, not individuals, e.g. USD 132,000]
- Context (optional): [e.g. "two resignations to carmakers"]

STEPS
1. Find our company by website; if the match is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Resolve the role (nearest Draup role if needed; say so) and the city.
2. Market heat: hiring difficulty for the role in the city, with drivers; monthly city postings for the last 24 complete months, last 12 vs previous 12.
3. Who could recruit the team: the 20 employers posting most for the role in the city, last 12 months, job boards excluded (also drop any job board that still appears by name). Flag staffing, engineering-services and IT-services firms and mis-matched names ("check postings"); keep the top 8 hiring for themselves.
4. Pay: median base pay for the role in the city; a team median I gave as % of it.
5. Where our people go: pick the 1–3 of our job families closest to the role (Draup's exact names); if none of our most common families fits, search Draup's family names and say which you used. Pull our top 10 destinations for them, latest 12 tracked months, in the team's country; if none has 10+ exits, rerun over 36 months and label it. If the country is still too thin, say so and rely on postings; show whole-company destinations only labelled "company-wide, mostly other countries", never as this team's rivals. Merge a destination's own units before ranking (e.g. a company and its cloud arm) and say so. Remove our parent, subsidiaries, own-brand units, one-way bulk flows (hundreds out, almost none back: a spin-off or transfer), "Self Employed" and universities.
6. Brand: company-level scores for us and one rival (top in-house destination with 10+ exits, else the largest in-house poster). Themes where either side leads by 0.5+ (editable default), ignoring themes with under 1% of the company's theme mentions (editable default).
7. Pressure call (editable; first match wins):
   - "High": postings Heating and (difficulty High+ or team pay under 95% of median).
   - "Elevated": any one of those three.
   - "Unknown": two or more missing; never Normal.
   - "Normal": none of the three; if one is missing, say which (e.g. "Normal, pay not checked").
   Heating = postings up 10%+, Cooling = down 10%+, else Flat.

OUTPUT
- Bottom line: 2 sentences: how hard the market pulls at this team and the manager's first move.
- Recommended next step: one action (who, what, by when) and its number.
- "Market pull on your team": Measure | Value | What it means. Rows: difficulty (band, top driver); postings trend (%); median base pay (local, USD, 10th–90th); team pay vs median; pressure call.
- "Who could recruit your people": Employer | Postings (12 months) | Type | Our exits to them. Top 8 in-house; then a count of staffing and services firms.
- "Five stay-conversation points": each tied to one number above; no pay promises without budget.
- Gaps: Draup can't see this team's engagement, individual pay or exit reasons; brand scores cover the whole company, not this team, and at manufacturers they often lean on plant and hourly staff reviews, so read them with care for engineers.
- Detail: drivers, monthly postings, destinations removed, theme scores.

RULES
- If exits to every employer are under 10 even over 36 months, say flows are too thin to name a rival; rely on postings.
- Never name or describe individual employees; team-level figures only.

STANDARD RULES (leave as is)
- If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Bracketed example still showing: use my saved context or ask me first.
- Check the role, city and company came back in each answer. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- Hiring difficulty: Draup's relative 0–10 score (higher = harder): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Pay is annual base pay, local currency and USD at Draup's rate, 10th–90th percentile, confidence and salaries (under 30 = indicative; Low confidence = placeholder, never rated on). Base pay only: not bonus, equity or total compensation.
- Postings: last 12 months; job boards out, staffing flagged, duplicates merged.
- Talent flow counts job moves, not people: print the window. No percentages on fewer than 30 moves.
- Brand scores are Draup's 0–10 index from employee reviews: show the review count (under about 300 = directional; gaps under 0.5 = tie); scores only, never quote reviews.
- Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Retention brief for my [Team's main role] team in [Team's city] at [Our company]: hiring difficulty, postings trend, top local employers, market pay vs team median [Team's median base pay], where our people go, brand vs top rival, pressure call, five talking points.
```

### Follow-ups

- Turn the five talking points into a one-page guide the manager can take into each stay conversation.
- Run the same brief for my team's second role and show both side by side.
- Price the pay fix: what would it cost to move the team's median to the market median, by currency?
- Run "Is a rival targeting our team?" for the top in-house employer in the list.
- Turn this brief into one slide for the division head.

### Tips

- Give the team's median pay rather than individual salaries: it keeps the brief shareable with the manager.
- Brand scores are company-wide; a manager's own team experience often matters more, so use them to pick themes, not to promise change.
- For mid-size companies, flows for one function are often thin; the postings and pay sections usually carry the brief.
- Re-run each quarter before talent review so the pressure call is current.

## Keep an employee leaving for a rival

- **id:** `rivals-keep-a-leaver`
- **What you get:** A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points.
- **Use it when:** An employee (or their manager) tells you they plan to leave for a named employer, and you have a day or two to decide what to do. Use "Counter a competing offer" for a candidate who has not joined yet, "Is a rival targeting our team?" if several people are leaving for the same company, and "Does brand explain losing people to rivals?" for the brand picture across all your leavers.
- **Best for:** HR Business Partner, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. fabrikam.com); Employee code (e.g. EMP-1042); Role (e.g. Software Development Engineer); City (e.g. Hyderabad); Years of experience (e.g. 6); Current base (e.g. INR 2,600,000); Destination employer (e.g. contosocloud.com); Their offer (optional) (e.g. INR 3,300,000); Criticality (e.g. High: leads the payments platform rewrite); Our band maximum (optional) (e.g. INR 3,200,000)

### Detailed prompt

```text
Act as my retention adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Employee code: [internal code, never a name, e.g. EMP-1042]
- Role: [e.g. Software Development Engineer]
- City: [e.g. Hyderabad]
- Years of experience: [e.g. 6]
- Current base: [annual, local currency, e.g. INR 2,600,000]
- Destination employer: [website, e.g. contosocloud.com]
- Their offer (optional): [base, e.g. INR 3,300,000]
- Criticality: [High, Medium or Low, e.g. High: leads a key rewrite]
- Our band maximum (optional): [e.g. INR 3,200,000]

STEPS
1. Find both companies by website; if a match is a subsidiary or another organisation, retry by name, ask me. Resolve the role (nearest Draup role) and city.
2. Market pay for the role in the city (median, 10th–90th, confidence, salaries), then the modelled median for years −1 to +1. Base ratio = base ÷ band median; offer gap = offer ÷ base − 1.
3. The destination's pay for this role (city, else country) with its salary count; if none, write "Not in Draup" and treat band median to 90th percentile as the likely offer zone.
4. Our job moves with the destination (exact name in quotes), latest tracked 12 months: whole company, my city, the employee's band. Read its row only: exits, hires, net.
5. Company-level brand scores for both: themes where either side leads by 0.5+ (editable default), ignoring themes with few mentions.
6. Decide, first match wins (editable defaults):
   a. Criticality Low: "Let go".
   b. Offer above the 90th percentile or our band maximum: "Let go", or "Escalate" if criticality is High (an exception counter needs leader sign-off).
   c. Base ratio under 0.90: "Counter" to the band median, capped at our band maximum (to the offer only if within the 90th percentile).
   d. Destination leads on 2+ themes we can act on (career, leadership, recognition, learning, flexibility): "Retain without a counter" via a stay conversation on them.
   e. Offer gap 15% or under, criticality High: "Counter" up to the offer, capped at the 90th percentile and band maximum.
   f. Else: "Retain without a counter", pay review next cycle.
   No offer skips b and e; under 300 reviews skips d; low-confidence pay skips c: say so.

OUTPUT
- Bottom line: 2 sentences: the call and why.
- Recommended next step: who does what by when and the number behind it.
- "Pay position": Measure | Local | USD | vs band median. Rows: base, offer, band median, market 10th / median / 90th, destination (salaries).
- "Why they may go or stay": Theme | Us | Destination | Gap. Top 3 each way; review counts in heading.
- Talking points: 3, each tied to a number above.
- Gaps: Draup can't see bonus, equity or manager issues: ask what matters most.
- Detail: moves with the destination, windows, skipped tests, names used.

RULES
- Employee code only: never ask for or repeat a name; keep pay inside HR.
- Destination pay under 3 salaries is anecdotal and never decides the call.
- "Net taker" only if our exits to it are 10+ and at least twice our hires from it (editable default): put it in the bottom line; under 30 moves, say "small sample".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used; retry once with Draup's closest spelling. A missing row means no match or no data, not zero: say so and write "Not in Draup".
- Put the window and unit on every number; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation.
- An experience-band figure is a modelled median, with no range.
- Talent flow counts job moves, not people, in the 12 months ending about 3 months ago: print the window; no percentages under 30 moves.
- Brand scores are Draup's 0–10 index from employee reviews: show review counts; under about 300, call it directional. Never quote reviews.
- About 400 words including tables; at most 2 tables up front (5 columns, 10 rows).
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
[Employee code], a [Role] in [City] with [Years of experience] years on [Current base], is leaving for [Destination employer]. From Draup pay, job moves and brand scores, should we counter, retain without a counter or let go? Give three talking points.
```

### Follow-ups

- Write the three talking points as a short script for the manager's conversation this week.
- Run the same check for the other two people in this team most likely to get a similar approach, using their codes.
- Run "Is a rival targeting our team?" for this destination and our key titles in this city.
- Draft a one-paragraph note to the business leader explaining the call, with no pay figures.

### Tips

- Act within a day or two; a counter made after the employee has accepted elsewhere usually fails.
- Draup rarely has many salaries for a single employer and role, so the market range is often a better guide to the likely offer than the destination's own figure.
- Counters that fix pay alone often buy only a few months; pair any counter with the career or manager theme where the destination scores higher.
- If several people leave for the same company within a quarter, treat it as a team issue rather than case by case.

## Where we lose people, site by site

- **id:** `rivals-site-by-site-losses`
- **What you get:** Your own sites ranked by attrition rate against the company rate, with the companies taking the most leavers at the two hottest sites and a Hot spot / Watch / Normal call per site.
- **Use it when:** For a multi-site retention review, when you need to know which of your own sites loses people fastest and to whom. Use "Rank our teams by attrition pressure" to rank teams rather than sites, "Who we lose to and hire from" for the company-wide list, "Which cities a rival is growing in" for a rival's sites, and "Grow or shrink each of our sites" for a footprint decision.
- **Best for:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Our company (e.g. northwindhealth.com); Sites (optional) (e.g. Bengaluru, Hyderabad, Dallas); Job families (optional) (e.g. Software Developers); Context (optional) (e.g. site leaders say attrition is worst in Hyderabad)

### Detailed prompt

```text
Act as my retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Sites (optional): [up to 5 metros, e.g. Bengaluru, Hyderabad, Dallas; default: our 5 metros with the most exits]
- Job families (optional): [1–2, e.g. Software Developers; default: all]
- Context (optional): [e.g. "site leaders say attrition is worst in Hyderabad"]

STEPS
1. Find our company by website; if the match is a subsidiary, another organisation or a loose name match, retry by name, show both and ask me. Resolve named sites to Draup's metro names.
2. Latest tracked 12 months, with my family filter: our total exits and attrition rate (the company baseline). Reported headcount; coverage = (unfiltered exits ÷ unfiltered rate × 100) ÷ reported headcount.
3. Our top 10 metros by exits, same window and filter, with hires and net. Keep the sites I named, or the top 5 by exits. Say what share of our total exits the top 10 metros hold.
4. For each kept site (first pass 5): its exits and attrition rate with the same filter; ratio = site rate ÷ company baseline.
5. Top 2 sites by ratio (ties: more exits first; offer the rest): the top 8 destinations by exits at that site. Move our parent, subsidiaries and own-brand rows to "internal"; drop "Self Employed", unnamed rows and universities. Flag a one-way flow of hundreds (almost none back) as a possible transfer or divestiture and ask me before ranking it. Note the top destination's share of site exits.
6. Call each site, first match wins (editable defaults): "Too thin" under 30 site exits (counts only, ranked last); "Hot spot" at a ratio of 1.25+, or 1.1+ with one destination taking 20%+ of site exits; "Watch" at 1.1+, or one destination taking 20%+; else "Normal". A site with no rate is "unknown": keep it, never rank it first.

OUTPUT
- Bottom line: 2 sentences: which site loses people fastest against our company rate, who takes them, and what it means for site retention.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Attrition by site": Site | Exits, hires (net) | Rate (ratio) | Top destination (share) | Call. Sorted by call, then ratio.
- "Who takes our people at [top site]": Company | Exits to them | Hires from them | Net. Top 5.
- Gaps: Draup can't see exit reasons, regretted leavers or transfers between our sites; check site exit interviews.
- Detail: window, filter, baseline, located share, coverage, rows removed, sites not checked.

RULES
- Compare a site's rate with the company rate only; never divide a site's exits by whole-company headcount.
- A site with high exits and strong net hiring may be scaling with first-year churn: say so beside its call rather than calling it a retention failure.
- If every kept site is "Too thin", drop the family filter once and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every site, job family and company came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people Draup tracks ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank our sites at [Our company] (optional [Sites], [Job families]) by attrition rate against our company rate from Draup talent flow, with the top destinations at the two hottest sites and a Hot spot / Watch / Normal call.
```

### Follow-ups

- Run "Head-to-head with one rival" for the company taking the biggest share of exits at our top site.
- Repeat this for Software Developers only and tell me which site's call changes.
- For the site under most pressure, split its exits by experience bands of 0–4, 5–10 and 11+ years.
- Run "Which rivals are growing in our city" for our top site to see who is expanding there.
- Turn the site table into a one-page brief for site leaders, with one action per site. Check your Draup licence before publishing Draup data externally.

### Tips

- Site figures count only moves with a recorded location, so they usually add up to less than the company total; compare rates between sites, not raw counts.
- A site that is hiring fast often shows high exits too, because new joiners churn in their first year; check net hiring before calling it a retention problem.
- The companies taking your people often differ from site to site; a local rival can matter more at one site than the big names do company-wide.
- Run it each quarter with the same sites so the calls can be compared over time.

## Check our exit data against Draup

- **id:** `rivals-exit-data-check`
- **What you get:** A side-by-side of where your HR system says leavers went and where Draup sees them go, with the matches and gaps per company and a short guide to which source to quote for which question.
- **Use it when:** Before you quote Draup's talent-flow numbers to leadership for the first time, or when exit interviews and Draup seem to disagree. Use "Who we lose to and hire from" for the Draup view on its own, "Is it rivals or the whole market?" to read what the destinations mean, and "Ask how Draup calculates a number" for how a figure is built.
- **Best for:** HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. contosoretail.com); Our leaver destinations (e.g. Microsoft 22; Contoso Services 15; Relecloud 12; a startup 14; unknown 60); Our leavers in that period (e.g. 480); Period of our data (e.g. Sep 2025 – Aug 2026); Scope (optional) (e.g. India); Context (optional) (e.g. voluntary leavers only)

### Detailed prompt

```text
Act as my people-analytics partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Our leaver destinations: [paste company counts from our HR system, no names or codes, e.g. "Microsoft 22; Contoso Services 15; Relecloud 12; a startup 14; unknown 60"]
- Our leavers in that period: [total, e.g. 480]
- Period of our data: [e.g. Sep 2025 – Aug 2026]
- Scope (optional): [one country or 1–2 job families, matching our data, e.g. India; default: whole company]
- Context (optional): [e.g. "voluntary leavers only"]

STEPS
1. Find our company by website; if the match is a subsidiary, another organisation or a loose name match, retry by name, show both and ask me. Resolve any scope.
2. Window: use our period if it ends no later than Draup's latest tracked month (about 3 months ago); otherwise use Draup's latest tracked 12 months and say the periods differ.
3. With my scope: Draup's exits and attrition rate for the window. Reported headcount; coverage = (unfiltered exits ÷ unfiltered rate × 100) ÷ reported headcount.
4. Draup's top 15 destinations by exits, same window and scope. Drop our parent, subsidiaries, rows with our brand or a former name, "Self Employed" and unnamed rows.
5. Companies on our list missing from step 4 (up to 8): one lookup naming them all; read only rows whose name matches; merge one group's units (say so). Still missing: "Not seen by Draup", not zero.
6. Per company: our count and share (÷ our leavers), Draup's exits and share (÷ Draup's exits). Read, first match wins (editable defaults): "Too small" if both counts are under 10; "Match" if the shares differ by 3 points or less; "Draup sees more" or "HR sees more" otherwise.
7. Overall, first match wins: "Same story" if 3+ of each side's top 5 companies overlap; "Partly the same" at 2; else "Different pictures".

OUTPUT
- Bottom line: 2 sentences: whether Draup and our HR data tell the same story about where leavers go, and whether Draup is safe to quote to leadership.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Side by side": Company | Our leavers (share) | Draup exits (share) | Read. Top 10 by the larger share.
- "Only in Draup" and "Only in our data": one line each, companies with counts.
- "Which source to use": 3 bullets, each tied to a number above: totals and rates; who takes our people; reasons and regretted leavers.
- Gaps: Draup sees public-profile job moves with a lag, so frontline staff and leavers who don't update profiles can be missing.
- Detail: windows, scope, totals, coverage, our "unknown" share, names merged.

RULES
- Compare shares, not counts. Draup counts job moves, ours counts people: say so beside the totals.
- Work only from the company counts I pasted; never ask for or repeat individual leaver records.
- A staffing or IT-services firm on our list can be the route to an end client that Draup shows instead: flag it, don't call it a mismatch.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every company I listed came back: a missing row means an unrecognised name or no recorded moves, not zero; say which, retry once, else write "Not seen by Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people: print the window. Coverage = people Draup tracks ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare our HR system's leaver destinations for [Our company] ([Our leaver destinations], [Period of our data]) with Draup's top destinations: matches and gaps per company, coverage, and which source to quote for which question.
```

### Follow-ups

- For the three biggest mismatches, split Draup's exits to each company by experience bands of 0–4, 5–10 and 11+ years so I can see which group our data misses.
- Repeat the comparison for India only, using our India leaver list.
- Run "Who we lose to and hire from" with the same scope, now that we know where Draup matches our data.
- Write a short note for our CHRO on when to quote Draup and when to quote our own exit data. Check your Draup licence before publishing Draup data externally.

### Tips

- Strip names and employee codes before pasting; company counts are all this needs.
- Group your HR system's free-text destinations first (for example two spellings of one employer) so the comparison isn't split.
- Exit records often say "a startup", "unknown" or a staffing firm; Draup often shows the end employer, which is why the two lists can disagree about the same people.
- Run it once a year, or before a board pack quotes where leavers go.

## A rival is opening near our site

- **id:** `rivals-rival-opening-near-us`
- **What you get:** A High / Elevated / Low exposure call for one of your sites when a rival opens or grows nearby: the announcement checked, the rival's local hiring trend, your site's attrition, your job moves with that rival and a stay-plan trigger.
- **Use it when:** The week a rival announces a new or bigger site in a metro where you employ people, or when its local hiring jumps. Use "Turn a news item into actions" for any headline and a 30-day plan, "Is a rival targeting our team?" when people from one team are already leaving for it, and "Which rivals are growing in our city" to compare every rival growing in that metro.
- **Best for:** HR Business Partner, Talent Acquisition Leader, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Rival (e.g. northwindsoftware.com); Our site (e.g. Bengaluru); Our company (e.g. fabrikam.com); Headline (optional) (e.g. Rival opens a 2,000-seat engineering centre in Bengaluru); Job families (optional) (e.g. Software Developers); News window (optional) (e.g. last 180 days); Context (optional) (e.g. our site has 1,200 engineers)

### Detailed prompt

```text
Act as my site talent-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival: [website, e.g. northwindsoftware.com]
- Our site: [metro, e.g. Bengaluru]
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Headline (optional): [paste it, e.g. "Rival opens a 2,000-seat engineering centre in Bengaluru"]
- Job families (optional): [1–2 at our site, e.g. Software Developers; default: all]
- News window (optional): [default: last 180 days, up to 365, as centres are announced months before hiring]
- Context (optional): [e.g. "our site has 1,200 engineers"]

STEPS
1. Find both companies by website; if a match is a subsidiary, another organisation or a loose name match, retry by name, show both and ask me. Resolve the site to Draup's metro name.
2. News for the rival in the news window: centre setups and expansions. Keep items where the rival itself opens or grows a staffed office or centre in our metro; read the text, as location tags can be wrong. Drop partner facilities, unstaffed data centres, university labs and "considering" stories. Note the date, stated seats or hires (as reported) and functions. Nothing kept: carry on, labelled "no confirmed announcement".
3. The rival's postings in the metro, month by month for the last 13 months, partial months dropped: last 3 complete months vs the 3 before, and vs the same 3 months a year earlier.
4. Our site, latest tracked 12 months, my family filter: exits and attrition rate, beside the company rate; the site's share of our total exits.
5. Our moves with the rival (its exact name in quotes; read its row only), at the site and company-wide: exits to it, hires from it, net.
6. Our site's top 8 destinations by exits (our own units and "Self Employed" out): the rival's rank and share of site exits.
7. Exposure: count three signals: (A) a kept announcement; (B) the rival is in our site's top 3 destinations or takes 10%+ of site exits; (C) its metro postings are up 25%+ on either comparison (editable defaults). First match wins: "Too thin to read the flow" if site exits are under 30 (report A and C only); "High" with 2–3 signals; "Elevated" with 1; else "Low".

OUTPUT
- Bottom line: 2 sentences: how exposed our site is, why, and act now or watch.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Exposure check": Signal | What Draup shows | Window. Rows: announcement, rival postings, our moves with the rival (site, company), its rank among site destinations, site vs company attrition.
- Stay-plan trigger: one line naming the number that should start stay conversations for exposed teams (e.g. 5+ exits to it in a quarter; editable default).
- Gaps: Draup can't see the rival's offers or whom it approaches; check recent resignations at the site.
- Detail: news kept and dropped (why), monthly postings, windows, names used.

RULES
- Announced seats are "as reported", never a hiring forecast.
- Postings show demand in the metro, not whom the rival approaches: never say it is targeting us from postings alone.
- Never divide site exits by whole-company headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every name came back: a missing row means no match or no data, not zero; retry once, else write "Not in Draup".
- Put the window and unit on every number; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Numbers are "as reported"; if sources conflict, say so.
- Compare posting periods from explicit windows. Company job postings carry no pay.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Metro rows hold only located moves. No percentages on fewer than 30 moves.
- Keep to about 400 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
[Rival] is opening near our [Our site] site: check the announcement, the rival's local postings trend, our site attrition and job moves with it, then give a High / Elevated / Low exposure call and a stay-plan trigger.
```

### Follow-ups

- Run "Is a rival targeting our team?" for this rival and our biggest team at the site.
- Show the job titles this rival posted most in our metro in the last 90 days and mark the ones we also hire for.
- Compare market pay in this metro for our two most exposed roles with what we pay. Base pay only: not bonus, equity or total compensation.
- Draft a short note for site leadership with the exposure call and the stay-plan trigger. Check your Draup licence before publishing Draup data externally.
- Re-run this in 90 days and tell me which signals changed.

### Tips

- Centres are often announced months before hiring starts; the postings trend tells you when the pull really begins.
- Start stay conversations with the teams whose skills match the rival's postings; they usually feel the pull first.
- A new site often brings in managers who know your people; recheck job moves a quarter after it opens.

## How long our people stay vs peers

- **id:** `rivals-tenure-vs-peers`
- **What you get:** A side-by-side of how long people in your key job titles have been with you, with up to three peers and with the market (median years, share under 2 years, share 5+ years), with a growth check so fast hiring or a hiring freeze isn't mistaken for attrition or loyalty.
- **Use it when:** At annual talent review, when a leader asks whether your engineers leave sooner than peers', or before a retention budget decision. Use "Hiring and attrition rates vs rivals" for hires and exits per year from job moves, "Rank our teams by attrition pressure" to compare your own teams, and "Retention brief for a team's manager" for one team's stay conversations.
- **Best for:** HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. fabrikam.com); Peers (e.g. litwareindustrial.com, northwindindustrial.com, alpineindustrial.com); Job titles (e.g. embedded software engineer, validation engineer); Leave out (optional) (e.g. intern, manager, director); Place (optional) (e.g. United States of America); Context (optional) (e.g. our HR median tenure is 3.5 years)

### Detailed prompt

```text
Act as my people-analytics partner for retention. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Peers: [up to 3 websites, e.g. litwareindustrial.com, northwindindustrial.com, alpineindustrial.com — skip if you saved talent competitors]
- Job titles: [1–3 title phrases as people write them on profiles, e.g. "embedded software engineer", "validation engineer"]
- Leave out (optional): [title words to exclude, e.g. intern, manager, director]
- Place (optional): [one country or metro, e.g. United States of America; default: worldwide]
- Context (optional): [e.g. "our HR median tenure is 3.5 years"]

STEPS
1. Find each company by website. If the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If a peer turns out to be part of our own company (for example after a merger), leave it out and say so. Resolve the place to Draup's name. Say once that titles match by their words as written on profiles ("software engineer" also matches "senior embedded software engineer"); Leave out removes titles with those words.
2. For each company, pull Draup's count of current profiles by years at their current employer for my titles (and place). Pull the same once for the market: my titles and place, no company filter.
3. For each company and the market: profiles; median years at the employer; share under 2 years (0 and 1 complete years); share 5 years or more (20 = 20+).
4. Gaps against the market, in percentage points: under-2 share and 5+ share. Then the same gaps between us and each peer.
5. Growth check: a high under-2 share can mean fast hiring, a low one little hiring. For each company 10+ points above or below the market on under-2 share (editable default; at most 3; skip any company under 100 profiles), pull its tracked workforce in the place over the latest 12 tracked months: Growing (up 5%+), Shrinking (down 5%+) or Flat (editable defaults). Say this covers the whole company in the place, not just my titles.
6. Verdict per company, first match wins: "Too thin" (under 100 profiles, editable default); "Short stays" (under-2 share 10+ points above market and not Growing); "Growing fast" (10+ above and Growing); "Low intake" (10+ points below market and not Growing: few recent joiners, so do not call it strong retention); "Long stays" (5+ share 10+ points above market); else "In line". A company with no growth figure gets "unchecked" added to its verdict. If two or more peers are "Too thin", say so and offer to rerun every company and the market without the place filter or with a broader title (never mix filtered and unfiltered rows).

OUTPUT
- Bottom line: 2 sentences: how long people in these titles stay with us compared with peers and the market, and what it means for our retention plan.
- Recommended next step: one action (who does what, by when) and the single figure behind it.
- "Tenure side by side": Company | Profiles | Median years at employer | Under 2 years % | 5+ years % | Verdict. Us first, then peers by under-2 share, highest first; market row last.
- "What it means": 3 bullets, fact → implication.
- Gaps: profiles, not HR records; recent moves update late, so the newest year is undercounted; no voluntary/involuntary split; a large acquisition in the last 2 years can inflate a company's under-2 share and its growth (acquired staff often show a new start date); check your HR tenure and exit data.
- Detail: each company's shares for 0–1, 2–4, 5–9, 10–19 and 20+ years; the title words and exclusions used; growth-check figures and window.

RULES
- Medians are whole years: never rank on the median alone; differences under 5 points in a share are "no meaningful difference" (editable default).
- Compare companies only on the same titles, exclusions and place; never set a filtered company against an unfiltered market.
- Profile counts are not talent size or headcount: never divide by either.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check every company and place came back in each answer: a missing row means an unrecognised name or no data, not zero; say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- People data is aggregate only: counts by employer, title, location or experience; never individuals' names, profiles or contact details; never infer protected traits.
- Tracked workforce covers the 12 months ending about 3 months ago: print the window.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Job titles] in [Place], compare how long people have been at [Our company] vs [Peers] and the market: median years, share under 2 years, share 5+ years, with a growth check, and a verdict per company.
```

### Follow-ups

- Rerun this for our second-largest country and show where our tenure gap is widest.
- For the peer with the shortest stays, run "Where a rival's leavers go" to see who is recruiting their people.
- Add the hiring and attrition rates for the same companies from "Hiring and attrition rates vs rivals" and say whether they tell the same story.
- Repeat this for only senior titles (add "senior" to the titles) and say whether the gap is in early-career or experienced people.
- Turn this into one slide for the division head's talent review.

### Tips

- Enter titles the way people write them on profiles; one broad phrase ("software engineer") often works better than many narrow ones.
- Set a place when your division sits mainly in one country: worldwide figures for a multinational are often dominated by its largest offshore centres.
- Read a very low share of recent joiners together with your hiring plan: it often means a slowdown in hiring rather than unusually loyal staff.
- Run it once a year before talent review and keep the table, since Draup shows only the current picture.

## Why candidates turn down our offers

- **id:** `rivals-offer-declines`
- **What you get:** For one role and city: our offer against the market and against the employers candidates chose instead, the terms those employers advertise that we don't, their brand edge on the themes that matter, and a Pay, Terms or Brand verdict on the main reason offers are declined.
- **Use it when:** Offer acceptance for one role is slipping, or decline notes keep naming the same two or three local employers. Use "Counter a competing offer" for a single candidate with an offer in hand, "Brand problem or pay problem?" when the issue is employees leaving for one rival rather than candidates declining, and "Market problem or our process?" when declines are only one of several slow funnel stages.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Registered Nurse); City (e.g. Nashville); Our offer (e.g. USD 84,000); Where decliners went (e.g. trey-health.org, fourthcoffeehealth.org); Our company (e.g. northwindhealth.com); Decline reasons logged (optional) (e.g. pay 40%, schedule 25%, other offer 20%); Beyond base (optional) (e.g. USD 10,000 night sign-on bonus, tuition support)

### Detailed prompt

```text
Act as my talent-acquisition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job losing offers, e.g. Registered Nurse]
- City: [metro area, e.g. Nashville]
- Our offer: [typical annual base offered, e.g. USD 84,000]
- Where decliners went: [up to 3 employers' websites from your decline notes, e.g. trey-health.org, fourthcoffeehealth.org; or "unknown"]
- Our company: [your website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Decline reasons logged (optional): [e.g. "pay 40%, schedule 25%, other offer 20%"]
- Beyond base (optional): [what we offer, e.g. "USD 10,000 night sign-on bonus, tuition support"]

STEPS
1. Resolve Role, City and each employer. After a website lookup, check the name returned is the one I meant; if not, retry once by name, show both and ask me. Employers unknown: use the 3 in-house employers posting most for Role in City (last 12 months), and say so.
2. Market pay for Role in City: median, 10th–90th percentile, salaries, confidence. Place Our offer in that range with its % gap to the median.
3. Employer pay for Role in City: for each named employer, merge local divisions Draup lists separately (say which); show median and salaries. Systems not operating in City: flag as likely remote or travel pay; leave out. A named employer with no pay row for City: write "Not in Draup for this city"; don't pull country-wide employer lists (very long) unless I ask.
4. Terms: share of each named employer's postings for Role in City (last 12 months; base = that employer's posting count for Role in City over the same window) mentioning sign-on bonus, relocation, education assistance, flexible hours or child care.
5. Brand: index and review count in City for each named employer and Our company (company level if under about 300 local reviews, labelled); compare Compensation, Work Design & Flexibility, Career Advancement, Work Environment & Safety, Learning & Skill Development.
6. Verdict per lever, first match wins (editable defaults):
   - Pay: "Unclear" if market confidence is Low and no named employer figure rests on 30+ salaries; "Behind" if Our offer is under the market 10th, more than 5% under the market median, or more than 5% under a named employer's median resting on 30+ salaries; "Level" within 5% of every figure used; else "Ahead". Employer figures on under 30 salaries, or missing, are shown but never decide the verdict.
   - Terms: "Unknown" if I gave nothing beyond base; "Behind" if a named employer mentions a benefit we lack in 25%+ of its postings; else "Level".
   - Brand: "Directional" if reviews are thin; "Behind" if a named employer is 0.5+ higher on Compensation or on 2+ of the five sub-scores (editable default); else tie.
7. Main reason: the first "Behind" lever in the order Pay, Terms, Brand (the three gaps are in different units, so don't compare their sizes). None behind: point to offer speed, schedule fit or interview experience.

OUTPUT
- Bottom line: 2 sentences: the likeliest market reason for declines and what it means for our offers.
- Recommended next step: one change (who, what, by when) and the number behind it.
- Table "Our offer vs the employers candidates choose": Employer | Median base, USD (salaries) | Gap to our offer % | Terms they mention more | Brand edge.
- "Three levers": Pay, Terms, Brand: verdict and one line of evidence each.
- Decline reasons (if given): one line on where they match the data.
- Gaps: no offer, acceptance or bonus amounts in Draup; a benefit mention is not its value; city brand scores lean on the largest local workforce (branch, store or ward staff), so read them with care for office roles.
- Detail: sub-scores; benefit shares.

RULES
- Employer pay mixes all experience levels: for a junior offer, say the gap overstates the problem.
- Benefit shares use each employer's own posting count as the base; never divide across employers.
- Never quote individual reviews.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling, else write "Not in Draup".
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation. Employer pay shows its salary count; under 30 is indicative only and must not drive advice.
- Job postings cover about the last 12 months; leave out job boards and aggregators, flag staffing firms.
- Employer-brand scores are Draup's 0–10 index from reviews: show the review count; under about 300 reviews or missing sub-scores = directional.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Candidates for [Role] in [City] decline our [Our offer] offers for [Where decliners went]. Compare our offer with market and their pay, the benefits they advertise and their brand scores: is pay, terms or brand the main reason?
```

### Follow-ups

- Draft a one-page note to Total Rewards proposing the offer change, with the market and employer figures behind it.
- Rewrite our job-ad benefits section to lead with the terms where we match or beat these employers. Check your Draup licence before publishing Draup data externally.
- Run "Recommend an offer range for a req" for this role at 2, 5 and 8 years so offers follow experience rather than one flat figure.
- Run the same check for our next most-declined role in this city.
- Turn this into a three-bullet update for our TA leader and CHRO.

### Tips

- Bring at least a quarter of decline notes; the employers candidates name are often a better input than a guess at your rivals.
- Employer pay mixes all experience levels, so a large gap on a junior offer often shrinks once you compare like for like.
- Sign-on bonuses are mentioned in postings far less than core benefits; a rival that does advertise one widely is usually signalling a hard-to-fill unit.
- If no lever comes out behind, look at offer speed and schedule fit before raising pay.
