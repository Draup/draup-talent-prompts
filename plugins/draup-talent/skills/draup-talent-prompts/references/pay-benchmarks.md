# Pay benchmarks

Base-pay ranges by city and experience, geo differentials, employer pay, benefits and offer ranges.

## Pay range for one role and city

- **id:** `pay-range-one-city`
- **What you get:** A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- **Use it when:** You need one set of numbers to quote, file or sanity-check: a new req, a band review, a hiring manager who says the market is higher. Use "Recommend an offer range for a req" when you need offer points for a specific candidate, "Pay by years of experience" when seniority matters more than the overall range, and "Price a role we've never hired" when the title is new and Draup's own figure may be thin.
- **Best for:** Total Rewards & Compensation, Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 1–2 min
- **Inputs:** Role (e.g. Data Scientist); City (e.g. Dublin); Peer roles (optional) (e.g. Data Analyst, Machine Learning Engineer); Context (optional) (e.g. our band midpoint for this role is EUR 72,000)

### Detailed prompt

```text
Act as my compensation analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Scientist]
- City: [a metro or country, e.g. Dublin]
- Peer roles (optional): [up to 3 roles to sanity-check against, e.g. Data Analyst, Machine Learning Engineer]
- Context (optional): [e.g. "our band midpoint is EUR 72,000"]

STEPS
1. Resolve Role, Peer roles and City to Draup's exact names; say which were used. If a title is not a Draup role, show the 2–3 closest, use the best match and say so.
2. In one lookup, pull Draup's pay for Role and Peer roles in City and in City's country: median, 10th and 90th percentiles, confidence, reported salaries, refresh date and exchange rate.
3. If City returns nothing for Role, write "no city-level pay in Draup", use the country as the benchmark and label every number "country".
4. Quality check each row (editable defaults): under 100 salaries = thin; a 10th percentile under 40% of the median or a 90th over 2.5 times it = range unreliable, so lean on the median; a 10th and 90th equal to the median = no usable range.
5. City vs national = city median ÷ national median − 1. Beyond ±10% (editable default), a national pay structure will under- or over-pay in this city: say which.
6. If Context gives a number, place it: below the 10th percentile, 10th to median, median to 90th, or above the 90th; and as a % of the median.

OUTPUT
- Bottom line: 2 sentences: the median and range to quote, and whether the data is solid enough to use.
- Recommended next step: one action with an owner and a date (e.g. "comp lead moves the band midpoint to the market median before Friday's review"), and the number behind it.
- "Benchmark" table: Measure | Local currency | USD | Note. Rows: 10th percentile, Median, 90th percentile, National median, City vs national (%). Note: confidence, salaries behind it, refresh date.
- "Peer check" (only if Peer roles given): Role | Median (local) | Median (USD) | vs Role (%) | Confidence.
- "Where your number sits" (only if Context has a number): one line.
- How to use it: 3 bullets: what to put in the req, what to tell the hiring manager, when not to rely on it.
- Gaps: only the 10th, 50th and 90th percentiles; no pay history; compare with your recent offers, acceptance rates and any salary survey you license.
- Detail: exchange rate, refresh dates, country-level rows.

RULES
- Round local pay to the nearest 100 and USD to the nearest 1,000; percentages to one decimal place.
- Never average Role with Peer roles, and never blend city and country figures into one number.
- A peer role paying clearly more than Role gets one line if candidates may prefer that title.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Keep to about 350 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup base pay for [Role] in [City]: median, 10th–90th percentile, confidence and salaries behind it, in local currency and USD, plus the national median and [Peer roles] side by side. Base pay only.
```

### Follow-ups

- Run "Pay by years of experience" for this role and city so I can see the junior-to-senior ladder.
- Show the same benchmark for [Role] in [Second city] and the gap between the two cities.
- Run "Who pays most for this role" in the same city and tell me which employers pay above the 90th percentile.
- Write a three-line pay note for the hiring manager with the median, the range and the confidence level.

### Tips

- Use the role name Draup uses; if your internal title is unusual, enter the closest common title and check which Draup role it lands on.
- A HIGH-confidence figure resting on thousands of salaries is safe to quote; a LOW one is often better used as a direction than as a number.
- The national median is a quick sanity check: a city well above it often needs its own differential.

## One role's pay across cities

- **id:** `pay-role-across-cities`
- **What you get:** A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- **Use it when:** You're deciding where to hire a role, quoting pay to a candidate in another city, or testing whether a cheaper location is really cheaper. Use "Remote and relocation pay zones" to set a policy across several roles, and "Cheaper second-tier cities in a country" when you don't yet know which cities to compare.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer, Location Strategy & GCC
- **Time:** 1–2 min
- **Inputs:** Role (e.g. Full Stack Engineer); Base city (e.g. Austin); Compare places (e.g. Chicago, Guadalajara, Krakow, Pune, Hyderabad, Manila, Portugal); Context (optional) (e.g. we pay USD 150,000 for this role in Austin); Reporting currency (optional) (e.g. EUR)

### Detailed prompt

```text
Act as my total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Full Stack Engineer]
- Base city: [where your pay structure is anchored, e.g. Austin]
- Compare places: [up to 8 cities or countries, e.g. Chicago, Guadalajara, Krakow, Hyderabad, Portugal]
- Context (optional): [e.g. "we pay USD 150,000 for this role in Austin"]
- Reporting currency (optional): [e.g. EUR; default USD]

STEPS
1. Resolve Role, Base city and every Compare place to Draup's exact names. Countries stay countries.
2. In one lookup, pull Draup's base pay for Role in Base city and all Compare places: median, 10th and 90th percentiles, confidence and exchange rate.
3. Check every place came back. For a missing city, pull its country once and label the row "country". If a row looks odd (e.g. under half its country's median), check its salary count once; under 100 = thin (editable default).
4. Index = place USD median ÷ Base city USD median × 100 (Draup's exchange rates). With a Reporting currency, also show each median in it: USD × Draup's rate for it; the index is unchanged.
5. Flag each row: LOW confidence; a 10th percentile under 40% of the median or a 90th over 2.5 times it (editable default) = "range unreliable".
6. If Context gives a base-city salary, translate it to each place: salary × index ÷ 100, in USD and local currency.

OUTPUT
- Bottom line: 2 sentences: the cheapest and dearest places that pass the quality check, and what it means for where you hire.
- Recommended next step: one action, owner and date (e.g. "TA lead shortlists two deep-discount cities by month end"), and the index behind it.
- "Geo pay index" table: Place | Median (local) | Median (USD or reporting currency) | Index (base = 100) | Confidence. Cheapest first; mark the base city.
- "Range check" table: Place | 10th–90th percentile (local) | Flag. Base city plus flagged rows.
- What it means: 3 bullets: real discount, marginal, too weak to act on.
- "Your salary translated" (only if Context has a salary): Place | Equivalent (local) | Equivalent (USD). Label it market-equivalent, not an offer.
- Gaps: no social costs, taxes or allowances; no experience split; no talent-supply view, so check depth first.
- Detail: exchange rates and country-level rows.

RULES
- Index bands on the whole-number index (editable default): over 110 "premium", 90–110 "near parity", 70–89 "moderate discount", 50–69 "deep discount", under 50 "offshore-level".
- Never add or average local-currency amounts across places.
- If two places in the same country differ by more than 15% in local-currency median (editable default), say so: one country rate would mislead.
- A row flagged "range unreliable", thin or LOW confidence keeps its flag and stays out of the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit on every number, and Draup's refresh month where the lookup gives one (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup median base pay for [Role] in [Base city] and up to 8 [Compare places], in local currency and USD, indexed to the base city (100), with range and confidence, cheapest first. Base pay only.
```

### Follow-ups

- Add Draup's talent size and projected supply growth for the three cheapest places, so I can see whether there are enough people.
- Re-run the index for [Second role] with the same places and show both roles side by side.
- Run "Offshoring savings on base pay" for a team of [N] in the cheapest place that passed the quality check.
- Draft a short note to the hiring manager explaining why the offer in [Place] is lower than in [Base city].

### Tips

- Choose the base city where your pay structure is anchored, usually headquarters; the index then reads as a direct pay multiplier.
- Mix cities and countries freely; a country figure is a useful fallback when a smaller city has no data.
- A deep discount on a LOW-confidence figure is often a data gap, not a bargain; confirm it before building a case on it.

## Which of these roles pays more

- **id:** `pay-compare-roles`
- **What you get:** Up to 10 roles ranked by median base pay in one city or country, with ranges, confidence, salaries behind each and the gap to a reference role, ready for levelling, internal moves or reskilling pay jumps.
- **Use it when:** You're levelling roles in a job architecture, pricing an internal move or reskilling path, or deciding whether a new role sits above or below an existing one. Use "Pay range for one role and city" for a single role, "Pay by years of experience" when seniority is the real question, and "Pay quote sheet for my hubs" for the same roles across up to 3 cities.
- **Best for:** Total Rewards & Compensation, HR Business Partner, L&D & Skills, Talent Acquisition Leader
- **Time:** 1–2 min
- **Inputs:** Roles (e.g. Human Resources Business Partner, Talent Acquisition Specialist, Talent Acquisition Manager, Payroll Analyst, Compensation & Benefits Associate); Place (e.g. Chicago); Reference role (optional) (e.g. Talent Acquisition Specialist); Context (optional) (e.g. we are moving 6 TA specialists into HRBP roles next quarter)

### Detailed prompt

```text
Act as my job-architecture and pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2–8 roles, e.g. Talent Acquisition Specialist, Human Resources Business Partner, Payroll Analyst]
- Place: [one city or country, e.g. Chicago]
- Reference role (optional): [the role every gap is measured against; default: the first role listed, e.g. Talent Acquisition Specialist]
- Context (optional): [e.g. "we are moving 6 TA specialists into HRBP roles next quarter"]

STEPS
1. Resolve every role and Place to Draup's exact names; say which were used. If a title is not a Draup role, show the 2–3 closest, pick the best match and say so; never compare a role Draup did not return.
2. In one lookup, pull Draup's base pay for all Roles in Place: median, 10th and 90th percentiles, confidence, reported salaries, refresh date and exchange rate.
3. Gap vs Reference role = role median ÷ reference median − 1.
4. Step test (uses ranges, not just medians): a role whose median sits above the reference role's 90th percentile is "a clear step up"; below its 10th, "a clear step down"; otherwise "within normal spread". If a role's 10th and 90th equal its median, write "not usable" instead.
5. If Context describes moves between roles, price each move at median: the pay change in local currency and %, and whether it is a clear step or within spread.

OUTPUT
- Bottom line: 2 sentences: the pay order and the one gap that matters most for my decision.
- Recommended next step: one action with an owner and a date (e.g. "HRBP lead sets the move-up increase at the median gap before the reorg memo goes out"), and the number behind it.
- "Roles ranked by median base pay" table: Rank | Role | Median (local) | vs Reference (%) | Confidence. Up to 8 rows.
- "Spread and evidence" table: Role | 10th–90th percentile (local) | Salaries | Refreshed | Step vs reference.
- "Moves priced" (only if Context describes moves): one line per move.
- What it means: 3 bullets: levelling, roles that are effectively the same price, figures too thin to use.
- Gaps: Draup roles are market roles, not your grades, so map them to your job codes; no internal equity view, so check your incumbents.
- Detail: USD equivalents and exchange rate.

RULES
- Medians within 5% of each other (editable default) are "about the same": say so instead of ranking one above the other.
- Under 100 reported salaries (editable default) or LOW confidence: mark the row "thin" and keep it out of the Bottom line.
- One place per answer. For a second place, run again; never mix places in one ranking.
- Lead with the gap %: "within normal spread" can still hide a large median gap, so never call a move "no change" on the step test alone.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank [Roles] (up to 8) by Draup median base pay in [Place]: range, confidence, salaries behind each and the gap to [Reference role], in local currency and USD. Base pay only.
```

### Follow-ups

- Run the same comparison in [Second place] and tell me whether the pay order changes.
- For the two roles in the biggest move, run "Pay by years of experience" so I can price the move by seniority.
- Which of these roles is hardest to hire in [Place]? Show Draup's hiring difficulty for each.
- Turn the ranking into a one-paragraph levelling recommendation for the job-architecture review.

### Tips

- Put the role people are moving from first; every gap then reads as the raise a move implies.
- Two roles within a few percent of each other are effectively the same market price, even if one ranks higher.
- Draup roles are market roles; map them to your own job codes before using the order for grading.

## City pay versus national pay

- **id:** `pay-city-vs-national`
- **What you get:** For up to 10 roles, the city median beside the national median with each role's premium or discount, a verdict per role and a suggested city differential, so you know whether a national pay structure works there.
- **Use it when:** You run national pay bands and need to know whether a city needs its own differential, or a site leader is asking for a location premium. Use "One role's pay across cities" to compare several cities for one role, and "Remote and relocation pay zones" to group many cities into zones.
- **Best for:** Total Rewards & Compensation, HR Business Partner, Location Strategy & GCC
- **Time:** 1–2 min
- **Inputs:** City (e.g. Manchester); Roles (e.g. Accountant, Data Analyst, Cyber Security Analyst, Registered Nurse); Our pay structure (optional) (e.g. UK-wide bands with the midpoint at the national median); Context (optional) (e.g. the Manchester site lead is asking for a 10% location premium)

### Detailed prompt

```text
Act as my total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [a metro, e.g. Manchester]
- Roles: [up to 8 roles that cover the site's workforce, e.g. Accountant, Data Analyst, Cyber Security Analyst, Registered Nurse]
- Our pay structure (optional): [e.g. "UK-wide bands with the midpoint at the national median"]
- Context (optional): [e.g. "the Manchester site lead is asking for a 10% location premium"]

STEPS
1. Resolve City to Draup's metro name and its country, and every role to Draup's exact name; say which were used.
2. In one lookup, pull Draup's base pay for all Roles in City and in the country: median, 10th and 90th percentiles, confidence level, reported salaries and exchange rate.
3. Check every role came back for both places. A role with a national figure but no city figure: write "no city-level pay in Draup" and leave its premium blank.
4. Premium per role = city median ÷ national median − 1.
5. Verdict per role (editable defaults; checked in this order, first match wins; no city figure = no verdict): above +10% "needs a city differential"; +3% to +10% "watch"; −3% to +3% "national works"; below −3% "national over-pays here".
6. City differential = the middle value (median) of the role premiums, using only rows with MEDIUM or HIGH city confidence and 100 or more city salaries (editable default). Say how many roles it rests on.
7. If Context names a requested premium, compare it with step 6 and say whether the data supports it.

OUTPUT
- Bottom line: 2 sentences: whether a national structure works in City, and the suggested differential.
- Recommended next step: one action with an owner and a date (e.g. "reward lead tables role-level differentials at next month's pay committee"), and the number behind it.
- "City vs national" table: Role | City median (local) | National median (local) | Premium (%) | Verdict. Biggest premium first, up to 8 rows.
- "Evidence" table: Role | City confidence | City salaries | National salaries.
- "Suggested city differential": one line with the figure, the roles it rests on and how it compares with any premium requested.
- Gaps: base pay only; a premium on medians says nothing about the top or bottom of the range; no cost-of-living or tax view; your own incumbents' pay in the city is the next check.
- Detail: USD equivalents, 10th–90th ranges for both places, exchange rate and refresh dates.

RULES
- Premiums use medians only, never the 10th or 90th percentiles.
- If verdicts split widely (at least one role above +10% and another below −3%), the city is role-specific: recommend role-level differentials rather than one city rate.
- City and country share a currency, so premiums need no conversion; show USD only in Detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] in [City], show Draup's city median beside the national median, each role's premium or discount, a verdict per role and a suggested city differential. Local currency, base pay only.
```

### Follow-ups

- Run the same check for [Second city] and compare the two city differentials.
- For the roles that need a differential, show the 10th–90th percentile in the city and nationally so I can set band edges.
- Run "Remote and relocation pay zones" for these roles across our other sites.
- Draft a short reply to the site lead explaining whether the requested premium is supported, base pay only.

### Tips

- Use 5–10 roles that cover the site's workforce; one role rarely tells you whether a site needs a differential.
- When verdicts disagree across roles, role-level differentials usually work better than one city rate.
- Healthcare and other nationally bargained roles often show almost no city premium; don't let them dilute the differential for market-priced roles.

## Pay by years of experience

- **id:** `pay-experience-ladder`
- **What you get:** A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate.
- **Use it when:** You're setting pay for levels, pricing a junior versus a senior hire, or explaining why a senior offer sits above the market median. Use "Pay range for one role and city" for the overall range, "Draft pay ranges for a job family" to build ranges for several roles at once, and "Check staff pay against market" to place employees against their experience band.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Mechanical Engineer); Place (e.g. Munich); Bands (optional) (e.g. 0–2, 3–5, 6–10, 11–20 years; default: Draup's junior, mid and senior split for this market); Context (optional) (e.g. we are hiring two juniors and one senior this quarter)

### Detailed prompt

```text
Act as my compensation analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Mechanical Engineer]
- Place: [city or country, e.g. Munich]
- Bands (optional): [e.g. 0–2, 3–5, 6–10, 11–20; default: Draup's junior, mid and senior split]
- Context (optional): [e.g. "hiring two juniors and one senior this quarter"]

STEPS
1. Resolve Role, Place and Place's country to Draup's exact names.
2. In one lookup, pull the all-experience benchmark for Role in Place and in the country: median, 10th and 90th percentiles, confidence, reported salaries and exchange rate.
3. Bands: if I gave Bands, use them. Otherwise pull Draup's experience split for Role in Place and make three bands that don't overlap: Junior = 0 to the lower cut-off, Mid = the next year to the upper cut-off, Senior = the next year to 20 (20 means 20+). State the cut-offs.
4. For each band, pull Draup's modelled median for Role in Place (one lookup per band).
5. If a band returns nothing for Place, or a median identical to the all-experience median, pull the same band for the country and label it "country"; if the country also returns nothing or an identical figure, write "no band figure" for that band. Then add a city estimate = country band median × city ÷ country all-experience median, labelled "estimate".
6. Floor and order check: a band median at, below or within 1% of the all-experience 10th percentile has hit the bottom of Draup's range: write "at or below" beside it. If the Junior median is above the all-experience median, or bands don't rise in order, also pull 0–2 years, show it as a "fresher check" row and say the wide band distorts the figure.
7. Step between bands = band median ÷ previous band median − 1.

OUTPUT
- Bottom line: 2 sentences: the junior-to-senior spread and what it means for pricing levels.
- Recommended next step: one action with an owner and a date, and the band figure behind it.
- "Experience ladder" table: Band | Years | Modelled median (local) | USD | Step vs previous band. Mark country and estimate rows.
- "All-experience benchmark" (kept separate): one line with median, 10th–90th percentile, confidence and salaries.
- How to use it: 3 bullets: level midpoints, the junior floor, the senior premium.
- Gaps: Draup bands are years of experience, not your job levels; check your recent offers by level.
- Detail: band cut-offs, country-level or estimate rows, exchange rate.

RULES
- Compare bands with bands: the all-experience median is not the mid-level median, and a band below it is normal when senior people pull it up.
- Use whole years; if my bands overlap or leave gaps, fix them and say how.
- Cap at 5 bands (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number (e.g. "modelled median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 350 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Junior-to-senior base pay for [Role] in [Place]: Draup's experience bands for this market, modelled median per band, step between bands, all-experience range kept separate. Local currency and USD, base pay only.
```

### Follow-ups

- Repeat the ladder for [Second city] and show both side by side.
- Use these bands to set midpoints for our 4 levels, and show where each midpoint sits on the ladder.
- Run "Check staff pay against market" for my team in this role.
- How many people are in each band? Show Draup's talent size for each experience band in [Place].

### Tips

- Leave Bands blank first: Draup's split shows how experience is really distributed in that market, which is often not how internal levels are drawn.
- Junior figures often sit at the bottom of the range; treat them as a floor, not a target.
- If the city has no experience figures, the country ladder scaled by the city premium is a reasonable starting point, as long as it stays labelled as an estimate.

## Draft pay ranges for a job family

- **id:** `pay-range-grid`
- **What you get:** A draft salary-range grid (minimum, midpoint, maximum) for up to 4 roles × 3 experience levels in up to 2 places, built from Draup's experience-level medians, with floored or flat levels flagged, policy steps labelled and the range spread stated.
- **Use it when:** You're building or refreshing pay ranges for a job family: the annual range cycle, a new job architecture or a new country. Use "Pay by years of experience" for one role's full ladder in one place, "Audit our pay ranges against market" when ranges already exist and you want to test them, and "Structure increase by country" to decide how far existing structures move in each country.
- **Best for:** Total Rewards & Compensation, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Roles (e.g. Data Analyst, Data Engineer, Supply Chain Analyst, Demand Planner); Places (e.g. United Kingdom, Mexico); Levels (optional) (e.g. L1 = 0–3, L2 = 4–7, L3 = 8–12 years of experience); Range spread (optional) (e.g. 50% (maximum ÷ minimum − 1)); Market position (optional) (e.g. midpoint at the market median; median + 5% for Data Engineer); Context (optional) (e.g. next year's ranges for Contoso Retail's new analytics and planning team)

### Detailed prompt

```text
Act as my reward analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 roles in one family, e.g. Data Analyst, Data Engineer, Supply Chain Analyst, Demand Planner]
- Places: [up to 2 cities or countries, e.g. United Kingdom, Mexico]
- Levels (optional): [years per level; default L1 = 0–3, L2 = 4–7, L3 = 8–12]
- Range spread (optional): [maximum ÷ minimum − 1; default 50%]
- Market position (optional): [default: Draup's level median, e.g. "median + 5% for Data Engineer"]
- Context (optional): [e.g. "next year's ranges, Contoso Retail analytics team"]

STEPS
1. Resolve every role and place to Draup's exact names.
2. Per place, one lookup for all Roles: all-experience median, 10th and 90th percentiles, confidence, salaries and exchange rate.
3. Per place and level, one lookup for all Roles: Draup's modelled median for that level's years. No city figure: use the country, labelled "country". A role still missing, or a level figure identical to the all-experience median, has no level curve: write "no level figure" and build that role's levels as policy steps around the all-experience median, labelled "policy step, not Draup".
4. Checks, in order: "floored" = level median at, below or within 1% of the all-experience 10th percentile; "flat" = under 5% above the level below (editable default), or top level below the all-experience median; "thin" = under 100 salaries.
5. Midpoint = level median, adjusted by Market position. Floored L1: use the all-experience 10th percentile. Flat level: the level below's midpoint + 10% (editable default), labelled "policy step, not Draup".
6. Minimum = midpoint × 2 ÷ (2 + spread); maximum = minimum × (1 + spread). At 50%: 80% and 120% of the midpoint.
7. Guardrail for the whole role: say if the L1 minimum is below the all-experience 10th percentile or the top maximum above the 90th.

OUTPUT
- Bottom line: 2 sentences: whether the family can share one structure, and what needs its own treatment.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Draft ranges" table, one per place: Role | Level | Minimum | Midpoint | Maximum (local). Mark floored, flat, thin and policy-step rows.
- "Evidence" table: Role | Place | All-experience median (10th–90th) | Salaries | Confidence.
- How to use it: 3 bullets: solid midpoints, policy steps, roles that could share a range.
- Gaps: years are not your job levels; test each range against incumbents and recent offers before publishing.
- Detail: level medians as returned, midpoint steps between levels (%), range overlaps, USD equivalents, exchange rates.

RULES
- Minimum and maximum come from the spread, never from Draup.
- Never mix places in one range.
- Round to the nearest 500 in local currency (editable default).
- First pass: 4 roles, 3 levels, 2 places; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draft salary ranges for [Roles] in [Places]: minimum, midpoint and maximum per [Levels] from Draup's experience-level medians at a [Range spread] spread, with floored or flat levels flagged and policy steps labelled. Base pay only.
```

### Follow-ups

- Add [Third place] to the grid with the same levels and spread.
- Re-run with a 40% spread for L1 and 60% for L3 and show how the overlaps change.
- Run "Audit our pay ranges against market" with our current ranges for these roles so I can see the gap to this draft.
- Turn the grid into a one-page note for the pay committee, with the policy-step rows called out.

### Tips

- Use the same levels across the family; mixed level definitions make roles hard to compare.
- Where Draup's model is flat between levels, a clear policy step is usually easier to defend than a figure that barely moves.
- Run one place first, check the grid with an HRBP, then add the second place.

## Who pays most for this role

- **id:** `pay-by-employer`
- **What you get:** Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median.
- **Use it when:** You're losing candidates to specific employers, or a hiring manager asks what a rival pays across the market. Use "Counter a competing offer" when one candidate holds a specific rival offer. Use "Is our posted pay range competitive?" to compare with the pay ranges rivals advertise in job postings, and "Pay range for one role and city" for the market benchmark alone.
- **Best for:** Total Rewards & Compensation, Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Place (e.g. New York (or a country, e.g. Germany)); Competitors (optional) (e.g. Woodgrove Bank, Capital One, Fabrikam Bank); Minimum salaries (optional) (e.g. 3)

### Detailed prompt

```text
Act as my compensation intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Scientist]
- Place: [one city or country, e.g. New York]
- Competitors (optional): [up to 5 employers, e.g. Woodgrove Bank, Capital One, Fabrikam Bank]
- Minimum salaries (optional): [salaries needed to rank an employer; default 3 for a city, 30 for a country]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used.
2. Pull the market benchmark for Role in Place: median, 10th and 90th percentiles, confidence and reported salaries.
3. Pull Draup's employer pay list for Role in Place, with salaries per employer. Keep only employers with at least Minimum salaries, plus my Competitors whatever their count. If the list is too long to read in full, say so and report Competitors and the biggest evidence base first.
4. If Place returns no employer data, say so and try the country once; then label every employer figure "national" and measure vs market against the country benchmark.
5. Match Competitors to employer names in the list; say which matched. Absent means not in Draup's list, not zero: retry once with the parent or main brand.
6. Clean before ranking:
   - Set aside staffing, recruitment and contractor firms (judge by name too; an industry tag can miss them): their figures reflect placements, not their own staff.
   - Flag employers that don't plausibly employ this role here, or whose salary count far exceeds plausible headcount.
   - Keep business units separate, but say when two rows belong to one group.
   - A figure exactly equal to the market median, 10th or 90th percentile = filled-in value: mark it "not employer-specific", unranked.
7. Rank the remaining employers by median; vs market = employer median ÷ market median − 1.

OUTPUT
- Bottom line: 2 sentences: who pays most on solid evidence, and where my competitors sit against the market.
- Recommended next step: one action with an owner and a date (e.g. "recruiter leads with the gap to [Competitor] in the next three screens"), and the number behind it.
- "Your competitors" table (if Competitors given): Competitor | Median (local) | vs market (%) | Salaries | Evidence (solid 30+, indicative 3–29, anecdotal under 3; editable default).
- "Top-paying employers" table: Employer | Median (local) | vs market (%) | Salaries | Industry. Top 10 by median among employers meeting Minimum salaries.
- "Biggest evidence base": the 5 employers with the most salaries and their medians.
- Gaps: reported salaries, not offers; no level split by employer; check what candidates tell you in offer conversations.
- Detail: staffing firms set aside, rows excluded and why, USD equivalents.

RULES
- Never place an anecdotal row in the top-10 table; show it only under competitors, labelled.
- Employer rows have no range: compare medians only.
- Fewer than 5 employers meeting Minimum salaries: say the employer view is thin; lean on the market benchmark.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show the salaries behind each figure; under 3 = anecdotal, under 30 = indicative only, never the basis for advice.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Employers paying most for [Role] in [Place] per Draup: median base pay and salaries behind each, anecdotal rows (under 3 salaries) flagged, staffing firms set aside, [Competitors] placed against the market median. Base pay only.
```

### Follow-ups

- Show the same list for [Second place] and tell me which employers pay above market in both.
- Run "Is our posted pay range competitive?" for the same role and place.
- Run "Benefits rivals advertise for a role" for [Competitor] so I can see the full offer, not just base pay.
- Write a recruiter talking point for candidates coming from [Competitor], using only the base-pay gap. Check your Draup licence before sharing Draup data outside the company.

### Tips

- Large markets return hundreds of employers; naming 3–5 competitors keeps the answer focused on who you actually lose candidates to.
- Employers with many salaries are steadier benchmarks than the top payers, which often rest on small samples.
- If a city's employer list is thin or empty, try the country: the list is longer, but check that each employer really has staff there.

## Offshoring savings on base pay

- **id:** `pay-offshoring-savings`
- **What you get:** A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out.
- **Use it when:** You're building a business case for a capability centre, nearshore hub or offshore team, or testing a vendor's savings claim. Use "One role's pay across cities" for a quick single-role comparison, and "Cheaper second-tier cities in a country" to find candidate cities first.
- **Best for:** Location Strategy & GCC, Total Rewards & Compensation, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Current location (e.g. London); Destinations (e.g. Krakow, Manila, Mexico City); Team (e.g. Accountant ×20, Customer Service Agent ×30, Java Developer ×15); Load factor (optional) (e.g. 1.3 in London, 1.25 in each destination); Context (optional) (e.g. Northwind Health shared-services move, phased over 18 months)

### Detailed prompt

```text
Act as my location-strategy and total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Current location: [e.g. London]
- Destinations: [up to 3 cities or countries, e.g. Krakow, Manila, Mexico City]
- Team: [up to 4 roles with headcount, e.g. Accountant ×20, Customer Service Agent ×30, Java Developer ×15]
- Load factor (optional): [your employer-cost multiplier, e.g. 1.3 in London, 1.25 elsewhere; default none]
- Context (optional): [e.g. "Northwind Health shared-services move over 18 months"]

STEPS
1. Resolve every role and place to Draup's exact names; say which were used.
2. For each role (one lookup per role), pull Draup's base pay in Current location and all Destinations: median, 10th and 90th percentiles, confidence and exchange rate.
3. Per role and destination: saving per head = current minus destination median, in USD and %.
4. Team view per destination: team base cost = sum of headcount × median, for current and destination; saving in USD and %, applying any Load factor to each side.
5. Talent depth: for each destination, pull Draup's talent size for all Team roles in one lookup: estimate, 95% range and projected supply growth. Depth ratio = talent size ÷ planned headcount; under 20 (editable default) = "thin"; no talent size = "unknown", never deep.
6. Inflation: for each destination, pull the latest inflation rate (country figure); fast-rising prices erode the gap.
7. Quality flag: a 10th percentile under 40% of the median or a 90th over 2.5 times it (editable default) = "range unreliable": show the saving, but keep it out of the Bottom line.

OUTPUT
- Bottom line: 2 sentences: the destination with the largest credible saving and the constraint that could break the case.
- Recommended next step: one action with an owner and a date (e.g. "location lead gets load factors from finance before the steering committee"), and the figure behind it.
- "Team saving by destination" table: Destination | Team base cost (USD) | Saving vs current (USD) | Saving (%) | Thinnest role (depth ratio).
- "Per-role view" table: Role | Destination | Median (USD) | Saving per head (%) | Talent size (95% range). Up to 10 rows.
- Risks to the case: 3 bullets on depth, data confidence and inflation.
- Gaps: no social charges, benefits, facilities, transition, attrition or vendor margin; Draup has no fully loaded cost.
- Detail: local-currency medians and ranges, exchange rates, growth/yr (projected), inflation month.

RULES
- Call it a base-pay saving, never a total cost saving.
- Round team totals to the nearest USD 10,000 and percentages to whole numbers.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, PHP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Label every location figure city or country. Inflation is a country figure. If a city has no city-level data, use the country and say so.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Base-pay saving if we move [Team] from [Current location] to [Destinations]: per-head and team saving in USD, talent depth, confidence and country inflation per destination, and what the case leaves out. Base pay only.
```

### Follow-ups

- Add a load factor of [1.3] in [Current location] and [1.2] in each destination and re-run the team view.
- Where a pool is thin, swap [Role] for its closest Draup peer role in [Destination] and show the new depth ratio.
- Run "Cheaper second-tier cities in a country" for [Role] in [Country] to see whether a second city has more depth.
- Turn the case into a 5-bullet summary for the steering committee, with the risks first.

### Tips

- Put headcount on every role: the team view is what a business case needs, and depth ratios show where you would strain the local market.
- Contact-centre and support work can be spread across several Draup roles; if a pool looks small, check the closest peer roles before ruling a city out.
- Ask finance for a load factor per country; base pay is only the starting point of a fully loaded cost.

## Benefits rivals advertise for a role

- **id:** `pay-benefits-advertised`
- **What you get:** The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company.
- **Use it when:** You're refreshing a job ad, benefits page or recruiter script for a role where rivals compete on perks, or checking what a rival leads with. Use "Turn brand strengths into recruiting messages" when you want the full message and copy, "Is our posted pay range competitive?" for the pay side of job postings, "Who pays most for this role" for employer base pay, and "Benefits norms across countries for a role" to compare 2–4 countries instead of named rivals.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. Chicago); Competitors (e.g. Woodgrove Bank, Capital One); Our benefits (optional) (e.g. health, 401(k) match, hybrid, tuition support); Our company (optional; adds the brand step) (e.g. contosoretail.com · agency: your client's website)

### Detailed prompt

```text
Act as my rewards and brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Analyst]
- Place: [city or country, e.g. Chicago]
- Competitors: [up to 3, e.g. Woodgrove Bank, Capital One]
- Our benefits (optional): [e.g. health, 401(k) match, hybrid, tuition support]
- Our company (optional; adds the brand step): [website, e.g. contosoretail.com; agency: the client's]

STEPS
1. Resolve role, place and companies (website if ambiguous); if a company match is another organisation, a subsidiary or a loose name match, retry by name, show both, ask me.
2. Market: top 10 benefits in the role's postings in Place (postings mentioning each).
3. Each competitor: benefits in its postings for the role (all locations by default). Empty list: check its posting count; postings but no benefits = "names no benefits in its postings", not "offers none". Band each benefit against that competitor's most-named one (editable defaults): 80%+ standard, 20–79% frequent, under 20% targeted.
4. Clean: names only; merge near-duplicates; flag benefits that don't fit the country or role.
5. Table stakes: market top 5 benefits every competitor has as standard or frequent. Mark each line-up benefit against Our benefits: Have, Don't have or Unclear (not listed; add "confirm" to its call).
6. Brand step (with Our company only; not in Draup: skip, say so): scores for us and the first 2 competitors: review count, five themes (score, weight): Core Benefits (health, retirement), Well-being & Leave, Work Design & Flexibility (flexible work), Learning & Skill Development (training, tuition), Compensation (bonuses). Thin theme = missing or under 0.5% of that company's total weight.
7. Call each benefit, first match wins:
   - Gap: table stakes or a competitor's standard benefit that we Don't have.
   - Don't lead: (brand step) we trail any competitor by 0.3+ on its theme, or ours is thin.
   - Match: table stakes or any competitor's standard benefit.
   - Lead with: (brand step) we beat every competitor by 0.3+, neither side thin. No brand step: "Lead candidate" if we have it outside the market top 5.
   - Optional: the rest.

OUTPUT
- Bottom line: 2 sentences: what the market leads with, and our lead (or none) or first gap.
- Recommended next step: one action, owner, date, and the evidence behind it.
- "Benefit line-up" table: Benefit | Market rank | one column per competitor (rank, band) | Call. Up to 10 rows: gaps, market top benefits, then differentiators (rivals' standard or frequent ones outside the top 10).
- "How employees rate it" (brand step): Theme | Us | Competitor A | Competitor B; review counts in the header.
- Gaps: counts are postings mentioning a benefit, not employers offering it; no values, eligibility or uptake; brand scores are company-wide. Base pay only: not bonus, equity or total compensation.
- Detail: market benefits 11–20, competitors' cleaned lists, flagged items.

RULES
- No percentages of postings; compare competitors by rank and band.
- Most-named benefit in under 20 of a competitor's postings (editable default): its list is directional.
- Compensation ratings are not pay levels.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Postings: last 12 months unless I give dates; leave out job boards and aggregators. Benefit lists are raw text: merge variants and drop junk before ranking.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Keep to about 450 words (550 with brand step) including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Top 10 benefits in [Role] postings in [Place], [Competitors]' benefits banded standard, frequent or targeted, and a gap, match or lead call per benefit against [Our benefits]; add [Our company] to check employee brand scores. Ranks, not percentages.
```

### Follow-ups

- Draft our job-ad benefits section for [Role] from this line-up, under 70 words. Check your Draup licence before publishing Draup data externally.
- Repeat the competitor pull for [Metro] only to see whether offers change locally.
- Repeat the comparison for [Second role] and tell me which benefits are common to both.
- Which of these competitors mention a sign-on or retention bonus for this role, and how often?
- Run "Is our posted pay range competitive?" so the job ad gets the pay side right too.

### Tips

- Name the competitors you actually lose candidates to; their differentiators are usually more useful than the market list alone.
- Look hardest at targeted benefits: a perk a rival adds to only some of its ads often shows where it struggles to hire.
- A benefit everyone advertises still belongs in your ad; candidates often notice when it is missing.
- Benefit counts show what employers choose to advertise, not everything they offer, and patterns differ between frontline and corporate roles, so run one role at a time.

## Recommend an offer range for a req

- **id:** `pay-offer-range`
- **What you get:** Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.
- **Use it when:** A req is open and you need an offer range before the first candidate conversation, a candidate has named a number, or you carry up to 5 open reqs before a pipeline review or client call. Use "Counter a competing offer" when the candidate holds a rival offer, "Pay range for one role and city" for a benchmark without offer advice, "Set pay positioning by hiring difficulty" to set lead or match policy across several roles, "Check staff pay against market" for people already on the payroll, and "Will this offer compress our team?" before an offer lands above current staff.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Total Rewards & Compensation
- **Time:** 2–4 min
- **Inputs:** Reqs (e.g. Product Manager | Seattle | 6 | USD 158,000 (one req); or up to 5 lines, e.g. Data Engineer | Austin | 3; Financial Analyst | Dallas | 8 | USD 115,000); Pay policy (optional) (e.g. target the market median; up to the 75th percentile for hard-to-hire roles); Internal bands (optional) (e.g. Product Manager USD 135,000–175,000)

### Detailed prompt

```text
Act as my recruiting compensation advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Reqs: [1–5, one per line: role | place | candidate's years | ask or current base (optional), e.g. "Product Manager | Seattle | 6 | USD 158,000"]
- Pay policy (optional): [default: step 4]
- Internal bands (optional): [per role, e.g. "Product Manager USD 135,000–175,000"]

STEPS
1. Resolve roles and places (see standard rules).
2. Per place, one pay lookup for all its roles (median, 10th, 90th, confidence, salaries, exchange rate) and one difficulty lookup (score, band, top driver).
3. Experience reference: Draup's modelled median for the years ±1; one lookup per place and band. City empty or unchanged from its all-experience median: use the country's experience median with its 10th and 90th, labelled "national". Role missing: all-experience median, "no experience figure". At, below or within 1% of the 10th = floored: use the 10th. 5+ years below the all-experience median = flat: show that median beside it.
4. Offer points (editable defaults; Pay policy overrides):
   - Floor = experience reference, never below the 10th.
   - Target = Floor + 0% (Low, Moderate), 5% (High) or 10% (Very High). Flat, or floored at 5+ years: at least halfway from Floor to the all-experience median.
   - Stretch = Floor × (estimated 75th ÷ median) for High+, else Floor + 5%; never below Target or above the 90th. Estimated 75th ≈ median + 0.53 × (90th − median).
5. Flag each req, first match wins: "Data thin" (under 30 salaries, Low confidence, 10th = 90th, or no difficulty score: no offer points); "Over band" (Target above the band maximum); "Under band" (Stretch below the band minimum: open there); "Ask above Stretch"; "Decline risk" (High+ difficulty and an ask above Target); else "On track". Sort by flag, then difficulty.

OUTPUT
- Bottom line: 2 sentences: the offer (several reqs: how many close at Target) and what needs approval.
- Recommended next step: one action, owner and date, and the figure behind it.
- "Offer points" table. One req: Point | Base (local) | USD | vs experience reference (%) | Risk (Floor: declines likely if High+; Target: competitive; Stretch: check peer pay; over band: approval). Several: Req (role, place, years) | Floor | Target | Stretch (local) | Flag.
- "Evidence" table: Req | Median (10th–90th) | Experience reference | Difficulty (score, band, top driver) | Salaries, confidence.
- Asks: one line each: % of experience reference, inside the band or not.
- One req: 3 talking points.
- Gaps: no sign-on, acceptance or collective-agreement data; years are not levels.
- Detail: USD, exchange rates, formulas.

RULES
- First pass: 5 reqs, 3 places; say what was left out.
- Label estimated percentiles "estimated".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 100 = directional, lean on the band; under 30 = indicative only, never the basis for advice.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers.
- Keep to about 450 words (550 for several reqs) including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Offer points for 1–5 reqs [Reqs] (role | place | years | ask, optional): floor, target and stretch base pay from Draup's benchmark, experience median and hiring difficulty, a flag per req, talking points for one req. Base pay only.
```

### Follow-ups

- Re-run with [8] years of experience for the [Product Manager] req and show how the offer points move.
- Take the req flagged first and give me the one-req view: risk at each point and three manager talking points.
- Turn this into five base-pay-only talking points for my first candidate call, ending with the verbal offer at Target. Check your Draup licence before sharing Draup data outside the company.
- Run "Who pays most for this role" in [City] so I know which rivals the candidate may compare us with.
- Add these reqs and run them the same way: [role | place | years | ask].

### Tips

- Give each candidate's real years of experience; the experience figure usually moves the offer more than the overall range, and when it sits at the bottom of the range, hiring difficulty and the ask matter more.
- Batch reqs by city where you can: reqs in the same place and experience band share lookups, so the run stays quick.
- Share the Evidence table with the hiring manager; it often settles a 'the market is higher' debate quickly, and the flag column orders your approval requests.
- Where pay follows a collective-agreement scale, as for many nursing roles, the scale step usually sets the offer; use Draup to show where that step sits against the market.

## Set pay positioning by hiring difficulty

- **id:** `pay-positioning-by-difficulty`
- **What you get:** For up to 8 roles in one place, a lead, match or lag recommendation per role from Draup's hiring difficulty, the target pay point it implies, the uplift versus the market median, and which premium to drop first if budget is tight.
- **Use it when:** Setting pay policy for a site or job family, or deciding where paying above market is worth it. Use "Recommend an offer range for a req" for one candidate, and "Which of these roles pays more" to compare pay without a policy view.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Data Analyst, Data Engineer, Supply Chain Analyst, Demand Planner, Merchandise Planner, Category Manager); Place (e.g. Chicago); Pay policy (optional) (e.g. Lead = estimated 75th percentile, Match = median, Lag = 5% below median); Critical roles (optional) (e.g. Data Engineer); Context (optional) (e.g. budget allows premium pay for at most two roles)

### Detailed prompt

```text
Act as my total-rewards strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 8 roles, e.g. Data Analyst, Data Engineer, Demand Planner, Category Manager]
- Place: [one city or country, e.g. Chicago]
- Pay policy (optional): [default: Lead = estimated 75th percentile, Match = median, Lag = 5% below median]
- Critical roles (optional): [roles the business can't leave open, e.g. Data Engineer]
- Context (optional): [e.g. "budget allows premium pay for at most two roles"]

STEPS
1. Resolve every role and Place to Draup's exact names; say which were used.
2. One lookup for all Roles in Place: median, 10th and 90th percentiles, confidence, salaries and exchange rate.
3. One lookup for all Roles in Place: hiring difficulty score, band and two strongest drivers.
4. Position (in this order, first match wins; editable defaults): no difficulty score, or placeholder pay, or under 30 salaries = "decide internally"; High or Very High = "Lead"; Moderate = "Match" ("Lead" if Critical); Low = "Lag" ("Match" if Critical).
5. A score within 0.3 of a band cut-off (3, 5, 7) is "borderline": name the position it would take on the other side.
6. Target from Pay policy; estimated 75th ≈ median + 0.53 × (90th − median), never above the 90th. Uplift vs median in % and per head.
7. If a role's 90th is under 1.3 times its median (editable default), say Lead buys little above Match.
8. Rank Lead roles by score; the lowest is the first premium to drop. If Lead roles tie, drop first the non-Critical one with the smallest uplift.

OUTPUT
- Bottom line: 2 sentences: which roles to lead, match or lag, and the premium per head.
- Recommended next step: one action with an owner and a date (e.g. "reward lead takes Lead roles to pay committee on the 15th"), and the score behind it.
- "Positioning" table: Role | Difficulty (0–10, band) | Position | Target (local) | vs median (%). Lead first.
- "Why" table: Role | Top drivers | Salaries | Note (borderline, tie, narrow spread).
- Budget view: 2 bullets: Lead uplift per head, and the first premium to drop.
- Gaps: no time-to-fill or acceptance data; check your vacancy ages and decline reasons.
- Detail: medians and 10th–90th, confidence, exchange rate.

RULES
- Label estimated percentiles "estimated", never as Draup figures.
- If every role sits in one band, say difficulty doesn't separate them; lean on spread and Critical roles.
- One place per answer.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Scores within 0.3 points are a tie: say "no meaningful difference" rather than ranking them.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] in [Place], recommend lead, match or lag pay per role from Draup's hiring difficulty and pay spread, with the target pay point, uplift vs median and the first premium to drop. Base pay only.
```

### Follow-ups

- Run the same positioning for [Second place] and show where a role changes position.
- For the Lead roles, run "Recommend an offer range for a req" at [6] years of experience.
- Re-run with Data Engineer and [Role] as Critical roles and show the extra cost.
- Turn this into a one-paragraph pay-policy statement for the hiring managers.

### Tips

- Name only the roles that truly can't stay open as critical; if everything is critical, nothing is.
- A narrow spread between median and 90th percentile means leading the market buys little; a sign-on or faster process may do more.
- Re-check positioning each pay cycle: difficulty moves as demand shifts.

## Price a role we've never hired

- **id:** `pay-new-role-price`
- **What you get:** A starting base-pay benchmark for a new or emerging role in one place: whether Draup has the role itself, the 2–4 closest Draup roles chosen from its role family with the reason for each, their pay and evidence, a blended midpoint and a confidence label.
- **Use it when:** A hiring manager wants a role you've never had (a new AI, data or retail-media role, say) and there is no internal pay history. Use "Pay range for one role and city" when the role is already well covered in Draup, and "Which of these roles pays more" to compare roles you already know.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** New role (e.g. Prompt Engineer); What the role does (e.g. writes and tests prompts for our customer-service assistant; Python; works with product and data science); Place (e.g. Bengaluru); Candidate roles (optional) (e.g. Generative AI Engineer, NLP Engineer); Context (optional) (e.g. first two hires; we expect 3–5 years' experience)

### Detailed prompt

```text
Act as my compensation analyst pricing a new role. Use Draup for Talent for every fact.

INPUTS (edit these)
- New role: [the business's title, e.g. Prompt Engineer]
- What the role does: [2–3 lines, e.g. "writes and tests prompts for our customer-service assistant; Python; works with product"]
- Place: [one city or country, e.g. Bengaluru]
- Candidate roles (optional): [Draup roles you think are close, e.g. Generative AI Engineer, NLP Engineer]
- Context (optional): [e.g. "first two hires, 3–5 years' experience"]

STEPS
1. Search Draup for New role. If it is a Draup role, it is the anchor; if not, say so, show the closest roles returned and use the best fit as the anchor.
2. Pull Draup's description and peer roles for the anchor. The peer list is long and not ordered by closeness: pick the 2–4 peers that best fit What the role does, plus any Candidate roles, with one line on why each fits.
3. One lookup for the anchor and chosen peers in Place: median, 10th and 90th percentiles, confidence, salaries and exchange rate.
4. Evidence (in this order, first match wins; editable defaults): no pay = "not in Draup"; placeholder, under 30 salaries, or a 10th under 40% of the median = "weak"; under 100 salaries = "usable"; otherwise "solid".
5. Blended benchmark = the median of the solid and usable roles' medians. Fewer than 2 qualify: don't blend; call the answer directional.
6. Starting range: lowest to highest qualifying median, blend as midpoint. A weak anchor is shown but never sets the midpoint.
7. Confidence: High = 3+ qualifying roles with the highest median within 25% of the lowest; Medium = 2, or 3+ spread wider; Low = fewer than 2.

OUTPUT
- Bottom line: 2 sentences: the starting benchmark and how far to trust it.
- Recommended next step: one action with an owner and a date (e.g. "reward analyst sets a provisional band at the blend and reviews it after three offers"), and the figure behind it.
- "Comparable roles" table: Role | Why it fits | Median (local) | Salaries | Evidence. Anchor first.
- "Starting range": low, midpoint, high (local and USD) and confidence.
- Hiring-manager notes: 3 bullets: what the role most resembles, which comparable pays most, what would move the benchmark.
- Gaps: pay for a new title settles as the market matures; review the range against your first offers.
- Detail: roles considered but not chosen, 10th–90th per role, exchange rate.

RULES
- Choose peers by fit, never by their order in Draup's list.
- Never average a weak figure into the blend.
- Judge fit from the description, responsibilities and peer roles only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Price a new role, [New role], in [Place]: check whether Draup has it, pick the 2–4 closest Draup roles for [What the role does], show their pay and evidence, and recommend a blended starting benchmark with confidence. Base pay only.
```

### Follow-ups

- Run "Pay by years of experience" for the closest comparable role so I can price the 3–5-year hire.
- Swap [Peer role] for [Other Draup role] and re-blend.
- Repeat the pricing in [Second place] where we may also hire.
- Write a three-line note for the hiring manager explaining the provisional band, base pay only.

### Tips

- Describe what the role does, not just the title; new titles mean different things at different companies.
- A new title in Draup often rests on few salaries; the comparables usually tell you more than the title itself.
- Treat the first band as provisional and review it after a handful of offers.

## Remote and relocation pay zones

- **id:** `pay-remote-zones`
- **What you get:** A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee.
- **Use it when:** You're setting or refreshing a remote or hybrid pay policy, or someone is relocating and you need the adjusted salary. Use "One role's pay across cities" for a single role's index, "City pay versus national pay" for one city against its national median, and "Relocation offer for an international hire" for one candidate moving between countries. Use "Pay zones across our store network" to zone a national store or branch network from Draup's own metro list, and "Country pay index for a global structure" for country multipliers.
- **Best for:** Total Rewards & Compensation, HR Business Partner, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Benchmark roles (e.g. Data Analyst, Product Manager, Java Developer); Base (e.g. San Francisco (or a country for a national base, e.g. United States)); Cities (e.g. New York, Austin, Denver, Raleigh, Phoenix, Atlanta); Zone cut-offs (optional) (e.g. Zone 1 = 95+, Zone 2 = 85–94, Zone 3 = 75–84, Zone 4 = under 75); Relocation (optional) (e.g. USD 140,000, Product Manager, San Francisco to Denver)

### Detailed prompt

```text
Act as my total-rewards policy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Benchmark roles: [2–4 roles that represent the workforce, e.g. Data Analyst, Product Manager, Java Developer]
- Base: [the city or country your pay structure is anchored to, e.g. San Francisco]
- Cities: [up to 8, e.g. New York, Austin, Denver, Raleigh, Atlanta]
- Zone cut-offs (optional): [default: Zone 1 = 95 or more, Zone 2 = 85–94, Zone 3 = 75–84, Zone 4 = under 75]
- Relocation (optional): [salary, role and move, e.g. USD 140,000, Product Manager, San Francisco to Denver]

STEPS
1. Resolve Benchmark roles, Base and Cities to Draup's exact names; say which were used.
2. For each benchmark role (one lookup per role), pull Draup's base pay in Base and all Cities: median, 10th and 90th percentiles, confidence and exchange rate.
3. Index per role and city = city median in USD ÷ Base median in USD × 100.
4. Basket index per city = the average of its role indices, leaving out LOW-confidence rows.
5. Disagreement: if a city's highest and lowest role indices differ by more than 10 points (editable default), flag it "role-specific".
6. Zone each city from its basket index using the Zone cut-offs.
7. Relocation (if given): adjusted salary = salary × destination index ÷ origin index, using that role's own index if it is a benchmark role, otherwise the basket index; say which; show the change in local currency and %.

OUTPUT
- Bottom line: 2 sentences: how many zones the cities fall into and the one city that breaks the pattern.
- Recommended next step: one action with an owner and a date (e.g. "reward lead circulates the draft zone map to HRBPs by the 20th"), and the index behind it.
- "Pay zones" table: City | Basket index | Zone | Roles used | Flag. Highest index first.
- "Index by role" table: City | one column per benchmark role. Up to 10 rows.
- "Relocation" (if given): one line with the adjusted salary, the % change and the index used.
- Policy notes: 3 bullets: where one zone fits all roles, where role-specific differentials are needed, which cities are too thin to zone.
- Gaps: these are market-pay zones, not cost-of-living or tax zones; check local pay-transparency rules before posting ranges by zone.
- Detail: medians in local currency and USD, confidence, exchange rates.

RULES
- A city missing for a role is left out of that role's column and basket.
- Round indices to whole numbers and show medians to the nearest USD 1,000.
- A relocation cutting pay by more than 10% (editable default) gets a one-line note on a phase-in or one-off adjustment, for me to decide.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit on every number, and Draup's refresh month where the lookup gives one (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Pay zones for [Cities] against [Base] from Draup median base pay for [Benchmark roles]: index per role and city, basket index, zone, role disagreements, and the adjusted salary for [Relocation]. Base pay only.
```

### Follow-ups

- Add [City] and [City] to the zone map and tell me which zone each lands in.
- Re-run with the national figure as the base instead of [Base] and compare the zones.
- For the role-specific cities, show each role's 10th–90th range so I can set role-level differentials.
- Draft a one-page remote pay policy summary from these zones for the HR leadership team.

### Tips

- Pick benchmark roles that cover your workforce mix; one technical and one business role is often enough to start.
- Run it once with headquarters as the base and once with the national figure; the second suits a national pay structure.
- Cities flagged role-specific are where a single zone will under-pay one group and over-pay another.

## Is our posted pay range competitive?

- **id:** `pay-posted-range-check`
- **What you get:** How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment.
- **Use it when:** You're about to post a job with a pay range (pay-transparency markets especially), or applications are thin and you suspect the range. Use "Who pays most for this role" for employer pay from reported salaries, "Audit our pay ranges against market" to test many ranges against Draup's medians, "Recommend an offer range for a req" to build offer points for a candidate, and "Contract rates for a role" for daily or hourly contract rates.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Product Manager); Place (e.g. Seattle); Our posted range (e.g. USD 140,000–170,000 annual); Alternative ceiling (optional) (e.g. USD 187,000 (default: our maximum + 10%))

### Detailed prompt

```text
Act as my pay-transparency and recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Product Manager]
- Place: [city, state or country where job postings often state pay, e.g. Seattle]
- Our posted range: [annual base, e.g. USD 140,000–170,000]
- Alternative ceiling (optional): [a higher maximum to test; default: our maximum + 10%]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used. Outside the US, run step 4 twice: with our range as typed and converted to USD at Draup's rate (step 7); if the two readings disagree, say so and base the Bottom line on the benchmark check.
2. Count all postings for Role in Place.
3. Count postings that state pay, split by pay period (annual, hourly, daily, monthly). Use annual-pay postings only; say how many were set aside.
4. Count annual-pay postings whose advertised range:
   - starts at or above our maximum ("start above us");
   - tops out at or below our minimum ("top out below us");
   - sits entirely inside our range ("inside us").
   The rest overlap our range. Share = count ÷ annual-pay postings.
5. If more than 25% start above us (editable default), re-count "start above" for the Alternative ceiling and report the new share.
6. Top employers posting ranges that start above our maximum: pull 20 so 8 survive cleaning; leave out job boards, flag staffing and consulting firms by name (an industry tag can miss them) and merge brands with their parent.
7. Pull Draup's pay benchmark for Role in Place (median, 10th and 90th percentiles, confidence) to set our range beside it.

OUTPUT
- Bottom line: 2 sentences: is our range competitive, and the single change that would fix it.
- Recommended next step: one action with an owner and a date, and the share behind it.
- "Our range vs posted ranges" table: Bucket | Annual-pay postings | Share. Rows: start above us, overlap, inside us, top out below us, total; then postings set aside.
- "Who posts above our ceiling" table: Employer | Postings | Type (in-house, staffing, or IT services and consulting). Up to 8.
- "Benchmark check": one line placing our minimum and maximum against Draup's median and 10th–90th range.
- Suggested adjustment: one line: raise to the Alternative ceiling or hold, with the share it changes.
- Gaps: only postings that state pay count, often a minority outside pay-transparency markets; advertised ranges are not offers.
- Detail: counts per pay period, the window and the employers set aside.

RULES
- Shares use annual-pay postings only, and the four buckets add up to 100%.
- Under 100 annual-pay postings (editable default): call the result directional. Under 30 (common where few postings state pay): skip the buckets and step 5; base the Bottom line on the benchmark check.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "annual-pay postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Benchmark: show the salaries behind it; under 30 or Low confidence = indicative only.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare our posted range [Our posted range] for [Role] in [Place] with pay ranges in rival job postings (last 12 months): share starting above our ceiling or below our floor, top employers advertising above us. Annual pay only.
```

### Follow-ups

- Re-run the check with a range of [USD 150,000–185,000] and compare the shares.
- Run "Who pays most for this role" in [Place] to compare reported salaries with what rivals advertise.
- Write the pay-range line for the job ad. Check your Draup licence before publishing Draup data externally.
- Repeat this for [Second place] where we also post the role.

### Tips

- Run this before posting in pay-transparency markets; the share of rival ranges starting above your ceiling is often the clearest warning sign.
- Outside the US, the comparison can flip depending on the currency reading; when the two readings disagree, rely on the benchmark check.
- In contractor-heavy markets many postings quote daily or hourly rates; setting them aside keeps the annual comparison clean, and "Contract rates for a role" covers them. Where ads often quote monthly pay, check whether the employer pays 12 or 14 times a year before comparing.

## Audit our pay ranges against market

- **id:** `pay-range-audit`
- **What you get:** For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- **Use it when:** Annual range review, new pay-transparency rules, or a leader saying your ranges are behind. Use "Check staff pay against market" for individual employees' pay, "Is our posted pay range competitive?" for one range against rival job postings, "Draft pay ranges for a job family" to build ranges from scratch, and "Market pay movement since our last review" to see how far the market moved against last cycle's figures.
- **Best for:** Total Rewards & Compensation, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Ranges (e.g. R1, Data Analyst, Chicago, USD 75,000–105,000, 12; R3, Supply Chain Analyst, United Kingdom, GBP 32,000–44,000, 9); Levels (optional) (e.g. R1 and R2 = 4–7 years); Thresholds (optional) (e.g. midpoint under 95% of market = lag; over 105% = lead); Context (optional) (e.g. new pay-transparency rules start next quarter)

### Detailed prompt

```text
Act as my compensation analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Ranges: [up to 10 rows: code, role, place, minimum–maximum, headcount (optional), e.g. "R1, Data Analyst, Chicago, USD 75,000–105,000, 12; R3, Supply Chain Analyst, United Kingdom, GBP 32,000–44,000, 9"]
- Levels (optional): [years a range is meant for, e.g. "R1 and R2 = 4–7 years"; default: all-experience median]
- Thresholds (optional): [default: midpoint under 95% of market = lag; over 105% = lead]
- Context (optional): [e.g. "new pay-transparency rules start next quarter"]

STEPS
1. Resolve every role and place to Draup's exact names.
2. Per place, one lookup for all its roles: median, 10th and 90th percentiles, confidence, salaries and exchange rate. No city figure: use the country, labelled "country".
3. Where Levels gives years, pull Draup's modelled median for those years. A role missing from that lookup, or a figure identical to its all-experience median, has no level figure: try the country once, else use the all-experience median labelled "no level figure" and set the position to "directional"; "floored" if at, below or within 1% of the all-experience 10th percentile; "odd curve" if a band starting at 5+ years comes back below the all-experience median: use the all-experience median as the reference for that row and say so.
4. Midpoint = (minimum + maximum) ÷ 2. Market ratio = midpoint ÷ reference × 100; reference = the level median if pulled, else the all-experience median.
5. Position (first match wins): no Draup figure = "unknown"; placeholder, floored or thin (under 100 salaries or Low confidence, editable default) = "directional", left out of totals; under the lag threshold = "lag"; over the lead threshold = "lead"; otherwise "match".
6. Edge check, all-experience rows only: minimum below Draup's 10th percentile or maximum above the 90th, and by how much (%). Spread = maximum ÷ minimum − 1.
7. Cost to move each lagging midpoint to market = (reference − midpoint) × headcount, totalled by currency; blank where headcount is missing.

OUTPUT
- Bottom line: 2 sentences: how many ranges lag, match or lead, and the one to fix first.
- Recommended next step: one action with an owner and a date, and the ratio behind it.
- "Range audit" table: Code | Role, place | Midpoint (local) | vs market (%) | Position. Lag first, then lead, match, directional, unknown.
- "Cost to move" table: Currency | Ranges lagging | Uplift per head (lowest–highest) | Total.
- Edge and spread notes: up to 4 bullets.
- Gaps: a range can match market while people sit low in it: check compa-ratios next.
- Detail: reference per row (level or all-experience; city or country), salaries, USD equivalents.

RULES
- Without Levels, warn that the range may target another level.
- Use range codes and headcounts only; never employee names or individual pay.
- First pass: 10 ranges in up to 3 places; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Audit [Ranges] (code, role, place, minimum–maximum, headcount) against Draup: each midpoint as % of the market median or the [Levels] median, lag/match/lead, edges outside the 10th–90th, and the cost to fix lagging ranges. Base pay only.
```

### Follow-ups

- Re-run with Levels for every range and show which positions change.
- For the lagging ranges, run "Set pay positioning by hiring difficulty" so I know where leading the market is worth it.
- Run "Check staff pay against market" for the people in [Range code], using employee codes.
- Draft a short pay-committee note on the ranges to move this cycle, with the cost to move.

### Tips

- Add the years each range is meant for: an experienced-hire range compared with the all-experience median often looks further behind than it is, and a junior range looks better.
- Headcount turns a list of gaps into a budget; even rough numbers help the conversation.
- Ranges whose maximum sits above Draup's 90th percentile are worth a look before you publish them under pay-transparency rules.

## Check staff pay against market

- **id:** `pay-staff-market-check`
- **What you get:** For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix.
- **Use it when:** Pay review season, a retention scare or an equity check on a team. Use "Recommend an offer range for a req" for new hires, "Audit our pay ranges against market" to test the ranges themselves rather than people, "Pay by years of experience" for the full ladder of one role, and "Will this offer compress our team?" to test one new-hire offer against the current team.
- **Best for:** Total Rewards & Compensation, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Employees (e.g. E1, Data Analyst, Atlanta, 6, USD 82,000; E2, Data Analyst, Atlanta, 2, USD 70,000; E3, Human Resources Business Partner, Chicago, 10, USD 105,000); Market thresholds (optional) (e.g. below 90% = below market; above 110% = above market); Context (optional) (e.g. two resignations on this team last quarter)

### Detailed prompt

```text
Act as my pay-review analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Employees: [up to 10 rows: code, role, city, years, annual base; codes only, e.g. "E1, Data Analyst, Atlanta, 6, USD 82,000"]
- Market thresholds (optional): [default: under 90% of the experience median = below; over 110% = above]
- Context (optional): [e.g. "two resignations on this team last quarter"]

STEPS
1. Resolve every role and city to Draup's exact names.
2. For each employee, pull Draup's modelled median for their years ±1 (within 0–20), role and city; shared role, city and band = one lookup. No city figure: use the country, labelled "country". No experience figure in either (common for thin or Low-confidence roles; a figure identical to the all-experience median counts as none): show the all-experience median in Detail only, mark the ratio "no level match" and the priority "review", never "no action".
3. Per role and city, pull the all-experience median, 10th, 90th and confidence.
4. Market ratio = employee base ÷ experience median × 100.
5. Flag each employee with the Market thresholds. An experience median at, below or within 1% of the all-experience 10th percentile is "floored": the ratio may flatter them. 5+ years and an experience median below the all-experience median = "flat": show that median in Detail.
6. Pull Draup's hiring difficulty per role and city (one lookup per city).
7. Priority: below market and High or Very High difficulty = "fix first"; below market otherwise = "review"; at or above market = "no action"; no difficulty score = "review".
8. Cost to fix: raise per below-market employee to the lower threshold and to the experience median; totals by currency.

OUTPUT
- Bottom line: 2 sentences: how many are below market; who to fix first.
- Recommended next step: one action, owner and date, and the ratio behind it.
- "Market position" table: Employee | Role, city | Years | Base vs experience median (%) | Priority. Fix first, then review, then no action.
- "Cost to fix" table: Currency | To threshold | To experience median | Employees.
- "Difficulty by role and city" table: Role | City | Difficulty (0–10, band) | Main driver.
- Gaps: Draup medians describe the market, not performance or internal equity; check job matching and compa-ratios.
- Detail: experience medians and all-experience benchmarks.

RULES
- Use employee codes only; never ask for or repeat names.
- Never compare an employee with the all-experience median or range.
- First pass: at most 8 experience lookups; name employees left for a second pass.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Employees] (code, role, city, years, base pay), compare each with Draup's experience-band median for that role and market, flag below 90% or above 110%, add hiring difficulty and rank retention fixes with the cost to fix. Base pay only.
```

### Follow-ups

- Re-run with a 95% threshold and show who moves into review.
- For the fix-first employees, run "Who pays most for this role" in their city to see which employers might be recruiting them.
- Draft a short pay-committee note for the fix-first cases, base pay only, using employee codes.
- Add these employees and re-run the full table: [Employees].

### Tips

- Use employee codes, never names; the analysis needs only role, city, years and base pay.
- Group the review by team: employees sharing a role, city and experience band share one lookup, which keeps big reviews quick.
- A floored experience figure means Draup's model is flat at that level; lean on your own data for those cases.

## Hourly equivalents for frontline roles

- **id:** `pay-hourly-frontline`
- **What you get:** Draup's annual base pay for store, warehouse and other frontline roles turned into hourly equivalents at your standard hours, by place, with the 10th–90th range, salaries behind each figure, a flag where part-time pay may drag the low end down, and your current rates placed against market.
- **Use it when:** Setting or reviewing hourly rates for stores, distribution centres, contact centres or care settings, planning peak-season hiring, or quoting temp rates. Use "Contract rates for a role" for hourly rates quoted in contract postings, "One role's pay across cities" for salaried roles across places, and "Pay range for one role and city" for one salaried benchmark. Use "Pay zones across our store network" to set metro pay zones for a whole store estate.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Warehouse Associate, Cashier, Shop Assistant, Store Manager); Places (e.g. Dallas, Chicago, United Kingdom); Standard hours (optional) (e.g. 2,080 a year (40 × 52); United Kingdom 1,950); Our rates (optional) (e.g. Warehouse Associate USD 18.50 in Dallas; Cashier USD 15.00 in Dallas); Statutory minimum (optional) (e.g. the adult legal minimum per place, from payroll); Context (optional) (e.g. peak-season hiring of 300 associates across two distribution centres)

### Detailed prompt

```text
Act as my frontline pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 frontline roles, e.g. Warehouse Associate, Cashier, Shop Assistant, Store Manager]
- Places: [up to 3 cities or countries, e.g. Dallas, United Kingdom]
- Standard hours (optional): [paid full-time hours a year, per place if they differ; default 2,080 (40 × 52), e.g. "United Kingdom 1,950"]
- Our rates (optional): [current hourly rates, e.g. "Warehouse Associate USD 18.50 in Dallas"]
- Statutory minimum (optional): [the legal minimum hourly rate per place for adult workers, from your payroll or legal team]
- Context (optional): [e.g. "peak hiring of 300"]

STEPS
1. Resolve every role and place to Draup's exact names. Frontline titles often map to a differently named Draup role ("Retail Associate" to Shop Assistant): use the nearest role and say so.
2. Per place, one lookup for all Roles: annual median, 10th, 90th, confidence, salaries, exchange rate. No city figure: use the country, labelled "country".
3. Hourly equivalent = annual 10th, median and 90th ÷ that place's Standard hours. Label figures "annual base ÷ hours", never "hourly rate".
4. A 10th under 60% of the median (editable default) suggests part-time pay in the data: flag "low end may include part-time pay" and quote the median, not the 10th. If Statutory minimum is given and Draup's hourly median or 10th is below it, flag "below legal minimum: figure likely mixes part-time, youth or older pay", never recommend a rate below the minimum, and treat that row as indicative.
5. Manager or lead role in Roles: show its hourly equivalent as a multiple of each frontline role in the same place; skip placeholder or indicative rows.
6. If Our rates are given: each as % of Draup's hourly median, and where it sits (below the 10th, 10th–median, median–90th, above the 90th).

OUTPUT
- Bottom line: 2 sentences: the market hourly figure per place for the main role; whether our rates keep up.
- Recommended next step: one action with an owner and a date, and the figure behind it.
- "Hourly equivalents" table: Role | Place | Median per hour (local) | 10th–90th per hour | Flag. Grouped by place; up to 12 rows.
- "Our rates vs market" (if given): Role | Place | Our rate | vs median (%) | Position.
- What it means: 3 bullets: rates that trail, distorted low ends, supervisor gap.
- Gaps: Draup has no hourly pay, shift premiums, overtime, collective-agreement scales or minimum wage; check payroll before setting rates.
- Detail: annual figures, hours used per place, exchange rates, salaries.

RULES
- Divide by the hours I give; never assume part-time hours.
- Compare places with different currencies only in USD per hour; keep local currency in the main table.
- Round to two decimals.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Hourly equivalents for [Roles] in [Places]: Draup's annual base divided by [Standard hours], with the 10th–90th range, salaries behind each figure, a part-time flag, and [Our rates] placed against market. Annualised base only.
```

### Follow-ups

- Add [Fourth place] and show where our rate sits there.
- Re-run with 1,820 standard hours (35 a week) for the stores and compare.
- For Warehouse Associate, run "One role's pay across cities" across our distribution-centre cities.
- Draft the hourly pay line for our peak-season job ad. Check your Draup licence before publishing Draup data externally.

### Tips

- Use the paid hours your payroll actually uses for a full-time year; the hourly figure moves a lot with that one number.
- Country-wide frontline figures often have a long low tail from part-time pay; a metro figure is usually steadier.
- Check the legal minimum wage yourself before quoting any rate; Draup doesn't hold it.
- Nursing and care roles are often paid on collective-agreement scales; compare the scale's hourly step with Draup's median rather than setting a new rate.

## Counter a competing offer

- **id:** `pay-counter-offer`
- **What you get:** A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band.
- **Use it when:** A candidate tells you a named employer has offered them a specific base pay and you must respond within a day or two. Use "Who pays most for this role" to see what rivals pay across the market, "Recommend an offer range for a req" to build offer points (one req or up to 5) before any rival offer exists, and "Keep an employee leaving for a rival" when the person already works for you.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); City (e.g. Chicago); Candidate experience (e.g. 5 years); Rival employer (e.g. Capital One (adatumbank.com)); Rival offer (e.g. USD 150,000 base); Our current offer (e.g. USD 128,000); Internal band (optional) (e.g. USD 115,000–145,000)

### Detailed prompt

```text
Act as my offer-negotiation advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Engineer]
- City: [city or country, e.g. Chicago]
- Candidate experience: [years, e.g. 5]
- Rival employer: [name and website, e.g. Capital One (adatumbank.com)]
- Rival offer: [annual base, e.g. USD 150,000]
- Our current offer: [annual base, e.g. USD 128,000]
- Internal band (optional): [e.g. USD 115,000–145,000]

STEPS
1. Resolve Role, City and Rival employer to Draup's exact names. If the company returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Benchmark for Role in City: median, 10th and 90th, confidence, salaries, exchange rate.
3. Experience reference: Draup's modelled median for Candidate experience ±1 year. At, below or within 1% of the 10th = floored: use the 10th.
4. Hiring difficulty for Role in City: score, band, top driver.
5. Rival's reported pay: search Draup's employer pay list for Role in City for the Rival employer and its parent brand; if the list is too long to read in full, say so. No City list: try the country once, labelled "national". A figure exactly equal to the market median, 10th or 90th = "not employer-specific".
6. Experience stretch = experience reference × (estimated 75th ÷ median), never above the 90th; estimated 75th ≈ median + 0.53 × (90th − median).
7. Recommendation, first match wins (editable defaults):
   - Rival offer not confirmed as base = "Clarify first".
   - Our offer at or above it = "Hold: we already lead".
   - Above the 90th = "Verify first": a market outlier; confirm it is base.
   - Above the band maximum = "Escalate" for approval; give the gap.
   - At or below the experience stretch: "Beat" (+2%, within the band) if High or Very High, else "Match".
   - Above it: "Escalate" if High or Very High, else "Hold": lead with non-pay strengths.
8. Rival offer over 15% (editable default) above the rival's reported median on 30+ salaries: flag it: possibly total pay.

OUTPUT
- Bottom line: 2 sentences: the recommendation and the figure that decides it.
- Recommended next step: one action, owner and date (e.g. "recruiter requests match approval today"), and the figure behind it.
- "Offer comparison" table: Measure | Base (local) | Rival offer as % of it. Rows: experience reference, all-experience median, experience stretch, rival's reported median (salaries), Our current offer, band maximum; then hiring difficulty (score, band, top driver).
- Gaps: no offer, sign-on or bonus data; check the offer letter.
- Detail: USD, exchange rate, formulas.

RULES
- Never present estimated percentiles as Draup figures.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show the salaries behind each figure; under 3 = anecdotal, under 30 = indicative only, never the basis for advice.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply).
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
A [Role] candidate in [City] with [Candidate experience] holds a [Rival employer] offer of [Rival offer] against our [Our current offer]: compare it with Draup's experience median and the rival's reported pay; recommend match, beat, escalate or hold. Base pay only.
```

### Follow-ups

- Re-run with the rival offer at [USD 145,000] and show whether the recommendation changes.
- Run "Who pays most for this role" in [City] so I can see which other employers the candidate may be talking to.
- Draft the recruiter's call script for this counter, base pay only, in under 120 words. Check your Draup licence before sharing Draup data outside the company.
- Run "Benefits rivals advertise for a role" for [Rival employer] so I can answer the non-pay side.

### Tips

- Ask the candidate whether the rival figure is base pay or includes bonus, sign-on or allowances (in some markets offers are quoted as total cost to the employer); that one question often settles the counter.
- Big employers have many reported salaries, so their figure is a steadier check than a small firm's; treat thin rows as a hint, not proof.
- If the recommendation is Hold, lead with the reasons people stay: role scope, team and flexibility, rather than a smaller pay bump.

## Contract rates for a role

- **id:** `pay-contract-rates`
- **What you get:** Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls.
- **Use it when:** You're pricing a contractor or temp, quoting a bill or pay rate to a client, or checking whether a contract rate will attract applicants. Use "Is our posted pay range competitive?" for annual salary ranges in postings, "Hourly equivalents for frontline roles" for employee hourly figures, "Pay range for one role and city" for the employee benchmark alone, "Bill rate versus market pay" to test a supplier's rates, and "Contract rate card for a bid" for many roles at once.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); Place (e.g. Chicago); Rate period (optional) (e.g. hourly (default: whichever of hourly or daily more pay-stating postings use)); Our rate (optional) (e.g. USD 65 an hour); Paid hours, days or weeks a year (optional) (e.g. 2,080 hours; 220 days; 52 weeks)

### Detailed prompt

```text
Act as my contingent-workforce pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Engineer]
- Place: [city or country, e.g. Chicago]
- Rate period (optional): [hourly, daily or weekly (travel and fixed-term packages); default: whichever more pay-stating postings use]
- Our rate (optional): [e.g. USD 65 an hour]
- Paid hours, days or weeks a year (optional): [default 2,080 hours, 220 days or 52 weeks; 1,872 hours for 36-hour nursing weeks]

STEPS
1. Resolve Role and Place.
2. Count pay-stating postings by pay period; for nursing, also count postings titled "travel nurse" or "travel RN" (often untagged to the role).
3. Pick the Rate period: hourly, daily or weekly, never annual or monthly. Under 30 postings in it (editable default) = directional; under 10 = too thin: stop and say so.
4. Employee benchmark for Role in Place: median, 10th and 90th, confidence, salaries, exchange rate. Employee equivalent = median ÷ paid hours (or days, or weeks), labelled "employee base ÷ hours", never "contract rate".
5. Cut-offs: 100%, 150% and 200% of the employee equivalent (editable defaults), in whole currency units, plus Our rate. Count Rate-period postings whose rate starts at or above each, and those topping out at or below Our rate. Ranges crossing a cut-off count in neither. Share = count ÷ Rate-period postings.
6. Outside the US, run the step-5 start counts twice: cut-offs as typed and converted to USD at Draup's rate. Readings more than 10 points apart (editable default): show both as a range, call it directional, never pick one.
7. Middle of the market: say "most posted rates start between X and Y", where Y is the lowest cut-off that fewer than half of postings start at or above and X the cut-off below it; if half or more start at or above 200%, say "most start above 2×"; if fewer than half start at or above 100%, say "most start below 1×".
8. Our rate: share starting above and topping out below it, and its multiple of the employee equivalent.

OUTPUT
- Bottom line: 2 sentences: where most posted contract rates sit against the employee equivalent, and whether Our rate keeps up.
- Recommended next step: one action, owner and date (e.g. "account manager quotes at least USD 67 an hour this week"), and the share behind it.
- "Posted rates vs employee equivalent" table: Cut-off | Multiple of employee equivalent | Postings starting at or above | Share. Our rate as its own row.
- Context: pay-stating postings by period, the employee benchmark.
- What it means: 2 bullets: the contractor premium the market shows, and any currency or thin-data caution.
- Gaps: Draup benchmarks employee base pay, not contractor or bill rates; posted rates may include agency margin and, in weekly packages, untaxed stipends; check your placements and rate cards.
- Detail: counts per cut-off for each reading, hours or days used, exchange rate.

RULES
- Shares use Rate-period postings only.
- Never call the employee equivalent a contract or bill rate.
- Never turn a count from one pay period into a share of another.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data.
- Put the window and the unit on every number (e.g. "hourly-rate postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Benchmark: show the salaries behind it; under 30 or Low confidence = indicative only.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Place], where do hourly or daily rates in contract postings (last 12 months) sit against Draup's employee base-pay equivalent, and where does [Our rate] fall? US figures are firmest. Base pay only.
```

### Follow-ups

- Re-run with our rate at [USD 72 an hour] and show the new shares.
- Repeat this for [Second place] and compare the employee equivalents in USD.
- Run "Is our posted pay range competitive?" for the permanent version of this role.
- Write the rate line for our contract job ad. Check your Draup licence before publishing Draup data externally.

### Tips

- Contract rates usually sit above the employee equivalent because contractors carry their own gaps between assignments and benefits; the multiple column shows by how much.
- US postings state pay most consistently; elsewhere read the answer as a range and lean on the employee benchmark.
- If very few postings state a rate, widen the place to the country before drawing conclusions.

## Relocation offer for an international hire

- **id:** `pay-international-move`
- **What you get:** Destination-market offer points for a candidate moving between countries, with the origin and destination experience-band medians, the USD gap and what the move means against the candidate's current base.
- **Use it when:** You're hiring someone who will move from one country to another (for example an internationally recruited nurse or an engineer transferring to a new hub) and need a destination base offer. Use "Remote and relocation pay zones" for a standing pay-zone policy or moves within one zone map, "Recommend an offer range for a req" for a local hire, "Offshoring savings on base pay" for whole-team cost cases, and "Source countries for international recruitment" to choose the countries first.
- **Best for:** Recruiter & Sourcer, Total Rewards & Compensation, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Registered Nurse); Origin (e.g. Manila); Destination (e.g. Toronto); Candidate experience (e.g. 5 years); Candidate's current base (optional) (e.g. PHP 420,000); Internal band at destination (optional) (e.g. CAD 82,000–102,000)

### Detailed prompt

```text
Act as my international mobility and offers advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Registered Nurse]
- Origin: [city or country moving from, e.g. Manila]
- Destination: [city or country of the new job, e.g. Toronto]
- Candidate experience: [years, e.g. 5]
- Candidate's current base (optional): [annual, origin currency, e.g. PHP 420,000]
- Internal band at destination (optional): [e.g. CAD 82,000–102,000]

STEPS
1. Resolve Role, Origin and Destination to Draup's exact names.
2. One lookup for Role in both places: median, 10th and 90th, confidence, salaries, exchange rate. City under 30 salaries or empty in step 3? Use its country, labelled.
3. One lookup for Role in both places with Candidate experience ±1 year: Draup's modelled median in each. At, below or within 1% of that place's 10th = floored: use the 10th. 5+ years yet below that place's all-experience median: keep it, flag the flat model, show that median.
4. Hiring difficulty for Role in Destination: score and band.
5. Destination offer points (editable defaults):
   - Floor = Destination experience reference, never below its 10th.
   - Target = Floor + 0% (Low, Moderate), 5% (High) or 10% (Very High).
   - Stretch = Floor × (estimated 75th ÷ median) for High or Very High, otherwise Floor + 5%; never below Target or above the 90th. Estimated 75th ≈ median + 0.53 × (90th − median).
6. Gap: Destination ÷ Origin experience reference, both in USD, as a multiple.
7. Current base, if given: its % of the Origin experience reference, then Target ÷ current base in USD. Below 1.0 = "pay cut in USD": suggest a one-off relocation package rather than a base above the Destination evidence.
8. Price the base to the Destination market only, never origin pay plus uplift.

OUTPUT
- Bottom line: 2 sentences: the destination offer and what it means for the candidate in USD.
- Recommended next step: one action, owner and date and the figure behind it.
- "Destination offer points" table: Point | Base (local) | USD | vs experience reference (%) | Note.
- "Origin vs destination" table: Measure | Origin (local, USD) | Destination (local, USD). Rows: all-experience median (10th–90th), experience reference, confidence and salaries.
- What it means: 3 bullets: the USD gap, the change vs current base, where the band sits.
- Gaps: no cost-of-living, tax, housing, visa, licensing or relocation-allowance data; check your mobility policy and registration rules (e.g. nursing).
- Detail: rates, formulas.

RULES
- Compare in USD unless both places share a currency (e.g. EUR).
- Never present estimated percentiles as Draup figures.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, CAD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Destination offer for a [Role] with [Candidate experience] moving from [Origin] to [Destination]: origin and destination experience medians, the USD gap, offer points priced to the destination market, and the change against [Candidate's current base]. Base pay only.
```

### Follow-ups

- Re-run with [Calgary] as the destination and compare the offer points in USD.
- Run "Remote and relocation pay zones" for [Role] so we have a standing policy for future moves.
- Draft a short, base-pay-only explanation of the offer for the candidate. Check your Draup licence before sharing Draup data outside the company.
- Show the same comparison for [8] years of experience.

### Tips

- Price to the destination market; anchoring on origin pay tends to create pay gaps with local peers that are hard to fix later.
- When the move is to a lower-cost country, a one-off relocation package is usually easier to justify than a base above the local market.
- For licensed professions, the time to register in the destination often matters more to the start date than the offer itself.

## Quote a placement fee from market pay

- **id:** `pay-placement-fee`
- **What you get:** Placement-fee estimates for up to 5 roles built from Draup's market base pay and your fee rate, with a low-to-high fee range, a confidence label per role and a check of the client's salary budget against market.
- **Use it when:** You're a staffing, search or RPO firm quoting fees on a new client brief, or checking whether a client's salary budget will support the fee you expect. Use "Recommend an offer range for a req" for offer points on the same reqs (up to 5), "Contract rates for a role" for contract and temp rates, and "Which of these roles pays more" for a plain pay comparison.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Accountant 8 years, Accounting Controller, Financial Analyst 8 years); Place (e.g. Dallas); Fee rate (e.g. 20% of first-year base); Client's base budget (optional) (e.g. Financial Analyst USD 105,000; Accounting Controller USD 135,000); Minimum fee (optional) (e.g. USD 15,000); Context (optional) (e.g. retained search for a mid-size manufacturer)

### Detailed prompt

```text
Act as my staffing-firm pricing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 5, with years if known, e.g. Accountant 8 years, Accounting Controller, Financial Analyst 8 years]
- Place: [one city or country, e.g. Dallas]
- Fee rate: [e.g. 20% of first-year base]
- Client's base budget (optional): [per role, e.g. "Financial Analyst USD 105,000"]
- Minimum fee (optional): [e.g. USD 15,000]
- Context (optional): [e.g. "retained search for a mid-size manufacturer"]

STEPS
1. Resolve every role and Place to Draup's exact names.
2. One lookup for all Roles in Place: median, 10th and 90th, confidence, salaries, exchange rate.
3. Roles with years: one lookup per experience band (years ±1) for Draup's modelled median. A role missing from that answer: use the all-experience median, labelled "no experience figure". Floored (at, below or within 1% of the 10th): use the 10th. 5+ years and below the all-experience median: keep it, say the model is flat there, and show the fee at the all-experience median beside it.
4. Base reference: the step-3 figure if years were given, otherwise the all-experience median.
5. Fees (editable defaults):
   - Expected = Fee rate × base reference, never below the Minimum fee.
   - Low–High without years: at the estimated 25th and 75th: median − 0.53 × (median − 10th) and median + 0.53 × (90th − median).
   - Low–High with years: base reference ± 10% (an experience figure has no range).
6. Confidence, first match wins: "indicative only" = under 30 salaries, Low confidence or a 10th equal to the 90th: quote no Draup fee, use the client's budget; "directional" = 30–99 salaries; "solid" = 100+.
7. Budget, if given: % of the base reference. Under 90% (editable default) = "below market": expect a longer search; show the fee at budget too. Above the 90th = "above market": confirm the level.
8. Rank by expected fee; indicative-only roles last.

OUTPUT
- Bottom line: 2 sentences: the total expected fee and the one budget or data issue to raise with the client.
- Recommended next step: one action, owner and date (e.g. "account lead sends the fee schedule by Thursday"), and the figure behind it.
- "Fee estimates" table: Role | Base reference (local) | Expected fee | Low–High fee | Confidence. Then a total.
- "Budget check" table (if given): Role | Client budget | vs market (%) | Fee at budget.
- Client talking points: 3 bullets, base pay only.
- Gaps: fee bases that include bonus or first-year total pay will be higher; no fill-time, guarantee or fee-benchmark data; check your recent placements.
- Detail: medians and 10th–90th, experience figures, USD equivalents, formulas.

RULES
- Never present estimated percentiles as Draup figures.
- One place per answer; round fees to the nearest 100 (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so, list it last, never rank on it.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Placement-fee estimates for up to 5 [Roles] (with years where known) in [Place] at [Fee rate] of base: Draup's market base, expected and low-to-high fee, confidence per role, and a check of [Client's base budget]. Base pay only.
```

### Follow-ups

- Re-run the fees at [22%] and show the change in the total.
- Repeat the fee schedule for [Phoenix] and compare the totals in USD.
- Draft a one-paragraph note to the client explaining the budget gap, base pay only. Check your Draup licence before sharing Draup data outside the company.
- Run "Recommend an offer range for a req" for these roles so the client sees offer points too.

### Tips

- Quote the fee on the base reference and show the low-to-high range; clients often accept a range more readily than a single number.
- Raise a below-market budget at intake; it is easier to adjust before the search starts than after the first declines.
- Agree with the client whether the fee base is base pay or first-year total pay; Draup's figures are base pay only.

## Market pay movement since our last review

- **id:** `pay-market-movement`
- **What you get:** How far Draup's current market medians sit from the figures you used last cycle, per role and place, with a verdict on each, the midpoint each range needs to hold its position, and a clear warning where the comparison isn't like for like.
- **Use it when:** The annual range refresh starts and you need to know how far the market moved since last year's benchmarks. Use "Audit our pay ranges against market" to test today's ranges without a baseline, "Structure increase by country" to turn positions into a per-country increase, and "Draft pay ranges for a job family" to rebuild ranges from scratch.
- **Best for:** Total Rewards & Compensation, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Baseline (e.g. Data Analyst | United Kingdom | GBP 41,000 | Draup, Nov last year; Supply Chain Analyst | India | INR 1,120,000 | salary survey, Oct last year); Range midpoints (optional) (e.g. Data Analyst UK GBP 43,000; Supply Chain Analyst India INR 1,150,000); Movement threshold (optional) (e.g. ±3% (default)); Context (optional) (e.g. next year's ranges, Contoso Retail analytics and supply-chain teams)

### Detailed prompt

```text
Act as my reward analyst running the annual range refresh. Use Draup for Talent for every fact.

INPUTS (edit these)
- Baseline: [up to 8 rows: role | place | last cycle's market median | source and date, e.g. "Data Analyst | United Kingdom | GBP 41,000 | Draup, Nov last year"; works best with last cycle's Draup figures: a survey baseline gives a gap, not movement]
- Range midpoints (optional): [per row, e.g. "Data Analyst UK GBP 43,000"]
- Movement threshold (optional): [default ±3%]
- Context (optional): [e.g. "next year's ranges, Contoso Retail analytics team"]

STEPS
1. Resolve every role and place to Draup's exact names. Keep each row's level (city or country).
2. Per place, one lookup for all its roles: median, 10th and 90th, confidence, salaries, exchange rate and refresh month.
3. Currency: a baseline not in Draup's local currency = "currency mismatch": no movement; ask me for the local figure.
4. Movement = (Draup median ÷ baseline − 1) × 100.
5. Verdict per row, first match wins:
   - "Data thin": under 30 salaries, Low confidence or a 10th equal to the 90th: movement shown in Detail only.
   - "Not like for like": baseline from another source than Draup, role name or place level: movement shown, no verdict (it mixes method and market).
   - "Check": beyond ±25% (editable default): likely a data or method change; confirm first.
   - "Moved up": at or above +threshold. "Moved down": at or below −threshold. Otherwise "Flat".
6. Midpoints, if given: last cycle's position = midpoint ÷ baseline × 100. Midpoint to hold that position = Draup median × position ÷ 100. Change needed = new ÷ current midpoint − 1. Only for Moved up, Moved down and Flat rows.
7. Per country: median movement across its Moved up, Moved down and Flat rows, with the count; under 3 rows: no country figure.

OUTPUT
- Bottom line: 2 sentences: how far the market moved overall and where ranges need to move first.
- Recommended next step: one action, owner and date (e.g. "reward lead adds the two Moved-up UK midpoints to the January update"), and the movement behind it.
- "Market movement" table: Role, place | Last cycle (local) | Now (local, refresh month) | Movement (%) | Verdict. Moved up first, then Moved down, Flat, Check, Not like for like, Data thin.
- "Midpoint to hold position" table (if midpoints given): Role, place | Midpoint now | Position last cycle (%) | Midpoint to hold | Change (%).
- Country lines: median movement and row count.
- Gaps: Draup holds today's figures, not past ones, so movement mixes real market change with Draup's data refresh and method; no merit or increase-budget data; check your survey vendors.
- Detail: 10th–90th, salaries, confidence, USD equivalents, Data thin rows.

RULES
- Never call movement "inflation" or a merit budget.
- Never compute movement across currencies, or between a city and a country figure.
- A gap under 1 point between two rows is not a difference.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence, a 10th equal to the 90th, or one median repeated across places = placeholder: say so, list it last, never rank on it.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare my last-cycle market medians [Baseline] with Draup's current medians: movement % per role and place, a verdict, the midpoint that keeps each range's position, and where the comparison isn't like for like. Base pay only.
```

### Follow-ups

- Add these rows from last cycle and run them the same way: [role | place | median | source and date].
- Run "Audit our pay ranges against market" with our full range table for the rows that moved up.
- Run "Structure increase by country" for [United Kingdom, India] using these positions.
- Turn this into a one-page note for the pay committee, Moved-up rows first, with the like-for-like caveat stated once.

### Tips

- Keep the Draup figures you pull this year with their refresh month; next year's comparison is only like for like if you do.
- A survey baseline and a Draup figure often differ by method alone; treat the first year's comparison as a calibration, not a trend.
- Look at the country median movement before single rows; one odd role rarely justifies moving a whole structure.

## Will this offer compress our team?

- **id:** `pay-offer-compression`
- **What you get:** For one new-hire offer, which current employees in the same role and place would earn less than the newcomer despite equal or more experience, where each stands against Draup's experience-band median, and what each fix would cost.
- **Use it when:** You're about to make an offer that looks high next to the existing team, or a manager worries a new hire will out-earn longer-serving staff. Use "Recommend an offer range for a req" to set the offer first, "Check staff pay against market" to review a whole team without an offer in play, and "Counter a competing offer" when a rival offer is driving the number.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** New-hire offer (e.g. Data Analyst | Atlanta | 3 years | USD 88,000); Team (e.g. T1, 7, USD 84,000; T2, 4, USD 86,500; T3, 2, USD 74,000; T4, 9, USD 96,000); Squeeze margin (optional) (e.g. 3% (default)); Context (optional) (e.g. two analysts left this year; budget for fixes is tight)

### Detailed prompt

```text
Act as my reward analyst checking internal equity before an offer goes out. Use Draup for Talent for every fact.

INPUTS (edit these)
- New-hire offer: [role | place | years | base, e.g. "Data Analyst | Atlanta | 3 years | USD 88,000"]
- Team: [up to 10 people in the same role and place: code, years, base; codes only, e.g. "T1, 7, USD 84,000; T2, 4, USD 86,500"]
- Squeeze margin (optional): [default 3%]
- Context (optional): [e.g. "budget for fixes is tight"]

STEPS
1. Resolve the role and place to Draup's exact names.
2. Benchmark for the role and place: median, 10th and 90th, confidence, salaries, exchange rate.
3. Experience medians: one lookup per band in use (editable defaults 0–2, 3–5, 6–9, 10+ years; at most 4). City empty or unchanged from its all-experience median: use the country, labelled "national". At, below or within 1% of the 10th = floored. 5+ years and below the all-experience median = flat: say so; show that median beside it.
4. Offer position = offer ÷ the hire's band median × 100.
5. For each person: vs offer = base ÷ offer × 100; vs market = base ÷ their band median × 100.
6. Flag each person, first match wins:
   - "Data thin": benchmark under 30 salaries, Low confidence or a 10th equal to the 90th: positions shown, no costs.
   - "Inverted": same or more years than the new hire and base below the offer.
   - "Squeezed": same or more years, base within the Squeeze margin above the offer.
   - "Below market": under 90% of their band median (editable default).
   - Otherwise "Clear" (fewer years and below the offer is expected).
7. Options, each with people touched and annual cost (local):
   - A. Offer at the lowest Inverted base; as % of the hire's band median, under 95% = "below market for the hire".
   - B. Raise Inverted people to the offer.
   - C. Raise Inverted and Squeezed people to offer plus margin, or their band median if higher.

OUTPUT
- Bottom line: 2 sentences: how many people the offer would invert or squeeze, and the cheapest fair option.
- Recommended next step: one action, owner and date (e.g. "HRBP takes option B to the hiring manager"), and the figure behind it.
- "Team against the offer" table: Code | Years | vs offer (%) | vs market (%) | Flag. Inverted first, then Squeezed, Below market, Clear.
- "Options" table: Option | Offer | People raised | Annual cost.
- Gaps: Draup medians describe the market, not performance, level or scope; this is not a pay-equity analysis; check job levels.
- Detail: band medians, benchmark, salaries, USD equivalents.

RULES
- Use codes only; never ask for or repeat names, gender or other personal traits.
- Never compare a person with the all-experience range.
- Costs are annual base only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Check a [New-hire offer] (role | place | years | base) against my team [Team] (code, years, base): who would earn less with equal or more experience, each person against Draup's experience-band median, and the cost of each fix. Base pay only.
```

### Follow-ups

- Re-run with the offer at [USD 85,000] and show which flags change.
- Run "Check staff pay against market" for the whole team, including people outside this role.
- Draft three manager talking points for option [B], base pay only, codes only.
- Add these people and run the same check: [code, years, base].

### Tips

- Inversions found before the offer is made are far cheaper to fix than ones staff discover later.
- Experience is only a proxy for level; confirm each flagged person's job level before costing a raise.
- If option A lands below market for the hire, the team is probably below market too; that is a range problem, not an offer problem.

## Structure increase by country

- **id:** `pay-structure-increase`
- **What you get:** An indicative salary-structure increase for each of 2–4 countries, built from Draup's latest country inflation figure and where your midpoints sit against Draup's market medians, with the method shown so reward can adjust it.
- **Use it when:** You're budgeting next year's structure movement across several countries and need a consistent, explainable starting point. Use "Market pay movement since our last review" when you have last year's market figures, "Audit our pay ranges against market" to test individual ranges, and "Country risk screen" for the wider country picture.
- **Best for:** Total Rewards & Compensation, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Countries (e.g. United Kingdom, India); Roles and midpoints (e.g. Data Analyst: UK GBP 43,000, India INR 1,250,000; Supply Chain Analyst: UK GBP 38,000, India INR 1,100,000); Target position (optional) (e.g. 100% of Draup's median (default)); Context (optional) (e.g. Contoso Retail budget round; finance wants one figure per country by mid-January)

### Detailed prompt

```text
Act as my global reward analyst preparing the structure-increase budget. Use Draup for Talent for every fact.

INPUTS (edit these)
- Countries: [2–4 per run, in full, e.g. United Kingdom, India; for more, run in batches of 4 and ask me to merge the tables]
- Roles and midpoints: [up to 4 roles, your current midpoint in each country, e.g. "Data Analyst: UK GBP 43,000, India INR 1,250,000"]
- Target position (optional): [default 100% of Draup's median]
- Context (optional): [e.g. "finance wants one figure per country by mid-January"]

STEPS
1. Resolve countries and roles to Draup's exact names.
2. Per country, one pay lookup for all roles at country level: median, 10th and 90th, confidence, salaries, exchange rate, refresh month.
3. Per country, one location lookup: the latest inflation figure (consumer prices, % year on year), its month, and the figure about four months earlier. Label it a country figure.
4. Position per role and country = midpoint ÷ Draup median × 100. Data thin (under 30 salaries, Low confidence or a 10th equal to the 90th): shown, left out of step 5.
5. Country position = the median of its usable role positions; under 2 usable roles: "unknown".
6. Indicative increase per country (editable defaults; method, not a Draup figure):
   - Start from the latest inflation figure, rounded to the nearest 0.5.
   - Position under 95% of target: add half the gap to the target, at most 3 points.
   - Position over 105% of target: subtract 1 point, never below 0.
   - Position unknown or no midpoints: inflation only, labelled "no market adjustment".
   - Inflation missing: "unknown"; never fill it in.
7. Trend flag: latest inflation 0.5+ points above the earlier figure = "rising: revisit mid-year"; 0.5+ below = "easing". Latest inflation 10% or more (editable default) = "high inflation: consider a mid-year review" whatever the trend, and compare positions in local currency only.

OUTPUT
- Bottom line: 2 sentences: the indicative increase per country and the country that needs the most attention.
- Recommended next step: one action, owner and date, and the figure behind it.
- "Structure increase by country" table: Country | Inflation (% YoY, month) | Position vs market (%) | Indicative increase (%) | Flag.
- "Role positions" table: Role | one column per country (position %, Data thin marked).
- How it was built: 3 bullets: the inflation base, the market adjustment, the trend flags.
- Gaps: no salary-increase survey, merit-budget, minimum-wage or collective-agreement data in Draup; inflation is a country figure, not a city or sector one; check vendor surveys first.
- Detail: medians with 10th–90th, salaries, confidence, USD equivalents, exchange rates.

RULES
- Every inflation figure is a country figure; never apply it to one city.
- Never call the indicative increase a market movement or a Draup recommendation.
- Positions compare figures in the same currency only.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure where Draup gives them; under 30 = indicative only, never the basis for advice. Low confidence or a 10th equal to the 90th = placeholder: say so.
- Label every location figure city or country. Governance, inflation and tax are country figures.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Countries], suggest an indicative structure increase per country from Draup's latest inflation figure and my [Roles and midpoints] against Draup's medians, with the method shown. Country figures only. Base pay only.
```

### Follow-ups

- Re-run with a target position of [105%] for [Data Analyst] and show the change per country.
- Run "Market pay movement since our last review" for these roles so I can set movement beside inflation.
- Add [Mexico] with our midpoints there and run it the same way.
- Turn this into a one-page note for finance with the method stated in two lines.

### Tips

- Agree the method with finance before showing numbers; a shared rule settles more debates than any single figure.
- Structure increases and merit budgets usually differ; keep them in separate lines of the budget.
- Where inflation is rising, a mid-year checkpoint is often cheaper than over-budgeting now.

## Benefits norms across countries for a role

- **id:** `pay-benefits-by-country`
- **What you get:** The benefits employers name most in job postings for one role in 2–4 countries side by side, banded as norm, common or niche within each country, sorted into global and local norms, with your own gaps per country.
- **Use it when:** You're harmonising benefits across countries, entering a new country, or checking whether a global benefits standard fits local markets. Use "Benefits rivals advertise for a role" for named competitors in one place, "Benefits offered to juniors" for entry-level offers, and "Structure increase by country" for the pay side of a multi-country review.
- **Best for:** Total Rewards & Compensation, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Supply Chain Analyst); Countries (e.g. United Kingdom, India, Mexico); Our benefits by country (optional) (e.g. UK: pension, private health, 25 days leave; India: health insurance, gratuity, flexible hours); Statutory items (optional) (e.g. UK: pension auto-enrolment; India: gratuity, provident fund)

### Detailed prompt

```text
Act as my global benefits analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Supply Chain Analyst]
- Countries: [2–4, in full, e.g. United Kingdom, India, Mexico]
- Our benefits by country (optional): [e.g. "UK: pension, private health, 25 days leave; India: health insurance, flexible hours"]
- Statutory items (optional): [the items you know are required by law in each country]

STEPS
1. Resolve the role and countries to Draup's exact names.
2. Per country, the benefits named in the role's postings (last 12 months), ranked by postings mentioning each.
3. Clean each list: names only (descriptions are generic); merge near-duplicates; drop junk. Flag products from another country's system (for example US-style health savings or flexible spending accounts outside the US) as "likely mis-tagged" and leave them out of rankings.
4. Band each benefit within its own country against that country's most-named benefit (editable defaults): 50%+ "norm", 20–49% "common", under 20% "niche". Most-named benefit in under 20 postings: that country is directional.
5. Take the top 10 of each country and combine them. Pattern per benefit, first match wins:
   - "Global norm": norm in every country.
   - "Local norm": norm in at least one country, not all.
   - "Widely common": common or better everywhere.
   - "Niche": the rest.
6. Our benefits, if given, per country: Have, Don't have or Unclear (not listed; add "confirm"). Gap = a Global or Local norm in that country that we Don't have. Items in Statutory items: tag "statutory (your list)", never a gap. Without that list, add once: "Leave, retirement and health items can be statutory in some countries: check locally."
7. Sort: gaps, Global norms, Local norms, then Widely common.

OUTPUT
- Bottom line: 2 sentences: what is standard everywhere, and the biggest local difference or gap.
- Recommended next step: one action, owner and date (e.g. "benefits lead confirms the India gaps with local HR by month end"), and the evidence behind it.
- "Benefits by country" table: Benefit | one column per country (rank, band). Up to 10 rows, in step 7 order; Gap and statutory tags in the cell.
- Harmonisation calls: up to 4 bullets: what to standardise globally, what to keep local, what to confirm.
- Gaps: counts are postings mentioning a benefit, not employers offering it; no values, eligibility, statutory status or uptake; check local benefits advisers. Base pay only: not bonus, equity or total compensation.
- Detail: each country's cleaned top 10 with posting counts, mis-tagged and dropped items.

RULES
- Compare countries by rank and band only; never by raw counts or percentages of postings (posting volumes differ by country).
- First pass: 1 role, 4 countries; offer more.
- Never present a benefit as statutory unless it is in my Statutory items.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings mentioning it, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Postings: last 12 months unless I give dates; leave out job boards and aggregators. Benefit lists are raw text: merge variants and drop junk before ranking the top 10.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Countries], which benefits do job postings (last 12 months) name most in each country, which are global versus local norms, and where do [Our benefits by country] fall short? Ranks, not raw counts.
```

### Follow-ups

- Add [Poland] and re-run the comparison.
- Run "Benefits rivals advertise for a role" in [United Kingdom] for [Tesco, Sainsbury's] to see what named rivals lead with.
- Re-run for [Data Analyst] so I can see whether the pattern holds across the family.
- Draft a one-page benefits harmonisation proposal from this. Check your Draup licence before sharing Draup data outside the company.

### Tips

- A benefit that is a norm everywhere is usually a hygiene factor; harmonise it first and stop debating it.
- Local norms are often driven by law or tax treatment; ask local HR before you remove one to simplify the global plan.
- If one country's list is thin, try a closely related role there before drawing conclusions.

## Contract rates across several cities

- **id:** `pay-contract-rate-map`
- **What you get:** For one role you place on contract, a map of up to 4 cities showing where posted hourly and weekly rates run richest or leanest against local staff base pay, so you know where to send available contractors and what to quote.
- **Use it when:** You redeploy contractors or travel staff coming off assignment, or price the same role for clients in several cities. Use "Contract rates for a role" for one city in depth (several cut-offs and your own rate), "Contract rate card for a bid" for many roles in one city, and "One role's pay across cities" for employee salaries only.
- **Best for:** Recruiter & Sourcer, Staffing & RPO Firms, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Registered Nurse); Places (e.g. Phoenix, Dallas, Charlotte, Seattle); Hours (e.g. 1,872 a year for 36-hour nursing weeks; weekly view uses 52 weeks); Our rates (optional) (e.g. Phoenix USD 2,100 a week; Dallas USD 58 an hour); Context (optional) (e.g. 12 travel nurses coming off assignment in January)

### Detailed prompt

```text
Act as my contingent-workforce pricing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role you place on contract, e.g. Registered Nurse]
- Places: [up to 4 metros in one country, e.g. Phoenix, Dallas, Charlotte, Seattle]
- Hours: [paid hours a year, e.g. 2,080; 1,872 for 36-hour nursing weeks]
- Our rates (optional): [e.g. "Phoenix USD 2,100 a week"]
- Context (optional): [e.g. "12 travel nurses come off assignment in January"]

STEPS (first pass: 4 places, about 3 lookups each; then offer more)
1. Resolve Role and places to Draup's exact names. One country per map.
2. One lookup for all places: employee benchmark for Role (median annual base, 10th–90th, confidence, exchange rate). Employee equivalents: hourly = median ÷ Hours; weekly = median ÷ 52. Label them "employee base per hour / per week", never "contract rate".
3. Per place: pay-stating postings for Role by pay period (last 12 months); for nursing, the weekly view also counts postings titled "travel nurse" or "travel RN", often untagged to the role. Use the hourly and weekly (travel and fixed-term packages) views.
4. Per place and view: postings whose rate starts at or above 1× the employee equivalent (whole currency units). Share = that count ÷ the view's postings.
5. Outside the US, run step 4 twice: the cut-off as typed and converted to USD at Draup's rate. Readings over 10 points apart: show both as a range, call the place directional and leave it out of the verdict.
6. Map average per view = mean share across places with 30+ postings. Verdict per place and view, first match wins (editable defaults): Not shown = under 10 postings; Thin = 10–29; Rich = 10+ points above the map average; Lean = 10+ points below; In line = the rest.
7. Our rates (if given): each as a multiple of its employee equivalent; do most postings in that view start above it?
8. Offer a 1.5× cut-off for Rich places as a second pass.

OUTPUT
- Bottom line: 2 sentences: where contract rates run richest and leanest against local staff pay, naming the view.
- Recommended next step: one action, owner and date and the share behind it.
- "Rate map": Place | Employee base per hour; per week | Hourly postings (share at or above 1×) | Weekly postings (share at or above 1×) | Verdict (hourly / weekly). Rich first.
- "Where to point the desk": 2–3 bullets: where to send available contractors, where to hold your rate (Our rates, if given, as a multiple), where data is thin.
- Gaps: posted rates may include agency margin and, in weekly packages, untaxed stipends; Draup has no bill rates or contractor pay records.
- Detail: medians, 10th–90th, confidence, counts, hours, exchange rate.

RULES
- Hourly and weekly are different markets (local per-diem and staff contracts vs travel packages): never compare one view's share with the other's, and never turn a count from one pay period into a share of another.
- Never call the employee equivalent, or the gap above it, a bill rate or a margin.
- This benchmark has no salary count: before quoting on it, check it with "Pay range for one role and city".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Identical medians across places, a 10th equal to the 90th, or Low confidence mark a placeholder: say so and never rank on it.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] across [Places] (up to 4 cities in one country), where do posted hourly and weekly contract rates (last 12 months) most often start above local staff base pay? Rich, In line, Lean or Thin per city.
```

### Follow-ups

- Run the 1.5× cut-off for the two Rich cities so I can see how far the top of the market runs.
- Check the benchmark behind our biggest city with salary counts and confidence before we quote.
- Which employers post the most weekly-rate jobs for this role in the richest city? Flag staffing and travel firms.
- Run the same map for Licensed Practical Nurse in the same cities.
- Turn the rate map into a one-paragraph note for our recruiters. Check your Draup licence before publishing Draup data externally.

### Tips

- Hourly and weekly postings often describe different work (local per-diem shifts vs travel packages), so read each column on its own.
- Set Hours to your real paid hours; 36-hour nursing weeks raise the hourly equivalent by about a tenth against a 40-hour default.
- A city where weekly packages run rich but hourly rates run lean often signals a travel market with lower local staff pay; quote by view, not one city-wide number.
- Keep a map to one country; cross-border rates are clearer as two maps compared in USD.

## Pay quote sheet for my hubs

- **id:** `pay-hub-quote-sheet`
- **What you get:** One sheet of Draup base pay for up to 5 roles in up to 3 hub cities, at the experience level you hire, in local and one reporting currency, with every thin or placeholder figure flagged before a recruiter quotes it.
- **Use it when:** You recruit the same roles in several cities and candidates or hiring managers ask what each hub pays, or you are refreshing the quick-reference pay figures your recruiters use on calls. Use "One role's pay across cities" for one role across up to 8 places with a geo index, "Recommend an offer range for a req" to build floor, target and stretch for a live req, and "Draft pay ranges for a job family" when total rewards needs min–mid–max ranges.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Total Rewards & Compensation
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Data Engineer, Data Scientist, Machine Learning Engineer, Backend Engineer, Site Reliability Engineer); Hubs (e.g. London, Berlin, Lisbon); Level to quote (optional) (e.g. 6–10 years); Reporting currency (optional) (e.g. EUR); Context (optional) (e.g. candidates keep asking how Berlin pay compares with London)

### Detailed prompt

```text
Act as my recruiting pay analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 5, e.g. Data Engineer, Data Scientist, Machine Learning Engineer, Backend Engineer, Site Reliability Engineer]
- Hubs: [up to 3 cities, e.g. London, Berlin, Lisbon — skip if you ran the start-here prompt]
- Level to quote (optional): [years of experience, e.g. 6–10; default: all experience]
- Reporting currency (optional): [e.g. EUR; default: local currency plus USD]
- Context (optional): [e.g. "candidates keep asking how Berlin pay compares with London"]

STEPS
1. Resolve roles and hubs (see standard rules). A common title may not be a Draup role (e.g. Software Engineer → Backend Engineer): use the nearest role and say so. First pass: 5 roles × 3 hubs.
2. Per hub, one lookup for all roles: median, 10th and 90th percentiles, confidence, salaries, refresh month, exchange rate.
3. With a Level, per hub one more lookup for all roles in that band: Draup's modelled median.
4. Missing from the first lookup: pull that role for the hub's country once, labelled "country". Missing only from the Level lookup: write "no level figure" and quote the all-experience median.
5. Flag each cell, first match wins (editable defaults): "Placeholder" = Low confidence, a 10th equal to the median or the 90th, or one median repeated across roles; "Thin" = under 30 salaries; "Level suspect" = a Level starting at 5+ years with a median below the all-experience median (model flat: show both); "Floored" = a Level median within 1% of the 10th; else "OK".
6. USD = local ÷ Draup's exchange rate. Reporting currency = USD × Draup's rate for it (GBP to EUR goes through USD).
7. Hub gap per role: each hub's figure, in one currency, as a % of the dearest hub's; OK cells only, all on one basis (Level medians only if every hub has one, else all-experience).

OUTPUT
- Bottom line: 2 sentences: the dearest-to-cheapest hub spread, and the figure most likely to be misquoted.
- Recommended next step: one action (who updates which quote, by when) and the figure behind it.
- "Quote sheet": Role | Hub 1 | Hub 2 | Hub 3 | Flags. Each cell: Level median if given, else all-experience median; local currency, reporting currency in brackets.
- "Ranges": Role | Hub | 10th–90th percentile (local) | Salaries | Confidence. Flagged cells first.
- How to quote: 3 bullets: "base pay only"; a range, not a point; never a Placeholder or Thin cell as "the market".
- Gaps: no bonus, equity, pension or allowances; years are not your levels; no employer pay; check your recent offers and acceptances.
- Detail: exchange rates, refresh months, country cells, hub gaps.

RULES
- Placeholder and Thin cells keep their flag and stay out of the Bottom line and hub gaps.
- Compare hubs in one currency; never add or average local amounts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and city to Draup's exact name before pulling data, and say which name was used.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Show the salaries behind each figure; under 30 = indicative only, never the basis for advice.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
```

### Quick version

```text
Draup median base pay for [Roles] in [Hubs] at [Level to quote] years, local and [Reporting currency], with the 10th–90th range, salaries and confidence, flagging thin or placeholder figures. Base pay only.
```

### Follow-ups

- Add Draup's hiring-difficulty score for each role in each hub so I can see where pay pressure is highest.
- Re-run the sheet at 2–4 years of experience for our graduate and junior hires.
- Turn the OK cells into a one-page quote card for my recruiters. Check your Draup licence before publishing Draup data externally.
- For the Thin and Placeholder cells, show the country-level figure instead and label it.

### Tips

- Quote the all-experience median only when you don't know the candidate's experience; the level figure is usually closer to what they expect.
- Smaller hubs often have thin pay data for niche roles; the country figure is a safer reference there.
- Re-run the sheet each quarter: Draup shows a refresh month for every figure, so you can see when it last moved.
- Base pay only: not bonus, equity or total compensation.

## Country pay index for a global structure

- **id:** `pay-country-index`
- **What you get:** A pay index for up to 12 countries against your reference country, built separately for store and head-office benchmark roles, with a suggested multiplier per country, a flag where one multiplier cannot fit both groups, and a raise, lower or hold call against your current multipliers.
- **Use it when:** You run one global grade structure with country multipliers and need to reset them in the annual range cycle, or you're adding a country. Use "Remote and relocation pay zones" for city zones and individual moves, "Structure increase by country" for how far each country's structure should move this year, and "Pay zones across our store network" for zones inside one country.
- **Best for:** Total Rewards & Compensation, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Reference country (e.g. United Kingdom); Countries (e.g. United States of America, Germany, Spain, Poland, Mexico, India, Japan); Store roles (e.g. Store Manager, Cashier); Office roles (e.g. Supply Chain Analyst, Category Manager); Current country multipliers (optional) (e.g. Germany 1.20, Poland 0.45; reference 1.00); Statutory floors (optional) (e.g. Spain: EUR 16,576 a year); Context (optional) (e.g. Contoso Retail, ranges refresh in January)

### Detailed prompt

```text
Act as my global reward analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Reference country: [the country your structure is anchored to, e.g. United Kingdom]
- Countries: [up to 12, in full, e.g. United States of America, Germany, Spain, Poland, India]
- Store roles: [1–2 frontline benchmark roles, e.g. Store Manager, Cashier]
- Office roles: [1–2 head-office or support benchmark roles, e.g. Supply Chain Analyst, Category Manager]
- Current country multipliers (optional): [e.g. "Germany 1.20, Poland 0.45; reference 1.00"]
- Statutory floors (optional): [annual full-time minimum per country, local currency, from payroll, e.g. "Spain: EUR 16,576 a year"]
- Context (optional): [e.g. "Contoso Retail, ranges refresh in January"]

STEPS
1. Resolve every role and country to Draup's exact names. A title Draup lacks gets the nearest role, said so.
2. Per role, one lookup across the reference country and all Countries: median, 10th and 90th percentiles, confidence, currency and exchange rate.
3. Per row, first match wins: missing = "Not in Draup"; Low confidence, 10th equal to the 90th, or a 10th under 40% of the median (editable default) = "placeholder"; store row with a median below that country's Statutory floor, if given = "below floor", kept out of the store index; otherwise usable.
4. Index per role and country = country median in USD ÷ reference median in USD × 100, usable rows only.
5. Store index and Office index per country = the median of that family's usable role indices; one usable role = "one role"; none = "unknown". Two roles more than 25% apart = "role-specific".
6. Split check: higher family index ÷ lower − 1 over 25% (editable default) = "split structure": one multiplier won't fit both.
7. Draup multiplier per country and family = index ÷ 100, rounded to 0.05.
8. With current multipliers, verdict per country and family, first match wins: unknown = "No data"; "one role" = "Directional"; unrounded Draup figure 10%+ above current (editable default) = "Raise"; 10%+ below = "Lower"; otherwise "Hold". Before showing a Raise or Lower (or, with no current multipliers, a Draup multiplier), pull that country's salary counts for all its roles in one lookup (the many-country figures carry none; at most 6 countries, the rest marked "unchecked"): a family resting on a role under 30 salaries becomes "Directional".

OUTPUT
- Bottom line: 2 sentences: how many countries can share one store and office multiplier, and the country furthest from market.
- Recommended next step: one action, owner and date, and the index behind it.
- "Country pay index" table: Country | Store index | Office index | Draup multiplier (store / office) | Flag. Highest office index first.
- "Against current multipliers" table (if given): Country | Current | Draup (store / office) | Gap (%) | Verdict. Raise and Lower first.
- Gaps: indices move with exchange rates, so part of any change is currency; Draup has no bonus, allowance, 13th-month or collective-agreement data; check local surveys first.
- Detail: per role and country, local median, USD, 10th–90th, confidence, exchange rate.

RULES
- Compare countries only in USD; never mix local figures.
- Indices within 5% of each other (of the higher one) are not a difference.
- Placeholder rows stay in Detail and never enter an index.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used.
- Put the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and country I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Label every figure as a country figure.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Index base pay for [Store roles] and [Office roles] in [Countries] against [Reference country], store and office roles separately; suggest a multiplier per country, flag where one can't fit both, and compare with [Current country multipliers].
```

### Follow-ups

- Re-run with [United States of America] as the reference country and show which verdicts change.
- For the split-structure countries, show each role's 10th–90th range in local currency so I can set separate store and office multipliers.
- Add [Merchandiser] to the store roles and show whether any country's store index moves by 5 points or more.
- Run "Structure increase by country" for the four countries marked Raise.
- Turn this into a one-page note for the range committee with the method in two lines.

### Tips

- Pick benchmark roles you employ in every country; an index built from different roles in different countries is hard to defend.
- Frontline and head-office pay often sit at different levels in lower-cost countries, so a single country multiplier tends to over-pay one group.
- Indices are in USD at Draup's exchange rate; when a currency moves sharply, re-run before the committee rather than relying on last quarter's figures.
- Base pay only: not bonus, equity or total compensation.

## Pay zones across our store network

- **id:** `pay-national-zones`
- **What you get:** A draft geographic pay-zone map for a national store network: each metro's median base pay for your main store roles as a percentage of the national median, a zone per metro, role-specific and placeholder metros flagged, and moves against your current zones.
- **Use it when:** You set store or branch pay by zone (for example a London or big-city premium) and are refreshing the zone map in the annual cycle or opening stores in new metros. Use "City pay versus national pay" for many roles in one city, "Remote and relocation pay zones" for office roles and individual relocations, and "Hourly equivalents for frontline roles" to turn the zone medians into hourly rates.
- **Best for:** Total Rewards & Compensation, HR Business Partner, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Country (e.g. United Kingdom); Store roles (e.g. Cashier, Store Manager, Merchandiser); Our store metros (optional) (e.g. Greater London, Greater Manchester, Kent, Bristol, Glasgow); Zone cut-offs (optional) (e.g. A 110+, B 100–109, C 90–99, D under 90); Current zones (optional) (e.g. London A, Manchester B, Kent C); Context (optional) (e.g. Contoso Retail, new zone map from April)

### Detailed prompt

```text
Act as my reward analyst setting geographic pay zones for a national store network. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [in full, e.g. United Kingdom]
- Store roles: [1–3 roles covering most store headcount, e.g. Cashier, Store Manager, Merchandiser]
- Our store metros (optional): [up to 10, e.g. Greater London, Greater Manchester, Kent, Bristol, Glasgow; default: Draup's top metros for the first role]
- Zone cut-offs (optional): [metro median as % of national; default A 110+, B 100–109, C 90–99, D under 90]
- Current zones (optional): [e.g. "London A, Manchester B, Kent C"]
- Context (optional): [e.g. "Contoso Retail, new zone map from April"]

STEPS
1. Resolve the country, roles and metros to Draup's exact names. Store titles may not be Draup roles ("Retail Associate" to Shop Assistant): use the nearest role and say so.
2. Per role, one lookup of Draup's top 15 metros in the country: median base pay and modelled talent size. "Rest of" areas are regional remainders.
3. Per role, one lookup for the national figure plus Our store metros (or the top 10 from step 2): median, 10th and 90th, confidence.
4. Per role and metro, first match wins: missing = "national rate"; Low confidence or a 10th equal to the 90th = "placeholder"; metros sharing the same median (to the unit, even when their 10th and 90th differ) = "repeated figure: placeholder"; talent size under 500 (editable default) = "small pool: indicative". Placeholders never set a zone. If the national figure is Low confidence or repeated by a metro, flag that role's indices.
5. Index per role and metro = metro median ÷ national median × 100.
6. Basket index = median of the metro's usable role indices; none = "unknown". Role indices more than 10 points apart (editable default) = "role-specific".
7. Zone each metro by basket index; unknown metros stay on the national rate.
8. If Current zones are given: "Move up" or "Move down" only when the basket index is 3+ points past the cut-off, else "Same (borderline)" or "Same".

OUTPUT
- Bottom line: 2 sentences: how many zones the network needs and the metro whose zone most needs to change.
- Recommended next step: one action, owner and date, and the index behind it.
- "Draft pay zones" table: Metro | Basket index | Zone | Change (if given) | Flag. Highest index first; up to 12 rows.
- "Index by role" table: Metro | one column per role. Up to 10 rows.
- Gaps: Draup has no store-level pay, shift premiums, minimum or living wage or collective-agreement scales; metro medians can mix full-time and part-time pay; check payroll and local agreements first.
- Detail: per role and metro, median, 10th–90th, confidence; national figure; talent size (modelled estimate).

RULES
- Indices compare a metro with its own national median only.
- A gap under 3 index points between two metros is not a difference.
- Talent size is context only: never rank or zone on it.
- First pass: 3 roles, 12 metros; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit on every number (e.g. "annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and metro I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Label every figure city or country. If a city has no city-level data, use the country and say so.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Store roles] in [Country], index each metro's median base pay to the national median, group metros into pay zones using [Zone cut-offs], flag placeholders and compare with [Current zones].
```

### Follow-ups

- Re-run with cut-offs of [115 / 105 / 95] and show which metros change zone.
- Add [Leeds] and [Cardiff] to our store metros and tell me which zone each lands in.
- Turn the zone medians into hourly equivalents at [1,950] hours with "Hourly equivalents for frontline roles".
- Draft a one-page note for retail operations explaining the new zones and the method.

### Tips

- Zone on the roles that make up most store headcount; a manager role often shows a smaller metro premium than frontline roles.
- Metros with a small talent pool often swing more year to year; consider keeping them in their current zone unless the gap is large.
- Check the legal minimum or living wage yourself before publishing a lower zone; Draup doesn't hold it.
- Base pay only: not bonus, equity or total compensation.

## Slot roles into our grade structure

- **id:** `pay-grade-slotting`
- **What you get:** Each benchmark role placed in the grade whose midpoint is closest to Draup's market median in one place, with borderline and wide-market roles flagged, a fit, possible-move or regrade-review verdict against today's grade, and any roles whose market order contradicts your grade order.
- **Use it when:** You are regrading after a job-architecture change, adding new roles to an existing grade structure, or checking that the grade order still matches the market before the pay cycle. Use "Draft pay ranges for a job family" to build new ranges rather than place roles into existing ones, and "Audit our pay ranges against market" to test whether each grade's range itself is positioned right.
- **Best for:** Total Rewards & Compensation, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Place (e.g. United Kingdom); Grades (e.g. G1 GBP 22,000; G2 GBP 27,000; G3 GBP 33,000; G4 GBP 40,000; G5 GBP 48,000; G6 GBP 58,000); Roles (e.g. Shop Assistant (G1), Store Manager (G4), Buyer (G4), Category Manager (G5)); Levels (optional) (e.g. Category Manager = 6–10 years); Context (optional) (e.g. Contoso Retail, regrading before April)

### Detailed prompt

```text
Act as my reward analyst slotting roles into our grades. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one country or city, e.g. United Kingdom]
- Grades: [grade midpoints in local currency, lowest first, e.g. "G1 GBP 22,000; G2 GBP 27,000; G3 GBP 33,000; G4 GBP 40,000; G5 GBP 48,000; G6 GBP 58,000"]
- Roles: [up to 10 benchmark roles, with today's grade if known, e.g. "Shop Assistant (G1), Store Manager (G4), Buyer (G4), Category Manager (G5)"]
- Levels (optional): [years a role is pitched at, e.g. "Category Manager = 6–10 years"; default: all-experience median]
- Context (optional): [e.g. "Contoso Retail, regrading before April"]

STEPS
1. Resolve roles and place to Draup's exact names. In-house titles may not be Draup roles: use the nearest and say so.
2. One pay lookup for all Roles: median, 10th, 90th, confidence, salaries, exchange rate. No city figure: use the country, labelled so.
3. Levels given: one lookup per distinct band for the modelled median. Within 1% of the 10th, or below the all-experience median for a band starting at 5+ years = "odd curve": use the all-experience median.
4. Data check, first match wins: no figure = "Not in Draup"; Low confidence, 10th equal to 90th, or under 30 salaries = "directional"; otherwise usable.
5. Market grade = the grade midpoint closest to the reference median in % terms. Next grade within 3 points of the same distance (editable default) = "borderline": name both. Over 10% beyond the top or bottom midpoint (editable default) = "off scale".
6. Four or more grade midpoints (editable default) between Draup's 10th and 90th = "wide market: grade depends on level".
7. Verdict against today's grade, first match wins: no current grade = "Place in [grade]"; directional = "Check before moving"; two or more grades away = "Regrade review"; one grade away and not borderline = "Possible move"; otherwise "Grade fits".
8. Order break: a role in a higher grade whose median is 5%+ below a lower-graded role (editable default).

OUTPUT
- Bottom line: 2 sentences: how many roles fit their grade; which is furthest out.
- Recommended next step: one action, owner and date (e.g. "reward lead takes regrade reviews to the job-evaluation panel"), and the median behind it.
- "Grade placement" table: Role | Draup median (local) | Market grade | Current grade | Verdict. Regrade review first; up to 10 rows.
- Watch-outs: up to 4 bullets: order breaks (both roles, % gap), wide-market and off-scale roles, titles that may not match your job.
- Gaps: Draup prices market roles, not job-evaluation points or scope; check job content and internal relativities first.
- Detail: 10th–90th, confidence, salaries, USD, level median, % distance to neighbouring grades.

RULES
- Place roles on Draup's median only, never on the 10th or 90th.
- Directional roles never drive a regrade verdict or the bottom line.
- One place per run; never mix currencies.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit on every number (e.g. "median annual base pay, GBP"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; under 30 = indicative only. Low confidence or a 10th equal to the 90th = placeholder: say so, list it last, never rank on it.
- Experience-band pay is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Place [Roles] into our grades [Grades] in [Place] using Draup's median base pay: nearest grade midpoint, borderline and wide-market flags, verdict against today's grade, and roles whose market order breaks our grade order. Base pay only.
```

### Follow-ups

- Re-run with Levels for the roles flagged wide market and show which placements change.
- For the roles marked Regrade review, run "Audit our pay ranges against market" on their current ranges.
- Repeat the same placement for [second country] using our local grade midpoints.
- For any role whose Draup title may not match our job, run "Find Draup's role for our job title" before I move it.
- Draft a one-page note for the job-evaluation panel on the regrade reviews, with the market evidence per role.

### Tips

- Give today's grade for each role: the verdict and the order check are where the useful conversation starts.
- Roles flagged wide market often hide two jobs under one title; splitting them by level usually settles the grade.
- Market pricing is one input to grading: job content and internal relativities often matter as much, so treat a regrade review as a question, not an answer.

## Check Draup against our salary survey

- **id:** `pay-survey-check`
- **What you get:** For up to 10 role-and-place rows, your survey median beside Draup's market median with the gap, an agree, explainable-gap, divergent or check-job-match verdict, whether the differences are systematic or role-specific, and which rows Draup supports and which to price on the survey alone.
- **Use it when:** Before you lock new ranges, when a survey figure looks off, or when you add Draup as a second source beside a licensed survey. Use "Market pay movement since our last review" to see how far the market moved since last cycle, and "Pay range for one role and city" for a full benchmark of a single role.
- **Best for:** Total Rewards & Compensation, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Survey rows (e.g. Buyer, United Kingdom, GBP 41,000; Buyer, London, GBP 48,000; Store Manager, Mexico, MXN 420,000); Survey definition (optional) (e.g. annual base, aged to 1 April, large retail peers); Agreement band (optional) (e.g. within ±10% = agree); Context (optional) (e.g. survey is our primary source)

### Detailed prompt

```text
Act as my compensation analyst checking our salary survey against Draup. Use Draup for Talent for every fact.

INPUTS (edit these)
- Survey rows: [up to 10: role, place, survey base-pay median in local currency, e.g. "Buyer, United Kingdom, GBP 41,000; Buyer, London, GBP 48,000; Store Manager, Mexico, MXN 420,000"]
- Survey definition (optional): [what the figure is and its aged-to date, e.g. "annual base, aged to 1 April, large retail peers"]
- Agreement band (optional): [default: within ±10% = agree]
- Context (optional): [e.g. "survey is our primary source"]

STEPS
1. Resolve roles and places to Draup's exact names. Survey titles may not be Draup roles: use the nearest, say so and mark the row "match check".
2. Per place, one pay lookup for all its roles: median, 10th, 90th, confidence, salaries, exchange rate, refresh date. City rows: add the national median from one country-level lookup for those roles (reuse the country row if already pulled). No city figure: use the country, labelled so.
3. Gap = survey median ÷ Draup median − 1, local currency only.
4. Verdict per row, first match wins:
   - No Draup figure = "Survey only".
   - Low confidence, 10th equal to 90th, or under 30 salaries = "Survey only (Draup thin)".
   - Survey median outside Draup's 10th–90th = "Check job match".
   - Gap within the agreement band = "Agree".
   - Gap up to twice the band (editable default) = "Explainable gap"; beyond = "Divergent".
5. Pattern: at least three usable gaps, and two-thirds of usable rows, in the same direction within 5 points of each other (editable default) = "systematic difference" (likely definition, peer group or ageing, not market); give its size. Otherwise "role-specific".
6. For each Divergent or Check job match row, the likeliest reason from what Draup shows: a broader Draup role (wide 10th–90th), a narrower survey peer group, the city premium (city vs national), or an older survey date.

OUTPUT
- Bottom line: 2 sentences: how many rows agree; systematic or role-specific differences.
- Recommended next step: one action, owner and date (e.g. "comp analyst re-matches divergent roles with the survey provider by 20 January"), and the gap behind it.
- "Survey vs Draup" table: Role, place | Survey median (local) | Draup median (local) | Gap (%) | Verdict. Divergent first; up to 10 rows.
- Pattern and reasons: one line on the pattern, then one bullet per Divergent or Check job match row.
- How to weight: 2 bullets: rows Draup supports; rows to price on the survey alone.
- Gaps: Draup covers the whole market, not your peer group; it has no pay history to check survey ageing; no 25th or 75th percentiles.
- Detail: Draup 10th–90th, confidence, salaries, refresh date, national median, USD.

RULES
- Never call either source "right": show where they agree and where to look.
- Thin rows never count toward the pattern or the bottom line.
- Never blend survey and Draup figures unless I ask.
- First pass: 10 rows in up to 3 places; offer the rest.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, MXN"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Show the salaries behind each figure; one median repeated across places = placeholder: say so, list it last.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare my survey medians [Survey rows] with Draup's base-pay medians: gap per row, agree / explainable / divergent / check job match, whether gaps are systematic, and which rows to price on the survey alone. Base pay only.
```

### Follow-ups

- For the Check job match rows, run "Find Draup's role for our job title" and re-check the gap with the better role.
- Show the same rows at the experience level our survey matched, using Draup's experience-band medians.
- Turn the systematic difference into a one-line note for our pay methodology document.
- List the rows where Draup is too thin, so I can ask the survey provider for more data there.

### Tips

- Tell it what your survey figure is (base or total cash, aged-to date, peer group): most big gaps turn out to be definitions rather than market.
- A steady gap in the same direction across many roles usually reflects the survey peer group or ageing, so adjust once rather than row by row.
- Store and frontline titles often mean different jobs in different surveys; check the job match before you trust a large gap.

## Build the case for higher rates

- **id:** `pay-rate-increase-case`
- **What you get:** For one contract role in one market, evidence for or against a rate increase at a client review: how far posted contract rates have moved past your current rate in a year, which test increase still keeps your market position, demand and hiring-difficulty pressure, and the counter-points the client will raise.
- **Use it when:** Before a client or managed service provider (MSP) rate renewal, or when a client asks you to freeze or cut rates. Use "Contract rates for a role" for a one-off quote with no history, "Contract rates across several cities" to compare markets, and "Contract rate card for a bid" to price many roles at once.
- **Best for:** Recruiter & Sourcer, Staffing & RPO Firms, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Registered Nurse); Place (e.g. Houston); Current rate (e.g. contractor pay USD 50 an hour); Rate period (e.g. hourly (weekly for travel packages)); Paid hours a year (optional) (e.g. 1,872 for 36-hour nursing weeks); Client (optional) (e.g. northwindhealth.com); Context (optional) (e.g. client wants rates frozen)

### Detailed prompt

```text
Act as my staffing-firm pricing analyst for a client rate review. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role we place on contract, e.g. Registered Nurse]
- Place: [one metro or country, e.g. Houston]
- Current rate: [bill rate or contractor pay rate, and which, e.g. "contractor pay USD 50 an hour"]
- Rate period: [hourly, daily or weekly (travel packages)]
- Paid hours a year (optional): [default 2,080; 1,872 for 36-hour nursing weeks]
- Client (optional): [website, e.g. northwindhealth.com]
- Context (optional): [e.g. "client wants rates frozen"]

STEPS (about 13 lookups; 14 with a Client)
1. Resolve Role and Place; find any Client by website (wrong organisation: retry once by name, show both, ask me).
2. Windows: Recent = latest 6 complete months; Year-ago = same months a year earlier. Print both.
3. Posted rates: in each window, count pay-stating postings for Role in Place in the Rate period. Nursing on weekly: count postings titled "travel nurse" or "travel RN" instead; travel packages are often untagged to the role. Under 30 in either window (editable default) = directional; under 10 = stop.
4. Employee benchmark for Role in Place: median, 10th–90th, confidence, salaries. Employee equivalent = median ÷ paid hours, ÷ 220 days or ÷ 52 weeks.
5. Shares, both windows: Rate-period postings starting at or above (a) Current rate and (b) 1× the employee equivalent, ÷ that window's Rate-period postings. Shift = Recent − Year-ago share, in points.
6. Ask test, Recent window: share starting at or above Current rate +6%; test +3% only if +6% fails (editable). An increase "holds our position" if that share is no more than 1 point (editable default) below the Year-ago share at Current rate.
7. Demand pressure: monthly postings, last 24 complete months by date (last 12 vs previous 12, growth %); hiring difficulty (band, top two drivers); Client's postings for Role, both windows from one monthly count.
8. Verdict, first match wins (editable defaults): Not enough data = step 3 stopped; Strong = shift at Current rate +5 points or more, with postings growth −5% or better or difficulty 5+; Moderate = shift at Current rate or 1× +3 points or more; Weak = shift at Current rate −3 points or worse, or postings down 10%+ with difficulty under 5; Hold = the rest.

OUTPUT
- Bottom line: 2 sentences: the verdict and the largest test increase that holds our position (or none).
- Recommended next step: one action, owner and date (e.g. "account manager tables a +3% ask by 15 January"), and the figure behind it.
- "Rate evidence": Measure | Year-ago | Recent | Shift. Rows: Rate-period postings; share at or above Current rate, 1× and each test increase (Recent only).
- "Market pressure": postings growth, difficulty, client postings, employee benchmark.
- Counter-evidence: one line on what a client will raise (falling postings, thin data).
- Gaps: no bill rates, margins, MSP caps or contractor pay records in Draup; weekly packages may include stipends; check your own rate history.
- Detail: counts per cut-off and window, hours, exchange rate.

RULES
- Use the Rate-period count only; never turn a count from one pay period into a share of another.
- Never call the employee equivalent a bill or contract rate, or the gap above it a margin.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency, with USD at Draup's rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation. Under 30 salaries or Low confidence = indicative only.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Growth comes from two explicit windows; leave out the partial current month.
- Keep to about 450 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Place], compare posted contract rates (last 6 months vs a year earlier) with our [Current rate] per [Rate period]: how strong is the case for an increase, and does +3% or +6% hold our position?
```

### Follow-ups

- Re-run the ask test with increases of +4% and +8% and show which still hold our position.
- Run the same review for weekly travel packages for this role in the same market.
- Write a one-page rate-review note for the client from this evidence, in client-facing wording. Check your Draup licence before publishing Draup data externally.
- Run "Contract rates across several cities" for this role to see whether the client's market is rich or lean against nearby metros.

### Tips

- Lead the client conversation with the posted-rate shift and the hiring-difficulty band; falling postings are the point a client will raise first, so address it up front.
- Pay rates and bill rates move together only if your markup holds; run the review on the contractor pay rate and apply your markup afterwards.
- Travel nursing packages are often posted under travel job titles rather than the nursing role, so the weekly view usually needs the travel-title count.
- Six-month windows smooth out a single busy month; rerun a quarter later before a second ask.

## Build our annual market data file

- **id:** `pay-market-data-file`
- **What you get:** A fixed-column market data file for up to 10 job codes in one country and up to 2 cities: Draup's median, 10th–90th percentiles, salaries, confidence, refresh date and a usable, thin, indicative or placeholder flag per row, as a table and a paste-ready comma-separated block you can load and keep as next cycle's baseline.
- **Use it when:** At the start of the annual range cycle, when you need Draup's figures in one consistent format for your range workbook, or to save this year's cut so next year's comparison is like for like. Use "Audit our pay ranges against market" to test existing ranges, "Check Draup against our salary survey" to compare with a survey, and "Country pay index for a global structure" for country multipliers.
- **Best for:** Total Rewards & Compensation, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Country (e.g. Spain); Cities (optional) (e.g. Madrid, Barcelona); Roles (e.g. RT-110 Store Manager; RT-120 Cashier; HO-310 Category Manager; HO-320 Inventory Analyst); Levels (optional) (e.g. HO-310 = 3–6 years); Cycle label (e.g. FY27 range refresh, November cut); Context (optional) (e.g. Contoso Retail; loads into our range workbook)

### Detailed prompt

```text
Act as my compensation data analyst building this cycle's market data file. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [one country, in full, e.g. Spain]
- Cities (optional): [up to 2 you price separately, e.g. Madrid, Barcelona]
- Roles: [up to 10, each with your job code, e.g. "RT-110 Store Manager; RT-120 Cashier; HO-310 Category Manager; HO-320 Inventory Analyst"]
- Levels (optional): [years a code is priced at, e.g. "HO-310 = 3–6 years"; default: all-experience only]
- Cycle label: [e.g. "FY27 range refresh, November cut"]
- Context (optional): [e.g. "Contoso Retail; loads into our range workbook"]

STEPS
1. Resolve every role and place to Draup's exact names. A title that is not a Draup role gets the nearest role, marked "stand-in"; if several fit equally, ask.
2. One lookup for all Roles at country level: median, 10th and 90th percentiles, confidence, reported salaries, exchange rate and refresh date.
3. One lookup per City, same fields. No city row = "Not in Draup" for that city; never copy the country figure into it.
4. If Levels is given: one lookup per place and band. A role missing from it, or a median identical to its all-experience median, has no level figure: write "no level figure", cell empty. A level median at or within 1% of the all-experience 10th percentile is "floored".
5. Usability flag per row, first match wins: no data = "Not in Draup"; Low confidence, a 10th equal to the 90th, or a median repeated across places = "placeholder"; under 30 salaries = "indicative"; under 100 salaries (editable default) = "thin"; otherwise "usable". If confidence and salary count disagree, the weaker sets the flag.
6. USD median = local median ÷ Draup's exchange rate, to the nearest 10.

OUTPUT
- Bottom line: 2 sentences: how many rows are usable, and the codes to price from another source.
- Recommended next step: one action, owner and date (e.g. "reward analyst sends the placeholder codes to the survey vendor by 15 December"), and the count behind it.
- "Market data file" table: Code | Draup role | Place (city or country) | Median (local) | Flag. Country rows only, usable first, up to 10; city rows in the file block.
- File block: the same rows as plain comma-separated text with a header row, ready to paste into a spreadsheet, columns in this order: Cycle, Job code, Draup role, Stand-in (Y/N), Place, Place level, Currency, Median, 10th percentile, 90th percentile, Median (USD), Exchange rate, Salaries, Confidence, Refresh date, Level years, Level median, Flag. No thousands separators; empty cells stay empty, never zero.
- Notes: up to 4 bullets: stand-ins, floored or missing level figures, cities 15+ points off that city's typical gap to the country (editable default).
- Gaps: no 25th or 75th percentile and no pay history; check job matches against your survey codes.
- Detail: names resolved and anything left out.

RULES
- Table and file block carry the same figures, to whole units; never restate one differently.
- Each row carries its own refresh date.
- First pass: 10 roles, 1 country, 2 cities; offer the next batch with the same columns so blocks append.
- Remind me once to save the file block: next cycle it is the baseline for "Market pay movement since our last review".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Put the unit on every number and label it city or country. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back. A missing row means Draup didn't recognise the name or has no data, not zero: say which, retry once with the nearest role, else write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words plus the file block.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build a market data file labelled [Cycle label] for [Roles] (with job codes) in [Country] and [Cities]: Draup median, 10th–90th, salaries, confidence, refresh date and a usability flag per row, plus a comma-separated block to paste and save. Base pay only.
```

### Follow-ups

- Run the next 10 codes for [Country] with the same columns so I can append them.
- Run the same codes for [Next country] and keep the column order identical.
- For the placeholder and indicative rows, suggest the nearest Draup role with usable data and show its figures beside the original.
- Add the level figures for [Code] at [years] and mark any that come back floored or missing.
- Turn the flags into a one-paragraph data-quality note for the range committee.

### Tips

- Keep your own job code in every row: it is the key that joins Draup's figures to your workbook and to next year's file.
- Save each cycle's block with its date; Draup shows current figures, so a stored cut is the only like-for-like baseline next year.
- Batch by country rather than by role: one country's figures share a currency and usually a refresh date.
- Treat stand-in rows as job-match questions for your survey vendor, not as final prices.

## Explain new pay ranges to managers

- **id:** `pay-manager-range-brief`
- **What you get:** A manager-ready sheet for up to 6 roles in one country: how each midpoint moved, where the new range sits against Draup's market median, how hard the role is to hire, how the change compares with the latest inflation figure, a message type and talking point per role, and short answers to three questions managers ask.
- **Use it when:** After ranges are approved and before managers talk to their teams, so they can explain the changes consistently. Use "Pay brief for the remuneration committee" for the committee version, "Audit our pay ranges against market" to decide the ranges in the first place, and "Retention brief for a team's manager" when one team is under attrition pressure.
- **Best for:** Total Rewards & Compensation, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Country (e.g. Spain); Range changes (e.g. Store Manager | EUR 24,000 | EUR 25,200; Category Manager | EUR 39,000 | EUR 39,500); Increase budget (optional) (e.g. 3.5% average merit); Audience (e.g. store and area managers); Context (optional) (e.g. Contoso Retail; letters go out in March)

### Detailed prompt

```text
Act as my reward communications partner preparing managers for new pay ranges. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [one country, in full, e.g. Spain]
- Range changes: [up to 6 rows: role | old midpoint | new midpoint, annual base, e.g. "Store Manager | EUR 24,000 | EUR 25,200"]
- Increase budget (optional): [e.g. "3.5% average merit"]
- Audience: [e.g. "store and area managers"; default: line managers]
- Context (optional): [e.g. "Contoso Retail; letters go out in March"]

STEPS
1. Resolve the country and every role to Draup's exact names and say which were used; a non-Draup title gets the nearest role, said so.
2. One pay lookup for all roles at country level: median, 10th and 90th percentiles, confidence, reported salaries and refresh date.
3. One hiring-difficulty lookup for all roles in the country (0–10 score with its band).
4. One location lookup: the country's latest inflation (consumer prices, % year on year), its month, and the figure about four months earlier.
5. Per role: midpoint change = new ÷ old − 1; position = new midpoint ÷ Draup median × 100; gap to inflation = midpoint change minus latest inflation, in points. Inflation direction: rising, falling or flat (within 0.3 points) against the earlier figure. Increase budget given: say if each midpoint change is above or below it.
6. Message type per role, first match wins:
   - "Check before sharing": no Draup figure, Low confidence, a 10th equal to the 90th, under 30 salaries or no salary count, or a midpoint that went down.
   - "Catch-up": new position under 95% (editable default).
   - "Above market": new position over 110% (editable default).
   - "Hard to hire": hiring difficulty High or Very High and position 95–110% (no difficulty score = "Unknown", never Hard to hire).
   - "In line": the rest.
7. Draft a 2-sentence plain-language talking point per role from its message type, and answers to three manager questions: "Why did my range move less than prices?", "Why does this role move more than that one?", "What can I tell someone who says a rival pays more?". If no role moved less than prices, replace the first with "Does my pay go up by the same amount as the range?".

OUTPUT
- Bottom line: 2 sentences: what the new ranges mean against market and prices, and the one role managers will get questions about.
- Recommended next step: one action, owner and date, and the figure behind it.
- "What changed and why" table: Role | Midpoint change (%) | New position vs market (%) | Hiring difficulty | Message type. Up to 6 rows, Check before sharing last.
- Talking points: one per role.
- Manager Q&A: the three answers, 60 words each at most, using only the figures above.
- Gaps: no merit-budget, minimum-wage or collective-agreement data in Draup; inflation is a country figure.
- Detail: Draup medians with 10th–90th, salaries, confidence, refresh date, inflation months and direction.

RULES
- Talking points never quote Draup's median or percentiles to employees, and never promise an increase; positions are shown to managers only.
- Never call a range change "inflation-proof" or say pay "kept up" unless the change is at or above the latest inflation figure.
- Hiring difficulty within 0.3 points between roles is no meaningful difference: don't use it to explain why one role moved more.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every role came back; a missing row means unrecognised or no data, not zero: retry once with the nearest role, else write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Label every location figure city or country. Inflation is a country figure.
- Keep to about 500 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Country], explain new pay ranges for [Range changes] to [Audience]: midpoint change, position against Draup's market median, hiring difficulty, change against inflation, talking points and a manager Q&A. Base pay only.
```

### Follow-ups

- Rewrite the talking points for store managers with fewer numbers and a friendlier tone.
- Run the same sheet for [Next country] with these roles.
- For the Catch-up roles, draft a two-line note managers can use when someone asks when their pay will reach market.
- Turn the Q&A into a one-page FAQ for the HR intranet. Check your Draup licence before publishing Draup data externally.

### Tips

- Brief HR business partners first; they field most follow-up questions from managers.
- Where your structure has a statutory or collective-agreement floor, check frontline medians against it before sharing: Draup's frontline figures can mix part-time or youth pay.
- Keep market positions with managers; employees usually respond better to the range and the reason than to a market percentage.
- Run it country by country: inflation and market position rarely tell the same story across countries.

## Pay for a role at named employers

- **id:** `pay-at-named-employers`
- **What you get:** Base pay for one role at up to five named employers in one place, each with the salaries behind it, set against the market median and an experience ladder that stands in for job levels Draup does not hold.
- **Use it when:** A candidate, hiring manager or client quotes what specific employers pay, often "at L5" or "at senior level", and you need what Draup can and cannot say about each one. Use "Who pays most for this role" for the market-wide ranking of employers, "Counter a competing offer" when one candidate holds a named offer, "Pay by years of experience" for the full experience ladder, and "Turn our job levels into experience bands" to map your own levels to years.
- **Best for:** Total Rewards & Compensation, Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Place (e.g. New York); Employers (e.g. Woodgrove Bank, Fabrikam, Contoso Retail); Experience bands (optional) (e.g. 0–3, 4–8, 9–20); Context (optional) (e.g. a candidate says Woodgrove pays 20% more at the same level)

### Detailed prompt

```text
Act as my compensation intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [job role, e.g. Data Scientist]
- Place: [one city or country, e.g. New York]
- Employers: [up to 5 companies, e.g. Woodgrove Bank, Fabrikam, Contoso Retail]
- Experience bands (optional): [years of experience; default: 0–3, 4–8 and 9–20]
- Context (optional): [e.g. "a candidate says Woodgrove pays 20% more at the same level"]

STEPS (about 8 lookups)
1. Resolve Role and Place to Draup's exact names; say which were used.
2. Market benchmark, one lookup: Role in Place and in Place's country: median, 10th and 90th percentiles, confidence, salaries behind it, refresh date and exchange rate.
3. Pull Draup's employer pay list for Role in Place, with the salaries behind each employer. It can run to hundreds of employers: read only my Employers' rows and say if it was cut short.
4. Match each Employer to a row; say which name matched. A separately listed unit of the same group (e.g. a cloud arm) gets its own line. Absent means not in Draup's list, not zero: retry once with the parent or main brand.
5. Fewer than 5 employers in total, or none of mine? Try the country once, labelled "national" and compared with the national median. Empty too: write "Not in Draup" for employer pay and carry on.
6. vs market = employer median ÷ market median − 1, city with city and national with national.
7. Experience ladder: for each band, pull Draup's modelled market median for Role in Place (one lookup per band).
8. Nearest band: for each employer with 30+ salaries, name the band whose median is closest to the employer's median, or "above the top band" or "below the bottom band".

OUTPUT
- Bottom line: 2 sentences: where my named employers sit against the market median, and how solid the evidence is.
- Recommended next step: who does what, by when, and the number behind it.
- "Named employers" table: Employer | Median base pay (local; USD) | vs market (%) | Salaries behind it | Evidence (solid 30+, indicative 3–29, anecdotal under 3; editable default). Solid rows first.
- "Market and experience ladder" table: Row | Median (local) | USD | Note. Rows: market median; 10th percentile; 90th percentile; one row per band (modelled).
- "Reading it by level": one line per solid employer with its nearest band, then one sentence that Draup has no internal job levels.
- Gaps: no job levels (L5, L6, grades) and no level split by employer; reported salaries, not offers; no bonus or equity; check offer conversations and any survey you license.
- Detail: employers not found, units listed separately, national figures, exchange rate.

RULES
- State plainly, once: Draup holds pay by role, place and years of experience, not by an employer's internal level; the nearest band is a stand-in, not that employer's level.
- An employer median far above the market can mean higher pay or a more senior mix: say both.
- Employer rows have no range: compare medians only. A figure exactly equal to the market median, 10th or 90th percentile is a filled-in value: mark it "not employer-specific".
- The salary count shown with a band is the all-experience count, not the band's.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the unit and Draup's refresh month on every number (e.g. "median annual base pay, USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show the salaries behind each figure; under 3 = anecdotal, under 30 = indicative only, never the basis for advice.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draup base pay for [Role] in [Place] at [Employers]: each employer's median with the salaries behind it and % against the market median, plus the market 10th–90th percentile and modelled medians by years of experience. Say plainly that Draup has no internal job levels (L5, L6) and show the nearest experience band instead. Base pay only.
```

### Follow-ups

- Run "Who pays most for this role" in [Place] to see where these employers rank in the whole market.
- Repeat for [Second role] at the same employers and show which role has the wider gap to market.
- Our band for this role is [Min]–[Max]: place it against the market, the ladder and each solid employer.
- Write a three-line talking point for the recruiter on how our offer compares. Check your Draup licence before publishing Draup data externally.

### Tips

- Enter employers by the name candidates use; if a group reports a technology or cloud arm separately, the answer shows both lines rather than blending them.
- A large city often returns a long employer list while a smaller one returns a handful; when the city is thin, the national figure is usually the more honest comparison.
- Employers known for large bonus or equity awards can look close to market on base pay alone; say so before anyone reads the gap as the whole story.
