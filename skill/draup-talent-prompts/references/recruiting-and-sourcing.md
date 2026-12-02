# Recruiting and sourcing

Target and feeder companies, schools, search strings, intake briefs and candidate pitch angles.

## Target companies to source from

- **id:** `sourcing-target-companies`
- **What you get:** The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- **Use it when:** You have a new req and need to know which companies to search first. Use "Feeder companies behind a role" instead when you want the employers that trained today's people (one step back), "Who is hiring this role most" when you care about who competes with you for the same candidates, and "Where people with a skill stack work" when the job title is too generic to search on. Use "Industry peers hiring my role, by hub" when you recruit within one industry (e.g. fintech) and want your industry peers and recruit-from industries per city, since this list cannot be filtered by industry. Use "Find a specialty inside a broad role" when the job is a specialty Draup files under a broader role (e.g. ICU nurse under Registered Nurse).
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); City (e.g. Hyderabad); Experience band (optional) (e.g. 5–10 years); Exclude (optional) (e.g. Northwind Health and its sister companies); Context (optional) (e.g. we can't hire from our top 3 clients)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Data Engineer]
- City: [metro area, e.g. Hyderabad]
- Experience band (optional): [total years, e.g. 5–10; default: all]
- Exclude (optional): [your own company, sister companies or no-hire clients, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "we can't hire from our top 3 clients"]

STEPS
1. Resolve Role, City and every excluded company to Draup's exact names and say which names were used.
2. Pull the current employers of people in Draup's talent-pool profiles who hold [Role] in [City], with the experience band if given. Work with the top 30: merge variants and duplicate entries for one company; drop "self-employed", "confidential", freelance and junk rows and excluded companies.
3. Classify each of the top 15: in-house (hires for itself), IT services or consulting, or staffing/RPO. Check Draup's company profile for up to 5 you can't place; write "unclear" rather than guess. Flag likely mix-ups with a similarly named company (e.g. a small firm based abroad with many local profiles) and leave them out of the ranking.
4. Pull the companies posting [Role] in [City] in the last 12 months (top 25, job boards excluded; drop staffing firms and aggregators that slip through). Mark each of the top 15 employers "hiring now" with its posting count, or "not in top 25 posters".
5. Build a "Start here" list of 5: in-house employers with 30+ matching profiles (editable default; fewer than 5? take the largest in-house employers and say so), largest first, with "not hiring now" ahead of "hiring now" when their profile counts are within 20% of each other (editable default: they compete with you for the same people). Group parent and subsidiary brands of one group.

OUTPUT
- Bottom line: 2 sentences: where [Role] talent in [City] is concentrated, and the best place to start.
- Recommended next step: one concrete action (who searches which 3 companies, by when) and the single data point that justifies it.
- "Where they work now" (top 10): Rank | Company | Matching profiles | Type | Hiring now? (postings, last 12 months).
- "Start here": 5 targets, one line each on why.
- Gaps: what Draup doesn't show (subsidiaries counted separately, thin coverage of small private firms) and what to check internally (your ATS history, where past hires came from).
- Detail: rows 11–15; services firms as their own list; filters and exclusions applied.

RULES
- Show counts, not shares: profile counts and posting counts are different measures, so never add, divide or rank them together.
- Treat employers with fewer than 10 matching profiles (editable default) as too thin to rank.
- If IT-services and consulting firms fill most of the top 10, say so in the bottom line and still name the largest in-house employers.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
```

### Quick version

```text
Top 15 current employers of [Role] people in [City] from Draup profiles, split in-house vs IT services, flagged if also posting the role (last 12 months), plus 5 companies to source from first.
```

### Follow-ups

- Run "How movable is this talent pool" for the top 4 in-house employers on this list.
- Show the same list for people with 3–6 years of experience only.
- Which of these companies have announced job cuts in the last 90 days?
- Build a Boolean string that targets people at the five Start here companies.

### Tips

- Add your own company and close partners to Exclude so they don't crowd the list.
- In cities dominated by IT-services firms, in-house employers often give the closest fit while services firms give volume.
- Use an experience band when the req is clearly junior or senior: the employer mix often changes a lot.

## Feeder companies behind a role

- **id:** `sourcing-feeder-companies`
- **What you get:** The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search.
- **Use it when:** The obvious target companies are already worked, or you want to understand the career path into the role. Use "Target companies to source from" instead for where the talent sits today.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Product Manager); City (e.g. London); Experience band (optional) (e.g. 4–12 years); Exclude (optional) (e.g. Contoso Retail); Context (optional) (e.g. our best hires came from consulting)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Product Manager]
- City: [metro area, e.g. London]
- Experience band (optional): [total years, e.g. 4–12; default: all]
- Exclude (optional): [companies you can't recruit from, e.g. Contoso Retail — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "our best hires came from consulting"]

STEPS
1. Resolve Role and City to Draup's exact names and say which names were used.
2. Pull the previous employers of people who hold [Role] in [City] today (Draup's talent-pool profiles, experience band if given). Work with the top 30 after merging variants and dropping "self-employed", freelance, universities, junk or mis-matched rows and excluded companies.
3. Pull the current employers of the same people with the same filters, cleaned the same way; keep the top 50.
4. Compare ranks, not counts. For each of the top 20 previous employers, note its rank among current employers, or "outside top 50". Label each, first match wins:
   - Feeder: in the top 20 previous employers but outside the top 50 current employers, or 15 or more places lower there (editable default). These companies train the talent and then lose it.
   - Two-way: in the top 20 of both lists (they supply the role and keep many).
   - Neither: the rest.
   Also list Destinations: top 15 current employers that sit outside the top 50 previous employers (people move in and rarely move on).
5. Group the feeders by type (consulting and IT services, banks, telecoms, retailers, product companies and so on), checking Draup's company profile for up to 5 you can't place, and say which type feeds [Role] most.
6. Pick 5 feeder companies to add to my search, largest first; if Context describes my company, favour feeders whose people now sit at companies like mine.

OUTPUT
- Bottom line: 2 sentences: where today's [Role] people came from and what that means for my search.
- Recommended next step: one action (e.g. "add the top 3 feeders to the search this week") and the single data point that justifies it.
- "Feeder companies" (top 10): Company | Past employer of (profiles) | Rank as past employer | Rank as current employer | Pattern.
- "Career paths": the 3 strongest patterns in one line each (e.g. "consulting → banks", "telecoms → product companies").
- Gaps: Draup doesn't show when the move happened, the job held there or whether it was the last move; check where your own successful hires came from.
- Detail: Two-way companies; Destination companies; rows grouped as counts during cleaning.

RULES
- People list several past employers: never total past-employer counts or turn them into shares.
- Past employers cover the whole career with no date window: say "career history", not a period.
- The person may have done a different job at the feeder: write "worked there before", not "did this role there".
- Parent and subsidiary brands appear as separate rows: group them before labelling, and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles, career history"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
```

### Quick version

```text
Where did today's [Role] people in [City] work before? Top past employers vs current employers, labelled Feeder, Two-way or Destination, with 5 feeder companies to add to my search.
```

### Follow-ups

- Which of these feeder companies are posting [Role] jobs in [City] right now?
- Run the same analysis for people with 8 or more years of experience.
- Run "Recruit from one target company" for the top feeder.
- Write a two-line outreach opener for people at consulting-firm feeders who might want to move in-house. Check your Draup licence before publishing Draup data externally.

### Tips

- Feeders often make the best second ring once the obvious target companies have been worked.
- If consulting firms dominate the feeder list, a "build it in-house" message often lands well.
- Run it with an experience band to see the feeders behind mid-career hires, which often differ from the overall picture.

## Schools that produce this talent

- **id:** `sourcing-schools`
- **What you get:** The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines.
- **Use it when:** You want alumni networks to search, or partners for a pipeline. Use "Feeder companies behind a role" instead when you want the employers people worked at before, and "Degree mix of the talent pool" when the question is degree level (master's, PhD).
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cyber Security Analyst); City (e.g. Washington DC); Experience band (optional) (e.g. 3–10 years); Purpose (optional) (e.g. alumni outreach); Context (optional) (e.g. we sponsor apprenticeships)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Cyber Security Analyst]
- City: [metro area, e.g. Washington DC]
- Experience band (optional): [total years, e.g. 3–10; default: all]
- Purpose (optional): [alumni outreach, campus partnership or bootcamp partners; default: alumni outreach]
- Context (optional): [anything else, e.g. "we sponsor apprenticeships"]

STEPS
1. Resolve Role and City to Draup's exact names and say which names were used.
2. Pull the schools listed by people who hold [Role] in [City] today (Draup's talent-pool profiles, experience band if given). The raw list can run to hundreds of rows: work with the top 40.
3. Clean before ranking: merge campus, department and school-within-university entries into the parent institution (e.g. "<University> – College of Engineering" into "<University>"), merge renamed institutions where both names appear, and drop high schools, certification names, employer names and junk rows. Re-rank after merging and note how many variants each row absorbed.
4. Label each institution only from what its name shows: University; Community or technical college; Online-first university (only when the name says so, e.g. "Global Campus" or "Online"); Bootcamp or training programme; Military or government school. Write "unclear" rather than guess.
5. Put institutions outside [City]'s country into one line, "institutions abroad", with a combined count and no conclusion about the people.
6. Pick 3 institutions for alumni outreach (largest cleaned counts, universities first). If Purpose is campus or bootcamp partners, also pick the 3 community colleges, bootcamps or programmes with the most current role holders.

OUTPUT
- Bottom line: 2 sentences: where [Role] people in [City] studied and the best alumni network to work first.
- Recommended next step: one concrete action (who runs which alumni search or partner call, by when) and the data point behind it.
- "Where they studied" (top 10 after merging): Rank | Institution | Type | Current role holders (profiles) | Variants merged.
- "Use these for": alumni outreach (3) and early-career or skills-based pipelines (3), one line each.
- Gaps: this view has no graduation year, degree level or field of study; people who studied here but left [City] aren't counted; check your own hires' schools and campus results internally.
- Detail: rows 11–20; rows dropped by type (high schools, certifications, junk).

RULES
- Counts are people who list the school, at any level and any year; a person can list several schools, so never total the column or turn it into shares.
- Never infer nationality, ethnicity, age or any protected trait from schools.
- This ranks where your talent studied, not school quality: don't add rankings or reputations from memory.
- If one online-first university tops the list, say so: its alumni may not be local.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles listing the school, current role holders"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- School counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
```

### Quick version

```text
Schools most listed by current [Role] people in [City], merged and labelled (university, community college, bootcamp), top 10 with counts, plus 3 for alumni outreach and 3 for early-career pipelines.
```

### Follow-ups

- Show the same list for people with under 5 years of experience.
- Which of these schools also appear for [Peer role] in [City]?
- Draft an 80-word alumni-network outreach note for the top university. Check your Draup licence before publishing Draup data externally.
- Run "Credential stack for a role" for the same role and city.

### Tips

- Community colleges and bootcamps are often strong pipelines for skills-based or early-career hiring.
- Use a mid-career experience band to see the schools behind experienced hires, not just recent graduates.
- When an online-first university tops the list, pair the alumni search with a location filter.

## Profile the talent pool

- **id:** `sourcing-pool-profile`
- **What you get:** An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list.
- **Use it when:** You are planning a sourcing campaign, briefing an agency, or pitching a client on a hard-to-fill role and need to know who these people are in aggregate. Use "Which industries hold the talent" instead when you want the industry view against hiring demand. This prompt gives the whole profile in one pass; use "Target companies to source from", "Schools that produce this talent", "Credential stack for a role" or "How movable is this talent pool" for one slice in depth.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Job title (e.g. supply chain analyst); Place (e.g. Chicago); Title variants (optional) (e.g. supply chain planning analyst, supply planner); Exclude (optional) (e.g. our own company, e.g. Contoso Retail)

### Detailed prompt

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as written on profiles, e.g. supply chain analyst]
- Place: [city or metro area, e.g. Chicago]
- Title variants (optional): [up to 3, e.g. supply chain planning analyst, supply planner]
- Exclude (optional): [our own company, e.g. Contoso Retail — skip if you ran the start-here prompt]

STEPS
1. Resolve Place to Draup's exact name (e.g. Chicago → Greater Chicago Area, United States). Draup's people lists match job titles as written on profiles, not Draup role names: use my Job title plus any variants, and say which titles were searched.
2. Pull the current-employer breakdown of Draup profiles with those titles in the place. Lists can run to hundreds of rows: keep the top 15 after merging spelling variants of one company, flagging parent and subsidiary listed separately, look-alike companies (e.g. a small firm abroad with many local profiles) and implausible names. Work out the top 10's share of all profiles in the list. Drop my Exclude company from the ranking but report its count.
3. Pull the schools list: keep the top 10 degree-granting institutions after merging campus, department and business-school variants of one university; drop high schools, bootcamps, online course platforms and professional bodies.
4. Pull the certifications list (often hundreds of rows): top 10 after merging variants; drop degrees, courses and junk. Under 5 profiles (editable default) = anecdotal.
5. Pull tenure at current employer and total years of experience (both with medians). Work out the share with under 2 years' tenure and the share with 10+ years' experience.
6. For scale only, resolve the closest Draup role and pull its talent-size estimate in the place (estimate, 95% range, projected growth); show it apart from profile counts.

OUTPUT
- Bottom line: 2 sentences: who these people are in aggregate (where they work, how mobile they are) and how to approach them.
- Recommended next step: one concrete action (e.g. which recruiter builds a target list from which employers, by when) and the single number that justifies it.
- "Where they work now": Rank | Employer | Profiles | Share of the list. Top 10.
- "Background and mobility": top 5 schools; top 5 certifications; median tenure and median experience; share under 2 years' tenure.
- Gaps: Draup doesn't show who is open to move, pay by employer, or people with other titles doing the same work; check where your past hires came from.
- Detail: employers 11–15, schools and certifications 6–10, the talent estimate for scale.

RULES
- Call the pool concentrated if the top 10 employers hold over 40% of profiles, mixed at 20–40%, fragmented under 20% (editable defaults): concentrated favours a target-company approach, mixed favours named targets plus broad outreach, fragmented favours broad outreach and advertising.
- Each list has its own base: show shares within a list only, never divide one list's count by another's.
- Under about 50 profiles in a list: call the profile directional and suggest title variants.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current"; "median years at current employer"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that the place and every title came back in each list; a missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's spelling, else write "Not in Draup".
- People data is aggregate only: counts by employer, school, certification or experience. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits, including from schools. Keep the top 10–15 rows and merge spelling variants.
- Seniority and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Keep to about 450 words including tables, at most 2 tables up front; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Profile people titled [Job title] in [Place] from Draup profiles, in aggregate: top 10 current employers and their share, top schools and certifications (variants merged), tenure and experience medians, and how concentrated the pool is.
```

### Follow-ups

- Which of these employers are growing or shrinking their workforce, so we know where people may be open to a move?
- Where did these people work before their current employer? Show the top 10 previous employers.
- Turn the top 10 employers into a sourcing target list with one pitch angle for each.
- Write a client-ready market snapshot from this for [Client]. Check your Draup licence before publishing Draup data externally.

### Tips

- Add the two or three title variants your market uses; people lists match titles as written, so variants can change the picture.
- A concentrated pool favours a targeted approach to a few employers; a fragmented one usually favours broad advertising and referrals.
- School and certification lists are raw; the answer merges variants, but sanity-check anything surprising with a local recruiter.
- If the answer stops early in your chat tool, ask for one list at a time, starting with current employers.

## How movable is this talent pool

- **id:** `sourcing-approachability`
- **What you get:** How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.
- **Use it when:** Before planning outreach volume or deciding which target companies to work first. Use "Target companies to source from" first if you don't yet know which employers hold the talent, "Outreach volume for one req" for a weekly contact plan to a slate date, and "How a target company levels a role" when a target shows few people under your title.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Site Reliability Engineer); City (e.g. Bengaluru); Target employers (optional) (e.g. contosocloud.com, wingtipsoftware.com, alpinesoftware.com); Experience band (optional) (e.g. 4–10 years); Context (optional) (e.g. must start within 60 days)

### Detailed prompt

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Site Reliability Engineer]
- City: [metro area, e.g. Bengaluru]
- Target employers (optional): [up to 4 company websites, e.g. contosocloud.com, wingtipsoftware.com; default: the 4 largest in-house employers of this talent]
- Experience band (optional): [total years, e.g. 4–10; default: all]
- Context (optional): [anything else, e.g. "must start within 60 days"]

STEPS
1. Resolve Role, City and each target employer (by website); say which names were used. If a website returns a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Pool tenure: for people holding [Role] in [City] (Draup profiles, experience band if given), pull years at current employer. Report the median and the shares under 1, 1–2, 3–5, 6–10 and over 10 years, all from this one distribution (lowest bucket = under 1 year; top bucket = 20+).
3. Time in title: years in current title for the same group: the median, and the share with 3+ years (editable default for "due a step up").
4. Experience: median total experience and median tenure at current company from Draup's seniority breakdown for [Role] in [City], with its profile count.
5. With no target employers given, take the 4 largest in-house current employers of the same group (skip services firms unless I ask). For each, pull years at current employer for [Role] in [City] there: matching profiles, median, share under 3 years.
6. Read each employer in this order, first match wins (editable defaults): under 30 matching profiles = counts only (other titles may hold this work); Restless = median 2 years or less, or half or more under 3 years; Settled = median 5 years or more; Mixed = the rest.

OUTPUT
- Bottom line: 2 sentences: how movable this pool looks and where to start.
- Recommended next step: one action (e.g. "work the two Restless employers first this week") and the data point behind it.
- "Pool at a glance": Measure | Value | Base (profiles). Rows: median years at employer; under 3 years; over 10 years; median years in title; 3+ years in title; median total experience.
- "By target employer": Company | Matching profiles | Median years at employer | Under 3 years | Read.
- "What this means for outreach": 3 bullets of advice (how wide to cast the net, which message suits short- vs long-tenure groups).
- Gaps: tenure, not intent to move; check response rates by source company.
- Detail: full tenure distribution, grouped; filters applied.

RULES
- Short tenure is a proxy for openness, not proof: never call a group "ready to move".
- Treat 2–5 years at the current employer as the outreach sweet spot and under 1 year as harder to move (editable defaults).
- Take shares only from within one distribution. If the seniority breakdown's profile count differs from the tenure total, show both; don't reconcile them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "years at current employer, median, current profiles"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Seniority and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
```

### Quick version

```text
How long have [Role] people in [City] been at their employer and in their title? Median, share under 3 years, and the same for [Target employers], each labelled Settled, Mixed or Restless.
```

### Follow-ups

- Repeat the employer table for 4 more companies: [websites].
- Show tenure for people with 3–8 years of total experience only.
- Which of the Restless employers are also posting this role right now?
- Write two outreach openers: one for people under 3 years at their employer, one for people over 6 years. Check your Draup licence before publishing Draup data externally.

### Tips

- A Restless employer is a good place to start, but a relevant message usually matters more than timing.
- Give target employers by website so Draup lands on the right company.
- Re-run every quarter: tenure patterns often shift after reorganisations and layoffs.

## Adjacent titles to widen the search

- **id:** `sourcing-adjacent-titles`
- **What you get:** The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out.
- **Use it when:** Your search returns too few people or the hiring manager's title is unusual. Use "Build a Boolean search string" instead when you're ready to turn the titles into a ready-to-paste string.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. UX Designer); City (e.g. Berlin); Must keep (optional) (e.g. design-system experience); Context (optional) (e.g. current search returns under 50 people)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the req's title, e.g. UX Designer]
- City: [metro area, e.g. Berlin]
- Must keep (optional): [non-negotiables, e.g. design-system experience]
- Context (optional): [anything else, e.g. "current search returns under 50 people"]

STEPS
1. Resolve Role and City to Draup's exact names and say which names were used (e.g. "UX Designer" may resolve to "UI/UX Designer").
2. From Draup's role definition for [Role], take the description, responsibilities and peer roles (roles in the same job family). Ignore any skill list in the definition.
3. Posting titles: the normalised job titles in postings for [Role] in [City] in the last 12 months (top 15, job boards excluded).
4. Profile titles: the titles people holding [Role] in [City] use on their profiles. Merge punctuation and word-order variants ("ux/ui designer", "ui/ux designer"), drop freelance and multi-job strings, set seniority words aside, and keep the top 15.
5. Compare the two lists: where does employers' wording differ from what people call themselves? That gap is where searches miss people.
6. From the peer roles, pick up to 4 whose responsibilities overlap most with [Role] and say why in a few words. Size [Role] and these peers in [City]: talent size, 95% range and projected supply growth (yearly average, next 3 years), in one pass for the one place.
7. Classify every candidate title: Same job, different label (add); Overlap (add with a skill screen, and name the screen); Different job (leave out). Base it on the description, responsibilities and Must keep; when unsure, choose Overlap.

OUTPUT
- Bottom line: 2 sentences: how much wider the search can go and the one title most worth adding.
- Recommended next step: one action (e.g. "add these 4 titles to the live search today") and the single data point that justifies it.
- "Titles to add" (up to 10): Title | Seen in (postings, profiles or both) | Count (say postings or profiles) | Fit | Screen for.
- "Peer roles by local pool": Role | Talent size (95% range) | Growth/yr (projected) | Fit.
- "Label gap": one or two lines on how employers and candidates word this job differently.
- Gaps: Draup doesn't show internal job titles at target companies; check your ATS for the titles of past successful hires.
- Detail: titles left out and why; the merged posting and profile title lists.

RULES
- Posting counts and profile counts are different measures: never add them, divide them or rank them together.
- Peer roles come from the same job family and can be loose: drop any that don't share the core responsibilities.
- Don't add peer-role pools into one total unless I ask; if I do, call it a rough upper bound.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill or experience filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
Titles employers post and titles people use for [Role] in [City], the gap between them, and up to 4 peer roles sized locally; classify each as add, add with a screen, or leave out.
```

### Follow-ups

- Now run "Build a Boolean search string" using the Same and Overlap titles.
- Size the top 3 peer roles in two other cities: [cities].
- Which skills in postings separate [Peer role] from [Role]?
- Rewrite our job title so it matches the wording candidates use. Check your Draup licence before publishing Draup data externally.

### Tips

- The biggest wins often come from the label gap: employers and candidates using different words for the same job.
- Keep Overlap titles and add a skill screen, rather than dropping them.
- Peer roles with small local pools are rarely worth a separate search; fold them into the main one.

## Build a Boolean search string

- **id:** `sourcing-boolean-string`
- **What you get:** Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city.
- **Use it when:** You're starting a search in LinkedIn Recruiter, a job board or your ATS. Use "Adjacent titles to widen the search" first if you're unsure which titles count as the same job, and "Sourcing plan for one req" when you want one string inside a full day-one plan. If the job is a specialty inside a broader role (e.g. ICU nurse), run "Find a specialty inside a broad role" first for the titles and credential in use.
- **Best for:** Recruiter & Sourcer, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Salesforce Developer); City (e.g. Pune); Must-have skills (optional) (e.g. Apex, Lightning Web Components); Exclude (optional) (e.g. intern, trainee, sales executive); Search tool (optional) (e.g. LinkedIn Recruiter); Context (optional) (e.g. product companies only)

### Detailed prompt

```text
Act as my sourcing specialist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Salesforce Developer]
- City: [metro area, e.g. Pune]
- Must-have skills (optional): [e.g. Apex, Lightning Web Components]
- Exclude (optional): [titles to keep out, e.g. intern, trainee]
- Search tool (optional): [e.g. LinkedIn Recruiter; default: generic Boolean]
- Context (optional): [e.g. "product companies only"]

STEPS
1. Resolve Role, City and must-haves to Draup's exact names; say which were used. If Role is a specialty of a broader Draup role (e.g. ICU nurse → Registered Nurse), use that role, say so, and keep the specialty words. Use Draup's skill names for reach checks, everyday wording in the string.
2. Titles: the top 15 normalised posting titles for [Role] in [City], last 12 months (drop one-offs), and the top 15 profile titles of people holding [Role] in [City] (merge spelling variants). With specialty words, add the top 10 posting titles containing them or their variants (e.g. ICU, critical care), minus neighbouring specialties (e.g. NICU).
3. Skills: the top 20 posting skills for [Role] in [City], last 12 months, with counts; pick 3–5 role-defining ones plus my must-haves.
4. Peer roles: up to 3 from Draup's role definition doing the same job, as widening titles (none? say so); ignore its skill list.
5. Blocks. Title: OR of quoted title variants from step 2, seniority words removed. Specialty: OR of specialty titles. Skill: OR of role-defining skills and must-haves (specialty but no must-haves? use its closest Draup skill). Exclusion: NOT my exclusions plus obvious false positives.
6. Strings. Narrow: titles AND each must-have AND any role skill. Balanced: titles AND any must-have (none given: any role skill). Broad: titles plus peer titles AND any role skill or must-have. With a specialty: Narrow = specialty titles AND any must-have; Balanced = specialty titles OR (titles AND any must-have). Add exclusions to all three; fit my search tool's syntax.
7. Reach in [City] profiles, one count each (totals only, no gender split): titles alone, Narrow, Balanced, Broad as built (exclusions left out). Specialty Balanced: count specialty titles alone and titles AND any must-have; reach = their sum minus Narrow. Zero? Retry once with the posting-skill spelling. If Narrow keeps under a quarter of Balanced (editable default), name the likely must-have behind the drop.

OUTPUT
- Bottom line: 2 sentences: which string to start with, and its reach.
- Recommended next step: one action and the data point behind it.
- "Your strings": three code blocks, each headed with its reach ("Balanced: about N profiles in [City]").
- "How each block narrows": Version | Title terms | Skill terms | Matching profiles | vs title-only.
- Gaps: Draup's reach is a guide, not your tool's result count; spot-check the first results.
- Detail: titles and skills used; terms left out and why.

RULES
- Compare reach counts only with each other.
- Quote multi-word terms; use wildcards only if my tool supports them; keep strings under 1,000 characters (editable default).
- Never build strings aimed at named individuals or contact details.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
Build Narrow, Balanced and Broad Boolean strings for [Role] in [City] from posting titles, profile titles, posting skills and peer roles, each with its measured reach in Draup profiles.
```

### Follow-ups

- Make a version for [Search tool] that fits its character limit.
- Add a block that targets people currently at these companies: [companies].
- Measure the Balanced string's reach in [Other city] as well.
- Drop any must-have that cuts reach by more than half and show the new Narrow string.

### Tips

- Start with Balanced: narrow strings often miss good people who list fewer skills on their profile.
- Name your search tool so the syntax and length fit it.
- If reach drops sharply when a must-have is added, check with the hiring manager whether it really is a must-have; "Are my must-have skills too narrow?" sizes the pool with each one.
- For a specialty, profiles often show only the broad title: the specialty-titles half of Balanced and the must-have half find different people, so keep both.

## Intake meeting brief for a new req

- **id:** `sourcing-intake-brief`
- **What you get:** A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.
- **Use it when:** The day before an intake meeting for a new or reopened req, or straight after it when a manager expects a fast fill or an unusual profile. Use "Why is this role hard to hire?" for a driver-by-driver diagnosis, "Sourcing plan for one req" afterwards to plan where to search, and "Who is hiring this role most" for a deeper look at competing employers.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner
- **Time:** 6–10 min
- **Inputs:** Role (e.g. Cloud Architect); City (e.g. Dallas); Experience asked (e.g. 8–12 years); Budget (optional) (e.g. USD 150,000–175,000 annual base); Must-have skills (optional) (e.g. AWS, Terraform); Other asks (optional) (e.g. financial-services background, filled in 45 days); Version (optional) (e.g. to forward to the hiring manager)

### Detailed prompt

```text
Act as my recruiting partner for a hiring-manager intake. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Cloud Architect]
- City: [metro area, e.g. Dallas]
- Experience asked: [total years, e.g. 8–12]
- Budget (optional): [annual base range, e.g. USD 150,000–175,000]
- Must-have skills (optional): [e.g. AWS, Terraform]
- Other asks (optional): [e.g. "financial-services background, filled in 45 days"]
- Version (optional): [for me (default) or to forward to the manager]

STEPS
1. Resolve Role, City and skills; say which names were used.
2. Definition: 2 sentences from Draup's role definition.
3. Pool: talent size (95% range, projected supply growth), then the Experience asked band and its share.
4. Experience check: where the ask sits against Draup's one-third and two-thirds experience cut-offs here and the median minimum years in postings (last 12 months).
5. Difficulty: score, band, two strongest drivers. No score? Say so; set expectations from pool, postings and pay.
6. Pay: place the Budget in the base-pay range (below 10th percentile, 10th–median, median–90th, above) and against the experience band's modelled median (one try; if empty or equal to the overall median, the band adds nothing).
7. Competition: top 15 posting employers, last 12 months; total postings; IT and professional-services share.
8. Skills: top 10 posting skills; mark each must-have's rank.
9. Asks vs market: each ask against steps 3–8. An industry background or a timeline can't be sized in Draup: say so.
10. Three trade-offs: "If we keep X, expect Y; if we move to Z, we gain W", each grounded in one number.

OUTPUT
- Bottom line: 2 sentences: is this req realistic as written, and the biggest lever.
- Recommended next step: the one change to agree, who agrees it, and the number behind it.
- "The req in numbers": Measure | Value | Window and unit. Rows: talent pool; experience-band pool (share); hiring difficulty; median base (10th–90th); postings, last 12 months; median experience asked.
- "Asks vs market": Ask | Market | Gap (skip if no asks).
- "Three trade-offs to agree".
- "Who you're up against": top 5 employers, postings and type.
- "Five questions for the hiring manager", each tied to one number (version for me only).
- Gaps: no time-to-fill, applicant or offer-acceptance data in Draup; use your own history for the timeline.
- Detail: posting skills vs must-haves; competitors 6–15; driver scores.

RULES
- Budget under the 10th percentile or its top under the band median, or a band under 15% of the pool (editable defaults) = question 1 and trade-off 1.
- Forward version: neutral facts and options, no judgements of the manager; no questions or Detail.
- Difficulty is "low confidence" if its pool is under 50 or the 95% range is wider than ±15% (editable defaults).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 600 words, at most 2 tables before Gaps; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and Draup's confidence, plus the salary count (under 30 or Low confidence = indicative only, never question 1). Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). An experience filter removes the growth figure: say so.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers.
- Job postings cover about the last 12 months. Leave out job boards, aggregators, staffing firms and freelance or AI-training marketplaces; merge group units.
```

### Quick version

```text
Intake brief for [Role] in [City], [Experience asked] years, budget [Budget], asks [Other asks]: pool and band share, difficulty, pay band, competitors, skills, asks vs market, three trade-offs and five questions. Optional forwardable version.
```

### Follow-ups

- Rewrite this as the forward version for the hiring manager, with the asks-vs-market table and the three trade-offs only.
- Rerun with the experience band at [range] and show how the pool and pay change.
- Run "Target companies to source from" for this role and city.
- Compare the pool, difficulty and pay for this role in [Other city].
- Run "Are my must-have skills too narrow?" for the must-have skills and show which one shrinks the pool most.

### Tips

- Fill in the manager's asks: the asks-vs-market table is usually the most persuasive part of the brief.
- Bring the trade-offs and questions, not the tables: they keep the intake focused on decisions.
- Give the budget as annual base so it can be placed against Draup's pay band.
- Bring your own time-to-fill for similar roles; Draup gives difficulty, your history gives days.

## Candidate pitch versus target employers

- **id:** `sourcing-pitch-angles`
- **What you get:** Three pitch lines per target employer, built from where its employees rate it weakest and where your company scores better or has a real strength, plus a check of your pay range against the local market band.
- **Use it when:** You know which companies you recruit from and need a reason for their people to listen. Use "Recruit from one target company" instead for a full read on a single company (pool size, tenure, where its people go).
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** My company (e.g. northwindhealth.com); Target employers (e.g. northwindservices.com, contososervices.com); Role (e.g. Data Engineer); City (e.g. Hyderabad); My pay range (optional) (e.g. INR 2,200,000–2,800,000 annual base); My strengths (optional) (e.g. hybrid 2 days, owns the data platform end to end); Context (optional) (e.g. we can't match consulting bonuses)

### Detailed prompt

```text
Act as my recruitment marketing partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- My company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Target employers: [2–3 websites you recruit from, e.g. northwindservices.com, contososervices.com]
- Role: [the job you are filling, e.g. Data Engineer]
- City: [metro area, e.g. Hyderabad]
- My pay range (optional): [annual base, local currency, e.g. INR 2,200,000–2,800,000]
- My strengths (optional): [what's true about the job, e.g. "hybrid 2 days, owns the data platform end to end"]
- Context (optional): [anything else, e.g. "we can't match consulting bonuses"]

STEPS
1. Resolve each company by website, plus Role and City; say which names were used. If a website returns a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If my company isn't in Draup, continue with My strengths only and say so.
2. Employer brand: for my company and each target, pull Draup's employer-brand scores for [City]. Under about 300 city reviews or missing sub-scores? Use company-level scores and say so. Keep only the index, review count, pillar scores and sub-scores with weights.
3. For each target, find its 3 weakest sub-scores among those with weight over half the average (editable default). Put my score next to each.
4. Edge = my score 0.5+ higher; tie = within 0.3 either way (no meaningful difference); anything else = no edge (editable defaults).
5. Pay: the market annual base for [Role] in [City]. Try employer-level pay once. Place My pay range against the market band.
6. Pitch lines: for each target, 3 lines leading with something I genuinely offer where it scores weakest (an edge from step 4 or one of My strengths), phrased as what we offer, never as criticism. With neither, write "no evidenced edge"; never invent one.

OUTPUT
- Bottom line: 2 sentences: the strongest overall angle and the target where it lands best.
- Recommended next step: one action (e.g. "use the flexibility line in this week's outreach") and the score gap behind it.
- "Where each target is weakest": Target | Index (reviews) | 3 weakest (score) | My score on those | Edge?
- "Pitch lines": per target, an opener plus 3 lines, each tagged with its score gap or strength.
- "Pay check": market band, where my range sits, employer figures with salary counts.
- Gaps: scores are company or city level, not team level; check your offer-decline reasons and exit interviews.
- Detail: pillar scores for every company; low-weight sub-scores left out.

RULES
- Don't name the target company inside a line meant for candidates.
- If my pay range sits below the market median, don't lead with pay.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "employer-brand score, 0–10, with review count"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews or the job titles in them.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show how many salaries each figure rests on; leave out anything under 3 salaries (anecdotal) and call under 30 indicative only.
```

### Quick version

```text
Compare [My company] with [Target employers] on Draup employer-brand scores in [City]: each target's 3 weakest areas, where we're ahead, 3 pitch lines per target, and a pay check for [Role].
```

### Follow-ups

- Turn the pitch lines for [Target] into a 90-word InMail. Check your Draup licence before publishing Draup data externally.
- Add one more target employer: [website].
- Show the 5 pillar scores for all companies side by side.
- Which of these targets holds the most [Role] people in [City]?

### Tips

- Pitch your strength, not their weakness: candidates often respond better, and it keeps copy safe to send.
- City-level scores can differ from company scores; use the city when it has enough reviews.
- If your company isn't in Draup, fill in My strengths: the prompt still maps them to each target's weak spots.
- At banks, retailers and other employers with large frontline workforces, city scores mostly reflect frontline staff: read them as company culture, not team culture.

## Credential stack for a role

- **id:** `sourcing-credential-stack`
- **What you get:** The certifications employers ask for in postings next to the ones people in the role actually hold, merged and ranked, so you know which to filter on, which to make nice-to-have, and which shrink the pool.
- **Use it when:** Writing a search or a job ad where certifications matter (project management, cloud, security, healthcare, safety). Use "Build a Boolean search string" instead for titles and skills. Use "Where credential holders work and live" when you want to search on one credential.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Project Manager); Place (e.g. Singapore); Required certifications (optional) (e.g. PMP, PRINCE2); Context (optional) (e.g. IT projects, not construction)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Project Manager]
- Place: [city or country, e.g. Singapore]
- Required certifications (optional): [the hiring manager's list, e.g. PMP, PRINCE2]
- Context (optional): [anything else, e.g. "IT projects, not construction"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which names were used.
2. Asked: pull the certifications named in job postings for [Role] in [Place] in the last 12 months. Merge spellings and formats into one credential ("PMP certification", "Project Management Professional (PMP)" → PMP), and drop junk tokens, methods (Agile, Waterfall), company standards (ISO 9001, unless it is a personal auditor certificate), degrees, licences, issuing bodies and vendor names on their own, and credentials for a different job (e.g. nurse-practitioner boards for a staff-nurse search). Rank the top 10 merged credentials by postings mentioning them.
3. Held: certifications on profiles of people holding [Role] in [Place] today. Merge and drop the same way, plus online course completions, short learning badges and hobby certificates. Rank the top 10 merged credentials by profiles listing them.
4. Compare by rank only; first match wins:
   - Core: in the top 5 of both lists.
   - Ask-heavy: in the asked top 10 but outside the held top 10 (filtering on it shrinks the pool sharply).
   - Held-heavy: in the held top 10 but outside the asked top 10 (a good search signal, rarely required).
   - Other: the rest. Also tag Niche or local: country-specific schemes or credentials that mark a sub-segment (e.g. a site-safety course that points to construction projects); say which segment.
5. If Context narrows the job (e.g. IT, not construction), say which credentials belong to the other segment and leave them out of the advice.
6. For each Required certification: its rank in both lists and a verdict: filter on it, nice to have, or don't filter.

OUTPUT
- Bottom line: 2 sentences: the credential stack that defines this role here, and the one requirement most likely to shrink the pool.
- Recommended next step: one action (e.g. "move X from required to preferred before the search goes live") and the data point behind it.
- "Asked vs held" (top 10): Credential | Postings mentioning (last 12 months) | Profiles listing it | Pattern.
- "Search advice": Filter on / Nice to have / Don't filter, one line each.
- Gaps: Draup can't verify that a listed certification is current; postings and profiles phrase credentials loosely; check what your successful hires held.
- Detail: the variants merged into each credential; items dropped as junk or non-certifications.

RULES
- Posting and profile counts are different bases: compare ranks only, never the raw numbers.
- Merged counts can double-count a posting or profile that names two variants: write "about".
- Keep vendor product certifications (cloud, security, ERP): they are real credentials.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings mentioning, last 12 months"; "profiles listing, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- Certification lists are raw text: merge spelling variants and drop junk before ranking the top 10. Don't report education requirements from postings.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
Certifications in postings vs on profiles for [Role] in [Place]: merged top 10 each, labelled Core, Ask-heavy, Held-heavy or Niche, and a verdict on [Required certifications].
```

### Follow-ups

- Show the same comparison for people with 3–7 years of experience.
- Rewrite the requirements section of our job ad using this advice. Check your Draup licence before publishing Draup data externally.
- Run the same check for [Peer role] in [Place].
- Run "Build a Boolean search string" and include the Core credentials as a block.

### Tips

- Ask-heavy credentials are often the quickest way to unblock a stuck search: moving one to preferred can widen the pool a lot.
- Give the Context for broad roles such as Project Manager: credentials often split by segment.
- Held-heavy credentials make good search keywords even when they aren't required.

## Talent affected by recent layoffs

- **id:** `sourcing-layoff-talent`
- **What you get:** Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.
- **Use it when:** After a wave of layoff news, or when a role is hard to fill and you want a time-sensitive pool. Use "Layoff tracker for an industry or region" for a monthly view of who is cutting and why, and "Who is hiring this role most" for the demand side of the same market.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Mechanical Engineer); Place (e.g. Germany); Industry (optional) (e.g. Automotive); Window (optional) (e.g. 90 days)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Mechanical Engineer]
- Place: [country or city, e.g. Germany]
- Industry (optional): [e.g. Automotive]
- Window (optional): [default 90 days, maximum 365]

STEPS
1. Resolve Role, Place and Industry; say which names were used. Read every timing against today's date.
2. Layoff news in [Place] over the window (cuts, consultations, exit dates, phases, voluntary schemes); with an Industry, mark which items belong to it rather than filtering on it. Drop items whose tagged company isn't in the headline or highlights. One event = one company's programme: merge outlets and follow-ups, keeping the latest timing fact. Note jobs cut (as reported), functions or sites named, and every stated timing fact.
3. Likely free from, first match wins: Now = exits done, closure or administration, or a stated leave date passed; Within weeks = a stated leave date within 60 days (editable default) or cuts starting now; After consultation = consultation open (its stated end, or "end not stated"); Phased = a voluntary scheme or phases beyond 6 months (show the end year); else Not stated. Use only timing written in the items, never notice periods from memory. Recheck date = stated consultation end or first exit date, else 30 days out (editable default).
4. If Industry is given, pull Draup's list of companies whose workforce shrank in that industry (headcount change %). Keep up to 5 that also appear in the news; if fewer, check at most 2 more decliners for [Role] profiles in [Place] (the list has no location; inside step 5's cap). Flag spin-offs, divestments and defunct firms (no people released).
5. For up to 6 companies (editable default), re-resolve each by website (never reuse the news tag) and count people currently holding [Role] or its common title variants there in [Place] (Draup profiles). Different organisation or loose name match? Show both and ask me. No profiles under its exact name? Try its parent or local entity once; still none = "unknown".
6. Priority, first match wins (editable defaults): Low = a voluntary scheme only; High = cuts name [Role]'s function (or, for a city, sites there) and the company is in the top third of this table by role holders; Medium = one of the two (unknown count = not met); Low = neither.

OUTPUT
- Bottom line: 2 sentences: where affected [Role] talent is in [Place], and how much is free now versus later.
- Recommended next step: one action (who, which company's teams, by when) and the data point behind it.
- "Cuts that touch your role" (top 8, Now and Within weeks first): Company | Cut as reported (date), functions, sites | [Role] profiles in [Place] | Likely free from (recheck) | Priority.
- "Watch list": up to 5 shrinking companies with headcount change % and any flag.
- "Approach notes": 2 bullets on timing and tone.
- Gaps: no lists or dates of affected individuals; announced cuts are plans; role-holder counts are current staff, not the number affected.
- Detail: dropped stories; window.

RULES
- A cut is not available talent: phased or voluntary programmes release people slowly, if at all. A global cut mentioning [Place] in passing is "local share not stated".
- Use respectful wording ("affected employees").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place, industry and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words; top results first, then end with one line saying exactly what I get if I reply "continue".
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Shrinking-company lists have no period or location and favour smaller firms; flag defunct or implausible entries.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide one list's count by another's. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
Layoff news in [Place] ([Industry]) last 90 days, deduped: jobs cut as reported, functions, likely free from (now, weeks, after consultation, phased) with recheck dates, and how many [Role] people work at each cutting company there. No individuals.
```

### Follow-ups

- Extend the window to 180 days and add [Industry].
- Recheck the After consultation events on their recheck dates and update the table with any new exit dates or final numbers.
- Run "Recruit from one target company" for the High-priority company.
- Draft an 80-word outreach note for [Role] people at restructuring companies that never mentions the layoffs. Check your Draup licence before publishing Draup data externally.
- Repeat the role-holder counts for [Peer role].

### Tips

- Now and Within weeks groups usually respond fastest; phased schemes are often better for building a talent community than for filling a role this month.
- Rerun on the recheck dates: follow-up stories often add the exit date or final number the first headline lacked.
- Add an Industry to get the watch list of shrinking companies.
- In outreach, leave a candidate's employer's layoffs unmentioned and lead with the opportunity.

## Recruit from one target company

- **id:** `sourcing-company-deep-dive`
- **What you get:** A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- **Use it when:** A hiring manager asks for someone from a named company, you're deciding whether to work a big target, or (profile-only mode) an HRBP wants the make-up of a rival's team in one role. Use "Candidate pitch versus target employers" instead when you already know the targets and need the message, "Feeder companies behind a role" for the market-wide view of where a role's people come from, and "How a target company levels a role" to match its titles to your level.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Target company (e.g. woodgrovebank.com); Role (e.g. Software Engineer); City (e.g. Charlotte); Mode (optional) (e.g. profile only); My company (optional) (e.g. contosoretail.com)

### Detailed prompt

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target company: [website, e.g. woodgrovebank.com]
- Role: [e.g. Software Engineer]
- City: [metro area or country, e.g. Charlotte]
- Mode (optional): [sourcing call (default) or profile only]
- My company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]

STEPS
1. Resolve the target by website, Role and City. Different organisation, subsidiary, loose or suggested near match? Retry once by name, show both and ask me.
2. Pool: [Role] holders at [Target] in [City] today (Draup profiles); years at the company: median and shares under 3, 3–5 and over 10, from one distribution.
3. Profile only (no verdict): for the same people, top 8 metros (skip for one metro), inferred gender mix (male, female, unknown) and previous employers with 2+ profiles, top 8 (others grouped; no universities, student teams or own subsidiaries). Then go to OUTPUT.
4. Where its people go: [Target]'s talent flow in [City], filtered to [Role]'s job family from Draup's role definition. Top 8 destinations by exits with hires back, total exits and exit rate. Empty, or under 30 family exits? Also run all functions, labelled.
5. Employer brand: [Target]'s scores in [City] (company level under about 300 reviews): index, reviews, 3 weakest and 3 strongest sub-scores (weight over half the average).
6. Signals: [Target]'s layoff or restructuring news, last 90 days; none? its top hiring item.
7. Verdict, first match wins (editable defaults): Skip = under 15 role holders; Go = 50+ role holders and either 35%+ under 3 years or recent cuts touching the function; Maybe = the rest.

OUTPUT
- Bottom line: 2 sentences: Go, Maybe or Skip, and why (profile only: how many, where they cluster, how settled).
- Recommended next step: one action (who, which message, by when) and its data point.
- "Snapshot": Measure | Value | Window or base. Rows: role holders; median years at company; under 3 years; exits and exit rate; brand index (reviews); recent cuts. Profile only: swap flow, brand and cuts for 3–5 years, female share of known (unknown share) and top metro.
- "Where their people go" (top 6): Destination | Exits to | Hires from | Net (moves). Profile only: "Where they came from": Company | Profiles (top 8).
- "Pitch hooks" (sourcing call): 3 lines on [Target]'s weakest sub-scores, phrased as what we offer.
- Gaps: no intent-to-move data; brand scores cover all roles; profiles are a sample; check your ATS.
- Detail: all-function flow; strongest sub-scores; news; metros.

RULES
- If My company is a destination or previous employer, say so.
- Under 50 matching profiles = "small sample"; suggest title variants.
- Most under 1 year at the company? Say so; they are usually harder to move, so don't call the team restless (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words; top results first, then end with one line saying exactly what I get if I reply "continue".
- People data is aggregate only: no individuals' names, profiles or contact details. Gender is inferred with an unknown share; never infer ethnicity, nationality, age or other protected traits. Never divide one list's count by another's.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries, parent and same-name units before naming destinations; flag large one-way flows as likely transfers, divestitures or layoff waves. Lead with counts; an exit rate above 30% (editable default) is a small base; no percentages on fewer than 30 moves.
- Employer-brand scores are Draup's 0–10 index from employee reviews: show the review count; under about 300 reviews or missing sub-scores = directional. Never quote or paraphrase reviews.
- News: state the window. The company must be the actor; drop duplicates and mis-tagged items. Job-cut numbers are "as reported".
```

### Quick version

```text
Should we recruit [Role] from [Target company] in [City]? Role holders, tenure, where its people go, brand weak spots, recent cuts and a Go/Maybe/Skip call. Profile-only mode: metros, tenure, inferred gender mix, previous employers.
```

### Follow-ups

- Run the same read for [Second company] and compare the two.
- Turn the pitch hooks into a 3-message outreach sequence. Check your Draup licence before publishing Draup data externally.
- Rerun in profile-only mode for [Subsidiary], the company's technology arm, and combine the two.
- Show years at company only for people with 5–10 years of total experience at [Target].

### Tips

- When a hiring manager insists on one company, this read gives you the numbers for that conversation.
- Flow for one job family in one city can be thin; the all-functions view often shows the pattern more clearly.
- Use the website rather than the name so Draup lands on the parent company; big groups often keep specialists in a separate technology arm, so run it too if numbers look small.
- In profile-only mode, the 2–5 year tenure band is often a practical pool: past onboarding, not yet locked in.

## Other cities to source from

- **id:** `sourcing-other-cities`
- **What you get:** A ranked list of other cities in the country where people in your role live, with Draup profile counts and local base pay against your home city, so you can open remote or relocation searches where the pool is deep and pay expectations fit.
- **Use it when:** Your home city is fished out, or the role can be remote or relocated. Use "Target companies to source from" instead for employers inside one city.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Country (e.g. Spain); Home city (e.g. Madrid); Region (optional) (e.g. Catalonia); Work model (optional) (e.g. remote within the country); Context (optional) (e.g. we pay home-city rates wherever people live)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Data Scientist]
- Country: [e.g. Spain]
- Home city: [where the team sits, e.g. Madrid]
- Region (optional): [state or province, e.g. Catalonia; advised for large countries]
- Work model (optional): [remote, hybrid with relocation, or occasional travel; default: remote within the country]
- Context (optional): [anything else, e.g. "we pay home-city rates wherever people live"]

STEPS
1. Resolve Role, Country, Home city and Region to Draup's exact names; say which were used.
2. Where the people are: count the people who hold [Role] in each metro of [Region], or of [Country] if no Region (Draup's talent-pool profiles). The list can run to dozens of metros: keep the top 10 and note the home city's rank and count.
3. Pay: annual base median and 10th–90th percentile for [Role] in the top 8 metros, [Home city] if outside them, and [Country] as a whole, in one pass (local currency, USD at Draup's rate, confidence). A metro missing from the answer has no Draup pay data: say so.
4. For each metro, the pay gap against the home city's median (%).
5. Read each metro in this order, first match wins (editable defaults): Thin = under 5% of the home city's count or under 50 profiles; Pay unknown = no Draup pay, or a placeholder (several metros share one median, or a 10th percentile equals its 90th): label it "indicative", keep the row, leave it out of the pay gap and never rank it first; Open now = median at or below the home city (within 3% counts as level; editable default); Deep but pricey = median above home. If a smaller metro's median sits above the main hub's on Medium or Low confidence, label it "indicative".
6. Order the Open now metros: by size for hybrid with relocation; by size, then pay gap, for remote.

OUTPUT
- Bottom line: 2 sentences: the best 2–3 cities to open and what pay to expect there.
- Recommended next step: one action (e.g. "open a remote search in City A and City B this week at the home-city band") and the single data point that justifies it.
- "Where else the talent is" (top 10): City | Matching profiles | Median base (local currency) | vs home city | Read.
- "Pay note": the country median and 10th–90th percentile, and whether your home band travels.
- Gaps: profile counts aren't the full talent pool; Draup doesn't show willingness to relocate or remote preferences; check licensing, local employment rules and your remote-work policy.
- Detail: metros 11–20; confidence per city.

RULES
- Profile counts are Draup profiles, not talent-size estimates: never add them to or compare them with talent size.
- Compare pay only within this one pay pull (same date and method).
- Never suggest paying below a city's 10th percentile.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "matching profiles, current"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
Other cities in [Country] with [Role] talent: profile counts by metro, base pay vs [Home city], and which to open now for remote or relocation hiring.
```

### Follow-ups

- Add base pay for [City] and [City] and redo the ranking.
- Run "Target companies to source from" for the top Open now city.
- Show the same table for [Peer role].
- Write a short remote-role job-ad paragraph that names the top 3 cities. Check your Draup licence before publishing Draup data externally.

### Tips

- Pair this with your remote-work policy before opening searches: pay and employment rules vary by place.
- Smaller cities with Medium or Low pay confidence are worth checking against your own offers before you commit to a band.
- Run it for adjacent roles too: some cities are deep in one role and thin in its neighbours.
- For large countries, fill in Region: national metros often crowd out the in-state cities candidates will actually move between.

## Source countries for international recruitment

- **id:** `sourcing-source-countries`
- **What you get:** For one role, up to 3 source countries per pass compared on talent pool and projected growth, base pay in USD against your destination market, how hard the role is to hire at home, and labour-market basics, with a verdict per country and the ethical-recruitment checks to run first.
- **Use it when:** You can't fill a role at home (nurses, engineers, technologists) and are weighing recruiting people who will relocate from abroad. Use "Nearshore options for a high-cost home team" instead when the work can move to the people, and "Relocation offer for an international hire" once you have a candidate and need the offer.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Role (e.g. Registered Nurse); Destination (e.g. United Kingdom); Source countries (e.g. Philippines, India, Kenya); Experience wanted (optional) (e.g. 3+ years)

### Detailed prompt

```text
Act as my international-recruitment analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Registered Nurse]
- Destination: [where they will work, e.g. United Kingdom]
- Source countries: [up to 3 per pass, e.g. Philippines, India, Kenya]
- Experience wanted (optional): [total years, e.g. 3+]

STEPS
1. Resolve Role, Destination and each country to Draup's exact names (countries in full). More than 3 sources: run the first 3 and offer the rest (keeps the run near 12 lookups).
2. Pay, in one lookup for the Destination and every source: annual base median, 10th–90th percentile, confidence and USD. Work out each source median as a % of the Destination median (the pay pull). If Experience wanted is given, add the Destination's modelled median for that band (a second lookup), labelled.
3. Pool: for each source, one per lookup: talent size, 95% range, projected supply growth.
4. Home competition: hiring-difficulty score in each source country (one per lookup) with band and strongest driver; also the Destination's score, as the reason to look abroad.
5. Basics: one lookup for all sources: labour force, unemployment rate, median age, cost-of-living index. Top country only: political stability and rule of law.
6. Verdict, first match wins (editable defaults): Unknown = no pool or no usable pay (never ranked first); Hold = a pool under 1,000, or difficulty at home 0.5+ points above the Destination's (health and care roles: 5 or more), since recruiting there deepens a home shortage; Shortlist = the rest, ranked by pool, then growth (missing growth = "unknown", ranked last at a tie). A pay pull under 40% is a strong incentive to move, not a reason to rank higher. All Hold? Say the role is scarce everywhere; rank by pool and growth.

OUTPUT
- Bottom line: 2 sentences: the best one or two source countries for [Role] and what that means for our hiring plan.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Source countries side by side": Country | Pool (growth/yr, projected) | Median base, USD (% of destination) | Difficulty at home | Verdict.
- "Why recruit abroad": the Destination's difficulty score and top driver; its median base and 10th–90th range.
- "Before you recruit": 3 questions to settle outside Draup: does the sector's ethical-recruitment code or a restricted-country list cover a shortlisted country; is the qualification recognised; which visa route applies.
- Gaps: no visa rules, registration pass rates, migration intent or recruitment costs in Draup; ask licensed agencies and the regulator.
- Detail: pay ranges and confidence; pool ranges; basics; governance.

RULES
- Never present the pay gap as a saving: it is the incentive to move. Offers follow Destination pay.
- A source whose pay has Low confidence, or a 10th percentile equal to its 90th, is a placeholder: show and flag it, keep it out of the verdict.
- Use respectful language about source countries and the people who move.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and country to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers; scores within 0.3 points are a tie.
- Unemployment and governance are country figures describing the place, not the talent pool.
```

### Quick version

```text
For [Role] relocating to [Destination], compare [Source countries] (up to 3): talent pool and growth, base pay in USD against the destination, hiring difficulty at home, labour-market basics, a verdict per country and ethical-recruitment checks.
```

### Follow-ups

- Add [Fifth country] and [Sixth country] to the comparison.
- Show the Destination's modelled median for 0–2, 3–5 and 6–10 years so we can set the offer band for international recruits.
- Run "Relocation offer for an international hire" for a [Role] moving from [Top country] to [Destination] with [N] years' experience.
- Write a one-page business case for an international recruitment campaign from this. Check your Draup licence before publishing Draup data externally.

### Tips

- In healthcare, check the WHO Global Code of Practice on the International Recruitment of Health Personnel and your own country's code (for example the UK's code of practice for international recruitment) before approaching any source country.
- A low hiring-difficulty score at home often means local employers have room to absorb talent; a high score can mean recruiting there deepens a local shortage.
- The pay gap is the reason people move, not your budget: offers usually follow destination pay and the experience band.
- Run the role with the destination as the first country you name so its pay sits in the same lookup as the sources.

## Where people with a skill stack work

- **id:** `sourcing-skill-stack-employers`
- **What you get:** Where people who list your must-have skill combination work today, the job titles they actually use, and (for a country) the cities they live in, so you can search on skills when the job title is too generic to find them.
- **Use it when:** The title is too generic or too varied to search on, for example streaming engineers who call themselves software engineers. Use "Size a niche skill combination" instead to size the pool with a range, and "Target companies to source from" when a clear job title defines the talent.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Skills (e.g. Apache Kafka, Apache Flink); Place (e.g. Bengaluru); Role (optional) (e.g. Data Engineer); Experience band (optional) (e.g. 4–10 years); Exclude (optional) (e.g. Northwind Health); Context (optional) (e.g. real-time payments work)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skills: [2–4 must-have skills, e.g. Apache Kafka, Apache Flink]
- Place: [city or country, e.g. Bengaluru]
- Role (optional): [narrow to one role, e.g. Data Engineer; default: any title]
- Experience band (optional): [total years, e.g. 4–10; default: all]
- Exclude (optional): [your own company or no-hire clients, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "real-time payments work"]

STEPS
1. Resolve each skill, Place and Role; say which names were used. Short skill names can match unrelated skills: check the meaning and retry once with the fuller name. Over 4 skills? Ask which 4 matter most.
2. Group size: count Draup's talent-pool profiles in [Place] listing all the skills (plus Role and band if given). Under 50? Also count those listing any of them and say which group the answer uses.
3. Where they work: current employers of the same group. Work with the top 30: merge variants and parent/subsidiary rows; drop self-employed, freelance, junk rows and excluded companies.
4. Classify the top 15: in-house, IT services or consulting, or staffing/RPO, checking Draup's company profile for up to 5 you can't place ("unclear" rather than guess). Leave out likely mix-ups with a similarly named company (e.g. a small firm based abroad with many local profiles).
5. Titles: the job titles of the same group, merged into title families (seniority, numbering and spelling variants such as "sde 2" and "software engineer ii"); drop one-offs; keep the top 8. Several professions among them? Say so and suggest adding Role.
6. If Place is a country, pull the same group by metro and keep the top 8.
7. Start here: 5 in-house employers with 10+ matching profiles (editable default; fewer? take the largest and say so), largest first.

OUTPUT
- Bottom line: 2 sentences: where people with this stack work in [Place], and which titles they hide behind.
- Recommended next step: one concrete action (who searches which employers with which skills block, by when) and the single data point that justifies it.
- "Where they work" (top 10): Rank | Company | Profiles with the stack | Type.
- "Titles they use" (top 8 title families): Title family | Profiles | Search note (e.g. "too generic alone: pair with the skills block").
- "Start here": 5 employers, one line each on why.
- Gaps: profiles show declared skills, not depth or recent use, and miss people who don't list a skill; check your own hires' skills.
- Detail: employers 11–15; services firms; metros (country only); skill names and filters; rows dropped.

RULES
- Counts are profiles listing every skill (or any, if step 2 switched), not the estimated talent pool: never call them market size.
- Treat employers with fewer than 5 matching profiles (editable default) as too thin to rank.
- If the top title families are generic (software engineer, consultant, developer), say so in the bottom line: search on skills, not titles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles listing both skills, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every skill, place, role and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer, title and location counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
```

### Quick version

```text
Where do people who list [Skills] in [Place] work now? Top 15 current employers (in-house vs services), the titles they use, cities if [Place] is a country, and 5 employers to search first.
```

### Follow-ups

- Build a Boolean string that searches on these skills plus the top 3 title families, without relying on one job title.
- Run "How movable is this talent pool" for the top 4 in-house employers on this list.
- Show the same view for people with 3–6 years of experience only.
- Add [Skill] as a third must-have and show how the employer list changes.

### Tips

- Two or three tight skills usually find people better than a long list: every extra skill required shrinks the group.
- Use the full product name for short or ambiguous skills ("Apache Flink", not "Flink") so Draup matches the right one.
- When the top titles are generic, put the skills block first in your search and keep titles as a loose filter.

## Sourcing plan for one req

- **id:** `sourcing-req-plan`
- **What you get:** A one-page day-one sourcing plan for a single req: five companies to search first, the titles to use, a ready-to-paste Boolean string with its reach, two or three back-up cities, and one pitch line, each tied to the number behind it.
- **Use it when:** Day one of a new req, when you want one page covering where to search, what to type and what to say. Use "Target companies to source from", "Build a Boolean search string", "Other cities to source from" or "Candidate pitch versus target employers" when you need any one of these in depth, and "Intake meeting brief for a new req" before the hiring-manager meeting.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 6–10 min
- **Inputs:** Role (e.g. Cyber Security Analyst); City (e.g. Warsaw); Must-have skills (optional) (e.g. Splunk, incident response); My strengths (optional) (e.g. fully remote within Poland, 24/7 SOC with a career ladder); Exclude (optional) (e.g. Fabrikam Manufacturing and its clients); Context (optional) (e.g. two hires by end of quarter)

### Detailed prompt

```text
Act as my sourcing lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Cyber Security Analyst]
- City: [metro area, e.g. Warsaw]
- Must-have skills (optional): [up to 2, e.g. Splunk, incident response]
- My strengths (optional): [true about the job, e.g. "fully remote, 24/7 SOC with a career ladder"]
- Exclude (optional): [e.g. Fabrikam Manufacturing — skip if you ran the start-here prompt]
- Context (optional): [e.g. "two hires by end of quarter"]

STEPS
1. Resolve Role, City and must-haves; say which names were used. A specialty of a broader Draup role (e.g. ICU nurse → Registered Nurse)? Use that role, say so, and favour specialty-word titles.
2. Targets: current employers of people holding [Role] in [City]. Top 30: merge variants; drop junk, freelance, staffing, excluded and look-alike companies. Pick 5 in-house "Start here" companies with 10+ profiles (editable default; else the largest), plus the next 2 largest as a second ring.
3. Titles: the top 15 posting titles (last 12 months) and top 15 profile titles for [Role] in [City]; keep the 5–7 that cover most of both, seniority words aside.
4. Skills: the top 20 posting skills; pick 3–5 role-defining ones; give each must-have's count or "outside the top 20".
5. Balanced string: titles AND any must-have (none given: any role skill); specialty: specialty titles OR (titles AND any must-have); NOT obvious false positives. Reach in [City] profiles, exclusions left out (specialty: count both halves, report "at least" the larger); zero? retry once with posting-skill spellings.
6. Back-up cities: the 2–3 metros after [City] with the most [Role] profiles in its state or region (small country: whole country).
7. Pitch line: employer-brand scores for the largest Start-here company in [City] (wrong organisation or a subsidiary? retry by name and say so; company level under about 300 reviews). From its weakest sub-score with weight over half the average (editable default), write one line on what we offer there from My strengths (never criticise or name the target); no match? write "no evidenced edge" and a question for the hiring manager.

OUTPUT
- Bottom line: 2 sentences: where to start and the reachable pool's size.
- Recommended next step: one action this week and its data point.
- "Plan on a page": Lever | What to do | Number behind it. Rows: Start here; Second ring; Titles; String reach; Back-up cities; Pitch line.
- "Your string": one code block headed with its reach.
- "Week one": 3 bullets, in order: Start here, second ring, back-up city.
- Gaps: reach is a guide, not your tool's count; no intent-to-move or response data; check your ATS for past candidates.
- Detail: counts behind each row; title and skill lists; brand scores.

RULES
- Profile counts, posting counts and reach are different measures: never combine or rank them together.
- Stay near 12 lookups.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "matching profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates; leave out job boards and aggregators.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews.
```

### Quick version

```text
Day-one sourcing plan for [Role] in [City]: 5 companies to search first, titles to use, a Balanced Boolean string with its reach, 2–3 back-up cities and one pitch line, each with the number behind it.
```

### Follow-ups

- Expand the Boolean part into Narrow, Balanced and Broad strings for LinkedIn Recruiter, with the reach of each.
- Run "Candidate pitch versus target employers" for the top 3 Start-here companies.
- Turn this plan into a short update for the hiring manager. Check your Draup licence before publishing Draup data externally.
- Repeat the plan for the best back-up city.

### Tips

- Run "Intake meeting brief for a new req" first if the req hasn't had its intake: the plan is only as good as the agreed must-haves.
- Fill in My strengths: the pitch line is far stronger when it answers a target's weak spot with something true about your job.
- Re-run the plan after two weeks with what you learned (titles that worked, companies that replied) in Context.

## Find a specialty inside a broad role

- **id:** `sourcing-specialty-pool`
- **What you get:** The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it.
- **Use it when:** The req is a specialty (ICU, ED or OR nurse; payments QA engineer; SAP FICO consultant) and broad-role answers feel generic. Use "Target companies to source from" instead when the job is a Draup role in its own right, and "Build a Boolean search string" afterwards to turn the titles into a string.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Specialty (e.g. ICU nurse); Specialty words (e.g. ICU, critical care, intensive care); City (e.g. Dallas–Fort Worth); Specialty skill (optional) (e.g. critical care); Leave out (optional) (e.g. NICU, PICU, pediatric); Context (optional) (e.g. adult ICU, nights)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Specialty: [the job as the hiring manager says it, e.g. ICU nurse]
- Specialty words: [title words that mark it, e.g. ICU, critical care, intensive care]
- City: [metro area, e.g. Dallas–Fort Worth]
- Specialty skill (optional): [e.g. critical care]
- Leave out (optional): [neighbouring specialties, e.g. NICU, PICU, pediatric]
- Context (optional): [e.g. "adult ICU, nights"]

STEPS
1. Resolve the broader Draup role behind Specialty (e.g. ICU nurse → Registered Nurse), City and Specialty skill to Draup's exact names; say which were used. If Specialty is itself a Draup role, say so and suggest "Target companies to source from".
2. Posting titles: the top 15 normalised posting titles for the broader role in [City], last 12 months, containing any Specialty word. Drop titles with a Leave out word or for a different job (e.g. nurse practitioner, student programmes); merge variants.
3. Who posts them: the top 15 companies posting those titles, same window. Merge brands and subsidiaries into the parent where the link is clear; flag staffing firms; drop look-alikes.
4. Specialty pool: count [City] profiles whose current title contains a Specialty word and a word of the broader role (e.g. nurse, RN); pull their top 15 titles. With a Specialty skill, also count broader-role holders listing it. Show both counts; never add them.
5. Who holds them: current employers of the specialty-titled profiles. From the top 30, merge the same way; drop junk, look-alikes and employers outside the specialty's setting (e.g. city governments); keep the top 10, marked Yes or No for appearing in step 3.
6. Marking credential: certifications on the same profiles. Merge spellings ("CCRN", "critical care registered nurse (ccrn)"); drop licences, degrees, issuing bodies, course badges and credentials every broader-role holder needs (e.g. basic life support). Name the top 1–2 left, with merged counts.
7. Titles to search: the 5–7 titles from steps 2 and 4 covering most of both, seniority words aside.

OUTPUT
- Bottom line: 2 sentences: the specialty-titled pool in [City] (a floor, not the whole pool) and where most of it works.
- Recommended next step: one action (who, what, by when) and its data point.
- "Where the specialty works" (top 10): Employer | Specialty-titled profiles | Also posting? (Yes with postings, or No).
- "How to spot them": titles to search; marking credential with merged count; Specialty skill count if given.
- Gaps: many specialists list only the broader title, so title counts under-count the pool; Draup has no unit, shift, licence or contract data; check your ATS for past specialty hires.
- Detail: posting titles with counts; companies posting (staffing flagged); profile titles; credential variants merged.

RULES
- Posting and profile counts are different measures: separate columns, never combined, divided or ranked together.
- Under 50 specialty-titled profiles (editable default)? Call the specialty thin in [City] and suggest "Other cities to source from".
- Never name a credential every broader-role holder needs as the marker.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "specialty-titled profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
For [Specialty] in [City], filed under a broader Draup role: specialty-titled profiles (a floor), top 10 employers holding them, who posts those titles (last 12 months), titles to search and the credential that marks the specialty.
```

### Follow-ups

- Build Narrow, Balanced and Broad Boolean strings for this specialty using the titles and marking credential above.
- Run the same specialty map for [City B] and [City C] and compare the specialty-titled pools.
- Which of the top 5 holding employers have announced job cuts in the last 90 days?
- Write a two-line outreach opener for these specialists at the top holding employers. Check your Draup licence before publishing Draup data externally.

### Tips

- Give two or three Specialty words: specialists title themselves in many ways (ICU, critical care, intensive care, CVICU).
- Use Leave out generously: neighbouring specialties (neonatal, pediatric) often share the same words and can swamp an adult search.
- An employer that holds many specialists but rarely posts the titles is often a steadier source than a heavy poster that is short-staffed itself.

## Where credential holders work and live

- **id:** `sourcing-credential-holders`
- **What you get:** Where people who list a given certification (e.g. CCRN, CISSP, PMP) live by metro and work by employer, what jobs they hold, and which employers ask for it in postings.
- **Use it when:** A credential is the real filter for the req and you want to search on it. Use "Credential stack for a role" first to decide which credentials to require, and "Find a specialty inside a broad role" when a specialty title, not a credential, defines the talent.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Credential (e.g. CISSP / Certified Information Systems Security Professional); Region (e.g. Texas); City (optional) (e.g. Austin); Title words (optional) (e.g. security, cyber); Context (optional) (e.g. need people who can start within 60 days)

### Detailed prompt

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Credential: [short form and full name, e.g. CISSP / Certified Information Systems Security Professional]
- Region: [state, province or country, e.g. Texas]
- City (optional): [metro for the employer list; default: the largest metro in Region]
- Title words (optional): [to keep one job family, e.g. security, cyber]
- Context (optional): [anything else, e.g. "need people who can start within 60 days"]

STEPS
1. Resolve Region and City to Draup's exact names; say which were used. Search profiles for the credential's short form first; if fewer than 50 holders in Region (editable default), retry once with the full name and say which spelling worked.
2. Where they live: count profiles listing [Credential] in each metro of [Region]. Keep the top 10 with counts and note the Region total.
3. Where they work: current employers of holders in [City]. Work with the top 30: merge variants and brands into parents; tag each In-house, Consulting or IT services, Staffing, Government or military; drop junk rows and look-alikes (a name that only resembles a known employer, or an organisation clearly outside the region); keep the top 10.
4. What they do: the top 15 current titles of holders in [City]; merge spelling variants and group them into 3–5 job families (e.g. security engineering, security management, audit).
5. Who asks for it: the top 15 companies whose job postings in [City] name [Credential], last 12 months (job boards excluded). Merge names; flag staffing firms. Mark each step-3 employer Yes or No for appearing here.
6. If Title words are given, repeat steps 2–3 for holders whose titles contain them and show both views.

OUTPUT
- Bottom line: 2 sentences: where holders of [Credential] are concentrated in [Region] and the employers to search first in [City].
- Recommended next step: one action (e.g. "search the top 3 in-house holders this week with the credential plus the top two titles") and the data point behind it.
- "Where they live" (top 10): Metro | Profiles listing [Credential].
- "Where they work in [City]" (top 10): Employer | Holders | Type | Also asking in postings?
- Gaps: credentials are self-listed on profiles and may have lapsed; Draup can't verify them; postings that ask for it don't show how many hires; check the issuing body's verification before an offer.
- Detail: job families and titles held; companies asking (staffing flagged); spellings searched.

RULES
- Holder counts are profiles listing the credential, a floor: write "at least" and never compare them with talent-size estimates.
- Posting counts and holder counts are different measures: separate columns, never combined, divided or ranked together.
- Government and military holders: list them, labelled; transition timing and clearance rules differ, so never rank them first without saying so.
- Staffing firms post for unnamed clients: list them separately, never as the employer behind the demand.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "profiles listing CISSP, current"; "postings naming it, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every credential, company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
Where people listing [Credential] live in [Region] (top 10 metros) and work in [City] (top 10 employers, typed), the jobs they hold, and which companies ask for it in postings (last 12 months).
```

### Follow-ups

- Build a Boolean string for [Credential] holders in [City] using the top titles above, with the credential's short form and full name.
- Repeat the employer list for the second-largest metro.
- Compare the in-house employers above on employer brand so I can pick the pitch.
- Write a short note to the hiring manager on where holders sit and what that means for the search. Check your Draup licence before publishing Draup data externally.

### Tips

- Search both the short form and the full name: people list credentials in many formats.
- Large holder counts at consulting and IT-services firms often mean billable specialists who are open to an in-house move.
- Government and military holders can be strong fits, but transition dates and clearance rules shape when they can start.

## Client and candidate map for one role

- **id:** `sourcing-client-candidate-map`
- **What you get:** One page for a staffing or RPO firm: the employers posting most for a role in a city (client leads) next to the employers holding the most people (candidate sources), with overlaps, your own clients and staffing competitors flagged.
- **Use it when:** You place this role in this city and want to work both sides at once: who to pitch and where to source. Use "Who is hiring this role most" instead for posting trends over time, and "Target companies to source from" for an in-house sourcing list.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Registered Nurse); City (e.g. Dallas–Fort Worth); Specialty words (optional) (e.g. ICU, critical care); My clients (optional) (e.g. Northwind Health); Context (optional) (e.g. we place contract and permanent staff)

### Detailed prompt

```text
Act as my staffing-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you place, e.g. Registered Nurse]
- City: [metro area, e.g. Dallas–Fort Worth]
- Specialty words (optional): [title words that narrow it, e.g. ICU, critical care]
- My clients (optional): [companies you already serve, e.g. Northwind Health — skip if you ran the start-here prompt]
- Context (optional): [anything else, e.g. "we place contract and permanent staff"]

STEPS
1. Resolve Role and City to Draup's exact names and say which were used. With specialty words, keep only titles containing them in steps 2 and 3.
2. Client side: the top 20 companies posting for [Role] in [City], last 12 months (job boards excluded). Merge duplicate names, brands and subsidiaries into the parent where Draup or the name shows the link; drop look-alikes (a name that only resembles a known employer); move staffing firms to their own list. Rank the rest by postings.
3. Candidate side: current employers of people holding [Role] in [City] (Draup profiles). Work with the top 30: merge variants and brands into parents the same way; drop junk, freelance and staffing rows; rank the top 20 by profiles.
4. Label every company in the top 10 of either list, in this order, first match wins (editable defaults):
   - Off-limits: one of My clients that appears on the candidate side (you can't recruit its people).
   - Both: top 10 in one list and top 20 in the other (hiring hard and holding talent).
   - Client lead: top 10 by postings, outside the top 20 by profiles.
   - Candidate source: top 10 by profiles, outside the top 20 by postings.
5. Staffing competition: the staffing firms from step 2 with posting counts, and their combined share of the top 20's postings.

OUTPUT
- Bottom line: 2 sentences: the best 2–3 client leads and the best 2–3 candidate sources for [Role] in [City].
- Recommended next step: one action (e.g. "pitch Company A this week; source from Company B and Company C") and the data point behind it.
- "The map" (up to 15 rows, Both first): Company | Postings rank (count) | Profiles rank (count) | Label.
- "Staffing competition": firms, postings and combined share.
- Gaps: postings are adverts, not open reqs; profile counts aren't headcount; Draup can't see client agreements or no-recruit clauses, so check them before sourcing from any client.
- Detail: companies 16–20 on each side; merges and look-alikes dropped.

RULES
- Compare by rank only: never add, divide or ratio a posting count against a profile count.
- Never suggest recruiting from a company labelled Off-limits, and say once that Both companies may become clients.
- If a parent merge moves a company between labels, say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

### Quick version

```text
For [Role] in [City]: top posting companies (client leads, last 12 months) next to top current employers (candidate sources), each labelled Both, Client lead, Candidate source or Off-limits, plus staffing competitors.
```

### Follow-ups

- Re-run the client side on the last 90 days versus the 90 days before and mark which client leads are ramping.
- Run "Candidate pitch versus target employers" for the top 3 candidate sources.
- Draft a short business-development note to the top client lead on what the market looks like for this role. Check your Draup licence before publishing Draup data externally.
- Repeat the map with specialty words added to see whether the leads change.

### Tips

- Keep My clients up to date: it protects client relationships by marking their people off-limits.
- A company in Both is often struggling to fill the role itself: a warm client lead, but handle its people carefully.
- Add specialty words when you place a niche: broad-role maps can hide very different specialty markets.

## Which employers to market a candidate to

- **id:** `sourcing-market-candidate`
- **What you get:** For up to 5 anonymised candidate profiles, the in-house employers posting that profile now in the candidate's city, which of them are new or ramping up, and how hard the role is to hire there, so you know where to send each profile first.
- **Use it when:** You have a strong candidate or a consultant coming off assignment and want to market them to employers (a most-placeable-candidate or bench-placement push). Use "Find clients for my staffing desk" for desk-level business development across the roles you place, and "Client and candidate map for one role" to work clients and candidate sources for one role at once.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Candidate profiles (e.g. C1 | Data Engineer | Snowflake, Python, dbt | Atlanta | 7 years); Do not approach (optional) (e.g. C1: Fabrikam Manufacturing (current employer)); Our clients (optional) (e.g. Northwind Health, Contoso Retail); Context (optional) (e.g. C1 open to hybrid, not to relocation)

### Detailed prompt

```text
Act as my candidate-marketing analyst at a staffing firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Candidate profiles: [up to 5, anonymised: code | role | 3–5 skills | city | years, e.g. "C1 | Data Engineer | Snowflake, Python, dbt | Atlanta | 7"]
- Do not approach (optional): [per code, current employer and employers ruled out, e.g. "C1: Fabrikam Manufacturing"]
- Our clients (optional): [e.g. Northwind Health, Contoso Retail — skip if you ran the start-here prompt]
- Context (optional): [e.g. "C1 open to hybrid, not to relocation"]

STEPS
1. Resolve each profile's role, skills and city to Draup's exact names; say which were used. Common titles may not be Draup roles: use the nearest role and say so. First pass: 3 profiles (editable default); offer the rest.
2. Match: for each profile, postings for the role in the city asking for its two most distinctive skills (both required), in two windows: the last 6 months and the 6 months before. Top 25 employers per window, job boards excluded.
3. Clean: remove remaining job boards, aggregators and staffing or search firms (flag unknown names that look like agencies); merge parent and subsidiary; drop employers implausible for the role and Do-not-approach names. List IT-services and consulting firms separately as subcontracting leads (both? count as services; flag, don't drop, unsure names).
4. Under 5 in-house employers with 3+ recent postings? Rerun once with the role and the single most distinctive skill, and say the match was widened.
5. Momentum, first match wins (editable defaults): New = 3+ recent postings and absent from the earlier top 25; Ramping = 3+ recent and at least 1.5 times its earlier count; Cooling = earlier count 6+ and recent at most half of it; Steady = 3+ recent; Light = 1–2. An employer absent from either list had at most that list's lowest count: say "at most N".
6. Pitch strength: hiring-difficulty score for each role in its city (roles in one city share a lookup), band and strongest driver.

OUTPUT
- Bottom line: 2 sentences: which profile is easiest to place and where, and which needs a wider net.
- Recommended next step: one action (e.g. "Recruiter sends C1 to the top 3 New or Ramping employers by Thursday") and the number behind it.
- One block per profile, headed with code, role, city and difficulty (score, band). Table "Send to first": Employer | Postings, last 6 months | Prior 6 months | Momentum | Our client? Top 8 in-house, New and Ramping first, then by recent postings; Cooling last.
- "Pitch line" per profile: one sentence on its difficulty band and skills match, no identifiers.
- Gaps: postings show demand, not budget, openness to agency candidates or whether a role is filled; check your CRM for past submissions.
- Detail: IT-services and consulting leads; widened matches; staffing firms posting the same profile (your competitors).

RULES
- Phone-first: full tables for the first 2 profiles; later profiles as a short list (top 5 employers with momentum), tables in Detail.
- Never output a candidate's name, current employer or other identifiers; use the codes.
- List Light employers only when fewer than 5 others exist.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "postings, 6 months to [month]"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Job postings: use the two explicit 6-month windows. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers; scores within 0.3 points are a tie.
```

### Quick version

```text
For up to 5 anonymised candidate profiles (role, skills, city, years): in-house employers posting that role and skill pair in the city, last 6 months vs prior 6, momentum flags, hiring difficulty and a pitch line.
```

### Follow-ups

- Run the next profiles: [C4] and [C5].
- Draft a 90-word marketing email for C1 to the top New employer, with no candidate identifiers. Check your Draup licence before publishing Draup data externally.
- Widen C2's match to the whole state or country and show any new employers.
- Run "Client hiring brief for a staffing pitch" for the top Ramping employer that is not yet our client.

### Tips

- Pick the two skills that set the candidate apart (for example a specific platform rather than a general language): common skills match almost every posting.
- New and Ramping employers are often more open to agency candidates than steady posters, which may already have preferred suppliers.
- Get the candidate's consent before sending even an anonymised profile, and log every send in your CRM.
- IT-services and consulting firms in Detail can be subcontracting routes for contract consultants.

## Market map for a leadership search

- **id:** `sourcing-leadership-market-map`
- **What you get:** A counts-only market map for a senior search: how many people hold the leadership title in a country or metro, which employers and metros hold most of them, how settled they are, which employers are recruiting that layer now, and the senior pay band, with no names.
- **Use it when:** You've won or are pitching a retained or executive search (for example a head of data, plant director or finance director) and need the market map for the kick-off or the client update. Use "Find a leader for the new centre" when the search is tied to one candidate city for a site launch, and "Leader moves in my function at rivals" for recent moves in and out of rival leadership teams. In-house HR checking succession cover should start with "External bench for a succession plan".
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 6–10 min
- **Inputs:** Leadership title (e.g. head of data); Title variants (optional) (e.g. chief data officer, director of data); Exclude words (optional) (e.g. data protection, data centre, privacy); Place (e.g. United Kingdom); Minimum experience (optional) (e.g. 12 years); Client (optional) (e.g. Contoso Retail)

### Detailed prompt

```text
Act as my executive-search researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Leadership title: [as written on profiles, e.g. head of data]
- Title variants (optional): [up to 3, e.g. chief data officer, director of data]
- Exclude words (optional): [different jobs sharing the words, e.g. data protection, data centre]
- Place: [country or metro, e.g. United Kingdom]
- Minimum experience (optional): [total years; default 12]
- Client (optional): [e.g. Contoso Retail; left out of targets]

STEPS
1. Resolve Place. Search the title and variants as written on profiles, with Exclude words removed and minimum experience applied.
2. Title check: titles match word by word, not as phrases. Judge the top 50 title rows: if over a fifth of their profiles are a different job (e.g. sales, marketing), add those words to Exclude words, rerun once and report the on-target share.
3. Where they work: current employers, top 15 after merging spelling variants and parent with subsidiary; flag recruiters, public bodies and implausible names. Work out the top 10's share; count the Client separately.
4. Where they live: top 10 metros (skip for one metro).
5. How settled: years at current employer from one distribution: median; shares under 2, 2–5 and over 8 years.
6. Who is recruiting this layer: postings for the titles in the Place, last 12 months vs the 12 before (top 25 employers each); keep the top 8 in-house with both counts.
7. Senior pay: resolve the closest Draup role by searching the title's core noun (e.g. "data" → Chief Data Officer); pull annual base in the Place (median, 10th–90th, confidence, salary count), then one try at the minimum-experience band's modelled median.

OUTPUT
- Bottom line: 2 sentences: how deep and concentrated this market is, and where to start.
- Recommended next step: one action (who, which employers, by when) and the number behind it.
- "Where the leaders are": Rank | Employer | Profiles | Share of list. Top 10, Client excluded.
- "The market in numbers": Measure | Value | Base. Rows: profiles matched; market depth; titles on target; top-10 employer share; top 3 metros; median years at employer; under 2 years; median base and 10th–90th (salaries).
- "Recruiting this layer now": top 5 in-house employers, postings, last 12 months vs prior 12.
- Gaps: profiles are a sample; no reporting lines, intent to move or notice terms; names come from your own research.
- Detail: employers 11–15; metros; title check (grouped); recruiters posting this title.

RULES
- Employers with 1–2 matching profiles are grouped as "others"; titles are grouped too, never showing a single-profile title that names an employer or unit, so no one can be identified.
- Market depth = matched profiles × on-target share (editable defaults): Deep = 200+; Workable = 50–199; Thin = under 50 (suggest variants). Top 10 employers hold 40%+ of the list = concentrated, 20–39% = mixed, under 20% = fragmented.
- Leadership pay: under 30 salaries, Low confidence, or a 10th percentile equal to the 90th = indicative only; never quote it to the client as a range.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 550 words; top results first, then offer more.
- People data is aggregate only: no individuals' names, profiles or contacts; never infer ethnicity, nationality, age or other protected traits. Never divide one list's count by another's; shares are of Draup profiles, not of every leader.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Job postings: remove job boards, aggregators, recruiters and search firms, and merge duplicate company names.
- End with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Counts-only market map for [Leadership title] (+ variants) in [Place], [Minimum experience]+ years: top employers and metros, title check, tenure, employers recruiting this layer now, and senior base pay. No names.
```

### Follow-ups

- Rerun for [Metro] only and compare its top employers with the national list.
- Show the same map for [Adjacent title], the layer below, as a bench for the search.
- Turn this into a one-page market update for the client. Check your Draup licence before publishing Draup data externally.
- Run "Recruit from one target company" for the top employer on the list.

### Tips

- Write titles the way leaders put them on profiles; two or three variants usually catch most of the market without much noise.
- Leadership titles share words with unrelated jobs; the title check and Exclude words keep the map honest.
- A fragmented market favours a broad research sweep; a concentrated one favours mapping a few target employers in depth.
- If the answer stops early in your chat tool, ask for one list at a time, starting with current employers.

## Degree mix of the talent pool

- **id:** `sourcing-degree-mix`
- **What you get:** The share of people in a role and place whose highest degree is a bachelor's, master's or doctorate, for the whole pool and for the experience band you are hiring, plus the schools they come from, so you can tell whether a degree requirement is realistic.
- **Use it when:** A hiring manager wants a master's or PhD, or you are sourcing for research-heavy, quant or ML roles where advanced degrees matter. Use "Schools that produce this talent" instead when you want alumni networks and pipeline partners rather than the degree levels, and "Which degrees feed a role" for graduate completions by major.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Job title (e.g. machine learning engineer); Place (e.g. Toronto); Degree asked for (optional) (e.g. master's or above); Experience band (optional) (e.g. 0–5 years); Compare with (optional) (e.g. Montreal, or the title data scientist); Title variants (optional) (e.g. ml engineer)

### Detailed prompt

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Job title: [as written on profiles, e.g. machine learning engineer]
- Place: [city, metro or country, e.g. Toronto]
- Title variants (optional): [up to 3, e.g. ml engineer]
- Degree asked for (optional): [e.g. master's or above; PhD]
- Experience band (optional): [total years, e.g. 0–5]
- Compare with (optional): [one other place OR one other title, e.g. Montreal]

STEPS
1. Resolve Place to Draup's exact name and say which was used. Draup's people lists match job titles as written on profiles: search my Job title plus variants and say which titles were searched.
2. Highest degree for the whole pool: profile counts for doctorate, master's, bachelor's and below bachelor's (associate, diploma, certificate, high-school equivalent grouped). Work out each as a share of profiles with a known degree.
3. Base and coverage: the total number of matching profiles (one total, no gender split). Degree known = step 2's sum ÷ this total; under 70% (editable default)? Say the mix may not represent the pool.
4. If Experience band is given, repeat step 2 with that band applied. This shows what is realistic for the level you are hiring, not the whole market.
5. If Compare with is given, repeat step 2 for that place or title (whole pool, plus the band if given).
6. Schools: the top 10 degree-granting institutions for the whole pool after merging campus and department variants; drop high schools, bootcamps, course platforms and student clubs. These cover all degree levels; Draup can't filter schools by degree.
7. Requirement check, first match wins (editable defaults), using the band if given, else the whole pool; "share" = profiles at or above the degree asked for ÷ profiles with a known degree: Sharp cut = share under 15%; Narrows = 15–39%; Common = 40%+. No degree asked for? Skip the check and describe the mix.

OUTPUT
- Bottom line: 2 sentences: the typical highest degree for this pool, and what a [Degree asked for] requirement does to it.
- Recommended next step: one action (e.g. "Recruiter agrees with the hiring manager by Friday that a master's is preferred, not required") and the single share behind it.
- "Highest degree": Degree | Whole pool (profiles, share) | [Experience band] (profiles, share) | [Compare with] (share). Doctorate, master's, bachelor's, below bachelor's.
- "Requirement check": the degree asked for, the share at or above it, the label and the profile count it leaves.
- "Where they studied": top 5 schools with profile counts.
- Gaps: degrees are self-reported and may be missing; Draup has no field of study for the pool or school-by-degree split; check your own hires' degrees and whether the degree truly predicts performance.
- Detail: schools 6–10; the coverage figure; titles searched.

RULES
- Shares are of profiles with a known degree, within one list; never divide one list's count by another's, and never mix profile counts with Draup's talent-size estimate.
- Under 50 profiles with a known degree in any column = "directional"; under 5 profiles in a cell = anecdotal (editable defaults).
- A degree requirement is a design choice: present the share and the trade-off, never advise screening people out by school.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every title and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "Draup profiles, current"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- People data is aggregate only: counts by degree level or school. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits, including from schools. Merge spelling variants.
```

### Quick version

```text
For people titled [Job title] in [Place], show the highest-degree mix (bachelor's, master's, doctorate) for the whole pool and the [Experience band], the top schools, and whether a [Degree asked for] requirement narrows the pool sharply.
```

### Follow-ups

- Repeat the degree mix for the 6–10 and 10+ year bands so I can see how it shifts with seniority.
- Compare the degree mix for [Job title] across [City 1], [City 2] and [City 3].
- Draft a 100-word note to the hiring manager on whether to make the degree preferred rather than required, using these shares.
- Run "Build a Boolean search string" for this role without any degree terms and show its reach.

### Tips

- Junior bands often show a very different mix from the whole pool; compare the band you are actually hiring.
- If a PhD share is small, ask the hiring manager which skills the PhD stands for and search for those instead.
- Degree data on profiles is self-reported; a missing degree is not the same as no degree.

## Outreach volume for one req

- **id:** `sourcing-outreach-volume`
- **What you get:** How many people to contact each week to reach a slate of a given size by your date, built from the measured reach of your search, the share of that pool likely to move and your own response and conversion rates, with a warning when the plan would exhaust the market.
- **Use it when:** After you have a search string and before you commit to a slate date with the hiring manager. Use "Build a Boolean search string" first if you don't yet have a string and its reach, and "How movable is this talent pool" when you want tenure by target employer rather than a weekly contact plan.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Machine Learning Engineer); City (e.g. Toronto); Titles to search (e.g. machine learning engineer, ml engineer); Slate size and date (e.g. 5 qualified candidates by 15 January); My rates (optional) (e.g. 25% reply, 30% of replies pass screen); Must-have skills (optional) (e.g. PyTorch, Kubernetes); Already contacted (optional) (e.g. 60 people in the last month)

### Detailed prompt

```text
Act as my recruiting operations analyst. Use Draup for Talent for every fact; my own rates are inputs, not Draup data.

INPUTS (edit these)
- Role: [the job, e.g. Machine Learning Engineer]
- City: [metro area, e.g. Toronto]
- Titles to search: [as written on profiles, e.g. machine learning engineer, ml engineer; or paste your Balanced string's reach]
- Must-have skills (optional): [e.g. PyTorch, Kubernetes]
- Slate size and date: [e.g. 5 qualified candidates by 15 January]
- My rates (optional): [reply rate and screen-pass rate; defaults 20% reply and 30% of replies pass screen, editable]
- Already contacted (optional): [e.g. 60 people in the last month]

STEPS
1. Resolve Role and City to Draup's exact names and say which were used. Read today's date and count whole weeks to the slate date.
2. Reach: one total of Draup profiles in the City matching the titles (and, if given, any of the must-have skills); totals only, no gender split. If I pasted a reach figure from "Build a Boolean search string", use it and say so.
3. Movable share: years at current employer for the same people, one distribution with its median. Under 1 year is usually harder to move (editable default): Movable pool = reach × share with 1+ years. Report the share under 1 year.
4. Market pressure: Draup's hiring-difficulty score for the Role in the City, band and strongest driver. High or Very High? Cut the reply rate by a quarter (editable default) and say so.
5. Funnel: contacts needed = slate size ÷ (reply rate × screen-pass rate). Contacts per week = contacts needed ÷ weeks left. Under 1 week left? Say the date is not realistic and give the earliest date at 50 contacts a week (editable default).
6. Market check, first match wins (editable defaults): Exhausts the market = contacts needed (plus Already contacted) above 50% of the Movable pool; Stretch = 25–50%; Workable = under 25%. Movable pool under 100 profiles? Call it thin whatever the label.

OUTPUT
- Bottom line: 2 sentences: contacts per week needed and whether the market can supply them by the date.
- Recommended next step: one action (e.g. "Recruiter sends 35 messages a week from Monday; if replies trail by week 2, widen titles") and the number behind it.
- "The plan": Measure | Value | Source. Rows: weeks left; reach (profiles); share under 1 year; movable pool; reply rate used; screen-pass rate used; contacts needed; contacts per week; market label.
- "If the numbers don't work": up to 3 levers ranked by effect (widen titles or skills, add a back-up city, move the date), each with what it changes in the plan.
- Gaps: Draup has no reply, interest or offer data; the funnel uses your rates; profile counts are a sample of the market, not everyone; track real replies weekly and rerun.
- Detail: the tenure distribution; the difficulty drivers; the arithmetic.

RULES
- Label every rate as mine or a default; never present a rate as Draup data.
- Round contacts per week up to a whole number; show the arithmetic once.
- Never compare reach with Draup's talent-size estimate; profile counts and estimates are different bases.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, title and city to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number (e.g. "Draup profiles, current"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- People data is aggregate only: never output individuals' names, profiles or contact details, and never divide a count from one list by a count from another, except the stated movable-share step, which uses one distribution. Never infer ethnicity, nationality, age or other protected traits.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; explain it with its drivers.
```

### Quick version

```text
For [Role] in [City], size the reachable pool for [Titles to search], set aside people under 1 year in their job, apply my reply and screen rates and give weekly contacts needed for [Slate size and date].
```

### Follow-ups

- Rerun the plan with a back-up city added to the reach: [City 2].
- Show the plan at a 15% and a 30% reply rate side by side.
- Week 3 update: we sent [N] messages and got [N] replies. Recalculate the weekly target from today.
- Draft a 3-line update for the hiring manager on the slate date and the weekly outreach behind it.

### Tips

- Use your own reply and screen-pass rates from the last few reqs if you have them; defaults are only a starting point.
- If the plan exhausts the market, moving the date rarely helps: widening titles or adding a city usually does more.
- Rerun weekly with real replies; the first two weeks usually tell you whether the rates hold.

## Phone-screen kit for one req

- **id:** `sourcing-screen-kit`
- **What you get:** A one-page phone-screen kit for one role and city: the skills most job postings demand (knock-outs) and the ones that only set people apart, interchangeable skill groups, the experience employers ask for, titles that count as a match, eight screening questions, and a check of your pay range against Draup's band.
- **Use it when:** Before you start screening applicants or sourced candidates for a new req, or when you hand first screens to a coordinator or agency. Use "Intake meeting brief for a new req" to agree the req with the hiring manager first, "Are my must-have skills too narrow?" when a must-have shrinks the pool, and "Draft a job description from postings" when you need the ad itself.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Backend Engineer); City (e.g. London); Experience asked (e.g. 5–8 years); Manager's must-haves (optional) (e.g. Kotlin, Apache Kafka, PostgreSQL); Our range (optional) (e.g. GBP 75,000–90,000 annual base); Context (optional) (e.g. a coordinator runs first screens)

### Detailed prompt

```text
Act as my technical screening partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the req, e.g. Backend Engineer]
- City: [metro area or country, e.g. London]
- Experience asked: [total years, e.g. 5–8]
- Manager's must-haves (optional): [e.g. Kotlin, Apache Kafka, PostgreSQL]
- Our range (optional): [annual base, e.g. GBP 75,000–90,000]
- Context (optional): [e.g. "a coordinator runs first screens"]

STEPS
1. Resolve Role, City and must-haves; say which names were used. Use the nearest role for common titles and say so.
2. Total postings for Role in City, last 12 months, job boards excluded: sum every industry row, unassigned included.
3. Top 20 posting skills with counts; share = skill postings ÷ step 2 total. Add Draup's ordered skill list for Role (top 25).
4. Tiers, first match wins (editable defaults): "Knock-out" = share 25%+; "Expected" = 10–24.9%; "Differentiator" = under 10% but in Draup's top 25. Group interchangeable skills (e.g. Java, Python or C#; AWS, Azure or Google Cloud) and screen for any one of a group; skip generic labels (e.g. DevOps Principles).
5. Each must-have: share and tier. Outside the top 20: one lookup filtered to that skill gives its count and the skills asked alongside it. Empty? Rerun without Role; under 20 City postings = "Not in Draup", not unusual. Under 10% = "unusual ask"; if a Knock-out appears in most of its postings, suggest accepting that instead.
6. Experience: minimum years asked in postings (median; shares asking 0–4, 5–7, 8+). Place Experience asked against it.
7. Titles: top 15 posting titles; set aside seniority variants; flag different jobs.
8. Pay: median, 10th–90th percentile, confidence and salaries for Role in City, plus the modelled median for the Experience asked band (one try). Place Our range against them.
9. Questions: from Draup's role responsibilities and the Knock-out and Expected tiers, write 8 behavioural questions, each tied to one skill or responsibility, with what a strong answer mentions.

OUTPUT
- Bottom line: 2 sentences: what a qualified candidate must show, and the manager ask most likely to slow screening.
- Recommended next step: who changes which screen criterion, by when, and the share behind it.
- "Screen criteria": Tier | Skill or group | Share of postings (last 12 months) | Manager asked? Up to 10 rows, Knock-outs first.
- "Eight screening questions": Question | Tests | Strong answer mentions.
- Experience and titles: 2 lines: the range most postings ask, where our ask sits, titles to accept.
- Pay expectation check: where each end of Our range sits (below 10th, 10th–median, median–90th, above), plus one question for candidates expecting more.
- Gaps: postings show what employers ask, not what candidates have; no interview or pass-rate data.
- Detail: skill counts and list, titles, experience split.

RULES
- At most 4 Knock-outs (editable default), a group counting as one; extras move to Expected.
- Screen on skills and experience only: never ask about age, family, nationality, health or other protected traits; never make a school or employer a knock-out.
- Every share uses step 2's total; never add skill counts together.
- The band median is modelled with no range: never pair it with the all-experience range; missing or equal to the overall median = the band adds nothing.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months; leave out job boards and aggregators.
- Take skills from postings (counted) or Draup's skill list for the role (ordered), never from the role description.
- Pay is annual base in local currency with USD at Draup's own rate, the 10th–90th range, confidence and salary count (under 30 = indicative only). Base pay only: not bonus, equity or total compensation.
- Keep to about 550 words, at most 2 tables before Gaps; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Phone-screen kit for [Role] in [City], [Experience asked] years, must-haves [Manager's must-haves], range [Our range]: skill tiers by share of postings, interchangeable groups, experience and titles to accept, eight questions, pay check.
```

### Follow-ups

- Turn the screen criteria into a one-page scorecard a coordinator can fill in during the call, with a 1–4 scale per criterion.
- Rerun the kit for [Second city] and show which knock-outs change between the two cities.
- Run "Are my must-have skills too narrow?" for the unusual asks and show how much each shrinks the talent pool.
- Rewrite the eight questions for a staff-level candidate, using the skills that postings asking 8+ years add.
- Write a short note to the hiring manager proposing the knock-out list and the one ask to relax, using the shares above.

### Tips

- Agree the knock-outs with the hiring manager before the first call; the kit is most useful when everyone screens against the same four.
- Language and cloud skills are often interchangeable for strong engineers: screening for any one of a group usually keeps good people in.
- A low share for a must-have often means the manager wants a niche variant of a common skill; the skills asked alongside it show what to accept instead.
- Keep the questions behavioural and job-related, and run the same questions for every candidate on the req.

## Are we hiring from the right companies?

- **id:** `sourcing-hire-source-check`
- **What you get:** A side-by-side of the companies your last year's hires for one role came from and the companies where that role's talent actually works in your city, showing the big employers you never recruit from, how much you lean on two or three sources, and three companies to add next quarter.
- **Use it when:** At a quarterly sourcing review, or when a role keeps filling from the same few companies. Use "Target companies to source from" for the pool view on its own, "Feeder companies behind a role" for the companies that train the talent and then lose it, and "Check our exit data against Draup" for the same check on leavers.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Engineer); City (e.g. London); Our hires by previous employer (e.g. Fabrikam Services 4; Contoso Services 3; Contoso Bank 3; Adatum Bank 2; a startup 5; unknown 4); Our company (optional) (e.g. contosoretail.com); Context (optional) (e.g. we avoid consultancies)

### Detailed prompt

```text
Act as my sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [a role we hire often, e.g. Data Engineer]
- City: [metro area, e.g. London]
- Our hires by previous employer: [last 12 months, ATS company counts, no names, e.g. "Fabrikam Services 4; Contoso Services 3; Contoso Bank 3; Adatum Bank 2; a startup 5; unknown 4"]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we avoid consultancies"]

STEPS
1. Resolve Role and City; say which names were used. Find Our company by website; if the match looks wrong (a subsidiary, another organisation, a loose name match), retry by name, show both and ask me.
2. Pool: current employers of people holding Role in City (Draup profiles), top 30 after dropping self-employed, freelance, universities, our group and mis-matched rows (a generic name or foreign unit with an implausibly high count: set aside, say so). List academies and graduate programmes that place trainees at clients separately; never Untapped unless we hire at entry level. Merge group units; tag each: bank or fintech, consulting or IT services, product or tech, other.
3. Our list: total hires; set aside unknown and generic rows ("a startup") with their share. Each named company: pool rank (1–30) or "outside top 30", exact name matches only.
4. Measures:
   - Concentration: share of named hires from our top 3 sources.
   - Coverage: how many of the pool's top 10 supplied a hire.
   - Untapped: pool top 15 that supplied none, largest first.
   - Off-map: our sources outside the top 30 with 15%+ of named hires (editable default): niche routes, not errors.
5. Verdict, first match wins (editable defaults):
   - "Unreadable": under 10 named hires, or unknown and generic rows over half of hires.
   - "Narrow": top 3 sources over 50% and coverage 2 of 10 or fewer.
   - "Well spread": coverage 5 of 10 or more and top 3 at 50% or less.
   - "Partly tapped": everything else.
6. Optional, with Our company: Draup's top 10 sources of hires into us (City's country, latest 12 tracked months, the 1–3 job families closest to Role (search family names), named; group units merged; staffing firms flagged). Note overlaps and Draup sources missing from our list; under 30 moves in total, directional only.
7. Pick 3 Untapped companies to add next quarter, favouring the types of our top sources unless Context rules them out.

OUTPUT
- Bottom line: 2 sentences: the verdict, and the biggest pool we don't recruit from.
- Recommended next step: who adds which companies to which search, by when, and the rank behind it.
- "Our sources vs the pool": Company | Our hires (share of named) | Pool rank (profiles) | Type. Our top sources, then untapped top-10 employers; 10 rows max.
- "Add next quarter": Company | Pool rank (profiles) | Why. 3 rows.
- One line: concentration, coverage, verdict.
- Gaps: profiles show where people work, not whether they'll move; Draup has no applicant or offer data.
- Detail: cleaned pool top 30; academies and set-aside rows; Draup's hires-into-us table if run.

RULES
- Our counts are people; Draup's are profiles or job moves: compare ranks and shares within each list, never divide one by the other.
- Work only from the company counts I pasted; never ask for or repeat candidate names or records.
- A staffing firm or consultancy on our list may be the route, not the employer: flag it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and company to Draup's exact name and say which was used; a missing row is not zero: retry once with the closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only (counts by employer); never individuals' names or profiles. Profile counts are not the talent pool.
- Talent flow counts job moves over 12 months ending about 3 months ago: print the window; no percentages on fewer than 30 moves.
- Keep to about 500 words, at most 2 tables before Gaps; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare where our [Role] hires in [City] came from ([Our hires by previous employer]) with where that talent works now: concentration, coverage of the top 10 employers, untapped pools, verdict and three companies to add.
```

### Follow-ups

- Run "Recruit from one target company" for the first company on the add list.
- Repeat the check for [Second role] and show which untapped employers appear for both roles.
- Run "Candidate pitch versus target employers" for the three companies to add next quarter.
- Turn the side-by-side into one slide for the quarterly sourcing review.

### Tips

- Export source-of-hire from your ATS as company counts only; candidate names are never needed.
- Clean 'previous employer' in your ATS first: agencies and recruitment firms recorded as the source hide the real employer.
- A narrow source list is not always bad: if two sources convert well, keep them and add one new type rather than many companies.
- Run it each quarter with the same role and city so you can see whether the add list actually changed where hires came from.

## How a target company levels a role

- **id:** `sourcing-target-levels`
- **What you get:** A level map for up to two target companies in your city: which titles they use for the work, how many years of experience sit behind each title against the market, and which titles to search for the level you are hiring.
- **Use it when:** A hiring manager wants "a Senior from company X", you are unsure whether a rival's Lead equals your Staff, or a target shows few people under your role's usual title. Use "Recruit from one target company" instead for a Go, Maybe or Skip call on working a company, and "Turn our job levels into experience bands" to set your own ladder against the market first.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Target companies (e.g. alpinebank.com, contosopay.com); Work family (e.g. software engineer, backend engineer); City (e.g. London); Our level (optional) (e.g. Senior Engineer, 8–12 years expected); Our ladder (optional) (e.g. Engineer 2–5, Senior 5–9, Staff 9+)

### Detailed prompt

```text
Act as my sourcing and levelling analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target companies: [up to 2 websites, e.g. alpinebank.com, contosopay.com]
- Work family: [main title words as written on profiles, e.g. software engineer]
- City: [metro area, e.g. London]
- Our level (optional): [e.g. "Senior Engineer, 8–12 years"]
- Our ladder (optional): [levels with years, e.g. Engineer 2–5, Senior 5–9, Staff 9+ — skip if you ran the start-here prompt]

STEPS
1. Resolve City and each company by website. Different organisation, subsidiary or loose name match? Retry once by name, show both and ask me. First pass: 2 companies (about 12 lookups).
2. Titles: each company's current profile titles in [City] containing my Work family words. Use the top 30; merge spelling variants; drop interns, contractors, one-offs and different jobs (e.g. test or quality engineers).
3. Ladder: sort titles into steps, lowest first: entry (junior, associate, graduate, I), core (no prefix, II, III), senior, staff, lead, principal. Managers are a separate track, left out. Give profiles per step and name steps the company doesn't use (e.g. "no Staff: Lead follows Senior").
4. Experience: for 2 steps per company (default: my level's step and the one above; a third on request), total years of experience at the company in [City]: median and count. Titles match on words, so exclude the higher steps' words and "manager" (count Senior without Staff, Lead, Principal, Manager); say which.
5. Market: the same steps for all employers in [City], same exclusions.
6. Read each company step against the market step of the same name, first match wins (editable defaults): under 10 profiles = "Too thin": count only; median 2+ years below = "Carries less experience"; 2+ years above = "Carries more experience"; otherwise "In line". Mark 10–29 profiles "indicative". Then map each step to the market step with the closest median (ties: the lower step), e.g. "their Lead ≈ market Staff".
7. With our ladder: map each step to the level whose range holds its median; a median on a shared boundary goes to the lower level; outside every range = "no match".

OUTPUT
- Bottom line: 2 sentences: how each company's titles line up with the market and my level, and whom to approach.
- Recommended next step: who searches which titles at which company, by when, and the data point behind it.
- "Level map", one block per company (up to 8 rows): Step | Profiles | Median years | Market equivalent | Our level.
- "Search titles": per company, 2–3 titles to search for my level and titles to skip.
- Gaps: titles and total years only, not scope, pay band or internal grade; teams within one company may differ. Check against your interview calibration.
- Detail: titles merged and dropped, words excluded, market counts.

RULES
- Never call titles "inflated"; state the gap in years.
- Medians are career years on Draup profiles, never the company's promotion criteria.
- A missing step is "not used here", not zero people: name the title likely holding that work.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the unit and base on every number (e.g. "total years of experience, median, current profiles"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only: counts by employer, title or experience. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits. Never divide a count from one list by a count from another.
- Counts are Draup profiles, not the estimated talent pool; never mix them with talent size.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Target companies] in [City], list the titles they use for [Work family], sort them into level steps, and compare the median years of experience per step with the market's. Which titles match our [Our level]?
```

### Follow-ups

- Run the same level map for two more companies: [websites].
- Repeat it for our own company so I can see where our titles sit against these targets.
- For the titles you suggested, show how long those people have been at the company and in their title.
- Turn the level map into a one-paragraph note for the hiring manager explaining which titles we will search and why.

### Tips

- Many fast-growing tech firms use a shorter ladder (no Staff step), so their Lead or Senior III often equals a Staff level elsewhere.
- If a target shows few people under your usual title, try a broader work family (e.g. software engineer instead of site reliability engineer): the work often sits under a generic title.
- Give companies by website, then check the name Draup returns: a website can map to a parent company or an unrelated one.
- Use the medians to calibrate conversations, not to screen out individuals: experience on profiles is self-reported.

## Find talent with military experience

- **id:** `sourcing-military-talent`
- **What you get:** Where people in a role whose work history includes military service live, the metros where they are concentrated against the overall pool, which employers they work for now, and three outreach angles for a military or veteran hiring programme.
- **Use it when:** You run or are launching a military and veteran hiring programme, a transition fellowship or a targeted campaign for technician, IT security, facilities or logistics roles. Use "Where credential holders work and live" when the target is a certification rather than a service background, and "Target companies to source from" for the employers to recruit from with no military angle.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, DEI & Early Careers
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Surgical Technologist); Area (e.g. Texas); Branches (optional) (e.g. Army, Navy, Air Force); Our sites (optional) (e.g. San Antonio, Houston); Context (optional) (e.g. we run a military-transition fellowship for techs)

### Detailed prompt

```text
Act as my sourcing strategist for military-experienced talent. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job, e.g. Surgical Technologist]
- Area: [one state, country or up to 3 metros, e.g. Texas]
- Branches (optional): [default: Army, Navy, Air Force, Marine Corps, Coast Guard, Space Force]
- Our sites (optional): [metros we hire in, e.g. San Antonio, Houston]
- Context (optional): [e.g. "we run a military-transition fellowship for techs"]

STEPS
1. Resolve Role to the job title people use in profiles and to Draup's nearest role name; resolve Area to Draup's place names (a state may resolve to the whole country: use "<State>, United States") and each branch to its own employer name only (e.g. "United States Army"; never look-alike charities or insurers); say which names were used.
2. Where they are: Draup profile counts by metro for people now working as Role in Area whose work history includes one of the Branches. Run the same search without the military filter. Military share per metro = military-experienced profiles ÷ all profiles, both from this one search type.
3. Where they work now: the top 20 current employers of the military-experienced group in Area. Merge spelling variants and group brands; tag each Government or military, Defence or IT contractor, Staffing firm, Education, Industry employer, or Other; keep the top 10.
4. Still serving: rows whose current employer is a branch or defence department are people still in uniform or civilian defence staff; show them as one line, not as rivals.
5. Rank metros by military-experienced profiles. Flag "concentrated" where a metro's military share is at least 1.5× the Area-wide share (editable default). Under 20 military-experienced profiles: "thin", list but don't rank or flag. None reaches 20? Rerun steps 2–3 once with a broader title and say so.
6. If Our sites are given, mark each site's metro as concentrated, average (0.67–1.49×), below average or thin.

OUTPUT
- Bottom line: 2 sentences: where military-experienced Role talent clusters in Area, and what that means for our outreach.
- Recommended next step: one action (who, what, by when), e.g. a transition-programme partnership or a targeted campaign in the top concentrated metro, with the number behind it.
- Table "Where military-experienced [Role] are": Metro | Military-experienced profiles | All profiles | Share % | Flag. Top 8.
- Table "Where they work now": Employer | Profiles | Type. Top 10.
- "Three outreach angles": each grounded in one figure (a concentrated metro, a dominant employer type to recruit from, our sites' position).
- Gaps: Draup cannot confirm veteran status, service dates, discharge, clearances or credentials earned in service, and people without public profiles are missing. Use your own veteran-hiring records for reporting.
- Detail: all metros; employers 11–20; branch filter used.

RULES
- "Military-experienced" means a military branch appears in a profile's work history. Never call it veteran status, never report it as a protected-group count, and never use it to screen or rank individuals; it is for outreach planning only.
- Shares only within one search type; never divide by a talent-size estimate or by another tool's count.
- Small counts are normal here: say so, and never compute a share on under 20 profiles.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, place and employer to Draup's exact name before pulling data, and say which name was used.
- Put the unit on every number ("Draup profiles, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and branch I asked about came back. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with Draup's closest spelling, else write "Not in Draup".
- People data is aggregate only: counts by employer, location or title. Never output individuals' names, profiles or contact details; never infer ethnicity, nationality, age, disability or other protected traits. Keep the top 10–15 rows and merge spelling variants.
- Location and employer breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
```

### Quick version

```text
For [Role] in [Area], show where people whose work history includes military service are concentrated against the overall pool, which employers they work for now, and three outreach angles for our military hiring programme.
```

### Follow-ups

- Run the same check for our three other priority roles and rank which has the most military-experienced talent near our sites.
- Draft a recruiter outreach note for military-experienced people in this role, with no claims about anyone's service.
- Run "Pay range for one role and city" for this role in the top concentrated metro so we know the base to quote.
- Turn this into a half-page brief for our veterans' employee network and talent-acquisition leads.

### Tips

- Search titles often differ between military and civilian work; if counts look thin, retry with the broader civilian title.
- Defence contractors and government agencies are often the first civilian stop after service, so they can be good places to recruit from.
- Counts here are profiles with public work histories, so treat them as a guide to where to focus, not as the size of the market.
- Keep veteran status reporting in your own HR systems; this view is for planning outreach only.

## Talent at one company in one city

- **id:** `sourcing-company-talent-in-city`
- **What you get:** An aggregate view of one company's people in a role in one place: how many Draup tracks, their experience mix and tenure, hires and exits, and the companies joiners came from and leavers went to. Counts only.
- **Use it when:** You need to understand a named team before sourcing from it, competing with it or benchmarking against it: how large, how senior, how settled, and who it trades people with. Use "Recruit from one target company" when you also want a go or no-go verdict with pitch hooks, "Who we lose to and hire from" for the company-wide picture, and "Profile the talent pool" for everyone in the role across employers.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** Company (e.g. fabrikam.com); Job title (e.g. software engineer); City (e.g. Hyderabad); Context (optional) (e.g. we are opening a team of 40 nearby)

### Detailed prompt

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikam.com]
- Job title: [the title people hold, or a function, e.g. software engineer]
- City: [metro area or country, e.g. Hyderabad]
- Context (optional): [e.g. "we are opening a team of 40 nearby"]

STEPS (about 9 lookups)
1. Find the company by website and check the name returned is the one I meant; if it is another organisation, a subsidiary or a loose match, retry once by name, show both and ask me. Resolve City to Draup's exact name. Say which names were used.
2. How many and how experienced: pull the spread of total years of experience for current Draup profiles holding the Job title at the company in the City. The sum of that spread is the profile count. Group the years into 0–2, 3–5, 6–10, 11–15 and 16+ and give the median.
3. Tenure: for the same people, years at the company: median, and shares under 3 years, 3–5 and over 10, from that one spread.
4. Job family: pull the company's main job families in Draup and pick the one that holds this title; say which. If none fits, run steps 5–6 for all functions and label them so.
5. Totals: hires into and exits from that job family at the company in the City over the talent-flow window, each with its rate.
6. Where leavers went and where joiners came from, same filters: top 10 companies by exits, and top 10 by hires, each with the opposite direction and net.
7. Clean both lists: drop the company's own parent, subsidiaries and same-name units; flag IT-services and staffing firms; flag any company with a large one-way flow.

OUTPUT
- Bottom line: 2 sentences: how big and how settled this team is, and which way people are moving.
- Recommended next step: who does what, by when, and the number behind it.
- "The team" table: Measure | Value | Base. Rows: profiles holding the title; median experience; experience mix (5 bands); median years at the company; under 3 years; over 10 years; hires and hire rate (flow window, job family); exits and exit rate.
- "Moves" table: Company | Joined from | Left to | Net (moves). Top 5 sources and top 5 destinations, own group removed.
- What it suggests: 2 bullets, e.g. a young or settled team, a feeder relationship, a rival pulling people out.
- Gaps: profiles are people Draup tracks, not headcount; flow is by job family, wider than one title; no reasons for leaving, pay or intent to move; check your own exit and hire records.
- Detail: experience by year, remaining sources and destinations, names dropped as own group.

RULES
- Counts only: never name, list or describe individuals, and never pair one person's title, employer and school.
- Fewer than 10 profiles: write "fewer than 10", give no breakdown and suggest a wider title or place. Under 50: call every share directional.
- Profile counts (by title) and flow counts (by job family) are different bases: never divide one by the other.
- A destination or source with under 5 moves is noise: group it under "others".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, role and place to Draup's exact name and say which was used. A missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Seniority breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries, parent and same-name units before naming destinations; flag large one-way flows as likely transfers, divestitures or layoff waves. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Aggregate Draup view of [Company]'s [Job title] people in [City]: how many profiles, experience mix and median, years at the company, hires and exits over the latest talent-flow window, the top 5 companies joiners came from and the top 5 leavers went to, own group removed. Counts only: no individuals, names or profiles.
```

### Follow-ups

- Run the same view for [Second city] and compare size, tenure and net moves.
- Run "Recruit from one target company" for this company, title and city to get a go or no-go call and pitch hooks.
- Split the hires and exits by experience: under 5 years against 5 years and over.
- Which other cities does this company employ this title in? Top 8 metros with profile counts.

### Tips

- Use the title as people write it on profiles; if the count looks low, add the most common variant (for example "software developer") and rerun.
- Read tenure before the move lists: a team with many people under one year is usually growing, not restless.
- Small move counts are normal at city level; lean on the totals and treat single-digit company rows as colour.
