# Campus and early careers

Universities, graduate output, entry-level demand and pay, and campus programme plans.

## Top universities for a field

- **id:** `campus-top-universities`
- **What you get:** A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- **Use it when:** You are choosing which campuses to visit, partner with or sponsor for a field or role. Use "Campus plan for a new hub" instead when you are also weighing entry-level demand and junior pay for a new site. Use "Build a target-school list across cities" when you need one tiered list across 2–4 cities.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Field or role (e.g. computer science, or Software Development Engineer); Place (e.g. Mexico City); How many universities (optional) (e.g. 10); Context (optional) (e.g. we hire 40 graduate engineers a year and visit 3 campuses today)

### Detailed prompt

```text
Act as my campus-recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Field or role: [a degree field or a job role, e.g. computer science, or Software Development Engineer]
- Place: [a country or metro area, e.g. Mexico City; states and provinces are not supported]
- How many universities (optional): [default 10]
- Context (optional): [e.g. "we hire 40 graduate engineers a year"]

STEPS
1. Resolve Place to Draup's exact metro-area or country name. For a state or province, ask: main metro or country? If I gave a role, resolve it to Draup's exact role name and look up its job family. Say which names were used.
2. Choose the matching field of study from Draup's US-style field list and say which you used. If a degree major fits the role better (e.g. Mechanical Engineering within Engineering), use it and say so. Outside the US, for technical roles also check "Engineering", where computing degrees are often filed.
3. Pull the universities in the place with the most graduates in that major or field (latest year); keep the top 25. If the major returns fewer than 3 universities (editable default), use the field and say so.
4. Pull Draup's university list for the place, narrowed to the job family if I gave a role, twice: the top 50 ranked by STEM graduates and the top 25 by research index. Draup can't look a university up by name: for a top field university in neither pull, write "outside the lists pulled" in those columns, not "Not in Draup". Keep for each university: total graduates, STEM graduates, enrolment, research index, gender diversity index, public or private, degrees offered and latest academic year.
5. Merge the lists by university; keep separately listed campuses as their own rows and give a group total under "Worth a second look". Rank by field graduates (missing ones last), then STEM graduates.

OUTPUT
- Bottom line: 2 sentences: the top 3 universities by field graduates and what that means for recruiting.
- Recommended next step: one action (who approaches which campus, by when) and its number.
- "Top universities": University (metro) | Field graduates, latest year | STEM graduates | Research index (0–10) | Public/private. Top [How many universities].
- "Worth a second look": up to 3 universities strong on STEM graduates or research index but low on field graduates, one line each.
- Gaps: no graduate trend by year, placement outcomes or university-to-employer hiring links; check your own offers and acceptances by campus.
- Detail: total graduates, enrolment, gender diversity index (0–10), degrees offered and latest academic year.

RULES
- Many large public universities have no research index: show "No index" (never zero) and never drop them for it. A row can be one value short in two ways: only one number before the metro name means no research index (that number is the gender diversity index); no figure at the end of the row means no STEM graduates. Leave only that cell blank ("No index" or "Not in Draup") and don't shift the other figures. Being outside the top-25 research pull does not mean a university has no index. Keep every figure in its own column; write "Not in Draup" for a missing figure.
- Field graduates count every degree level, including certificates and associate degrees, so community and career colleges can rank high. Mark a university "certificate-heavy" when it offers no bachelor's degree. Leave out off-field schools (e.g. music academies).
- Flag universities whose latest academic year is 2+ years older than the newest in the list (editable default), and any outside the place I named.
- If the place returns no field graduates, retry once at country level and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, field and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which universities in [Place] produce the most graduates in [Field or role]? Rank the top [How many universities] by field graduates, with STEM graduates, research index and type, plus 3 campuses worth a second look.
```

### Follow-ups

- Now show which degrees feed this role in the same place, so I know which departments to approach.
- Compare the top 3 universities on STEM graduates and gender diversity index side by side.
- Run the same list for a second country so I can compare campus pipelines.
- Which of these universities do people currently doing this role in this city actually come from?
- Turn this into a one-page campus shortlist for my campus team. Check your Draup licence before publishing Draup data externally.

### Tips

- Ranking by field graduates usually beats ranking by research index for volume hiring: many big public universities carry no research index at all.
- Outside the US, try both the computing field and "Engineering" for technical roles; local degree names often map to engineering.
- Graduate counts include certificate programmes, so check degrees offered before booking a campus visit for a degree-level role.

## Which degrees feed a role

- **id:** `campus-degrees-for-role`
- **What you get:** The degree majors that produce graduates for a role's job family in a country or metro, ranked by completions and sorted into core and adjacent majors, so you know which departments and degrees to target.
- **Use it when:** You are writing campus job adverts, choosing departments to partner with, or widening a graduate role beyond the obvious degree. Use "Top universities for a field" instead when you already know the degree and need the universities.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, L&D & Skills
- **Time:** 1–2 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. Philippines); Context (optional) (e.g. our graduate scheme only accepts computer science today)

### Detailed prompt

```text
Act as my early-careers talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire graduates into, e.g. Data Analyst]
- Place: [a country or metro area, e.g. Philippines; states and provinces are not supported]
- Context (optional): [e.g. "we only accept computer science today"]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used. From Draup's role record, note its job family, occupation and the 5 peer roles closest to its work. Pull Draup's ordered skill list for the role (top 15).
2. Pull the degree majors with the most graduates linked to that job family in the place (completions, latest year). Add up the list to get the family-linked total.
3. Pull the place's top 10 fields of study overall, for context.
4. Sort every major into a group, with a few words on why:
   - Core: named for the work (e.g. statistics, data science for an analyst role; computer science for software and data roles).
   - Adjacent: commonly feeds the role after some training (e.g. business administration, engineering).
   - Unlikely: no clear link (e.g. ecology for an analyst role); Detail only.
5. If Context names the degrees we accept today, mark which listed majors we accept, name the 3 largest Core or Adjacent majors we don't, and say if an accepted degree is missing from the list (give its broad field from step 3).

OUTPUT
- Bottom line: 2 sentences: which majors supply most graduates for this role here, and how much bigger the pool gets if we accept the majors we don't yet (adjacent majors if no Context).
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Majors that feed [Role]": Major | Graduates, latest year | Share of Core + Adjacent | Group (Core / Adjacent) | Accepted today (if Context given). Top 10, Core and Adjacent only.
- "Widen the net": the 3 adjacent majors with the most graduates, one line each on the skills gap to close (from the step 1 skill list).
- "Place context": the place's top 5 fields, one line.
- Gaps: no trend, gender split or graduate outcomes by major; check which majors your current graduate hires hold.
- Detail: the full major list including Unlikely majors, and the 5 peer roles.

RULES
- Shares are of Core plus Adjacent graduates, not the whole list or the place; say how many Unlikely graduates were left out.
- Count Core and Adjacent separately and say how many graduates each group holds; call the role "degree-flexible" if Adjacent graduates outnumber Core (editable default).
- Major names follow US degree categories; flag any major whose count looks implausible (e.g. an arts or language major topping a technical list) as a possible mapping error rather than a fact; this is most common outside the US.
- If the job family returns no majors for a metro area, retry once at country level; if still empty, use the closest field of study and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which degree majors in [Place] feed [Role]? Rank majors by completions, split them into core and adjacent, and suggest 3 adjacent majors to widen our graduate intake.
```

### Follow-ups

- Now show the top universities for the two biggest adjacent majors in the same place.
- Which skills appear most in entry-level postings for this role, so we know what adjacent-major graduates must learn?
- Run the same view for a peer role from the list.
- Rewrite our graduate advert's eligibility line to include the adjacent majors. Check your Draup licence before publishing Draup data externally.

### Tips

- Adjacent majors are often where the volume is: business and engineering graduates frequently outnumber the degrees named for a role.
- Outside the US, read major names as approximate; a local degree may be filed under a broader US category.
- Pair this with your own graduate-hire data: if most of your best performers came from an adjacent major, say so in your adverts.

## Build a target-school list across cities

- **id:** `campus-target-school-list`
- **What you get:** One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index.
- **Use it when:** You are setting a national or multi-city campus list for one graduate role and must decide where to spend a limited events budget. Use "Top universities for a field" instead when you only care about one city, and "Big STEM campuses with gender balance" when gender balance in one place is the main goal.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Analyst); Cities (e.g. Chicago, Atlanta, Dallas-Fort Worth, Boston); Job title for the feeder check (e.g. data analyst); Schools per city (optional) (e.g. 5); Context (optional) (e.g. we can staff 12 campus events a year)

### Detailed prompt

```text
Act as my campus-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the graduate role, e.g. Data Analyst]
- Cities: [2–4 metro areas, e.g. Chicago, Atlanta, Dallas-Fort Worth, Boston]
- Job title for the feeder check: [the title juniors hold, e.g. data analyst; consulting firms often use "analyst" or "consultant"; add the local-language title, e.g. "konstruktor"]
- Schools per city (optional): [default 5]
- Context (optional): [e.g. "12 campus events a year"]

STEPS
1. Resolve Role and Cities, then look up the role's job family. Cap at 4 cities.
2. Each city: universities ranked by graduates in fields linked to the job family; keep the top 10.
3. One pull across all cities: Draup's university list narrowed to the job family, first 40 by STEM graduates; keep metro, STEM graduates, research index, gender diversity index, degrees offered and latest academic year.
4. One pull across all cities: schools of current profiles holding the job title with 0–3 years' experience. Merge business-school, campus and spelling variants into the parent university; drop high schools (including India's junior and coaching colleges), study-abroad providers and online platforms; set bootcamps, coding schools and apprenticeship colleges aside as "Non-degree routes seen". Keep the top 20.
5. Tier (editable defaults; first match wins):
   - "Anchor": top 5 in its city for job-family graduates and a top-10 feeder.
   - "Core": top [Schools per city] in its city for job-family graduates, or a top-10 feeder in one of my cities.
   - "Opportunistic": in its city's top 10 with a gender diversity index of 6.5+ or a research index of 7+.
   - "Out-of-area feeder": a top-10 feeder outside all my cities with 3+ profiles.
   - Leave the rest out.
6. Flag universities with no bachelor's degree ("certificate-heavy"), mainly online, or listed under a different metro. Leave out off-field schools (e.g. music academies).

OUTPUT
- Bottom line: 2 sentences: the anchor schools to lock in and the city where the list is thinnest.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Target-school list": University (city) | Job-family graduates, latest year | Early-career profiles, 0–3 yrs | Gender diversity index (0–10) | Tier. Anchors, then Core, then Opportunistic; up to 10 rows.
- "By city": one line each: anchors, core count, best opportunistic pick.
- "Out-of-area feeders": up to 3.
- Gaps: graduates count every degree level, with no trend; profiles cover only people Draup tracks; no acceptance data by campus. Check your own hires by school.
- Detail: remaining tiered schools, merged variants, flags, and non-degree routes seen (take them to "Bootcamp and community routes into a role").

RULES
- Within a tier, rank by job-family graduates; a university missing that count shows "Not in Draup" and never ranks first.
- Under 30 profiles in the cleaned top 20 (editable default): tier on graduates only and say so.
- The gender diversity index covers all of a university's graduates, not the field. A row with one index is "Unclear": don't tier on it. Leave affiliating universities and exam boards out of the feeder rank.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Resolve every role, title and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] across [Cities], tier universities into anchor, core and opportunistic using job-family graduates, where early-career [Job title for the feeder check] profiles studied, and each school's gender diversity index.
```

### Follow-ups

- Build a one-page campus calendar for the anchor schools, spread across the academic year.
- Add one more city and re-tier the list.
- For the top anchor school, brief me before a campus visit.
- Show the female share of early-career people in this role in each city, so we can see where the pipeline is most balanced.

### Tips

- Out-of-area feeders often supply as many juniors as local campuses; a virtual event can reach them cheaply.
- Large public universities sometimes have no research index; judge them on graduates and feeder counts instead.
- Community and career colleges can rank high on graduates because every degree level counts; check degrees offered before booking a visit.

## Brief me before a campus visit

- **id:** `campus-visit-brief`
- **What you get:** A one-page profile of one named university: graduates, field strength and rank in its city, research and gender indices, how many early-career people in your role studied there, and which employers and cities its alumni now work in.
- **Use it when:** You are about to visit, sponsor or sign a partnership with one named university. Use "Schools early-career hires come from" instead when you want to compare all the schools in a city, and "Build a target-school list across cities" when you are still choosing which campuses to target.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** University (e.g. Georgia Institute of Technology); City (e.g. Atlanta); Role (e.g. Data Analyst); Job title (e.g. data analyst); Our company (optional) (e.g. northwindhealth.com)

### Detailed prompt

```text
Act as my campus-relations analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- University: [the name students use, e.g. Georgia Institute of Technology; a renamed university may appear under its old name]
- City: [its metro area, e.g. Atlanta]
- Role: [the graduate role, e.g. Data Analyst]
- Job title: [the title juniors hold, e.g. data analyst; consulting firms often use "analyst" or "consultant"; add a local-language title if common]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]

STEPS
1. Resolve City and Role to Draup's exact names and look up the role's job family; say which were used.
2. Profile: find the university in Draup's university list for the city (first 25 by STEM graduates, else by total graduates). Keep total and STEM graduates, research and gender diversity indices, degrees offered, latest year and STEM rank. Not found: say so.
3. Field strength: universities in the city ranked by graduates in fields linked to the job family; give its count and rank.
4. Local feeders: schools of current profiles in the city holding the job title with 0–3 years' experience; merge the university's variants and give its count and rank. Affiliating universities and exam boards are degree bodies, not campuses: leave them out of the rank and say so.
5. Alumni: current employers and metros of profiles holding the job title with 0–3 years' experience who studied there (few results: retry its short name and say which worked). Drop the university itself, placeholders and self-employment; label IT-services, consulting and engineering-services firms; keep the top 10 employers and top 5 metros, and the share in my city.
6. Our company, if given: find it by website, check the name returned is ours, and give its alumni count.

OUTPUT
- Bottom line: 2 sentences: how strong this campus is for the role and who competes for its graduates.
- Recommended next step: one action for the visit (who, what, by when) and the number behind it.
- "Campus at a glance": Measure | Value | Unit and window | Read. Rows: total graduates; STEM graduates; job-family graduates (city rank); research index; gender diversity index; early-career [Job title]s in the city who studied here (rank); share of its early-career alumni working in the city.
- "Who hires its graduates": Employer | Early-career alumni [Job title]s | Type. Top 10.
- "Talking points": 3 bullets, each tied to a number above.
- Gaps: no graduates by department or graduation year; no placement or salary outcomes; profiles cover only people Draup tracks. Ask the careers office for its placement report.
- Detail: alumni metros, merged variants.

RULES
- Retention (editable defaults; first match wins): "Thin sample" under 30 alumni profiles (counts only); "Stays local" if 50%+ work in the city; "Moves away" under 25%; "Mixed" otherwise.
- If the listed metro differs from the city I gave, say so.
- Never name, describe or suggest contacting individual alumni.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every university, role, title, city and company I asked about came back in each answer. Use Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Brief me on [University] in [City] for [Role]: graduates, field rank, research and gender indices, early-career [Job title]s who studied there, and the employers and cities its alumni work in.
```

### Follow-ups

- Turn the talking points into a 5-minute opening for the careers-office meeting.
- Compare this university with the 2 universities just above it on the same measures.
- For the top 3 employers of its alumni, draft a graduate pitch that answers what they offer.
- Draft a short partnership proposal for the careers office. Check your Draup licence before publishing Draup data externally.

### Tips

- If most alumni leave the city, a remote-friendly or relocation offer often matters more than a local campus stand.
- Universities often appear under several names (business school, campus); give the common name and let the brief merge variants.
- Ask the careers office for its placement report and compare it with the employer list here.

## Cities producing the most graduates

- **id:** `campus-graduate-cities`
- **What you get:** The areas in one country that produce the most graduates in your field, set against entry-level job postings and junior base pay, with the top universities in the leading areas, so you can pick less contested graduate hubs for campus drives or a campus-led site.
- **Use it when:** You are deciding which cities to run campus drives in, or where a campus-led or graduate-heavy site could go. Use "Top universities for a field" instead when you have already picked the city and need its full campus list, "Compare cities for graduate hiring" when you already have 2–4 named cities (including cities in different countries), "Campus plan for a new hub" once the site is decided, and "Shortlist cities for a new hub" when you are hiring experienced people.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Field or role (e.g. computer science, or Software Development Engineer); Country (e.g. Poland); Entry role (optional) (e.g. Software Development Engineer); Entry-level band (optional) (e.g. 0–2 years required); Candidate cities (optional) (e.g. Kraków, Wrocław); Context (optional) (e.g. 40 graduates a year)

### Detailed prompt

```text
Act as my location and campus strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Field or role: [e.g. computer science, or Software Development Engineer]
- Country: [one country, e.g. Poland]
- Entry role (optional): [the graduate job; default: the role above; if I gave only a field, ask me]
- Entry-level band (optional): [default 0–2 years required]
- Candidate cities (optional): [e.g. Kraków, Wrocław]
- Context (optional): [e.g. "40 graduates a year"]

STEPS
1. Resolve inputs to Draup's exact names. For a role, use its job family from Draup's role record; for a field, match a Draup job family or US-style field of study.
2. Pull graduates by area for the country, filtered to that family or field; keep the top 10 and note the full-list total. Areas can be counties, states or regions: map each candidate city to its area. If it fails, retry with the closest degree major, then the field; name the one used.
3. In one comparison, pull Entry role postings asking the entry-level band across the top 8 plus candidate areas (10 max): a relative posting index (last 12 months). Retry a missing area once with its main city.
4. In one pull, the modelled junior median base pay for Entry role in the top 5 areas, candidate areas and the country.
5. For the top 3 graduate areas, plus the best "Less contested" one, pull universities by graduates in the field. Merge campuses of one university, drop rows from another area and off-field schools, flag mainly online or distance providers; keep 3 per area.

OUTPUT
- Bottom line: 2 sentences: the leading graduate hubs and the least contested one, with its junior pay against the country.
- Recommended next step: one action (who, what, by when) and the data behind it.
- "Graduate hubs": Area | Graduates in the field, latest available | Entry-level posting index, last 12 months | Junior median base pay, local (USD) | Read. Top 8 by graduates.
- "Read" compares graduate rank with posting rank within the areas shown (editable defaults; first match wins): "Not in Draup" if postings are still missing (never ranked); "Thin market" under 5 on the index; "Less contested" if the graduate rank is 2+ places better; "Crowded" if the posting rank is 2+ better; else "Balanced".
- "Universities to approach": University | Area | Graduates in the field. Up to 10 rows, least contested area first.
- Gaps: no graduate trend, internship conversion or graduate migration; check where your hires studied versus work.
- Detail: top-10 graduates, city-to-area mapping, country junior median.

RULES
- Never divide graduates by postings. A count within 10% of the first in its group shares that rank (editable default).
- Show one junior pay figure per area and its % gap to the country. Highest median 25%+ above the lowest: flag it "check locally" (editable default). Identical medians across areas or Low confidence: a placeholder; don't compare on it.
- Label regions, states and counties as such. Flag implausibly small counts for large cities as coverage gaps. Outside the US, for technical fields also check "Engineering" graduates.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, field and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- University data is graduate completions (not a talent pool) using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Experience-band pay has no range of its own.
- The posting index is relative: rank on it only; never quote it as a count or mix it with other totals.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which areas in [Country] produce the most [Field or role] graduates? Rank the top 8 against entry-level [Entry role] postings and junior base pay, name the less contested hubs and the top 3 universities in each leading area.
```

### Follow-ups

- What skills do entry-level [Entry role] postings ask for most in the least contested area?
- Who are the biggest entry-level hirers in the crowded areas?
- Repeat this for a neighbouring country so I can compare graduate hubs across borders.
- Compare all-experience base pay for [Entry role] in the top 3 areas so I can see how pay grows after the first two years. Base pay only: not bonus, equity or total compensation.
- Draft a campus-partnership outreach note for the top university in the least contested area. Check your Draup licence before publishing Draup data externally.

### Tips

- A place where graduate output ranks well ahead of entry-level hiring is often the easiest place to build a graduate pipeline quickly.
- Very low posting counts can mean a small ecosystem rather than an opportunity; check whether graduates there tend to relocate.
- A Draup job family (for example Software Developers) or a degree major (for example Civil Engineering) often gives cleaner graduate counts than a broad field such as Engineering, especially outside the US.
- Graduate areas can be wider than a city (a county, state or region); the answer shows which city sits in which area.

## Compare cities for graduate hiring

- **id:** `campus-compare-cities`
- **What you get:** A side-by-side scorecard for 2–4 candidate cities, in any countries, on field graduates, entry-level postings, junior base pay in USD and the clearest trade-off between them.
- **Use it when:** You have a shortlist of cities, possibly in different countries, and must choose where to hire graduates. Use "Cities producing the most graduates" instead to find candidate cities inside one country, "Split a graduate intake across cities" once the cities are agreed, and "Campus plan for a new hub" once one city is chosen.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Cities (e.g. Wrocław, Kraków, Pune); Role (e.g. Mechanical Engineer); Field of study (optional) (e.g. Engineering); Entry-level band (optional) (e.g. 0–2 years required); Context (optional) (e.g. Fabrikam Manufacturing plans 30 graduate engineers a year from one city)

### Detailed prompt

```text
Act as my location and early-careers analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Cities: [2–4 metro areas in any country, e.g. Wrocław, Kraków, Pune]
- Role: [the main graduate role, e.g. Mechanical Engineer]
- Field of study (optional): [default: the field closest to the role, e.g. Engineering]
- Entry-level band (optional): [default 0–2 years required]
- Context (optional): [e.g. "Fabrikam Manufacturing plans 30 graduates a year"]

STEPS
1. Resolve the cities and the role to Draup's exact names; say which were used. Name the field used (technical roles outside the US: use "Engineering" if computing looks implausibly small).
2. Graduates: field graduates for all cities in one comparison (latest year).
3. Postings: the role's all-level postings for all cities in one comparison (average per month, last 12 months; ×12 = 12-month total). Then per city, the role's entry-level postings by industry, summed incl. no industry (last 12 months); entry-level share = entry-level ÷ 12-month total.
4. Junior pay: the modelled junior-band median for all cities in one comparison, then all-experience median, 10th–90th and confidence; USD at Draup's rates. Classify each junior figure (first match wins): "No junior estimate" (missing, no confidence level, or equal to the all-experience median; show the 10th percentile as "rough floor"); "At the floor" (within 5% of the 10th percentile); "Below the range"; "Within the range".

OUTPUT
- Bottom line: 2 sentences: the easiest graduate market and the main trade-off against the runner-up.
- Recommended next step: one action (who, what, by when) and its number.
- "City scorecard": City | Field graduates, latest year | Entry-level postings, last 12 months (share of all) | Junior pay, USD (classification) | Read. One row per city.
- "What separates them": 3 bullets (volume, competition, cost), each with the gap as a % or a rank.
- Gaps: no graduate migration, offer-acceptance, language or visa data; check campus yield and relocation policy.
- Detail: local pay, exchange rates, confidence, all-level postings, field per city.

RULES
- "Read" (editable defaults; first match wins): "Unknown" if graduates or postings are missing after the retry (rank last); "Thin market" under 60 entry-level postings in 12 months; "Less contested" if its graduate rank beats its entry-level posting rank; "Crowded" if the reverse; "Balanced" otherwise. Postings within 10% share a rank.
- Call a city "lower cost" only when its junior figure (or rough floor) in USD is at least 20% below the dearest city's (editable default). Placeholder pay (confidence Low, identical medians across cities, or 10th = 90th percentile) is shown, never ranked. All cities "At the floor": say the gap compares floors. Salary counts: write "not shown".
- Across countries, graduate gaps under 2× are indicative, not decisive (editable default).
- Take only all-level counts from the comparison: its entry-level figures run on a different basis. Never divide graduates by postings.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Resolve every city and role to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- University data is graduate completions using US field-of-study names, usually without a year; non-US field mapping can be off.
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Cities] for hiring graduate [Role]s: field graduates, entry-level postings and their share, junior base pay in USD, and which city is the easiest graduate market and why.
```

### Follow-ups

- Run the campus plan for the winning city with a target of 30 graduates a year.
- Show the top universities for this field in the two leading cities.
- Who are the top entry-level hirers for this role in each city?
- Add a fourth city in another country and rerun the scorecard.
- Turn the scorecard into a one-slide recommendation for the site steering group. Check your Draup licence before publishing Draup data externally.

### Tips

- Large Indian metros often produce many times the graduates of a European city; weigh competition and cost, not volume alone.
- A city with very few entry-level postings can be an untapped pool or a weak ecosystem; check who the local employers are before deciding.
- Graduate offers are often quoted monthly in Europe and yearly in India; convert to annual base before comparing.

## Split a graduate intake across cities

- **id:** `campus-split-intake`
- **What you get:** A proposed split of a fixed graduate intake across 2–4 cities, built from graduates in the major, entry-level competition and a stretch check, with every adjustment shown.
- **Use it when:** The cities are agreed and you must decide how many graduates each one takes. Use "Compare cities for graduate hiring" instead while you are still choosing the cities, and "Campus plan for a new hub" for the full plan in one city.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Total intake (e.g. 60); Cities (e.g. Wrocław, Pune, Coimbatore); Role (e.g. Electrical Engineer); Degree major (optional) (e.g. Electrical and Electronics Engineering); Max share per city (optional) (e.g. 60%); Minimum cohort (optional) (e.g. 5 graduates per city); Context (optional) (e.g. Pune must take at least 20; Fabrikam Manufacturing already runs a site there)

### Detailed prompt

```text
Act as my early-careers workforce planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Total intake: [graduates per year to place, e.g. 60]
- Cities: [2–4 metro areas, any country, e.g. Wrocław, Pune, Coimbatore]
- Role: [the main graduate role, e.g. Electrical Engineer]
- Degree major (optional): [default: closest to the role, e.g. Electrical and Electronics Engineering]
- Max share per city (optional): [default 60%]
- Minimum cohort (optional): [default 5 graduates per city]
- Context (optional): [e.g. "Pune must take at least 20"]

STEPS
1. Resolve the cities and the role to Draup's exact names; say which were used. Name the major used; if a city returns no graduates, switch every city to the role's job family, then the closest field, and say so.
2. Graduates: graduates in that major for all cities in one comparison (latest year).
3. Competition: the role's postings asking 0–2 years in all cities in one comparison (last 12 months); rank only.
4. Junior pay: the modelled 0–2-year median for all cities in one comparison, with the 10th percentile and confidence; USD at Draup's rates.
5. Allocate (editable defaults; apply in order):
   a. Start: each city's share of the cities' combined graduates.
   b. Cap: no city above Max share; spread the excess over the others by graduates.
   c. Competition: a "Crowded" city (posting rank 2+ places better than its graduate rank) gives a fifth of its share to the best-ranked "Less contested" city (the reverse), if any.
   d. Then apply Context constraints; say what they moved.
   e. Round to whole graduates so the total equals the intake. A city below Minimum cohort goes to zero and its places move to the largest city, unless Context requires it; say so.
6. Stretch check per city: allocation as a share of its graduates in the major.

OUTPUT
- Bottom line: 2 sentences: the proposed split and the one city that limits it.
- Recommended next step: one action (who, what, by when) and its number.
- "Proposed split": City | Graduates in the major, latest year | Competition rank (1 = most postings) | Allocation (share) | Stretch. One row per city, then a total row.
- "Why this split": 3 bullets: starting shares, each adjustment and its size, and each city's junior pay in USD with its position.
- Gaps: no graduate migration, offer-acceptance, academic-calendar or language data; check campus yield and relocation history.
- Detail: start shares, adjustments step by step, local pay, exchange rates, posting comparison.

RULES
- Stretch (editable defaults; first match wins): "Unknown" if graduates are missing (allocate nothing; say so); "Unrealistic" above 5% of the city's graduates in the major; "Stretch" above 2%; else "Comfortable".
- Junior pay position (first match wins): "No junior estimate" if missing or without a confidence level (show the 10th percentile as "rough floor"); "At the floor" if within 5% of the 10th percentile; else the figure. Pay is shown, never used to allocate, unless Context asks.
- Cross-country graduate gaps over 2× are indicative: say so.
- The posting comparison is relative: rank on it, never quote it as a count or divide graduates by it. Postings within 10% share a rank.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city and role to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- University data is graduate completions using US field-of-study names, usually without a year; non-US field mapping can be off.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Experience-band pay is a modelled median with no range of its own.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Split [Total intake] graduate [Role]s across [Cities]: start from graduates in the major, cap any one city, adjust for entry-level competition, round to whole cohorts and flag any city where the number is a stretch.
```

### Follow-ups

- Rerun the split with a maximum of 50% per city and show what moves.
- Build a target-school list for the two cities taking the most graduates.
- Show junior pay for the role in each city and the annual base payroll of this split, in USD.
- Turn the split into a one-slide proposal for the steering group. Check your Draup licence before publishing Draup data externally.

### Tips

- Large Indian metros can dominate a split on graduate volume alone; a cap keeps a smaller site viable as a second cohort.
- A cohort of fewer than about five graduates is hard to run as a programme; folding it into a larger site is often better.
- Revisit the split after the first campus season, using your own offers and acceptances by city.

## Who is hiring entry-level talent

- **id:** `campus-entry-level-demand`
- **What you get:** How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.
- **Use it when:** You are sizing graduate hiring competition, defending a graduate programme budget, or checking whether junior roles in your field are drying up. Use "Internship and graduate-scheme postings" instead when you care about internships and named graduate schemes rather than all entry-level jobs. Use "Track a rival's graduate hiring" for one named competitor. Use "Early-careers brief for leadership" for a one-page roll-up with pay and pipeline.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. Manila); Entry-level band (optional) (e.g. 0–2 years required); Context (optional) (e.g. we plan 25 graduate analysts next year)

### Detailed prompt

```text
Act as my talent-market analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire juniors into, e.g. Data Analyst]
- Place: [a metro area or country, e.g. Manila]
- Entry-level band (optional): [years of experience a posting asks for; default 0–2 years]
- Context (optional): [e.g. "we plan 25 graduate analysts next year"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Total postings for the role in the place, last 12 complete months as an explicit date window: add up the industry breakdown, including postings with no industry.
3. Entry-level postings: the same total, limited to postings asking for the entry-level band.
4. Experience profile, same window: the distribution of years required, with its median. Note how many postings state no requirement (step 2 total minus the sum of this distribution).
5. Trend: repeat steps 2 and 3 for the 12 months before. Work out growth for both.
6. Top 15 employers of entry-level postings, leaving out job portals. Merge a company's local legal-entity or development-centre names into its brand where the name makes it plain, and say which. Label each: in-house employer; IT services or consulting; engineering services or engineering-and-construction contractors; outsourcing or BPO; staffing or recruitment firm; job board (drop job boards); "unclear" if Draup doesn't say.
7. Top 10 entry-level job titles and the top 5 industries for entry-level postings.

OUTPUT
- Bottom line: 2 sentences: how open this market is to juniors and whether that is changing, and what it means for our graduate plan.
- Recommended next step: one action (who does what, by when) and the number behind it.
- "Entry-level market": Measure | Value | Window and unit. Rows: total postings; entry-level postings; entry-level share of all postings; entry-level share of postings that state a requirement; median years required; entry-level growth; total growth.
- "Top entry-level hirers": Company | Entry-level postings, last 12 months | Type. Top 10 after dropping job boards; the rest in Detail.
- Gaps: no applicant volumes, time-to-fill or posted salaries here; check your own graduate offer-acceptance rate and time-to-hire.
- Detail: entry-level titles, entry-level industries, the full years-required distribution.

RULES
- Show both shares: of all postings and of postings that state a requirement. Many postings state none, so the first share understates entry-level openness.
- Call entry-level hiring "shrinking faster than the market" if entry-level growth is 5 or more points below total growth, "outpacing the market" if 5 or more points above, and "in line" otherwise (editable defaults).
- Report growth only when both windows have at least 100 postings (editable default); otherwise show counts only and write "growth not shown" instead of a label.
- Treat outsourcing, BPO and staffing employers as competitors for the same graduates but a different employer pitch; say how many of the top 10 they are.
- Ignore years-required values above 25; they are parsing noise.
- If Context gives a hiring plan, express it as a share of last year's entry-level postings, labelled as a rough market-share check.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "entry-level postings, Nov 2025–Oct 2026"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Place]: what share of postings in the last 12 months ask for 0–2 years, is entry-level hiring growing or shrinking vs the year before, and who are the top 10 entry-level hirers?
```

### Follow-ups

- Which skills do the entry-level postings ask for that experienced postings don't?
- Show junior base pay for this role in the same place.
- Run the same check for this role in two other cities and rank them by entry-level share.
- Turn this into three bullet points for our graduate programme budget case.

### Tips

- If entry-level postings are falling faster than all postings, junior roles may be being redesigned or automated; it is often worth asking hiring managers what changed.
- Outsourcing and IT-services firms often dominate entry-level demand; a sharper employer pitch for graduates can matter more than a higher offer.
- Use explicit date windows when you repeat this check each quarter so the numbers stay comparable.

## Track a rival's graduate hiring

- **id:** `campus-rival-graduate-hiring`
- **What you get:** Whether one competitor is hiring more or fewer juniors than a year ago, measured against its overall hiring, plus the entry-level titles, skills and cities behind the change.
- **Use it when:** A competitor has launched, grown or cut a graduate programme near you, or you are benchmarking your campus plans against one rival. Use "Who is hiring entry-level talent" instead to see every employer hiring juniors into a role.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Rival company (e.g. fabrikamservices.com); Place (optional) (e.g. Poland); Role (optional) (e.g. Software Development Engineer); Cities (optional) (e.g. Kraków, Wrocław, Poznań); Entry-level band (optional) (e.g. 0–2 years required)

### Detailed prompt

```text
Act as my competitive-intelligence analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rival company: [website, e.g. fabrikamservices.com]
- Place (optional): [a country or metro area, e.g. Poland; default: worldwide]
- Role (optional): [limit to one role, e.g. Software Development Engineer; default: all roles; services firms often title juniors "analyst" or "consultant"]
- Cities (optional): [up to 3 metro areas to compare, e.g. Kraków, Wrocław, Poznań]
- Entry-level band (optional): [default 0–2 years required]

STEPS
1. Find the company by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Resolve Place, Role and Cities to Draup's exact names. Say which names were used.
2. Windows: the last 12 complete months and the 12 months before, as explicit date windows.
3. The rival's postings (in the place, and for the role if given) in each window, for all levels and for the entry-level band: add up the industry breakdown each time, including no industry. Work out the entry-level share and both growth rates.
4. Top 10 entry-level job titles in the latest window.
5. Top 10 skills in its entry-level postings in the latest window, each as a share of its entry-level postings.
6. If I gave Cities: its entry-level postings in each city, latest window, and their share of its entry-level total.
7. Market baseline, only if I gave a Role: the role's entry-level share in the place across all employers, latest window.
Steps 6–7 are extras: near 12 lookups, run step 7 first and offer the rest.

OUTPUT
- Bottom line: 2 sentences: what the rival is doing with junior hiring and what it means for our graduate pipeline.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Junior hiring at [Rival]": Measure | Latest 12 months | Previous 12 months | Change. Rows: all postings; entry-level postings; entry-level share; verdict.
- "What they hire juniors for": the top 5 titles and top 5 skills with counts or shares, one line each; then the city split.
- Gaps: postings are not hires; no intake sizes, pay or university links here; check campus events and offers you have lost to this rival.
- Detail: full title and skill lists, city counts, the market baseline.

RULES
- Verdict (editable defaults; first match wins): "Too thin to call" if the latest window has under 50 entry-level postings (only the earlier window under 50: give the verdict, marked "small base"); "Shifting toward juniors" if entry-level growth is 5 or more points above all-level growth; "Shifting away from juniors" if 5 or more points below; "In line with its overall hiring" otherwise. Always state the direction (up or down).
- Titles containing "senior", "lead", "principal" or "manager" inside the entry-level slice usually reflect a low stated minimum: list them separately.
- If Draup lists regional units of the same brand, use the one I confirm; never add them up without asking.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, role and city I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Take a role's skills from job postings (counted); never from the role description's skill list.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Is [Rival company] hiring more or fewer juniors in [Place]? Entry-level postings this year vs last against its total postings, plus its top entry-level titles, skills and cities.
```

### Follow-ups

- Compare this rival's junior hiring with a second competitor over the same windows.
- Which universities do early-career people at this rival come from?
- Show who else hires juniors into this role in the same place, so I can see this rival's share.
- Write a short internal note for our campus team on how to respond to this rival.

### Tips

- A rival cutting junior postings in line with its overall hiring is usually a budget story; cutting them faster often signals a change in how work is staffed.
- Entry-level titles show the programme names a rival uses; students often search for those exact words.
- Rerun this each quarter with explicit date windows so the comparison stays clean.

## Junior pay benchmark

- **id:** `campus-junior-pay`
- **What you get:** Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists.
- **Use it when:** You are setting graduate or junior offer bands, or checking whether your entry salaries compete. Use "Campus plan for a new hub" instead when junior pay is one input to a wider site decision. Use "Benefits offered to juniors" for the rest of the graduate package. Use "Check our graduate offer package" to test one draft offer against pay, benefits and rivals at once.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, DEI & Early Careers
- **Time:** 1–2 min
- **Inputs:** Roles (e.g. Data Analyst, Software Development Engineer, Business Analyst); Places (e.g. Kraków (or, for one role: Kraków, Warsaw, Manila, Bengaluru, Mexico City)); Junior band (optional) (e.g. 0–2 years); Our current offer (optional) (e.g. PLN 7,000 a month in Poland; INR 6 lakh a year in India)

### Detailed prompt

```text
Act as my total-rewards analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [1–4 roles, e.g. Data Analyst, Software Development Engineer, Business Analyst]
- Places: [one place for several roles, or up to 5 for one role, e.g. Kraków]
- Junior band (optional): [default 0–2 years]
- Our current offer (optional): [e.g. PLN 7,000 a month in Poland; INR 6 lakh a year in India]

STEPS
1. Resolve every role and place to Draup's exact names and say which were used. Keep to 4 roles × 1 place or 1 role × 5 places; offer to continue.
2. Pull all-experience base pay for each role and place: median, 10th and 90th percentiles, confidence level, currency, Draup's exchange rate and reported salaries (fetch per place if the view omits them, else "not shown").
3. Pull the modelled median for the junior band for the same roles and places.
4. Classify each junior figure (first match wins):
   - "No junior estimate": the role or place is missing from the junior answer, or the junior figure equals the all-experience median exactly.
   - "At the floor": the junior figure is within 5% of the all-experience 10th percentile (editable default).
   - "Below the range": the junior figure is under the all-experience 10th percentile.
   - "Within the range": anything else.
5. If I gave our current offer (one per country if needed), convert it to annual base in local currency (show the maths) and compare it with the junior figure or rough floor. Over 30% apart (editable default): say to check the role match and recent local offers first.

OUTPUT
- Bottom line: 2 sentences: the junior pay level for the main role (local and USD) and whether our offer, if given, competes.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Junior pay": Role, place | Junior median, 0–2 yrs (local, USD) | All-experience median (local) | 10th–90th, all experience (local) | Read (classification and confidence).
- "Our offer" (if given): one line per role: offer vs junior median, as a % difference.
- Gaps: no bonus, allowances or sign-on; no posted graduate salaries; Draup's junior figure is modelled, not surveyed; check your last cycle's offers, declines and reasons.
- Detail: salary counts, confidence and update dates per row.

RULES
- Never show the all-experience 10th percentile as junior pay. Where there is no junior estimate, show the 10th percentile labelled "rough floor (all experience)".
- Mark a row "indicative" (not for advice) if confidence is LOW, fewer than 30 salaries are reported (editable default), several places share the identical median, or the 10th and 90th percentiles are equal, implausibly far apart, or implausibly close (90th under 1.5× the 10th; editable default).
- Compare places in USD at Draup's rates; cost of living is not included.
- Round local figures to 3 significant figures in tables.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, PLN, 0–2 years, modelled"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Junior base pay (0–2 years) for [Roles] in [Places]: modelled junior median in local currency and USD, all-experience median and 10th–90th range, confidence, and where Draup has no junior estimate.
```

### Follow-ups

- Show the same roles at 3–5 years so I can see the first promotion step.
- Compare junior pay for this role across three cities in USD.
- How many entry-level postings does this role get in the same place?
- Draft a short note to hiring managers explaining the proposed graduate band. Check your Draup licence before publishing Draup data externally.

### Tips

- If Draup's junior figure sits on the 10th percentile, treat it as a rough floor rather than a target: some entry offers in the market are likely lower, so check recent local offers.
- Junior estimates are often missing for niche roles; a broader sibling role frequently has one.
- Convert monthly offers to annual base before comparing; many countries quote graduate pay monthly.

## Benefits offered to juniors

- **id:** `campus-junior-benefits`
- **What you get:** The benefits named most often in entry-level postings for a role and place, set against postings at all levels, so you can shape the graduate offer beyond base pay.
- **Use it when:** You are designing or refreshing a graduate or intern package. Use "Benefits rivals advertise for a role" instead for benefits across all experience levels, and "Junior pay benchmark" for base pay. Use "Check our graduate offer package" to test one draft offer end to end.
- **Best for:** Total Rewards & Compensation, DEI & Early Careers, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Software Development Engineer); Place (e.g. Bengaluru); Entry-level band (optional) (e.g. 0–2 years required); Our current graduate benefits (optional) (e.g. health insurance, learning budget, relocation support)

### Detailed prompt

```text
Act as my total-rewards analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire graduates into, e.g. Software Development Engineer]
- Place: [a metro area or country, e.g. Bengaluru]
- Entry-level band (optional): [years a posting asks for; default 0–2 years]
- Our current graduate benefits (optional): [e.g. health insurance, learning budget, relocation support]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Posting totals for the role in the place, last 12 months, for the entry-level band and for all levels: add up the industry breakdown each time, including postings with no industry.
3. Benefits named in the entry-level postings and in all postings for the same role and place (two lists).
4. Clean both lists the same way: merge variants of one benefit and drop junk. Outside the US, flag US-only items (e.g. health savings or flexible spending accounts) as likely tagging errors and leave them out. Use benefit names only, never their descriptions.
5. Turn each count into a share of its band's postings from step 2, and work out the ratio: junior share ÷ all-level share.
6. If I listed our current benefits, match each one to the cleaned list.

OUTPUT
- Bottom line: 2 sentences: the benefits graduates are most likely to compare us on, and the one that stands out for juniors.
- Recommended next step: one action (e.g. "rewards lead to add the stand-out benefit to the graduate offer letter before the spring intake") and the number behind it.
- "Benefits in entry-level postings": Benefit | Junior share | All-level share | Ratio | Read. Top 10 by junior share.
- "Shape the offer": 3 bullets: what to keep, add or say louder in adverts; mark what we already offer.
- Gaps: postings show benefits employers mention, not what they provide or its value; many postings name none; no benefit costs here. Check your own offer-decline reasons.
- Detail: both cleaned lists with counts, posting totals per band, removed items.

RULES
- "Read" (editable defaults; first match wins): "Too rare to read" if the junior share is under 1% (Detail only); "Stands out for juniors" if the ratio is 1.25 or more; "Less common for juniors" if 0.8 or less; "Same at all levels" otherwise.
- Tag the 3 highest junior shares "table stakes", whatever their Read.
- Compute shares only when the entry-level band has at least 200 postings (editable default); otherwise show counts and say the sample is thin.
- A posting counts once for every benefit it names, so shares don't add to 100%. Never present a share as "X% of employers offer".
- Equity, bonus and allowance mentions are benefits named in adverts, not pay data: keep them out of base-pay comparisons.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "share of entry-level postings, last 12 months, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators before counting where the data allows.
- Benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which benefits do entry-level [Role] postings in [Place] mention most? Show junior vs all-level shares, flag benefits that stand out for juniors, and compare with [Our current graduate benefits].
```

### Follow-ups

- Run the same comparison for a second city where we hire graduates.
- Show junior base pay for this role in the same place so I can see the whole graduate offer.
- Turn the 'Shape the offer' bullets into a one-page graduate package proposal for hiring managers.
- Draft the benefits section of our graduate advert from the table-stakes and stand-out items. Check your Draup licence before publishing Draup data externally.

### Tips

- Learning and training benefits often appear in junior postings as often as health cover; graduates tend to read them as a career signal.
- A benefit that stands out for juniors in one city is often a cheap way to differentiate a graduate offer there.
- Many postings name no benefits at all, so treat small differences between shares as noise.

## Check our graduate offer package

- **id:** `campus-offer-check`
- **What you get:** A verdict on your graduate offer in one place: base pay against the junior market figure, the benefits juniors see most in postings, and where named rivals score weakest on pay, growth and flexibility, with three concrete changes.
- **Use it when:** You have a draft graduate offer and want one answer on whether it competes before offers go out. Use "Junior pay benchmark" instead for pay bands across several roles or places, "Benefits offered to juniors" for the full benefits analysis, and "Graduate pitch against rival employers" when you need campus messages rather than an offer review.
- **Best for:** Total Rewards & Compensation, Talent Acquisition Leader, DEI & Early Careers
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. Atlanta); Our offer (e.g. USD 72,000; health insurance, retirement match, learning budget); Rivals (optional) (e.g. northwindservices.com, northwindbank.com)

### Detailed prompt

```text
Act as my total-rewards analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the graduate role, e.g. Data Analyst]
- Place: [a metro area or country, e.g. Atlanta]
- Our offer: [annual base and main benefits, e.g. USD 72,000; health insurance, retirement match, learning budget]
- Rivals (optional): [up to 2 websites of employers you lose graduates to, e.g. northwindservices.com, northwindbank.com]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used.
2. Pay: all-experience base pay (median, 10th–90th, confidence, salary count or "not shown") and the modelled 0–2-year median (editable default).
3. Junior figure (first match wins): "No junior estimate" if missing or equal to the all-experience median; "At the floor" if within 5% of the 10th percentile (editable default); "Below the range" if under it; "Within the range" otherwise. Give our offer's % gap to it in annual local base (no estimate: to the 10th percentile, labelled "rough floor").
4. Benefits: 0–2-year postings for the role in the place, last 12 months (sum the industry breakdown, including no industry), and the benefits they name; merge variants, drop junk and, outside the US, US-only items. Top 10 as shares; mark ours.
5. Rivals, if given: find each by website; if the name returned is another organisation, a subsidiary or a loose name match, retry once by name and ask me. Keep only each company-level brand index, review count, and the Compensation, Career Advancement, Learning & Skill Development and Work Design & Flexibility sub-scores.
6. Verdicts (editable defaults; first match wins): base "Competitive" if at or above the market figure, "Close" if up to 5% below, "Behind" otherwise; against a rough floor or an "At the floor" figure, "Below floor: check locally" instead of "Behind". Over 30% apart: check the role match first. Each top-5 benefit we lack is a "Gap".

OUTPUT
- Bottom line: 2 sentences: whether the package competes and the biggest change.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Offer check": Element | Market (unit, window) | Ours | Gap | Verdict. Rows: base pay; top 5 benefits; each rival's weakest of the four sub-scores.
- "What to change": 3 bullets: pay, a benefit, and a message tied to a rival weakness.
- Gaps: no bonus, sign-on or equity values; benefits are mentions, not provision. Check last cycle's offer declines.
- Detail: pay range, salary counts, cleaned benefits list, rival sub-scores.

RULES
- Pay is "indicative" (not for advice) if confidence is Low, under 30 salaries, or the 10th equals the 90th.
- Benefit shares need 200+ junior postings (editable default), else counts only, marked "small base".
- A sub-score is "weak" only 0.5+ below its company's index; within 0.3 is a tie; never base a message on a directional score.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, place and company I asked about came back in each answer. Use Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings cover about the last 12 months unless I give dates.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Check our graduate offer for [Role] in [Place] ([Our offer]) against Draup's junior base pay, the top benefits in junior postings and [Rivals]' brand weak spots. Base pay only.
```

### Follow-ups

- Rerun the check for a second city where we also hire graduates.
- Draft the offer-letter paragraph that describes our benefits, leading with the ones juniors see most.
- Show junior pay for two adjacent roles we could use as a fallback title.
- Draft a graduate careers-page section on our package. Check your Draup licence before publishing Draup data externally.

### Tips

- When junior pay sits at the bottom of the range, a small base increase can move an offer from the floor to the middle of what juniors see.
- Benefits that most junior postings name are table stakes; a benefit few postings name is often the better message.
- Base pay only: not bonus, equity or total compensation. Add your own sign-on and relocation figures before deciding.

## Skills employers want from juniors

- **id:** `campus-entry-skills`
- **What you get:** The skills that junior postings for a role ask for compared with experienced postings, as shares of postings, so you can see which skills a graduate programme must teach and which come later.
- **Use it when:** You are designing a graduate academy, a campus curriculum partnership or junior interview criteria. Use "Who is hiring entry-level talent" instead when you need the size and trend of entry-level demand rather than its content. Use "Write a graduate job advert" when you want the advert itself.
- **Best for:** L&D & Skills, DEI & Early Careers, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cyber Security Analyst); Place (e.g. United States); Junior band (optional) (e.g. 0–2 years required); Experienced band (optional) (e.g. 5 or more years required); Context (optional) (e.g. our graduate academy runs 12 weeks and covers networking and Python)

### Detailed prompt

```text
Act as my early-careers skills analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire juniors into, e.g. Cyber Security Analyst]
- Place: [a metro area or country, e.g. United States]
- Junior band (optional): [years required in the posting; default 0–2 years]
- Experienced band (optional): [default 5 or more years]
- Context (optional): [e.g. "our graduate academy runs 12 weeks and covers networking and Python"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used (e.g. Cybersecurity Analyst → Cyber Security Analyst; United States → United States of America).
2. Count postings in each band for the role and place, last 12 months: add up the industry breakdown, including postings with no industry.
3. Pull the top 15 skills asked for in junior postings and the top 15 in experienced postings, with posting counts.
4. Turn every count into a share of its band's postings (step 2). For skills that appear in only one top-15 list, mark the other share "below top 15".
5. Classify each skill (editable defaults; first match wins):
   - "Junior entry ticket": junior share is 3 or more points higher than experienced share, or the skill is in the junior top 15 only.
   - "Grows with experience": experienced share is 5 or more points higher.
   - "Baseline": everything else (asked at every level).
6. Pull the top 8 soft skills for junior postings and drop obvious extraction noise (e.g. "Improvisation" for an analyst role).

OUTPUT
- Bottom line: 2 sentences: what juniors must bring on day one versus what they can learn on the job, and what that means for our graduate programme.
- Recommended next step: one concrete action (e.g. "L&D lead to add triage practice to week 2 of the academy") and the single number that justifies it.
- "What juniors are asked for": Skill | Junior share of postings | Experienced share | Gap, points | Type. Top 12, Junior entry tickets first.
- "Build into the programme": 3 bullets, each naming a skill, its junior share and how to cover it (classroom, project, certification); compare with Context if given.
- Gaps: no proficiency levels in postings and no reliable education requirements; check your own junior performance reviews for the skills that predict success.
- Detail: both full top-15 lists with counts, the soft-skill list, and the posting totals per band.

RULES
- A posting counts once for every skill it lists, so shares don't add to 100%.
- Compute shares only when a band has at least 200 postings (editable default); otherwise show counts and say the sample is thin.
- Don't report education or degree requirements from postings; they are not reliable here.
- Skill names keep Draup's wording; merge only obvious duplicates and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "share of junior postings, last 12 months, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare skills in junior (0–2 years) vs experienced (5+ years) postings for [Role] in [Place], as % of postings: which skills juniors must already have, which come later, and what our graduate programme should teach.
```

### Follow-ups

- Which certifications appear most in junior postings for this role? Merge spelling variants first.
- Run the same comparison for a second role our graduates move into after two years.
- Turn the programme bullets into a 12-week graduate academy outline.
- Which degrees feed this role in the same place?

### Tips

- Skills that juniors are asked for more often than seniors are often the hands-on tasks teams hand to new starters; they make good first projects.
- Run the experienced band as well even if you only hire graduates: it shows what your promotion criteria will need in two to three years.
- Use the same bands every time you rerun this so the shares stay comparable.

## Write a graduate job advert

- **id:** `campus-graduate-advert`
- **What you get:** A ready-to-edit graduate or intern advert grounded in entry-level postings for the role: the title students search for, must-have and nice-to-have skills with their market shares, and an eligibility line that names adjacent degrees.
- **Use it when:** You are opening a graduate or intern role and want an advert that reflects what the market asks juniors for. Use "Skills employers want from juniors" instead when you need the full junior-versus-experienced skills analysis rather than the advert.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. United Kingdom); Programme (e.g. graduate programme (or summer internship)); Our company (e.g. Northwind Health); What we offer (optional) (e.g. two-year rotation, mentoring, hybrid working)

### Detailed prompt

```text
Act as my early-careers recruitment copywriter. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Role: [the job graduates or interns join, e.g. Data Analyst]
- Place: [a metro area or country, e.g. United Kingdom]
- Programme: [graduate programme or internship, e.g. graduate programme]
- Our company: [e.g. Northwind Health — skip if you ran the start-here prompt]
- What we offer (optional): [your own facts only, e.g. "two-year rotation, mentoring, hybrid working"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used. From Draup's role record take the description, responsibilities and job family (not its skill list).
2. Entry-level postings (0–2 years required) for the role in the place, last 12 months: add up the industry breakdown, including postings with no industry.
3. Top 10 job titles and top 12 skills in those postings; skills as a share of the step 2 total.
4. Degree majors with the most graduates linked to the role's job family in the place (latest year). Sort into Core (named for the work) and Adjacent (feeds the role after some training); leave out majors with no clear link and say so.
5. Write the advert (about 250 words): title; a two-line opening; "What you'll do" (4 bullets rewritten from the responsibilities for a first job); "What you'll bring" (must-haves); "Nice to have"; "Who can apply" (Core and Adjacent majors, plus "or equivalent experience"); "What we offer" from my input only. For an internship, say who is eligible and leave the dates as "[add]".

OUTPUT
- Bottom line: 2 sentences: the title and the 3 skills the advert leads with, and why.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "The advert": ready to paste.
- "Why these choices": Skill or title | Share or count, entry-level postings | Used as (title, must-have, nice to have, left out). Up to 10 rows.
- Gaps: no posted pay, applicant volumes or conversion data; check the advert against your job architecture and pay band before posting.
- Detail: full title, skill and majors lists.

RULES
- Must-have = in at least 30% of entry-level postings, up to 5; nice to have = 10–29.9%; under 10% is left out (editable defaults). If step 2 finds under 100 postings, use the top 4 skills as must-haves and say the sample is thin.
- Pick the title from the top entry-level titles; offer a "junior", "graduate" or "trainee" variant as an alternative if one is in the top 10. Never use titles containing "senior", "lead" or "manager".
- Use neutral, inclusive wording: no gendered or age-coded words (e.g. "young", "digital native"); write "graduates and early-career applicants". Add no experience requirement above the band and no degree-grade cut-off.
- Never copy wording from real job adverts, and never invent pay, benefits or facts about our company; write "[add]" where I gave nothing.
- End with: "Check your Draup licence before publishing Draup data externally."

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Don't report education requirements from postings.
- Take skills from entry-level postings (counted); never from the role description's skill list.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Write a [Programme] advert for [Role] in [Place] at [Our company]: the title students search for, must-have skills from entry-level postings, nice-to-haves, and who can apply, including adjacent degrees.
```

### Follow-ups

- Write an 80-word version for a careers-fair flyer and a LinkedIn post. Check your Draup licence before publishing Draup data externally.
- Rewrite the advert as a summer internship in the same team. Check your Draup licence before publishing Draup data externally.
- Which benefits do entry-level postings for this role mention most, so I can fill in what we offer?
- Which universities produce the most graduates in the Core majors here?

### Tips

- Titles that match what students type, such as the plain role name or a "junior" variant, often beat creative programme names in job-board search.
- Naming adjacent degrees in the eligibility line often widens a graduate pool more than relaxing skill requirements.
- Ask hiring managers to cut must-haves to the few they actually test for; long lists tend to put off strong applicants.

## Internship and graduate-scheme postings

- **id:** `campus-intern-postings`
- **What you get:** How much of a role's hiring in a place is internships, which employers run the most internships and graduate schemes, and the intern titles they use, with job boards and training providers separated out.
- **Use it when:** You are benchmarking your internship programme or graduate scheme against the market, or planning internship volumes. Use "Who is hiring entry-level talent" instead for all junior jobs, not just internships and schemes, and "When to open graduate applications" for the months employers post them.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. United Kingdom); Scheme words (optional) (e.g. graduate scheme, graduate programme, trainee); Context (optional) (e.g. we take 15 summer interns and convert about half)

### Detailed prompt

```text
Act as my early-careers market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the role your interns or graduates join, e.g. Data Analyst]
- Place: [a metro area or country, e.g. United Kingdom]
- Scheme words (optional): [phrases employers use, e.g. graduate scheme, graduate programme, trainee; default: graduate scheme, graduate programme, graduate program]
- Context (optional): [anything else, e.g. "we take 15 summer interns and convert about half"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used. Look up the role's job family in Draup's role record (e.g. Data Analyst → Business Intelligence & Analytics).
2. Work-type mix for the role in the place, last 12 months: full-time, contract, intern, part-time, temporary, freelance and not stated. Work out the intern share of postings that state a work type, and the not-stated share.
3. Top 15 employers posting internships for the role, leaving out job portals.
4. Top 10 intern job titles in the role's job family in the place: titles containing "intern", "internship" or "trainee".
5. If I gave scheme words (or by default), the top 15 employers whose postings in the place mention them (all roles, not just this one), leaving out job portals.
6. Label every employer in steps 3 and 5: direct employer; job board or aggregator (drop it); graduate-recruitment agency; apprenticeship or training provider; staffing firm.

OUTPUT
- Bottom line: 2 sentences: how big the internship market is for this role here and who sets the pace.
- Recommended next step: one concrete action (who does what, by when) and the single number that justifies it.
- "Internship market": Measure | Value | Window and unit. Rows: all postings for the role; intern postings; intern share of postings with a stated work type; share with no stated work type; postings mentioning the scheme words.
- "Who runs internships and schemes": Company | Intern postings | Scheme postings (all roles) | Type. Top 10 direct employers first; then one line naming the agencies and training providers.
- "Intern titles": the top 5 titles with counts, one line.
- Gaps: no conversion rates, stipends, seasonality or applicant volumes; check your own intern-to-hire conversion and acceptance rates.
- Detail: the full work-type split, all employers with their labels, the full title list.

RULES
- Most postings state no work type, so present the intern share as "at least X% of postings with a stated work type", never as a share of all postings.
- In some countries apprenticeship and training providers advertise heavily as "intern" or "trainee"; keep them out of the direct-employer ranking and count them separately.
- Scheme-word matches count postings that mention the phrase anywhere, which can include adverts for experienced roles; call this "postings mentioning", not "graduate schemes".
- Merge duplicate employer names (regional entities of one company) and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "intern postings, last 12 months"; "share of postings with a stated work type, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Internships for [Role] in [Place], last 12 months: intern share of postings with a stated work type, top 10 employers posting internships, common intern titles, and who advertises [Scheme words] — job boards and training providers flagged.
```

### Follow-ups

- Which of these direct employers also post the most entry-level jobs for this role?
- Show junior base pay for this role in the same place so we can set intern-to-graduate offers.
- Run the same view for a second country where we run internships.
- Draft a one-page internship benchmark for our early-careers committee. Check your Draup licence before publishing Draup data externally.

### Tips

- Graduate job boards and recruitment agencies often top scheme-word searches; the direct-employer list underneath is usually the real benchmark.
- Intern titles show how competitors brand their programmes; reuse the wording students search for.
- Pull this twice a year, before your intern recruiting season and after, to see who entered the market.

## When to open graduate applications

- **id:** `campus-application-calendar`
- **What you get:** A month-by-month read, per country, of when employers post graduate, intern and entry-level jobs for your role, so you can time application launches before the peak rather than after it.
- **Use it when:** Each year before you fix graduate and intern launch dates, especially when you recruit in several countries with different cycles. Use "Internship and graduate-scheme postings" instead for who runs schemes and how big the internship market is, "Who is hiring entry-level talent" for the employers competing for juniors, and "When to time our hiring waves" to phase all-level hiring for one role in one place.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Graduate role (e.g. Software Development Engineer); Countries (e.g. United States of America, United Kingdom, India); Scheme words per country (optional) (e.g. US: new grad, intern, entry level; UK: graduate, intern, placement; India: fresher, trainee, intern); Our current timing (optional) (e.g. US September; UK October; India August); Context (optional) (e.g. Northwind Health hires 45 graduates a year across three countries)

### Detailed prompt

```text
Act as my early-careers market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Graduate role: [the role graduates or interns join, e.g. Software Development Engineer]
- Countries: [up to 3, e.g. United States of America, United Kingdom, India]
- Scheme words per country (optional): [words in graduate and intern titles, e.g. "US: new grad, intern, entry level; UK: graduate, intern, placement; India: fresher, trainee, intern"; blank = graduate, intern, internship, trainee]
- Our current timing (optional): [the month applications open, e.g. "US September; UK October; India August"]
- Context (optional): [skip if you ran the start-here prompt]

STEPS
1. Resolve the role and countries to Draup's exact names and say which were used. Window: the 24 most recent complete months, as explicit dates. First pass: 3 countries (about 10 lookups).
2. Per country, three monthly series for the role: (a) all postings; (b) postings asking for 0–1 years (editable default); (c) postings with the scheme words in the title. Re-sort each by month: Draup ranks months by count.
3. Each month: scheme share = (c) ÷ (a); entry share = (b) ÷ (a).
4. Season index per calendar month = its scheme share averaged over both years ÷ the 12-month average share. Repeat for entry share as a cross-check.
5. Label each country (editable defaults; first match wins):
   - "Too thin to call": scheme series under 50 postings a month on average; use the entry series instead, and stop if that is also under 50.
   - "Clear season": 2+ consecutive months at 1.25 or more.
   - "Mild season": any month at 1.15 or more.
   - "No posting season": otherwise.
   Peak window = consecutive months at 1.15+ around the highest month; quiet window = months at 0.85 or less.
6. A second run of months at 1.15+ at least 3 months from the peak window is a "second peak": show both. If the highest month differs by more than one month between the two years and no second peak explains it, call the season "unstable".
7. If I gave Our current timing, compare it with the nearest peak: "Ahead" (1–2 months before it starts), "On time" (its first month), "Late" (later inside it) or "Off-season".
8. Volume: scheme postings, latest 12 months vs the 12 before, as growth %, beside all-posting growth.

OUTPUT
- Bottom line: 2 sentences: when each country's graduate posting season peaks and whether our launch dates catch it.
- Recommended next step: one action (who moves which launch date, by when) and the index behind it.
- "Posting season by country": Country | Peak window(s) (highest index) | Quiet window | Label | Our timing.
- "Volume": one line per country: scheme postings, latest 12 months, growth vs prior 12, against all-posting growth.
- Gaps: posting dates show when adverts go live, not deadlines, assessment centres or offers. A flat profile can mean hiring runs through campus drives without public adverts. Check your application volumes and career-service calendars.
- Detail: monthly series and shares per country, in month order; both index tables.

RULES
- Rank months on shares, never raw counts.
- Title words can catch unrelated titles; if a month's scheme count spikes 50%+ above both neighbours, pull that month's top titles once and drop the noise.
- A month with data in only one year is marked "one year only".
- Never turn the index into a number of hires.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check that every role and country came back in each answer. A missing row means Draup didn't recognise the name or has no data, not zero: retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 420 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Graduate role] in [Countries], show by month over 24 months when graduate, intern and 0–1-year postings peak as a share of all postings, label each country's season and compare it with [Our current timing].
```

### Follow-ups

- For the country with the clearest season, list the top 10 employers posting graduate and intern roles in its peak months, leaving out job boards.
- Repeat the calendar for our second graduate track, Data Analyst, and say whether its season differs from software.
- Turn the result into a one-page campus calendar for the early-careers team with launch, close and assessment dates per country. Check your Draup licence before publishing Draup data externally.
- Rerun with the entry band set to 0–2 years and say whether the peak months move.

### Tips

- Launching applications a month before the posting peak often catches strong candidates before rival deadlines close.
- Agree scheme words per country with local recruiters first; the words employers use for graduate roles differ a lot between markets.
- A flat profile does not mean there is no season: it often means hiring runs through university career services, so ask campus partners for their calendars.
- Rerun each year; posting seasons can shift when large employers move their own dates.

## Schools early-career hires come from

- **id:** `campus-feeder-schools`
- **What you get:** The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses.
- **Use it when:** You want campus targets based on where working juniors really studied, or to see a competitor's campus pipeline. Use "Top universities for a field" instead when you only need graduate volumes by university. Use "Brief me before a campus visit" for one named university.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Job title (e.g. data analyst); Place (e.g. Warsaw); Company (optional) (e.g. a competitor's website, e.g. contososervices.com); Experience band (optional) (e.g. 0–3 years); Field of study (optional) (e.g. Business)

### Detailed prompt

```text
Act as my campus sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [the title people hold, e.g. data analyst; consulting firms often use "analyst" or "consultant"; add a local-language title if common, e.g. "analityk danych"]
- Place: [a metro area or country, e.g. Warsaw]
- Company (optional): [a competitor's website, e.g. contososervices.com]
- Experience band (optional): [total years of experience; default 0–3 years]
- Field of study (optional): [for the graduate comparison, e.g. Business; default: the field closest to the title]

STEPS
1. Resolve Place to Draup's exact name. If I gave a company, find it by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Say which names were used.
2. Pull the schools of current profiles holding the title in the place (at the company, if given) with total experience in the band; keep the top 15 after cleaning.
3. Clean the list: merge campus, faculty, translated and renamed variants of one university; move schools (including India's junior and coaching colleges), bootcamps, training and online courses to a separate line, and affiliating universities and exam boards (degree bodies, not campuses) to another.
4. Pull the place's universities with the most graduates in the matching field (latest year).
5. Read (editable defaults; first match wins): "Out-of-area" = not in the place's graduate list; "Under-tapped" = top 10 for field graduates, outside the top 15 for profiles (check it isn't mainly online); "Over-performer" = top 5 for profiles, outside the top 10 for graduates; "Steady" otherwise.

OUTPUT
- Bottom line: 2 sentences: the top 3 feeder schools and the clearest under-tapped campus.
- Recommended next step: one action (who, what, by when) and its number.
- "Where early-career [Job title]s studied": School | Early-career profiles | Share of the cleaned top-15 profiles | Field graduates, latest year | Read. Top 10.
- "Other routes in": one line on bootcamps and other non-degree routes.
- Gaps: profiles are self-reported and cover only people Draup tracks; no graduation year or degree level; check your own hires' schools and performance.
- Detail: schools 11–15, merged variants.

RULES
- Shares are within this cleaned list only; never divide them by graduate numbers.
- Under 30 profiles in the cleaned top 15 (editable default): counts only, no shares; then rerun once without the company filter (or with a wider band) and show both.
- Never infer nationality, ethnicity or any other trait from school names or locations.
- In non-English-speaking countries, run the local-language title too if the English title returns few profiles, and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- School breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where did early-career [Job title]s in [Place] (optionally at [Company]) study? Top 15 schools by profiles with 0–3 years' experience, compared with each university's field graduates, flagging under-tapped campuses.
```

### Follow-ups

- Run the same list for all experience levels so I can see whether the feeder schools have changed.
- Now run it for a second competitor and show which schools both recruit from.
- Which employers do early-career people in this role in the same place work for now?
- Draft a short email to the under-tapped university's careers office proposing a partnership. Check your Draup licence before publishing Draup data externally.

### Tips

- An under-tapped university with large graduate output is often the cheapest campus win: competitors have not built a pipeline there yet.
- A competitor filter often gives small counts; treat it as a direction, not a ranking.
- School names arrive in many spellings and languages; check the merged list before sharing it.

## Where early-career talent works now

- **id:** `campus-early-career-employers`
- **What you get:** The employers and cities where people with 0–3 years in a role currently work, so you know who you compete with for graduates and where to recruit juniors with a first job behind them.
- **Use it when:** You are mapping competitors for graduate talent or sourcing juniors with one to three years' experience. Use "Schools early-career hires come from" instead when you need the universities behind the same people. Use "Brief me before a campus visit" to see where one university's alumni work.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Job title (e.g. mechanical engineer); Place (e.g. Pune, or a country such as Germany); Experience band (optional) (e.g. 0–3 years); Our company (optional) (e.g. Fabrikam Manufacturing)

### Detailed prompt

```text
Act as my early-careers sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [the title people hold, e.g. mechanical engineer; add a local-language title if common, e.g. "Maschinenbauingenieur"]
- Place: [a metro area or country, e.g. Pune, or Germany]
- Experience band (optional): [total years of experience; default 0–3 years]
- Our company (optional): [your employer, e.g. Fabrikam Manufacturing — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact metro-area or country name and say which was used (e.g. Pune → Pune Area, India).
2. Pull the current employers of profiles holding the title in the place with total experience in the band. The list is long: keep the top 15 after merging duplicate and regional names of one company (say which you merged).
3. Label each employer: in-house employer (and its industry); IT services, consulting or engineering services; outsourcing or BPO; staffing firm; public body or university. Mark our own company if it appears.
4. If Place is a country, pull the metro areas where the same early-career profiles live; keep the top 10.
5. Work out the share of the cleaned top-15 profiles held by the top 3 employers.

OUTPUT
- Bottom line: 2 sentences: who employs most early-career people in this role here, how concentrated that is, and what it means for where we recruit.
- Recommended next step: one concrete action (e.g. "sourcing lead to build a junior target list from the top 5 employers, by the end of the month") and the number that justifies it.
- "Who employs early-career [Job title]s": Company | Early-career profiles | Share of the cleaned top 15 | Type. Top 15.
- "Where they are" (country only): Metro | Early-career profiles. Top 10.
- "Pitch angle": 2 bullets on what the employer mix suggests (e.g. many juniors in engineering-services firms may want product work).
- Gaps: profiles cover only people Draup tracks; counts are not the talent pool; no pay or openness-to-move signal; check your own junior attrition and where your leavers go.
- Detail: employers 16–25 and merged names.

RULES
- Profile counts are counts of Draup profiles, not the estimated talent pool; never compare them with talent-size figures.
- Call the market "concentrated" if the top 3 employers hold 40% or more of the cleaned top-15 profiles (editable default), "fragmented" if under 20%, "moderate" otherwise.
- If the cleaned top 15 adds up to fewer than 30 profiles (editable default), show counts only and suggest widening the band or using the country.
- In non-English-speaking countries, run the local-language title too if the English title returns few profiles, and say so.
- Use this list to target employers, not individuals; never output names or profiles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "early-career profiles, 0–3 years' experience"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Gender, seniority and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Where do early-career [Job title]s (0–3 years) in [Place] work now? Top 15 current employers by profiles, labelled by type, plus the main metros if [Place] is a country.
```

### Follow-ups

- Now show the schools these early-career people studied at.
- Run the same list for 4–8 years' experience so I can see who keeps this talent as it matures.
- Which of these employers post the most entry-level jobs for this role?
- Draft three outreach angles for juniors at engineering-services firms.

### Tips

- Employers that hold many juniors but post few entry-level jobs often train and lose their graduates; they can be a good source after one to two years.
- If the English title returns few profiles in a non-English-speaking country, the local title usually fixes it.
- Compare the 0–3 and 4–8 year lists: employers that drop out of the second list are often where juniors leave from.

## Graduate pitch against rival employers

- **id:** `campus-graduate-pitch`
- **What you get:** The employer-brand scores of the three biggest entry-level hirers for your role in a city, where each is weakest on what graduates care about, and three campus pitch lines that play to those gaps.
- **Use it when:** You are preparing campus talks, careers-fair stands or graduate adverts in a city where established employers dominate junior hiring. Use "Recruiter pitch card against a rival" instead for an experienced-hire pitch against one named company. Use "Check our graduate offer package" when the question is the offer itself, not the message.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Software Development Engineer); City (e.g. Pune); Rivals (optional) (e.g. northwindbank.com, fabrikamcloud.com); Our company (optional) (e.g. northwindhealth.com); Context (optional) (e.g. we can't match the biggest payers but run a rotation programme)

### Detailed prompt

```text
Act as my early-careers employer-brand strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the graduate role, e.g. Software Development Engineer]
- City: [a metro area, e.g. Pune]
- Rivals (optional): [up to 3 websites to use instead of the top hirers, e.g. northwindbank.com; useful when your real rivals share your industry]
- Our company (optional): [our website if Draup tracks us, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we can't match the biggest payers but run a rotation programme"]

STEPS
1. Resolve Role and City to Draup's exact names and say which were used.
2. Unless I named rivals: pull the top 15 employers of entry-level postings (0–2 years required) for the role in the city, last 12 months, leaving out job portals. Drop job boards and staffing firms, label IT-services firms, and take the top 3 remaining employers (tie for 3rd: take the exact company match, name the other).
3. Find each rival (and our company) by website or name and check the name returned is the company meant; if it is another organisation, a subsidiary or a loose name match, retry once, show both and ask me.
4. Pull Draup's employer-brand score for each at company level; keep only the index, review count, and sub-scores with their weights.
5. Keep the graduate-relevant sub-scores: Learning & Skill Development, Career Advancement, Compensation, Work Design & Flexibility, Team & Collaboration, Leadership & Management. Ignore sub-scores under 2% of that company's total weight (editable default).
6. For each rival find its weakest and strongest graduate-relevant area, and any area where all three are weak.

OUTPUT
- Bottom line: 2 sentences: where the main graduate rivals are weakest and the pitch that exploits it.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Rival scorecard": Rival | Entry-level postings, last 12 months | Brand index, 0–10 (reviews) | Weakest graduate area (score) | Strongest (score). 3 rows, plus us if given.
- "Pitch lines": 3 one-line campus messages, each tied to a named sub-score gap and to something in Context or our own scores that makes it true for us.
- Gaps: company-level scores mix all roles and countries and lean towards frontline staff at big hourly employers; no graduate-only sentiment here; check your new-joiner survey and offer-decline reasons.
- Detail: all six sub-scores per company, review counts, employers 4–15 with labels.

RULES
- Call an area "weak" only if it is at least 0.5 below that company's own index (editable default). Scores within 0.3 points are a tie: say "no meaningful difference".
- Never build a pitch line on a directional score alone.
- If our company is given, claim an advantage only where our score beats the rival's by more than 0.3; otherwise word the line as a promise we will prove, not a comparison.
- City-level scores usually rest on few reviews: offer them as a follow-up only.
- Never use reviewers' job titles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, city and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates; merge duplicate company names before ranking.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [City], take the top 3 entry-level hirers (or [Rivals]), compare their employer-brand scores on learning, career growth, pay and flexibility, and give three campus pitch lines that beat them.
```

### Follow-ups

- Show the same rivals' scores for this city only, and say which rest on fewer than 300 reviews.
- Draft a 60-second campus talk opening built on the three pitch lines. Check your Draup licence before publishing Draup data externally.
- Which benefits do entry-level postings for this role here mention most?
- Turn the pitch lines into a careers-fair banner and two social posts. Check your Draup licence before publishing Draup data externally.

### Tips

- Graduates often weigh learning and career growth above pay, so a rival's weak spot there is usually the strongest campus message.
- Lead with what you can prove, such as a rotation or mentoring programme, rather than a general claim about culture.
- Firms that post many junior roles can score well overall but poorly on flexibility or autonomy; read the sub-scores, not just the index.

## Campus plan for a new hub

- **id:** `campus-hub-plan`
- **What you get:** A one-page early-careers plan for a new or growing site: junior talent pool, target universities, entry-level competition, junior pay and a 90-day campus plan, with a realism check on your graduate hiring target.
- **Use it when:** You are opening or scaling a site and need a graduate and junior hiring plan for it. Use "Compare cities for graduate hiring" instead while you are still choosing between cities, and "Top universities for a field" or "Junior pay benchmark" when you only need one of those pieces.
- **Best for:** Location Strategy & GCC, Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Hub city (e.g. Kraków); Role (e.g. Software Development Engineer); Graduate hires per year (e.g. 40); Context (optional) (e.g. Northwind Health is opening an engineering centre here next spring)

### Detailed prompt

```text
Act as my early-careers strategy lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hub city: [metro area, e.g. Kraków]
- Role: [the main graduate role, e.g. Software Development Engineer]
- Graduate hires per year: [your target, e.g. 40]
- Context (optional): [e.g. "Northwind Health opens an engineering centre here"]

STEPS
1. Resolve Hub city and Role to Draup's exact names; look up the role's job family.
2. Talent pool: Draup's estimate for the role (95% range, projected supply growth), then for 0–2 years' experience (report a band as shown).
3. Universities: the top 5 in the city by graduates in the closest degree major (the field if none fits or it returns under 3 universities), with STEM graduates and research index ("No index" if not in the research-index ranking). Outside the US, technical roles also check "Engineering"; name the count used.
4. Entry-level competition: share of the role's postings asking for 0–2 years (sum the industry breakdown incl. no industry), and the top 8 entry-level hirers (no job portals; label services, outsourcing and staffing firms). Top one under 5 postings: use all-level hirers and say so.
5. Junior pay: modelled 0–2-year median beside the all-experience median, 10th–90th range, confidence and reported salaries (under 30 = indicative). Missing or equal to the all-experience median = "No junior estimate" (show the 10th percentile as "rough floor"); within 5% of the 10th percentile = "at the floor".
6. Realism check: target as a share of annual field graduates.

OUTPUT
- Bottom line: 2 sentences: can the city support the target, and the main constraint.
- Recommended next step: one action (who, what, by when) and its number.
- "Hub scorecard": Measure | Value | Unit and window | Read. Rows: talent pool; 0–2-year pool; growth/yr (projected); field graduates per year; entry-level share; top entry-level hirer; junior median pay (local, USD); target as % of field graduates.
- "Target campuses": University | Field graduates | STEM graduates | Research index (0–10).
- "90-day plan": 3 dated bullets (campuses, offer band, pitch against top hirers).
- Gaps: no graduate migration, offer-acceptance or academic-calendar data; check other sites' graduate conversion and local campus timing.
- Detail: pay range, entry-level hirers, merged variants.

RULES
- Call the target "stretch" above 5% of annual field graduates (editable default) and suggest a second city or adjacent majors. A small 0–2-year pool limits lateral junior hires, not the graduate target.
- Entry-level share counts only postings stating 0–2 years: call it "at least X%". Ratios are "indicative", never forecasts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). The 0–2-year filter shrinks the pool and removes the growth figure: say so.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- Job postings cover about the last 12 months; merge duplicate employer names.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Campus plan for [Role] in [Hub city], [Graduate hires per year] graduates a year: junior talent pool, top 5 universities by field graduates, entry-level postings and top junior hirers, junior pay, a realism check and a 90-day plan.
```

### Follow-ups

- Run the same plan for a second candidate city and compare the two scorecards side by side.
- Show where early-career people in this role in the city studied, to test the target campus list.
- Which skills do junior postings here ask for, so we can shape the graduate academy?
- Run "Language-skill demand across hub cities" for this city with the languages our graduates would need.
- Turn this into a one-slide summary for the site steering committee. Check your Draup licence before publishing Draup data externally.

### Tips

- A graduate target above a few percent of a city's annual field graduates often needs a second city or adjacent majors from day one.
- The top entry-level hirers are your real competition for graduates; a sharper pitch against them often matters more than pay.
- Lead with ranges and labels rather than single numbers when you present this to site leadership.

## Technician pipeline from colleges and polytechnics

- **id:** `campus-technician-pipeline`
- **What you get:** A tiered list of the colleges and polytechnics producing technicians in one city, who competes for junior technicians there, and where junior technician pay sits.
- **Use it when:** You hire technicians, apprentices or diploma engineers rather than graduates with bachelor's degrees. Use "Top universities for a field" instead for degree-level graduate roles, and "Build a target-school list across cities" when you need one list across several cities.
- **Best for:** Talent Acquisition Leader, DEI & Early Careers, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Technician roles (e.g. Maintenance Technician, Electrical Technician); Place (e.g. Houston); Field of study (optional) (e.g. engineering technologies); Hires per year (optional) (e.g. 25); Context (optional) (e.g. Fabrikam Manufacturing runs a two-year apprenticeship)

### Detailed prompt

```text
Act as my technician-hiring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Technician roles: [1–2, e.g. Maintenance Technician, Electrical Technician]
- Place: [one metro area, e.g. Houston]
- Field of study (optional): [default: engineering technologies]
- Hires per year (optional): [e.g. 25]
- Context (optional): [e.g. "we run a two-year apprenticeship"]

STEPS
1. Resolve the roles and Place to Draup's exact names; say which were used.
2. Colleges: institutions in the place ranked by graduates in the field (latest year), top 15.
3. One pull: Draup's university list for the place narrowed to the field, by total graduates (first 20); keep degrees offered, public or private and latest academic year.
4. Merge campuses of one institution. Label each "Sub-degree route" (offers associate degrees or certificates) or "Degree only". Flag any listed under another metro or outside the field (e.g. a diving school).
5. Demand: the roles' postings asking 0–2 years in the place by industry (sum every row, incl. no industry), and their top 15 employers, job portals excluded; drop boards and staffing firms (flag likely ones by name), merge duplicates, keep 8.
6. Pay: all-experience base pay for the roles in the place (median, 10th–90th, confidence, reported salaries), then the modelled 0–2-year median.

OUTPUT
- Bottom line: 2 sentences: the 2–3 colleges that can supply most junior technicians and who we compete with for them.
- Recommended next step: one action (who, what, by when) and its number.
- "Technician colleges": Institution | Field graduates, latest year | Route (sub-degree or degree only) | Public/private | Tier. Up to 10 rows.
- "Who competes for junior technicians": Employer | Entry-level postings, last 12 months | Industry. Top 8, then the top 3 industries' shares.
- "Pay and target": per role, the junior median and its position beside the all-experience 10th–90th range; if given, Hires per year as a share of the top-5 colleges' field graduates.
- Gaps: graduates count every award level, not split by programme; no apprenticeship, licensing or placement data. Check apprentice conversion and local trade-school intakes.
- Detail: remaining colleges, degree-only universities, full industry split.

RULES
- Tier (editable defaults; first match wins): "Unknown" if field graduates are missing (rank last); "Anchor": top 3 by field graduates with a sub-degree route; "Core": top 10 with a sub-degree route; "Degree route": a degree-only university in the top 10 (suits technologist roles, not technicians); leave the rest out.
- Junior pay position (first match wins): "No junior estimate" if missing, without a confidence level, or equal to the all-experience median (show the 10th percentile as "rough floor"); "At the floor" if within 5% of the 10th percentile (editable default); "Below the range"; else "Within the range".
- "Stretch" if the target is above 10% of field graduates (editable default). Under 30 entry-level postings in total: counts only, competition read indicative.
- Outside the US, diploma boards and many polytechnics are only partly covered: call the list a starting point, never the full diploma output.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- University data is graduate completions using US field-of-study names, usually without a year; non-US field mapping can be off.
- Job postings cover about the last 12 months unless I give dates.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation. Under 30 reported salaries is indicative only.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Technician roles] in [Place]: rank the colleges and polytechnics by graduates in [Field of study], flag which offer sub-degree routes, show who competes for junior technicians, and where junior pay sits.
```

### Follow-ups

- Run the same check for a second city and compare the two college lists.
- Which skills do junior technician postings here ask for most, so we can shape the apprenticeship?
- Compare junior pay for these technician roles with the graduate engineer role we also hire.
- Draft an outreach note to the top two colleges' careers offices about our apprenticeship. Check your Draup licence before publishing Draup data externally.

### Tips

- Junior technicians are often recruited by facilities, property and hospitality employers as much as by manufacturers; pitch against them, not only against plants.
- Community and technical colleges usually beat universities for technician volume; a university with only bachelor's degrees suits technologist roles better.
- Outside the US, ask local polytechnics and diploma boards for their intake numbers: Draup's list is a starting point there.

## Early-careers brief for leadership

- **id:** `campus-leadership-brief`
- **What you get:** A one-page brief for a budget or planning meeting: whether entry-level demand for a role is gaining or losing ground, who competes for juniors, what juniors cost and where the pipeline comes from, with keep, grow or cut options.
- **Use it when:** You must defend, grow or cut a graduate programme in front of leadership and need one page, not an analysis. Use "Who is hiring entry-level talent" instead for the full demand analysis behind it, and "Board brief on a talent market" for a market brief that is not about early careers.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Analyst); Place (e.g. United States of America); Our programme (optional) (e.g. 30 graduates a year from 6 campuses); Decision needed (optional) (e.g. keep, grow or cut next year's intake)

### Detailed prompt

```text
Act as my early-careers strategy lead preparing a leadership paper. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the main graduate role, e.g. Data Analyst]
- Place: [a country or metro area, e.g. United States of America]
- Our programme (optional): [e.g. "30 graduates a year from 6 campuses"]
- Decision needed (optional): [e.g. "keep, grow or cut next year's intake"]

STEPS
1. Resolve Role and Place to Draup's exact names and look up the role's job family; say which were used.
2. Demand: the role's postings in the place in the last 12 complete months and the 12 before (explicit dates), for 0–2 years required and for all levels (sum the industry breakdown, including no industry). Work out the entry-level share and both growth rates.
3. Competition: top 15 employers of entry-level postings, latest window, leaving out job portals; drop boards and staffing firms (flag likely ones by name), label IT-services, consulting and engineering-services firms, show group totals where several units of one group appear, keep 5.
4. Cost: all-experience base pay (median, 10th–90th, confidence, reported salaries) and the modelled 0–2-year median.
5. Pipeline: top 5 majors by graduates in fields linked to the job family; for a metro area, also the top 5 universities.
6. Momentum (editable defaults; first match wins): "Too thin to call" if the latest window has under 50 entry-level postings; "Juniors gaining ground" if entry-level growth is 5+ points above all-level growth; "Juniors losing ground" if 5+ points below; "In line with the market" otherwise. Only the earlier window under 50: mark "small base".

OUTPUT
- Bottom line: 2 sentences: the early-careers market for this role and what it means for the decision.
- Recommended next step: one decision to ask for (who decides, by when) and the number behind it.
- "Early-careers scorecard": Measure | Latest 12 months | Previous 12 months | Change | Read. Rows: entry-level postings; all postings; entry-level share; momentum; junior median pay (latest only); top entry-level hirer.
- "Three things leadership should know": demand, competition, cost and pipeline, each with its number.
- "Options": keep, grow or cut, each with its trade-off. Lead with Keep for "Losing ground" or "In line", with Grow for "Gaining ground" only if Context confirms the work, else Keep.
- Gaps: postings are not hires; no acceptance or retention data. Add your own.
- Detail: hirers, pay range, majors, universities.

RULES
- Entry-level share counts only postings stating 0–2 years: call it "at least X%".
- Junior pay is "indicative" if confidence is Low or under 30 salaries are reported; within 5% of the all-experience 10th percentile (editable default), say it sits at the floor.
- Never recommend growth on a "Too thin to call" verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. Use Draup's exact names and say which were used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off. Treat research-index rankings as indicative.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Write a one-page early-careers brief for [Role] in [Place]: entry-level demand trend, top junior hirers, junior pay and graduate pipeline, with keep, grow or cut options for [Decision needed].
```

### Follow-ups

- Turn this into three slides: scorecard, competition, options.
- Add a second role and show both side by side.
- List the questions leadership is likely to ask and the number that answers each.
- Rerun the brief for the metro area where most of our graduates join, with the top universities.

### Tips

- Leaders often ask what juniors cost against experienced hires; keep the all-experience median beside the junior figure.
- A falling entry-level share while total demand holds often means employers are hiring experienced people instead, which can make graduates easier to attract.
- Pair the brief with your own acceptance and first-year retention rates; Draup does not have them.

## Graduate job titles by country

- **id:** `campus-graduate-titles`
- **What you get:** The titles early-career people actually hold and the titles entry-level postings use for one graduate role in up to 3 places, merged into a paste-ready title set per place for sourcing, adverts and every gender, school or employer check.
- **Use it when:** Before you run campus, diversity or sourcing prompts for graduates in several countries, or when a gender or school figure looks off because juniors are titled differently there (associate, trainee, graduate, level-coded). Use "Job titles employers use for a role" (Hiring demand) instead for posting titles at every level, and "Find Draup's role for our job title" to map one internal title to a Draup role.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Graduate role (e.g. Software Development Engineer); Core title word (e.g. software); Places (e.g. Hyderabad, London, Austin); Out of scope (optional) (e.g. test, QA, embedded); Context (optional) (e.g. Northwind Health runs graduate programmes in all three cities)

### Detailed prompt

```text
Act as my early-careers sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Graduate role: [e.g. Software Development Engineer]
- Core title word: [the word every relevant title contains, e.g. software; for analysts, analyst]
- Places: [up to 3 cities or countries, e.g. Hyderabad, London, Austin]
- Out of scope (optional): [title words to leave out, e.g. test, QA, embedded]
- Context (optional): [skip if you ran the start-here prompt]

STEPS
1. Resolve the role and every place to Draup's exact names and say which were used. First pass: 3 places (editable default); list any left out.
2. Each place, one pull: titles held by Draup profiles with 0–2 years' experience (editable default) that contain the core word. The list is long: merge spelling and level-number variants ("engineer 1", "engineer i", "engineer-1" become "engineer I"; typos fold in), drop out-of-scope, senior, lead, manager, freelance, student and student-club titles, and keep the top 15 with profile counts.
3. Each place, one pull: posting titles for the role asking for 0–2 years, last 12 months, job portals left out; top 12 with counts.
4. Group each place's titles: "Core graduate" (plain, junior, graduate, associate, trainee); "Level-coded" (I, 1, L1, SDE-1); "Intern"; "Specialist entry" (e.g. full stack, Java).
5. Build the paste-ready title set per place: every merged title with at least 2% (editable default) of that place's merged early-career profiles, plus any top-10 posting title not already in it; mark posting titles without the core word (e.g. "design engineer") "broad". Intern and co-op titles go in a separate line.
6. Title check, first place only: women's share of known gender (inferred) for the plain role title versus the set without "broad" titles, 0–2 years. Flag a difference of 3+ points (editable default).

OUTPUT
- Bottom line: 2 sentences: how differently juniors are titled across my places and how the title set changes the pool's size or gender mix.
- Recommended next step: one action (who updates which searches with which title set, by when) and the number behind it.
- "Entry titles by place": Place | Core graduate titles | Level-coded titles | Profiles covered by the set (0–2 years) | Top posting title (postings, 12 months). One row per place.
- "Paste-ready title sets": one line per place, comma-separated, then one line of intern titles per place.
- Title check: one line with both shares, the profile counts behind them and what the difference means.
- Gaps: profile titles show what juniors call themselves, not internal grades; grade titles and juniors titled without the core word need a manual check.
- Detail: merged lists, variants merged, titles dropped.

RULES
- Profiles and postings are different counts: never add them together or divide one by the other.
- Treat an employer's own grade title as specialist unless it is top 5 in the place.
- A place where the merged list holds under 300 early-career profiles (editable default) is thin: show the titles but call the set provisional. Under 30 entry postings (12 months), call the posting side too thin.
- Never output individuals' names or profiles; titles and counts only, leaving out any title held by fewer than 3 profiles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, 0–2 years, current"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data is aggregate only: counts by title, location or experience. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Graduate role] in [Places], list the titles early-career profiles (0–2 years) hold and entry-level postings use containing [Core title word], merged into a paste-ready title set per place, and check how the set changes women's share.
```

### Follow-ups

- Re-run "Women's share by career stage" for the first place using the paste-ready title set instead of the plain title.
- Use the title sets to run "Build a target-school list across cities" with the feeder check on the full set.
- Draft a graduate advert title and three alternative titles per country from the core graduate titles. Check your Draup licence before publishing Draup data externally.
- Repeat for our analyst graduate role with the core word analyst and the same places.

### Tips

- Entry titles often differ by country: associate and trainee forms are common in India, graduate and junior forms in the UK, and level-coded titles at large US employers.
- Save the title sets in your start-here context so every later prompt uses the same pool.
- Intern titles are usually best kept separate; mixing them in can make a pool look younger and more balanced than your hiring band.

## Local training pipeline against hiring demand

- **id:** `campus-pipeline-vs-demand`
- **What you get:** For up to 3 roles that need a qualification or licence in one US metro: yearly graduate completions in the matching program against postings and projected pool growth, a Pipeline-short / Tight / Pipeline-rich verdict per role, and the local schools worth partnering with.
- **Use it when:** Deciding where to fund school partnerships, clinical or apprenticeship placements, residency places or grow-your-own programmes, or when leaders ask why a licensed role never fills locally. Use "Technician pipeline from colleges and polytechnics" for technician roles with junior pay and rival hirers, "Top universities for a field" for a degree-level school ranking without the demand comparison, and "Hire junior and train, or experienced?" once you know the pipeline is short.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, DEI & Early Careers
- **Time:** 4–6 min
- **Inputs:** Place (e.g. Columbus, Ohio); Roles (e.g. Registered Nurse, Pharmacist, Medical Technologist); Our yearly hires (optional) (e.g. Registered Nurse 400, Pharmacist 25); Context (optional) (e.g. we fund 40 clinical placements a year with two colleges)

### Detailed prompt

```text
Act as my early-careers and workforce-pipeline analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Place: [one US metro, e.g. Columbus, Ohio]
- Roles: [up to 3 roles that need a qualification or licence, e.g. Registered Nurse, Pharmacist, Medical Technologist]
- Our yearly hires (optional): [per role, e.g. "Registered Nurse 400, Pharmacist 25"]
- Context (optional): [e.g. "we fund 40 clinical placements a year"]

STEPS
1. Resolve the place and roles to Draup's exact names. Over 3 roles: do the 3 with the most hires first.
2. Talent pool for all roles in the place, one pull: size, 95% range and projected supply growth per year. Net new talent per year = pool × growth/yr, labelled "estimate".
3. Job postings per role, last 12 complete months, one pull each, job portals excluded: total = the industry breakdown summed, unassigned row included; show the professional-services share (mostly staffing agencies).
4. Graduate completions in the place for the broad field that trains these roles (e.g. health professions), one pull. Match each role to its closest program and say which; a program feeding several of my roles is "shared": never split it; use those roles' combined postings and net new talent.
5. For the program of the role with the most postings, the schools in the place ranked by completions, one pull: top 10, each labelled community college, university or specialist college from its name.
6. Ratios per role, each labelled "ratio, not a forecast": pipeline cover = completions ÷ postings (last 12 months); graduate share of growth = completions ÷ net new talent per year. If I gave Our yearly hires: our hires as % of completions.

OUTPUT
- Bottom line: 2 sentences: which roles the local pipeline can and cannot feed, and what that means for school partnerships, residency places or recruiting from outside the metro.
- Recommended next step: one action with an owner and a date (e.g. "the TA lead proposes a placement partnership with the top two schools before the spring cohort") and the ratio behind it.
- Table "Pipeline against demand": Role | Completions per year (program) | Postings (last 12 months) | Pipeline cover | Verdict.
- Table "Schools to partner with": School | Completions | Type | Note. Top 8.
- Gaps: completions are not licensed new entrants: licensing pass rates, graduates who move away and those who never practise are not in Draup, nor are residency, vacancy or turnover data. Postings overstate hires (reposts, multi-opening ads). Check state licensing-board and school pass-rate data.
- Detail: programs with completions, net new talent per role, schools 9–10.

RULES
- Verdict (first match wins; editable defaults): Not rated = under 100 postings or no matching program; Shared program = feeds several of my roles: rate the group on combined cover, labelled "shared, upper bound"; Pipeline-short = cover under 0.15; Tight = 0.15–0.49; Pipeline-rich = 0.5 or more.
- If our hires exceed 20% of a program's local completions (editable default), flag "we depend on this pipeline".
- Rank schools by completions only, never by research or reputation scores.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data and say which was used; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] in [Place]: yearly graduate completions in each matching program vs postings (last 12 months) and projected pool growth, a Pipeline-short / Tight / Pipeline-rich verdict, top schools by completions, and [Our yearly hires] as % of local output.
```

### Follow-ups

- For the Pipeline-short role, compare the same ratio in two neighbouring metros so we can see where to recruit graduates from.
- List the top 10 schools for the second role's program, with completions and type.
- Draft a one-page partnership proposal for the top two schools, using only these figures. Check your Draup licence before publishing Draup data externally.
- Show who else posts most for the Pipeline-short role in this metro over the last 12 months, with staffing firms on their own line.

### Tips

- A low cover ratio is normal for roles with many reposted ads; compare roles with each other and the same role over time rather than reading the ratio as a shortage count.
- Check whether any top school is run by or affiliated with a rival employer; its graduates may be harder to attract.
- Broad programs such as allied health train several roles at once, so treat their numbers as shared capacity, not one role's pipeline.

## Universities a company hires from

- **id:** `campus-company-university-links`
- **What you get:** The schools one company's people most often studied at (counts only), its early-career share, and how its school mix compares with the market's schools for the same title and place.
- **Use it when:** You want to see a talent competitor's campus relationships, or your own as Draup sees them, before setting target schools or a campus budget. Use "Schools early-career hires come from" for the market-wide view of juniors in a title, "Schools that produce this talent" for all experience levels across employers, "Track a rival's graduate hiring" for its entry-level postings, and "Top universities for a field" for graduate volumes.
- **Best for:** DEI & Early Careers, Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Company (e.g. northwindhealth.com); Job title (optional) (e.g. software engineer); Place (optional) (e.g. Charlotte); Context (optional) (e.g. we compete with them for graduates in the Carolinas)

### Detailed prompt

```text
Act as my campus sourcing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. northwindhealth.com]
- Job title (optional): [the title people hold, e.g. software engineer; default: all titles]
- Place (optional): [a metro area or country, e.g. Charlotte; default: all locations]
- Context (optional): [e.g. "we compete with them for graduates in the Carolinas"]

STEPS (about 5 lookups)
1. Find the company by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a loose match, retry once by name, show both and ask me. Resolve Place to Draup's exact name. Say which names were used.
2. Company schools: pull the schools of current Draup profiles at the company (holding the Job title, in the Place, where given). The list is long: keep the top 15 after cleaning.
3. Clean the list: merge campus, faculty, business-school and renamed variants of one university; move high schools, bootcamps, training providers and online courses to an "other routes" line; show affiliating universities and exam boards (degree bodies with many colleges) with a note.
4. Early-career share: for the same people, pull the spread of total years of experience; early-career = 0–3 years as a share of that one spread, with the median.
5. Market schools (only if I gave a Job title): pull the schools of everyone holding the title in the Place, at any employer; clean it the same way and keep the top 30. With no Job title, skip this step and say the comparison needs one.
6. Compare ranks, first match wins (editable defaults): "Company favourite" = top 10 for the company, outside the market top 30; "Over-indexed" = company rank at least 5 places above its market rank; "Under-tapped" = market top 10, outside the company top 15; "In line" = the rest.

OUTPUT
- Bottom line: 2 sentences: the 3 schools this company's people most often come from, and how that differs from the market.
- Recommended next step: who does what, by when, and the number behind it.
- "Where [Company]'s people studied" table: School | Company profiles | Share of the cleaned top 15 | Market rank | Read. Top 10.
- "Market schools they under-use": up to 5 Under-tapped schools with market profile counts.
- "Early careers": one line: early-career share, median years of experience and the profile base.
- "Other routes in": one line on bootcamps, training providers and other non-degree routes.
- Gaps: schools are self-reported on profiles Draup tracks, not hiring records; no graduation year, degree level or campus-hire flag; the early-career share is experience today, not hires from campus; check your own hires by school.
- Detail: schools 11–15, merged variants, market top 30.

RULES
- Shares are within one cleaned list only; never divide a company count by a market count.
- Under 100 company profiles in the cleaned top 15 (editable default): counts only, no shares or reads; suggest dropping the Job title or widening the Place.
- Never infer nationality, ethnicity or any other trait from school names or locations.
- Fewer than 10 profiles in any group: write "fewer than 10" and give no breakdown.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every title, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- School breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
From Draup profiles, which schools do [Company]'s people (optionally [Job title] in [Place]) most often come from? Top 10 after merging campus variants, with counts; the share with 0–3 years of experience; and how the list compares with the schools of everyone holding that title in that place. Counts only, no individuals; never infer nationality or ethnicity from schools.
```

### Follow-ups

- Run the same view for [Second company] and show which schools the two share and which only one uses.
- Narrow the company list to people with 0–3 years of experience and show how the top 10 changes.
- For the top Under-tapped school, run "Brief me before a campus visit".
- Which degrees and fields do this company's people in [Job title] hold most often?

### Tips

- Give a job title and a place where you can; a whole company's school list mostly reflects where its biggest sites are.
- Use the title as people write it on profiles ("software engineer", not a job-family name), and add a common variant if the count looks low.
- Community colleges and training providers can be real pipelines for some roles; read the "other routes" line before discarding it.
