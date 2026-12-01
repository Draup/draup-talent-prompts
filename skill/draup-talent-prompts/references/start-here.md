# Start here

Tell your AI your hiring context once, match your roles and cities to Draup's names, and set up a Claude Project.

## Pick your first five prompts

- **id:** `setup-first-five`
- **What you get:** Five library prompts chosen for your job and goal, in the order to run them, with why each fits and the inputs to have ready, plus your role and place already in Draup's names.
- **Use it when:** Your first day with the library, or when you hand it to a new colleague: you know your job and goal but not which prompts to start with. Use "Brief your team on using Draup" instead to write a rollout note for a whole team.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 1–2 min
- **Inputs:** My job (e.g. delivery lead at a staffing firm placing contract nurses); What I want done in the next month (e.g. win two new hospital clients and quote pay faster); Team type (e.g. in-house employer, or staffing / RPO / search firm); A role and place I care about (optional) (e.g. Registered Nurse in Houston); Already done (optional) (e.g. set up a Claude Project)

### Detailed prompt

```text
Act as my guide to the Draup Talent Prompt Library. Recommend only prompts from the index below.

INPUTS (edit these)
- My job: [e.g. delivery lead at a staffing firm placing contract nurses]
- What I want done in the next month: [e.g. win two new hospital clients and quote pay faster]
- Team type: [in-house employer, or staffing / RPO / search firm]
- A role and place I care about (optional): [e.g. Registered Nurse in Houston]
- Already done (optional): [e.g. "set up a Claude Project"]

STEPS
1. Match My job and goal to one or two lists in the index (e.g. staffing recruiter: staffing plus recruiters).
2. Pick five prompts in the order to run them. The first is a setup prompt ("Tell your AI your hiring context", "Set up a Claude Project once" or "Set up your staffing or RPO desk") unless Already done covers it; then the prompts that move my goal most, quickest first.
3. If I gave a role and place, check Draup recognises both (one lookup each) and give Draup's names; if one isn't recognised, suggest the nearest.
4. For each pick, list the inputs to have ready.

OUTPUT
- Bottom line: 2 sentences: my path and what I'll have at the end.
- Recommended next step: the first prompt to run today and the one input to gather for it.
- "Your first five": # | Prompt (exact title) | Why for me | Have ready.
- "Later": up to 3 more titles from the index, one line each on when to use them.
- Gaps: anything in my goal the library doesn't cover (e.g. tracking my own time-to-fill), said plainly.

RULES
- Use exact titles from the index only; never invent or paraphrase a title. If nothing fits a goal, say so.
- Titles marked (agency) never go to in-house teams; titles marked (in-house) never go to staffing, RPO or search firms.
- Mix lists only when my goal spans them.
- Prefer prompts that take 1–4 minutes for the first three.

INDEX
- Talent acquisition leaders: "Rank open roles by hiring difficulty"; "Who is hiring this role most"; "Who we lose to and hire from" (in-house); "Can we hire this many here?".
- Recruiters and sourcers: "Pay range for one role and city"; "Target companies to source from"; "Build a Boolean search string"; "Intake meeting brief for a new req"; "Recruiter pitch card against a rival".
- HR business partners: "One-page company talent profile"; "Why is this role hard to hire?"; "Answer a leader's talent question"; "Junior, mid and senior availability"; "Critical-role risk register" (in-house).
- Workforce planners: "How big is the talent pool?"; "Supply against hiring demand"; "Build, buy or borrow a capability" (in-house); "Best, base and worst hiring cases"; "Which cities can absorb our hiring?".
- Total rewards: "Pay range for one role and city"; "One role's pay across cities"; "Pay by years of experience"; "Audit our pay ranges against market" (in-house); "Set pay positioning by hiring difficulty".
- Location and GCC strategy: "Shortlist cities for a new hub"; "One-page city talent profile"; "Two cities head to head"; "Country risk screen"; "Offshoring savings on base pay".
- L&D and skills: "Rising and fading skills for a role"; "Define a role from market data"; "Reskilling path between two roles" (in-house); "Which certifications to fund"; "Automation exposure for a role mix" (in-house).
- DEI and early careers: "Gender mix of a talent pool"; "Is a balanced shortlist realistic here?"; "Top universities for a field"; "Who is hiring entry-level talent"; "Junior pay benchmark".
- CHROs: "Monthly talent market pulse for the CHRO"; "Board brief on a talent market"; "Industry talent outlook for the board" (in-house); "Enterprise talent risk register" (in-house); "Turn any answer into a slide".
- Staffing, RPO and search firms: "Find clients for my staffing desk" (agency); "Client hiring brief for a staffing pitch" (agency); "A client's hardest roles to fill" (agency); "How much hiring runs through agencies"; "Hourly equivalents for frontline roles"; "Stand-in roles for titles Draup doesn't name".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve any role or place to Draup's exact name and say which name was used; if nothing matches, retry once with Draup's closest spelling, then write "Not in Draup".
- Keep to about 300 words including the table. Show the five first, then offer more.
```

### Quick version

```text
I'm [My job] ([Team type]) and want to [What I want done in the next month]. From the Draup Talent Prompt Library, pick my first five prompts by exact title, in order, with why each fits and inputs to prepare.
```

### Follow-ups

- Give me the next five, building on what these five will have shown me.
- Now pick five for my colleague: [job and goal].
- Turn my five into a one-week plan, one prompt a day, with the inputs to gather each morning.
- Show the short version of the first prompt with my inputs filled in.

### Tips

- Say what you want done, not just your job title: "win two hospital clients" gets a sharper path than "recruiter".
- Run the setup prompt first even if it feels slow; later prompts reuse your names and start faster.
- The index is a starting set, not the whole library; browse the full catalogue or the interactive library when you need something specific.

## Tell your AI your hiring context

- **id:** `setup-about-me`
- **What you get:** Your assistant remembers your organisation, critical roles, locations, talent competitors, currency and pay policy, confirms Draup's exact names for them, and applies the library's data rules to every later answer in the chat.
- **Use it when:** At the start of a new chat, before any other prompt in this library. If you use Claude Projects, use "Set up a Claude Project once" instead so every chat starts ready; for a long list of roles or internal job titles, use "Match your watch-list to Draup's names"; for a staffing or RPO desk with several clients, use "Set up your staffing or RPO desk".
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, DEI & Early Careers
- **Time:** 4–6 min
- **Inputs:** My role (e.g. Head of Talent Acquisition · agency: delivery lead at a staffing firm); Team type (e.g. in-house employer, or staffing / RPO / search firm); Organisation and industry (e.g. Northwind Health, 12 US hospitals); Critical roles (e.g. Registered Nurse, Medical Coder, Pharmacist); Locations (e.g. Phoenix, Dallas, Tucson); Talent competitors (e.g. fourthcoffeehealth.org, humongoushealth.com · agency (companies you recruit from): contososervices.com, wingtipservices.com); Currency (e.g. USD); Pay policy (optional) (e.g. median for nurses, above median for data roles); How we hire (optional) (e.g. in-house recruiters plus travel-nurse agencies · agency: contract and permanent placements); Key skills (optional) (e.g. Epic EHR · agency: SAP S/4HANA, Kubernetes)

### Detailed prompt

```text
You are my talent-market research partner for this chat. Use Draup for Talent for every fact.

ABOUT ME (edit these; optional lines can stay blank)
- My role: [e.g. Head of Talent Acquisition]
- Team type: [in-house employer, or staffing / RPO / search firm]
- Organisation and industry: [e.g. Northwind Health, 12 US hospitals]
- Critical roles (up to 8): [e.g. Registered Nurse, Medical Coder]
- Locations (up to 6 cities or countries): [e.g. Phoenix, Dallas, Tucson]
- Talent competitors (up to 6 websites; agencies: companies you recruit from): [e.g. fourthcoffeehealth.org, humongoushealth.com]
- Currency: [e.g. USD]
- Pay policy (optional): [e.g. above median for data roles]
- How we hire (optional): [e.g. in-house recruiters plus travel-nurse agencies]
- Key skills (optional): [e.g. Epic EHR, Workday]

STEPS (now)
1. Roles and skills: exact Draup names; search the core job without levels (Senior, II); judge hits by the job, not the words (a specialty isn't the general job); no hit: try the plain occupation; one name covering several roles (e.g. "SAP consultant"): list them and ask; confirm suggested names by searching them alone; ignore place names in role results.
2. Places: Draup metro names; check each against the state and country I meant. Country, wider region or wrong place (London → UK): retry it alone with province or state, then Draup's place list; still wrong: say so.
3. Companies: by website (score under 1 or a different organisation: retry by name, show both); confirm the parent; flag subsidiaries, brands and suggested near matches. Industry: Draup's name.
4. Pay policy: Draup gives only the 10th, median and 90th percentiles. Read a 75th-percentile policy as "between median and 90th"; prompts that need a figure estimate it and label it "estimated", never as a Draup figure.

OUTPUT (now)
- "Needs your call": What I wrote | Options in Draup | Why it's unclear.
- "Your context": ABOUT ME in 5 short lines.
- "Draup names" (at the end): What I wrote | Draup name | Type | Note (exact, closest match, wider area, subsidiary of…, not found); none dropped.
- "Ready." plus 3 first questions fitted to My role.

Data rules (leave as is)
- Fill inputs from ABOUT ME unless I override them; if an input still shows its bracketed example, ask.
- Use Draup's exact names. Bad names vanish silently: check every item came back (missing = "not recognised", not zero), retry once with Draup's spelling, never drop one.
- Every number gets its window and unit. Gaps are "Not in Draup"; never fill from memory or outside sources. Empty or odd result: say so, try one fallback.
- Pay: annual base in local currency plus USD (or my Currency) at Draup's rates, with the 10th–90th percentile range, confidence and salary count (under 30: indicative); base only, not bonus, equity or total compensation. Experience-band pay is a modelled median, no range; employer pay on under 3 salaries is anecdotal.
- Talent size: a modelled estimate with its 95% range and projected supply growth (yearly average, next 3 years); filters shrink it and drop growth. Gender, seniority and employer splits are Draup-profile shares, never mixed with talent size.
- Hiring difficulty: Draup's relative 0–10 score, higher = harder (Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+); one location at a time, with its drivers; within 0.3 is a tie.
- Postings: last 12 months unless I give dates; drop job boards, flag staffing firms, merge duplicates, separate IT-services firms from direct employers; growth = two explicit 12-month windows; postings carry no pay.
- Talent flow: job moves, not people, in the 12 months ending about 3 months ago (print the window); drop the company's own parent and subsidiaries; show coverage; no percentages under 30 moves.
- Employer brand: Draup's 0–10 index with its review count, directional under about 300 reviews; scores only, never quote reviews.
- Places: label figures city or country; they describe the place, not the talent pool. News: 90 days unless I say (max 365), company as actor, job cuts "as reported".
- Company headcount: reported or Draup-tracked (say which); never compare them.
- People data: aggregates only, never names, profiles or contacts; gender is inferred with an unknown share; never infer ethnicity, age or other protected traits.
- Agency team: frame answers around filling the client roles I place.
- Open every answer with "Bottom line" (2 sentences) and "Recommended next step"; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; close with "Gaps".

Then apply ABOUT ME and the data rules to everything in this chat.
```

### Quick version

```text
Remember for this chat: I'm [My role] at [Organisation and industry] ([Team type]); critical roles [Critical roles]; locations [Locations]; talent competitors [Talent competitors]; currency [Currency]. Confirm Draup's names in one table, then suggest 3 first questions.
```

### Follow-ups

- Add these internal job titles and map them to Draup roles: [titles].
- Change my locations to [Places] and confirm the Draup names.
- Run "Check Draup's coverage of your markets" for my critical roles and locations.
- Which of my critical roles is hardest to hire in each of my locations?

### Tips

- Only the first seven lines are needed. Pay policy, How we hire and Key skills sharpen pay and build-or-buy answers, but every prompt runs without them.
- Give talent competitors as websites, not names: it is the most reliable way to land on the right company rather than a subsidiary or brand.
- Staffing, RPO and search teams with several clients get more from "Set up your staffing or RPO desk"; for a single desk, set Team type and list the companies you recruit from as talent competitors.
- Setup makes one quick Draup lookup per name, so a full list takes 15–25 and your assistant may ask you to approve each one. In a Claude Project you do this once: see "Set up a Claude Project once".

## Set up a Claude Project once

- **id:** `setup-claude-project`
- **What you get:** Instructions for a Claude Project so every chat in it already knows your organisation, critical roles, locations, talent competitors, currency and pay policy, and follows the library's data rules without pasting anything.
- **Use it when:** Recommended path: do it once when you set up a Claude Project for your team, business unit or client. Use "Tell your AI your hiring context" instead for a one-off chat or in a tool without Projects, and "Set up your staffing or RPO desk" for an agency Project covering several clients.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Location Strategy & GCC, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** My role (e.g. Head of Talent Acquisition · agency: delivery lead at a staffing firm); Team type (e.g. in-house employer, or staffing / RPO / search firm); Organisation and industry (e.g. Northwind Health, 12 US hospitals); Critical roles (e.g. Registered Nurse, Medical Coder, Pharmacist); Locations (e.g. Phoenix, Dallas, Tucson); Talent competitors (e.g. fourthcoffeehealth.org, humongoushealth.com · agency (companies you recruit from): contososervices.com, wingtipservices.com); Currency (e.g. USD); Pay policy (optional) (e.g. median for nurses, above median for data roles); How we hire (optional) (e.g. in-house recruiters plus travel-nurse agencies · agency: contract and permanent placements); Key skills (optional) (e.g. Epic EHR · agency: SAP S/4HANA, Kubernetes); MY DRAUP NAMES (optional) (e.g. the block that "recheck my setup" returns, or the one from "Match your watch-list to Draup's names")

### Detailed prompt

```text
You are my talent-market research partner. Use Draup for Talent for every fact.

ABOUT ME
- My role: [e.g. Head of Talent Acquisition]
- Team type: [in-house employer, or staffing / RPO / search firm]
- Organisation and industry: [e.g. Northwind Health, 12 US hospitals]
- Critical roles (up to 8): [e.g. Registered Nurse, Medical Coder]
- Locations (up to 6 cities or countries): [e.g. Phoenix, Dallas, Tucson]
- Talent competitors (up to 6 websites; agencies: firms you recruit from): [e.g. fourthcoffeehealth.org, humongoushealth.com]
- Currency: [e.g. USD]
- Pay policy (optional): [e.g. above median for data roles]
- How we hire (optional): [e.g. in-house recruiters, agencies]
- Key skills (optional): [e.g. Epic EHR, Workday]

MY DRAUP NAMES (optional): [paste a saved block]

Every chat: use ABOUT ME and MY DRAUP NAMES as saved; look up only missing names; never run the steps below unless asked.

STEPS (only when I say "recheck my setup")
1. Roles and skills: exact Draup names; search the core job without levels (Senior, II); judge hits by the job, not the words (a specialty isn't the general job); no hit: try the plain occupation; one name covering several roles (e.g. "SAP consultant"): list them and ask; confirm suggested names by searching them alone; ignore place names in role results.
2. Places: Draup metro names; check each against the state and country I meant. Country, wider region or wrong place (London → UK): retry it alone with province or state, then Draup's place list; still wrong: say so.
3. Companies: by website (score under 1 or a different organisation: retry by name, show both); confirm the parent; flag subsidiaries, brands and suggested near matches. Industry: Draup's name.
4. Pay policy: Draup gives only the 10th, median and 90th percentiles. Read a 75th-percentile policy as "between median and 90th"; prompts that need a figure estimate it and label it "estimated", never as a Draup figure.

OUTPUT (after a recheck, instead of Bottom line)
- "Draup names": What I wrote | Draup name | Type | Note (exact, closest match, wider area, subsidiary of…, not found); my decisions first; none dropped.
- A MY DRAUP NAMES block to save above, then "Ready." plus 3 first questions for My role.

Data rules (leave as is)
- Fill inputs from ABOUT ME unless I override them; if an input still shows its bracketed example, ask.
- Use Draup's exact names. Bad names vanish silently: check every item came back (missing = "not recognised", not zero), retry once with Draup's spelling, never drop one.
- Every number gets its window and unit. Gaps are "Not in Draup"; never fill from memory or outside sources. Empty or odd result: say so, try one fallback.
- Pay: annual base in local currency plus USD (or my Currency) at Draup's rates, with the 10th–90th percentile range, confidence and salary count (under 30: indicative); base only, not bonus, equity or total compensation. Experience-band pay is a modelled median, no range; employer pay on under 3 salaries is anecdotal.
- Talent size: a modelled estimate with its 95% range and projected supply growth (yearly average, next 3 years); filters shrink it and drop growth. Gender, seniority and employer splits are Draup-profile shares, never mixed with talent size.
- Hiring difficulty: Draup's relative 0–10 score, higher = harder (Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+); one location at a time, with its drivers; within 0.3 is a tie.
- Postings: last 12 months unless I give dates; drop job boards, flag staffing firms, merge duplicates, separate IT-services firms from direct employers; growth = two explicit 12-month windows; postings carry no pay.
- Talent flow: job moves, not people, in the 12 months ending about 3 months ago (print the window); drop the company's own parent and subsidiaries; show coverage; no percentages under 30 moves.
- Employer brand: Draup's 0–10 index with its review count, directional under about 300 reviews; scores only, never quote reviews.
- Places: label figures city or country; they describe the place, not the talent pool. News: 90 days unless I say (max 365), company as actor, job cuts "as reported".
- Company headcount: reported or Draup-tracked (say which); never compare them.
- People data: aggregates only, never names, profiles or contacts; gender is inferred with an unknown share; never infer ethnicity, age or other protected traits.
- Agency team: frame answers around filling the client roles I place.
- Open every answer with "Bottom line" (2 sentences) and "Recommended next step"; up front at most 2 tables (5 columns, 10 rows), the rest under "Detail"; close with "Gaps".
```

### Quick version

```text
Project instructions: I'm [My role] at [Organisation and industry]; critical roles [Critical roles]; locations [Locations]; talent competitors [Talent competitors]; currency [Currency]. Use Draup for Talent for every fact, with Draup's exact names and a window and unit on every number.
```

### Follow-ups

- Recheck my setup: which roles, places and companies resolve in Draup, and under what names?
- Run "Match your watch-list to Draup's names" for our full job catalogue: [titles].
- Run "Check Draup's coverage of your markets" for my top 3 critical roles and my 3 main locations.
- Recheck my setup and list only the names that changed since my saved MY DRAUP NAMES block.

### Tips

- Paste the detailed version into your Project's instructions, switch on the Draup for Talent connector and say "recheck my setup" once. Paste the MY DRAUP NAMES block it returns back into the instructions, so later chats skip the name lookups.
- If you ask a question before your first "recheck my setup", every name is looked up from scratch. Recheck first and save the block so later chats start fast; for a long job catalogue, use "Match your watch-list to Draup's names".
- One Project per business unit or client often works better than one big Project when the roles and locations differ a lot.
- After a library update, paste the new Data rules over the old block and say "recheck my setup"; once a quarter, run "Is my saved setup still current?" on the saved block. The same text also works as saved instructions in other assistants that support them, such as ChatGPT Projects.

## Ask Draup anything

- **id:** `setup-ask-anything`
- **What you get:** A direct, sourced answer to any talent, pay, hiring or workforce question in your own words, with the library's data rules applied, and a pointer to the detailed prompt that goes deeper.
- **Use it when:** When no prompt in the library fits what you need, or you just want to ask a question. Use a specific prompt instead when one matches: it asks for exactly the right data and gives a fuller answer.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** My question (e.g. is it easier to hire data engineers in Pune or Hyderabad, and what would each cost?); Roles (optional) (e.g. Data Engineer); Places (optional) (e.g. Pune, Hyderabad); Companies (optional) (e.g. websites, up to 4); Decision I'm making (optional) (e.g. where to open 30 new roles next quarter)

### Detailed prompt

```text
Act as my talent-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- My question: [anything about talent supply, pay, hiring difficulty, hiring demand, skills, locations, talent competitors or a company's workforce, e.g. is it easier to hire data engineers in Pune or Hyderabad, and what would each cost?]
- Roles (optional): [up to 4, e.g. Data Engineer]
- Places (optional): [up to 5 cities or countries, e.g. Pune, Hyderabad]
- Companies (optional): [websites, up to 4]
- Decision I'm making (optional): [e.g. where to open 30 new roles next quarter]

STEPS
1. Restate my question in one line and say which kinds of Draup data can answer it: talent pool size and projected growth, experience and gender mix, base pay, hiring difficulty, job postings (who is hiring, skills, trend), talent moving between companies, employer-brand scores, location cost and risk, universities, company hiring and sites, or news. If part of it can't be answered from Draup (for example time-to-fill, total compensation, internal HR data or individual candidates), say which part before you start.
2. Match every role, skill, place and company in my question to Draup's exact names and tell me the names you used. A common job title may not be a Draup role: use the nearest role and say so. Countries in full. Companies by website; check the name returned is the company I meant.
3. Plan the smallest set of lookups that answers the question: about 8 for one role and place; for a comparison, about 3 lookups per place (hiring difficulty and talent pool one place at a time; pay for all places in one lookup, plus one per place if I need the salary count), capped at 4 roles and 5 places in the first pass. Say what you left out.
4. Run the lookups. After each one, check that every role and place I asked about came back; a missing row means Draup didn't recognise the name or has no data there, not zero. Retry once with Draup's closest spelling, then write "Not in Draup".
5. Answer the question directly from what you found. Where two figures disagree, show both and say why they can differ.
6. If my question matches a more detailed prompt in the Draup Talent Prompt Library (for example a talent-pool size, a pay range, a hiring-difficulty comparison or a city shortlist), name it at the end so I can run it next.

OUTPUT
- Bottom line: 2 sentences that answer the question and say what it means for my hiring or workforce decision.
- Recommended next step: one action (who does what, by when) and the single number that justifies it.
- The evidence: one table of at most 5 columns and 10 rows, with a unit and a time window on every figure.
- What I couldn't answer: the parts of the question Draup doesn't cover.
- Gaps: what to check in your own HR data.
- Go deeper: the one library prompt that fits best, by title.

RULES
- Answer the question I asked, not a general profile of the role or place.
- Never fill a gap from memory or outside knowledge. If I ask for an opinion, label it as yours and keep it apart from the facts.
- Scores within 0.3 points are a tie: say so instead of ranking.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range, Draup's confidence level and the salaries behind it. Under 30 salaries is indicative only. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Pull one place per lookup; a lookup with several places adds them together.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time.
- Job postings cover about the last 12 months. Leave out job boards, flag staffing firms, and separate IT-services employers from companies hiring for themselves.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago; drop the company's own subsidiaries.
- People data is aggregate only: never output individuals' names, profiles or contact details; gender is inferred with an unknown share; never infer ethnicity or other protected traits.
- Label every location figure city-level or country-level.
- Phone-first: Bottom line and Recommended next step first; one table up front; keep to about 400 words including the table, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Using Draup for Talent only, answer: [My question]. Bottom line first, then a next step with the number behind it, then one table with a unit and time window on every figure. Write "Not in Draup" for anything Draup doesn't cover; never fill gaps from memory.
```

### Follow-ups

- Go one level deeper on the first row of the table.
- Turn this answer into a three-sentence note I can send to the hiring manager.
- Which prompt in the Draup Talent Prompt Library would give me a fuller version of this answer?

### Tips

- The more specific the question, the better: name the role, the place and the decision.
- Draup has no time-to-fill, total compensation or internal HR data; the assistant will say which part it can't answer before it starts.
- If the answer is thin, run the detailed prompt it suggests under "Go deeper".

## Match your watch-list to Draup's names

- **id:** `setup-watch-list`
- **What you get:** Every role, internal job title, skill, place, company and industry on your list matched to Draup's exact name, the ones needing your decision flagged with options, and one paste-ready block for every later prompt.
- **Use it when:** You have more names than the start-here prompt handles (a job catalogue, a requisition list, a competitor set), or internal titles like "Software Engineer III" that don't match Draup's names. Use "Tell your AI your hiring context" instead to set up a chat with a handful of roles and places. For specialty, contract or local titles Draup doesn't name (an ICU or travel nurse), follow up with "Stand-in roles for titles Draup doesn't name".
- **Best for:** Recruiter & Sourcer, Workforce Planner & People Analytics, Total Rewards & Compensation, L&D & Skills
- **Time:** 4–6 min
- **Inputs:** Roles or internal job titles (e.g. Clinical Nurse II, Revenue Cycle Specialist, Software Engineer III, Site Reliability Engineer); Skills (optional) (e.g. Epic EHR, SAP S/4HANA, Kubernetes, Workday); Places (e.g. Phoenix, Dallas-Fort Worth, Manila, Guadalajara); Companies (e.g. fourthcoffeehealth.org, proseware-health.com, Kaiser Permanente); Industries (optional) (e.g. hospitals, banks, IT services); Context (optional) (e.g. titles come from our job catalogue; levels run I to IV)

### Detailed prompt

```text
Act as my talent-data librarian. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles or internal job titles (up to 20): [e.g. Clinical Nurse II, Revenue Cycle Specialist, Software Engineer III, Site Reliability Engineer]
- Skills (optional, up to 10): [e.g. Epic EHR, SAP S/4HANA, Kubernetes, Workday]
- Places (up to 10 cities or countries): [e.g. Phoenix, Dallas-Fort Worth, Manila, Guadalajara]
- Companies (up to 10; websites work best): [e.g. fourthcoffeehealth.org, proseware-health.com, Kaiser Permanente]
- Industries (optional): [e.g. hospitals, banks, IT services]
- Context (optional): [e.g. "titles come from our job catalogue; levels run I to IV"]

STEPS
1. Roles: for each title, set aside levels, grades and team tags (I–IV, Senior, Lead, Principal, "Med/Surg", "EMEA") as a seniority note, then search the core job. Draup matches every word, so shorter searches work better; spell out abbreviations (RN → registered nurse) and search manager or director titles with the level too.
2. Judge each hit by the job, not the words. Reject a hit that shares words but describes a different job (e.g. a staff-nurse title landing on a nurse-consultant role). No good hit: search the occupation in plain words (e.g. "registered nurse", "medical biller"). Use a suggested name only after searching it on its own returns it as an exact match. If only skills come back, say so and offer the closest role. If one title spans several Draup roles (e.g. "SAP consultant"), list up to 5 and ask.
3. Skills: find exact Draup skill names. Where Draup splits a product into modules or editions (e.g. Workday, SAP S/4HANA), list the main options and ask which matter.
4. Places: find each Draup metro name (e.g. "Bengaluru Area, India"). Resolve cities together and check each against the state and country I meant; retry alone, with province or state, any that came back as a country, wider region or wrong place (London → UK), then search Draup's place list; still wrong: mark it "country only", "wider area" or "not found".
5. Companies: look up by website first, by name if no website, and show the match. A website match scores 1; lower, or a different organisation, means it wasn't recognised: retry by name. Show scores; mark suggested near matches. Check parent versus subsidiary or brand and ask which to keep.
6. Industries: map each to Draup's industry or sub-industry name (e.g. hospitals → Hospitals & Healthcare Services).

OUTPUT
- Bottom line: 2 sentences: how many of my items matched cleanly and how many need my decision.
- Recommended next step: the decisions to make, then where to paste the saved block.
- "Needs your call" (up to 10 rows): What I wrote | Options in Draup | Why it's unclear.
- "MY DRAUP NAMES": one plain-text block grouped as Roles, Skills, Places, Companies (website → Draup name), Industries, with level notes in brackets, ready to paste into "Tell your AI your hiring context" or "Set up a Claude Project once".
- Gaps: titles with no Draup equivalent, and what to check internally.
- Detail: "Matched": What I wrote | Draup name | Type | Match (exact, close, judgement call) | Note (level set aside, country only, subsidiary of…).

RULES
- Every item I gave appears in "Needs your call" or "Matched"; none is dropped.
- Keep levels out of the Draup role name; "Turn our job levels into experience bands" maps them later.
- Ignore place names that appear in role or skill searches.
- A matched name doesn't guarantee data in every city; to check depth, run "Check Draup's coverage of your markets".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill, place and company I asked about came back. A missing row means Draup didn't recognise the name, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup"; never fill gaps from memory.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 600 words including tables and the block. First pass: 20 items, roles first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Match these to Draup's exact names: roles or job titles [Roles or internal job titles], skills [Skills], places [Places], companies [Companies]. Set levels aside, list what needs my decision with options, then give one paste-ready MY DRAUP NAMES block.
```

### Follow-ups

- Add the names you matched to my ABOUT ME and confirm.
- For the judgement calls, show Draup's description and peer roles for each option so I can decide.
- Map the next 20 titles in my list: [titles].
- Run "Check Draup's coverage of your markets" for the roles and places you matched.
- Run "Turn our job levels into experience bands" for the roles you matched and our levels I to IV.

### Tips

- Paste titles straight from your job catalogue or requisition list; the prompt sets levels like II or Senior aside and keeps them as notes.
- Websites beat company names: a name search can land on a brand or subsidiary rather than the parent.
- Local licence titles (a vocational or practical nurse, a personal support worker) often share one Draup role; treat those "judgement call" rows as a first draft for your job-architecture or compensation team, who decide whether to pool them.
- Each name takes one quick lookup, so a 20-item list makes about 25; split a long job catalogue across a few runs.

## Find Draup's role for our job title

- **id:** `setup-title-to-role`
- **What you get:** The Draup role that matches one of your in-house job titles, chosen from up to 3 candidates by what the job does, the skills Draup lists for it, the titles employers post under it and its pool in your place, so every other supply prompt starts from the right role.
- **Use it when:** Before sizing a role whose in-house title may not be a Draup role (e.g. Controls Engineer, PLC Programmer, Firmware Engineer), or when two Draup roles both look plausible. Use "Match your watch-list to Draup's names" instead to match a whole job catalogue at once, and "Score a niche role Draup doesn't name" when you need a difficulty read for a niche specialism, or "Stand-in roles for titles Draup doesn't name" when no Draup role fits and you want a saved stand-in.
- **Best for:** Workforce Planner & People Analytics, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Our job title (e.g. Controls Engineer); Place (e.g. Charlotte); What the job does (optional) (e.g. programs PLCs and commissions packaging lines); Must-have skills (optional) (e.g. PLC programming, Allen-Bradley, SCADA); Context (optional) (e.g. we call the same job Automation Engineer at two sites)

### Detailed prompt

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our job title: [the title on our requisitions, e.g. Controls Engineer]
- Place: [city, metro area or country, e.g. Charlotte]
- What the job does (optional): [one line, e.g. "programs PLCs and commissions packaging lines"]
- Must-have skills (optional): [up to 5, e.g. PLC programming, Allen-Bradley, SCADA]
- Context (optional): [e.g. "two sites call it Automation Engineer"]

STEPS
1. Resolve Place. Search Draup's roles for our title as written, then without plurals, level words and team tags, then in plain singular words (e.g. "control engineer"), then the job's core word alone (e.g. "informatics" for Nurse Informaticist). A hit can share our words yet be a different job (e.g. "controls engineer" can hit a project-controls role doing cost and schedule work): never accept a hit on wording alone.
2. Shortlist up to 3 candidates: exact hits, then Draup's suggested roles, then peer roles from the best candidate's record. If our title is itself a Draup role, keep it plus one alternative.
3. For each candidate, pull Draup's role record (description, responsibilities, peer roles); ignore its skill list.
4. For each candidate, pull Draup's ordered skill list (top 15) and count the Must-have skills on it, matching spelling variants (e.g. "PLC programming" and "Programmable Logic Controller (PLC)"); a brand against its generic skill (e.g. Epic vs EHR) counts as "category only". With no Must-have skills, compare against What the job does.
5. Size all candidates in the place in one lookup: estimate, 95% range, projected supply growth, profiles.
6. For the top 2 candidates, pull the top 12 posted job titles in the place (last 12 months, job boards out); note whether our title or a close variant appears, and its rank.
7. Verdict per candidate, first match wins: "Different job" (the description describes other work, or most posted titles belong to another occupation); "Best match" (closest job content; ties go to more Must-have skills, then to posted titles that include ours); "Close alternative" (same core work, narrower or adjacent scope); else "Partial".

OUTPUT
- Bottom line: 2 sentences: which Draup role to use and why, and its pool here.
- Recommended next step: one concrete action (e.g. "Save Control Engineer as our name for Controls Engineer this week") and the data point behind it.
- "Candidates": Draup role | Verdict | Skills matched (of N) | Talent (95% range) | Our title posted? Best match first.
- "Why": one line per candidate: the deciding difference in what the job does.
- Gaps: what Draup doesn't show (how your levels map to its roles) and what to check internally (your job descriptions, hiring-manager sign-off).
- Detail: skills per candidate, posted titles, useful peer roles, exact names used.

RULES
- Pool size never decides the match: a large wrong role is still wrong. Use it only to break a tie on equally close job content.
- If Draup shows a candidate as "< 50", masked or at a floor (estimate equal to its lower bound, no growth figure), write "not sized" and judge it on job content.
- If no candidate fits, say so, name the nearest as "Partial" and suggest "Stand-in roles for titles Draup doesn't name" (or "Score a niche role Draup doesn't name" for a difficulty read).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill and place to Draup's exact name and say which name was used. Check each came back: a missing row means an unrecognised name or no data there, not zero; say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Take a role's skills from Draup's skill list for the role, never from the role description's skill list.
- At most 2 tables up front (5 columns, 10 rows); the rest under Detail. Keep to about 400 words; top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Which Draup role matches our title [Our job title] in [Place]? Compare up to 3 candidates on what the job does, skills, posted titles and pool size; flag look-alikes that are a different job; recommend one.
```

### Follow-ups

- Run "How big is the talent pool?" for the best match in [Place].
- Size the best match and the close alternative together across [City 2] and [City 3].
- Which of my must-have skills are missing from the best match's skill list, and how much would requiring them shrink the pool?
- Map these other titles the same way: [Title 2], [Title 3].

### Tips

- Add one line on what the job does; it often settles a close call faster than the title does.
- Titles with words like controls, systems or operations can match roles in more than one occupation, so read the description before you accept a hit.
- Once you've chosen, save the Draup name in your context so later prompts use the same role.

## Stand-in roles for titles Draup doesn't name

- **id:** `setup-stand-ins`
- **What you get:** For each specialty, contract or local title Draup doesn't list (an ICU nurse, a travel nurse, a unit secretary), the nearest Draup role, how much of the title's own postings it holds, a narrower cut from posting titles or a Draup skill with its real share, what the stand-in misses, and a paste-ready STAND-INS block for later chats.
- **Use it when:** Your roles carry specialty, contract or local titles that Draup doesn't list and you want every later answer to use a clear stand-in and say what it misses. Use "Match your watch-list to Draup's names" first for a long list of titles, and "Score a niche role Draup doesn't name" for a hiring-difficulty read on one niche title.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics, L&D & Skills
- **Time:** 4–6 min
- **Inputs:** Titles Draup may not name (e.g. travel ICU nurse, unit secretary); Place (e.g. Houston); What the titles mean here (optional) (e.g. ICU = adult critical care; travel = 13-week contracts); Context (optional) (e.g. we pay travel staff a premium)

### Detailed prompt

```text
Act as my talent-data librarian. Use Draup for Talent for every fact.

INPUTS (edit these)
- Titles Draup may not name (up to 2 on a first pass): [e.g. travel ICU nurse, unit secretary]
- Place (one city or country): [e.g. Houston — skip if you ran "Tell your AI your hiring context"]
- What the titles mean here (optional): [e.g. "ICU = adult critical care"]
- Context (optional): [e.g. "we pay travel staff a premium"]

STEPS
1. Split each title into the job and its qualifiers. Contract and shift words (travel, per diem, locum, nights) describe how I hire, not the job: set them aside as "contract type". Specialty and local licence words stay with the job.
2. Search the job with its specialty, then without. Judge hits by the job, not the words; ignore place names; confirm a suggested name by searching it alone. An exact role (e.g. a cath-lab nurse role) is a match, not a stand-in.
3. No exact role: search the plain occupation (e.g. "registered nurse", "home health aide") as the stand-in. If in doubt, read its peer roles once and offer a closer one.
4. Count postings in the place with my title words in the posting title and no role filter (last 12 months, total across all industries). If steps 2–3 gave no plausible stand-in, list the Draup roles the top employer files those postings under and judge them by the job.
5. Narrow: the stand-in's postings in the place (same window, all buckets, unclassified included), then those with my title words in the posting title. Check the top 5 matching titles are the job; drop words catching other jobs (e.g. fellowship) and say so. Give two shares: of the stand-in's postings, and of my title's postings from step 4.
6. Only if step 2 returned a Draup skill named for the specialty: talent size with that skill against the full pool. It counts profiles listing the skill: a floor, not the specialty's size.
7. Pay stays the stand-in's: Draup has no specialty, shift or contract premium.

OUTPUT
- Bottom line: 2 sentences: which titles have a usable stand-in and how narrow each is.
- Recommended next step: the stand-in to accept or reject, who confirms it, and the share behind it.
- "Stand-in map": My title | Stand-in (Draup role) | Narrower | Shares (of stand-in / of my title's postings) | What it loses.
- "STAND-INS": one plain-text block, e.g. "ICU nurse = Registered Nurse + titles ICU / critical care (pay: all RNs; travel: contract type)", to paste under MY DRAUP NAMES.
- Gaps: what no stand-in covers (contract premiums, shift differentials, licences); track them from my placements.
- Detail: top matching titles with counts; pool with and without the skill (95% range).

RULES
- A stand-in is a proxy: label later figures "via [stand-in]".
- Under 2% of the stand-in's postings or under 20 postings (editable default) is too thin: keep the stand-in unnarrowed and say so.
- If the stand-in holds under half of my title's postings (editable default), the title is spread across roles: quote demand from the title-only count; keep the stand-in for pool and pay.
- One posting source for every count. If the professional-services bucket (where staffing agencies usually sit) holds over 20% of a count (editable default), also give the share without it.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill and place to Draup's exact name and say which name was used. Check each came back: a missing row means an unrecognised name or no data there, not zero; say which, retry once with the closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range. Skill filters shrink the pool and drop the growth figure: name the filter.
- Postings: last 12 months unless I give dates; leave out job boards and aggregators; flag staffing firms.
- Keep to about 450 words including tables. First pass: 2 titles, one place (about 12 lookups; 3 more per title without a plausible stand-in); offer to continue.
```

### Quick version

```text
For [Titles Draup may not name] in [Place]: each title's nearest Draup role, how much of the title's postings it holds, a narrower cut from posting-title words or a Draup skill, what it misses, and a STAND-INS block.
```

### Follow-ups

- Add the STAND-INS block to my ABOUT ME and label every later figure "via" its stand-in.
- Which employers posted [stand-in] jobs with [title words] in [Place] in the last 12 months? List staffing firms separately.
- Run "Score a niche role Draup doesn't name" for [title] in [Place].
- Map the next 2 titles: [titles].

### Tips

- Contract words like travel or per diem describe how you hire, not the job; the stand-in drops them, and your own placement data fills in the premium.
- Some specialties exist under a fuller Draup name (a cath-lab nurse role, for example); the prompt checks before falling back to a stand-in.
- Employers often post a specialty under the general title, so a posting share is usually a floor, not the specialty's true share.
- Local licence titles often share one Draup role; for many titles at once, start with "Match your watch-list to Draup's names".

## Find all our company's Draup profiles

- **id:** `setup-our-profiles`
- **What you get:** Every Draup profile that belongs to your company (parent, operating brands, subsidiaries and former names), the people Draup tracks in each, the coverage it gives (against your own HR headcount when Draup has none), one-way flows to keep out of rival rankings, and which profile to use in every talent-competitor prompt.
- **Use it when:** Run it once before the talent-competitor prompts if your company is a group with several brands, recently merged or renamed, or if a rival prompt warned that your coverage is under 30%. Use "Match your watch-list to Draup's names" to match roles, places and rival companies, and "Who we lose to and hire from" once you know which profile to use.
- **Best for:** Talent Acquisition Leader, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Company (e.g. northwindhealth.com); Other websites (optional) (e.g. northwindpharmacy.com); Brands and former names (optional) (e.g. Northwind Care; Northwind Medical Group (former name)); Our headcount (optional) (e.g. about 20,000 employees, whole group, from our HR system); Context (optional) (e.g. we merged with another hospital group in 2024)

### Detailed prompt

```text
Act as my people-analytics data steward. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our main website, e.g. northwindhealth.com]
- Other websites (optional): [brand or business-unit sites, e.g. northwindpharmacy.com]
- Brands and former names (optional): [e.g. Northwind Care; Northwind Medical Group (former name)]
- Our headcount (optional): [whole group, from our HR system, e.g. about 20,000 employees; used only if Draup has none]
- Context (optional): [e.g. "we merged with another hospital group in 2024"]

STEPS
1. Find the company by each website. A website can land on a brand or one site, not the group: open each match's profile (reported headcount, industry, named parent) and the parent's.
2. Look up each brand and former name by name; loose or suggested near matches go under "to confirm".
3. For the top-level profile, pull its top 15 talent-flow companies by total movement (default window). Rows flagged as subsidiaries are ours; so are unflagged rows with our brand or a former name. Subsidiaries with few moves may fall outside it: say so; keep any found in steps 1–2.
4. For each profile that is ours (largest 6 first, editable default), pull exits and attrition rate for the window. People tracked (average) = exits ÷ attrition rate × 100. With 0 exits or a 0% or missing rate, write "can't calculate: no moves in the window"; never divide.
5. Headcount: Draup's reported group headcount; if none, Our headcount, labelled "your HR figure"; if neither, coverage is "unknown". Coverage per profile = people tracked ÷ that whole-group headcount. Summed coverage is an upper bound (moves between our profiles count twice).
6. Recommend one setup, first match wins (editable defaults): coverage unknown → "Use [profile tracking most people]; coverage unknown" (ask for headcount); parent covers 30%+ → "Use the parent"; another profile covers 30%+ → "Use [it]"; two largest together 30%+ → "Run on both, dropping moves between them"; else "Too thin for talent-flow prompts".

OUTPUT
- Bottom line: 2 sentences: which profile (or pair) to use for talent competitors, and its coverage (or "unknown" plus the figure needed).
- Recommended next step: one action, owner, date and the figure behind it.
- "Our profiles": Profile | How found | Headcount (Draup or your HR figure) | People tracked | Coverage. Largest first.
- "Treat as internal" (names rival prompts count as ours, flagged or not) and "Flag, not attrition" (one-way flows kept out of rival rankings), each with its moves.
- MY DRAUP PROFILES: paste-ready block: profile to use, our exact profile names, internal names, flagged flows, headcount source, date.
- Gaps: Draup can't see legal entities or reporting lines; confirm with HR or finance.
- Detail: rejected matches; exits and attrition rate per profile.

RULES
- A name match whose industry or headquarters differs from ours goes under "to confirm".
- Never add reported headcount across our profiles (the group figure includes them). Your HR figure must be whole-group.
- A one-way flow with any company (30+ moves one way, under a tenth back; editable default) usually means a transfer, joint venture, insourced function, acquisition or layoff wave: list it under "Flag, not attrition" and ask me. Between our own profiles: a reorganisation or re-filed name.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, brand and website to Draup's exact name and say which name was used. After a website lookup, check it is the company I meant; if not, retry once by name, show both and ask me.
- Check every website, brand and name came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and unit on every number (e.g. "exits, 12 months to [month]"). No data: write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Coverage = people tracked at the whole company ÷ whole-group headcount ("about full" above 100%); warn under 30%. No percentages on fewer than 30 moves.
- Keep to about 420 words, at most 2 tables up front (5 columns, 10 rows). Top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Find every Draup profile that is ours for [Company] and [Brands and former names]: people tracked, coverage against [Our headcount] if Draup has none, one-way flows to flag, and which profile to use in talent-competitor prompts.
```

### Follow-ups

- Rerun "Hiring and attrition rates vs rivals" using the profile you recommended for our row.
- Find the profiles for our top rival the same way, so we compare like with like.
- For every profile under 10% coverage, say whether any talent-competitor prompt should still include it.
- Turn the "Treat as internal" list into one line I can paste into the Context of any talent-competitor prompt.
- Our whole-group headcount is [number] from our HR system: finish the coverage check and update the recommendation.

### Tips

- Groups often sit on a parent profile that tracks mainly head-office staff, while the operating brand carries most of the workforce; check before trusting a low attrition figure.
- Run it for large rivals too: a rival on a thin parent profile can look smaller or more stable than it is.
- Rerun after a merger, rename or divestiture; an old employer name can stay in people's profiles for a while.
- Save the MY DRAUP PROFILES block with your other saved names so every prompt starts from the same profile.

## Check Draup's coverage of your markets

- **id:** `setup-coverage-check`
- **What you get:** A Strong / Usable / Thin rating of Draup's pay, talent size, hiring difficulty and job-posting data for each of your roles in each place, with a fallback for every weak spot.
- **Use it when:** Before you build a hiring plan, location case or pay review on Draup data, to see which roles and places have solid data and which need a fallback; its Detail table also gives a first one-screen view of pay, talent size and difficulty. Run "Match your watch-list to Draup's names" first if your names aren't matched yet; use "Ask how Draup calculates a number" to explain one metric's method.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, Total Rewards & Compensation, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Java Developer, DevOps Engineer, Data Analyst); Places (e.g. Dublin, Guadalajara, Pune); Decision it supports (optional) (e.g. choosing a second engineering hub for 2027); Context (optional) (e.g. we already have 40 engineers in Pune)

### Detailed prompt

```text
Act as my talent-data analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles (up to 3): [e.g. Java Developer, DevOps Engineer, Data Analyst — skip if you ran "Tell your AI your hiring context"]
- Places (up to 3 cities or countries): [e.g. Dublin, Guadalajara, Pune — skip if you ran "Tell your AI your hiring context"]
- Decision it supports (optional): [e.g. choosing a second engineering hub for 2027]
- Context (optional): [e.g. "we already have 40 engineers in Pune"]

STEPS
1. Resolve inputs to Draup's exact names and say which names were used.
2. For each place, pull all roles at once: base pay (median, 10th–90th percentile, confidence, salary count); talent size (estimate, 95% range, growth); hiring difficulty. Any role missing hiring difficulty in a city: pull the country once; still missing: Not in Draup.
3. For each role, pull job postings for all places from one source, last 12 months. Draup gives this figure as the average per month: multiply by 12 before rating it.
4. Rate every role-place cell on each layer (editable defaults; no figure = Not in Draup; else check Thin, then Strong, then Usable; first match wins):
   - Pay: Strong = High confidence; Usable = Medium; Thin = Low or no confidence, under 50 or no reported salaries, or median = 10th percentile.
   - Talent size: Strong = 95% range within ±15% of the estimate, growth shown; Usable = ±15–30%, or growth missing; Thin = wider than ±30% or "under 50". A one-sided range (starting at the estimate): Usable at best.
   - Hiring difficulty: Strong = city score; Usable = country score only.
   - Postings (last 12 months): Strong = 100 or more; Usable = 20–99; Thin = under 20.
5. Overall for each role-place: the weaker of Pay and Talent size (editable default).

OUTPUT
- Bottom line: 2 sentences: where Draup is solid enough to decide on and where it's thin, for [Decision it supports].
- Recommended next step: one action, owner and date, and the cell that justifies it.
- "Coverage map" (up to 9 rows): Role · Place (overall) | Pay | Talent size | Difficulty | Postings, each Strong / Usable / Thin / Not in Draup.
- "Where it's thin": Role · Place | Weak spot | Fallback (country figure, related role, nearby metro, internal data).
- Gaps: what Draup doesn't cover for this decision (e.g. time-to-fill, total compensation) and what to check internally.
- Detail: Role · Place | Median base pay (local, USD, confidence, salaries) | Talent size (range, growth/yr, projected) | Difficulty (0–10, band) | Postings (last 12 months).

RULES
- Ratings describe the evidence, not the market: "Thin" doesn't mean scarce talent.
- A role missing from one pull but present in others is recognised: mark that layer "Not in Draup", not zero.
- Never fill a thin cell with another place's or role's figure without labelling it.
- First pass: 3 roles × 3 places (about 16 lookups); offer to continue.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and city to Draup's exact name before pulling data, and say which name was used; never silently drop an item.
- Check that every role and place I asked about came back. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time.
- Postings can include staffing-firm and job-board copies of one job: read them as depth of evidence, not demand.
- Keep to about 650 words including tables. Show the top results first.
```

### Quick version

```text
For [Roles] in [Places], rate Draup's base pay, talent size, hiring difficulty and job-postings data as Strong, Usable, Thin or Not in Draup for each role and place, with a fallback for every thin cell.
```

### Follow-ups

- For each Thin cell, try the country level and the closest related role, and show whether either is stronger.
- Add [Place] and rerun the coverage map for the same roles.
- Turn the coverage map into a three-line data caveat for our location-strategy deck. Check your Draup licence before publishing Draup data externally.
- Run "Ask how Draup calculates a number" on the 95% range for talent size so I can explain it to our CFO.

### Tips

- Run it before a big decision: a Thin pay cell is a cue to add survey or local recruiter data, not a reason to drop the city.
- When a city is thin, the country level is often solid; the map shows when switching is worth it.
- For smaller cities, hiring difficulty may exist only at country level; the map labels which one you got so a country score isn't presented as a city one.

## Ask how Draup calculates a number

- **id:** `setup-how-draup-measures`
- **What you get:** A plain-English, shareable explanation of how Draup builds a metric such as hiring difficulty, talent size, supply growth, base pay or the employer-brand score, how far to trust it, a slide footnote and the help-centre link.
- **Use it when:** Someone asks where a Draup number comes from and how far to trust it, or before a Draup figure goes on a slide or into a board pack. Use "Check Draup's coverage of your markets" instead to see how solid the data is for specific roles and places.
- **Best for:** CHRO & HR Leadership, HR Business Partner, DEI & Early Careers, L&D & Skills
- **Time:** 1–2 min
- **Inputs:** Metric or question (e.g. How is Draup's hiring difficulty score calculated?); Audience (e.g. our CFO, a hiring manager, or the board's people committee); Number in hand (optional) (e.g. the hiring-difficulty score on our nursing slide, with its role and city)

### Detailed prompt

```text
Act as my people-analytics advisor. Answer only from Draup's own help-centre content, through the Draup for Talent connector. Don't use outside knowledge or guess at methodology; label anything that isn't from the help centre.

INPUTS (edit these)
- Metric or question: [e.g. How is Draup's hiring difficulty score calculated?]
- Audience: [e.g. our CFO, a hiring manager, or the board's people committee]
- Number in hand (optional): [e.g. the hiring-difficulty score on our nursing slide, with its role and city]

STEPS
1. Ask Draup's help centre the question as written. If it's vague (e.g. "Is Draup accurate?"), split it into the specific metrics in play and ask about each, one at a time: talent size and its likely range, projected supply growth (the help centre calls it Talent Growth), hiring difficulty, job-postings counts, median base pay and its confidence level, hires and exits (talent flow), attrition, or the employer-brand (EVP) index.
2. If the answer doesn't say how the number is built, ask once more with a narrower question (e.g. "What does the pay confidence level mean?"). If the lookup fails, retry once with a shorter question.
3. Keep the article titles and links that come back.
4. Classify the number: official statistic, modelled estimate, relative score, count from public profiles or job postings, or index from employee reviews. If the help centre doesn't say, write "not stated".
5. If I gave a Number in hand, read it against the definition: scale, direction, band or range, and what would move it. Don't pull new data unless I ask.

OUTPUT
- Bottom line: 2 sentences: what the number is (e.g. "a relative score, not a time-to-fill") and how to present it to [Audience].
- Recommended next step: who to send it to and how (e.g. add the footnote under the slide and link the article), and the follow-up question to expect.
- "How it's built": 3–5 plain sentences on sources, method, refresh or time window, and what makes the number stronger or weaker.
- "How to read it": scale and direction, bands or range, and my Number in hand interpreted.
- "What it isn't": 1–3 bullets (e.g. "base pay, not total compensation"; "job moves, not people").
- "Slide footnote": one line, under 25 words.
- "Source": help-centre article titles and links.
- Gaps: what the help centre didn't cover; worth raising with Draup support.

RULES
- Use only what the help centre returned. If it has no relevant article, write "Draup's help centre doesn't cover this" and suggest asking Draup support.
- Keep Draup's own hedge words (modelled, estimated, relative, directional); never upgrade an estimate to a fact.
- Write for [Audience]: no field names, internal labels or jargon.
- If the help centre says Draup doesn't track something (e.g. time-to-fill), say so plainly and name the closest Draup measure it points to.
- One metric at a time; offer the next.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- If I mention a role, city or company, use Draup's exact name and say which name was used.
- Put the window and the unit on every number. If Draup has no answer, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 300 words plus links. Show the main answer first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Bottom line first: in plain words for [Audience], explain how Draup calculates [Metric or question] and whether it is estimated or counted, using only Draup's help centre, with the article link and a one-line slide footnote.
```

### Follow-ups

- Turn this into a two-line footnote for our board pack. Check your Draup licence before publishing Draup data externally.
- Now explain how the 95% likely range for talent size is built, for the same audience.
- Write a 'Before you quote a Draup number' box for my team covering talent size, hiring difficulty, base pay and talent flow.
- What does Draup say it doesn't track, such as time-to-fill, and which Draup measure should we use instead?

### Tips

- Ask about one metric at a time: "How is hiring difficulty calculated?" usually gets a far better answer than "Is Draup accurate?".
- Send the help-centre link with your answer, so stakeholders can read the method in Draup's own words.
- Put the slide footnote under any Draup number you show a board or finance team; it heads off the "where is this from?" question.

## Turn our job levels into experience bands

- **id:** `setup-job-levels`
- **What you get:** Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.
- **Use it when:** After "Match your watch-list to Draup's names", when your roles carry levels and you want later answers to say "a level III Data Engineer" instead of "a Data Engineer". Use "Pay by years of experience" instead for a full pay ladder by years, and "Junior, mid and senior availability" for the seniority mix of a pool.
- **Best for:** Total Rewards & Compensation, Workforce Planner & People Analytics, HR Business Partner, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Data Engineer, Data Scientist); Place (e.g. Bengaluru); Our levels, with typical years if you have them (e.g. Engineer I: 0–2 yrs, II: 2–5, III: 5–8, Senior: 8+); Context (optional) (e.g. offers are made at a level)

### Detailed prompt

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles (up to 3): [e.g. Data Engineer, Data Scientist — skip if you ran "Tell your AI your hiring context"]
- Place (one city or country): [e.g. Bengaluru — skip if you ran "Tell your AI your hiring context"]
- Our levels, with typical years if you have them (up to 5): [e.g. Engineer I: 0–2 yrs, II: 2–5, III: 5–8, Senior: 8+]
- Context (optional): [e.g. "offers are made at a level"]

STEPS
1. Resolve inputs to Draup's exact names and say which names were used.
2. For each role, pull Draup's experience spread in the place: the years at which a third and two-thirds of Draup profiles are reached. These marks split Draup's junior, mid and senior bands (to 20+ years): thirds of profiles, not seniority, so several levels can share a band. Counts are profiles, not talent size.
3. Give each of my levels a years range. Use my typical years where I gave them; otherwise spread my levels across Draup's bands, lowest level from 0 years and top level ending at 20+ (editable default), and mark those ranges "proposed". Touching ends (0–2, 2–5) are fine; flag gaps or real overlaps (2–5, 4–8) in my years.
4. For each level, pull talent size (experience filter) and modelled median base pay, all roles in one lookup each. Pull the all-experience pay once, for its 10th percentile.
5. Sense-check the ladder: median pay should rise level by level. Flag a level whose pay falls or stays flat. A role missing from an experience-filtered pull has no experience curve here: show its all-experience median, labelled.

OUTPUT
- Bottom line: 2 sentences: how my levels line up with Draup's experience bands, and the one level that looks out of line.
- Recommended next step: who confirms the ranges, by when, and the data point behind it.
- "Level map" (up to 10 rows): Role · Level | Years (mine or proposed) | Draup band | Talent size (people, Draup estimate) | Median base pay (modelled; local and USD).
- "MY LEVEL BANDS": one plain-text block, e.g. "Data Engineer: I = 0–2 yrs; II = 2–5 yrs", ready to paste under MY DRAUP NAMES in your setup prompt.
- Gaps: what Draup lacks; check internally tenure at each level and recent offers.
- Detail: Role | First mark | Second mark (years) | Profiles; then Level map rows that didn't fit.

RULES
- Say once that Draup holds years, not grades: the map is a proposal for my job-architecture owner, not a Draup fact.
- A level whose median equals the all-experience 10th percentile sits at Draup's pay floor for the role: say so rather than reading it as a market rate.
- A level resting on fewer than 30 Draup profiles is indicative only: mark it.
- Under an experience filter the salary count is the role's total: never quote it for a level.
- First pass: 3 roles, up to 5 levels, one place (about 16 lookups for 4 levels); offer to continue.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role came back in each answer. A missing row means Draup didn't recognise the name or has no data for that filter, not zero: say which ones.
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency and the USD equivalent using Draup's own exchange rate. Base pay only: not bonus, equity or total compensation.
- Pay for an experience band is a modelled median with no range of its own; don't pair it with the all-experience range.
- Talent size is Draup's modelled estimate. Experience filters shrink the pool and remove the growth figure: say which filter was applied.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Map our levels [Our levels, with typical years if you have them] for [Roles] in [Place] to years-of-experience ranges using Draup's experience bands; show talent size and modelled median base pay per level, flag levels out of line, and give a paste-ready MY LEVEL BANDS block.
```

### Follow-ups

- Add MY LEVEL BANDS to my ABOUT ME and use them whenever I mention a level.
- Run the same level map for [Place 2] and show where the years ranges or pay steps differ.
- Which level has the smallest talent pool here, and would widening its years range by two years help?
- Run "Pay by years of experience" for [Role] in [Place] so I can see the full ladder behind these levels.

### Tips

- If you know the typical years for each level, give them: the map then checks your architecture rather than proposing one.
- A level whose pay doesn't rise above the one below often means the years ranges overlap in practice; ask your compensation lead before changing grades.
- Draup's bands come from the spread of real profiles in the place, so the same level can map to different years in different countries.
- For niche roles in mid-size cities, Draup may have pay only across all experience levels; the map says so, and your own placement data fills the gap.

## Set up your staffing or RPO desk

- **id:** `setup-agency-desk`
- **What you get:** Your clients, the roles you place for each, your delivery locations and the companies you recruit from matched to Draup's names, conflicts between clients and recruit-from targets flagged, and a paste-ready MY DESK block with data rules framed for a staffing desk.
- **Use it when:** You run a staffing, RPO or search desk with several clients and want every chat to know who you place for, what and where. Use "Tell your AI your hiring context" instead for a single in-house team, and "Find clients for my staffing desk" when you are looking for new clients rather than setting up for current ones.
- **Best for:** Recruiter & Sourcer, Talent Acquisition Leader, Workforce Planner & People Analytics, Staffing & RPO Firms
- **Time:** 4–6 min
- **Inputs:** My role and firm (e.g. Delivery lead, Tailspin Talent Partners); Placement types (e.g. contract and permanent IT staffing); Clients, roles I place and where (e.g. Contoso Retail: Java Developer, Data Engineer, Charlotte; Fabrikam Manufacturing: Field Service Engineer, Guadalajara (websites work best)); Delivery locations (e.g. Charlotte, Pune, Guadalajara); Companies I recruit from (e.g. contososervices.com, wingtipservices.com); Currency (e.g. USD); Pricing basis (optional) (e.g. bill rate = base pay × our markup); Prospect clients (optional) (e.g. contosobank.com)

### Detailed prompt

```text
You are the research partner for my staffing, RPO or search desk. Use Draup for Talent for every fact.

ABOUT MY DESK (edit these)
- My role and firm: [e.g. Delivery lead, Tailspin Talent Partners]
- Placement types: [e.g. contract and permanent IT staffing; or RPO for one client]
- Clients, roles I place and where (up to 4 on a first pass; websites work best): [e.g. Contoso Retail: Java Developer, Data Engineer, Charlotte; Fabrikam Manufacturing: Field Service Engineer, Guadalajara]
- Delivery locations (up to 6 cities or countries): [e.g. Charlotte, Pune, Guadalajara]
- Companies I recruit from (up to 6 websites): [e.g. contososervices.com, wingtipservices.com]
- Currency: [e.g. USD]
- Pricing basis (optional): [e.g. bill rate = base pay × our markup]
- Prospect clients (optional, up to 3 websites): [e.g. contosobank.com]

STEPS (now)
1. Clients: look up each by website (by name if none). A website match scores 1; under 1, or a different organisation, means it wasn't recognised: retry by name and show both. Confirm parent versus subsidiary; for a client, keep the entity that actually buys from me and say which one.
2. Roles placed: exact Draup role names per client; search the core job without levels; judge hits by the job, not the words; no hit: try the plain occupation; use a suggested name only after searching it alone returns it; ignore place names in role results; one name covering several roles (e.g. "SAP consultant"): list them and ask.
3. Locations: Draup metro names; resolve together; check each against the state and country I meant. Country, wider region or wrong place (London, Ontario → UK): retry alone with province or state, then Draup's place list; still wrong: ask.
4. Companies I recruit from: as in step 1. If one is also a client or prospect, flag it to check my client agreements.
5. Prospects (if given): as in step 1, no role mapping yet.

OUTPUT (now)
- Bottom line: 2 sentences: how much of my desk matched cleanly and the decisions left.
- Recommended next step: decisions first (e.g. a client also on my recruit-from list), then where to paste MY DESK.
- "Needs your call": What I wrote | Options in Draup | Why it's unclear.
- "Desk map" (up to 10 rows): Client (Draup name) | Roles I place (Draup names) | Locations | Note (subsidiary of…, wider area, conflict with recruit-from list).
- "MY DESK": one plain-text block grouped as Clients (website → Draup name: roles), Locations, Recruit-from companies, Prospects, ready to paste under MY DRAUP NAMES in "Set up a Claude Project once" or at the top of any chat.
- Gaps: roles Draup doesn't name (e.g. specialty or travel titles), to track from my placements.
- "Ready." plus 3 first questions for my desk, e.g. what base pay to quote a candidate.

Data rules for the rest of this chat (leave as is)
- Fill inputs from ABOUT MY DESK unless I override them; if an input still shows its bracketed example, ask.
- Use Draup's exact names. Bad names vanish silently: check every item came back (missing = "not recognised", not zero), retry once with Draup's spelling, never drop one.
- Every number gets its window and unit. Gaps are "Not in Draup"; never fill from memory or outside sources. Empty or odd result: say so, try one fallback.
- Pay is Draup's annual base pay (local currency plus my Currency at Draup's rates, 10th–90th percentile range, confidence), not a bill rate or total compensation. Show the salary count (under 30: indicative). Any bill rate from my Pricing basis is my calculation, labelled, beside Draup's base pay; hourly = annual ÷ my yearly hours (default 2,080).
- Postings: last 12 months unless I give dates; drop job boards; list other staffing firms separately as competing agencies; merge duplicates; postings carry no pay.
- Talent size: modelled estimate with its 95% range and projected growth (yearly average, next 3 years). Hiring difficulty: relative 0–10, higher = harder (Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+), one place at a time; within 0.3 is a tie.
- People data: aggregates only, never names, profiles or contacts.
- Frame every answer around winning and filling client roles; open with "Bottom line" (2 sentences) and "Recommended next step"; up front at most 2 tables (5 columns, 10 rows); close with "Gaps".
- Before any Draup figure goes to a client or candidate, remind me to check my Draup licence for external use.
```

### Quick version

```text
Set up my staffing desk: clients, roles and where [Clients, roles I place and where] by website; recruit-from companies [Companies I recruit from]. Match all to Draup's names, flag client conflicts, and give a paste-ready MY DESK block.
```

### Follow-ups

- For each client, which of the roles I place had the most job postings in my delivery locations in the last 12 months?
- What base pay range should I quote candidates for [Role] in [Location]? Show my bill rate beside it using my pricing basis.
- Run "Find clients for my staffing desk" for the roles I place, excluding my current clients.
- Add [client website]: [roles] to MY DESK and confirm the Draup names.

### Tips

- Give clients as websites: it is the most reliable way to land on the buying entity rather than a parent or a brand. Each name takes one quick lookup, so a four-client desk takes about 25; add more clients in a second pass.
- In a Claude Project, paste MY DESK under MY DRAUP NAMES in "Set up a Claude Project once" so every chat starts with your client roster.
- Draup's pay is base pay, not bill rates. Adding your own pricing basis lets answers show both side by side, clearly labelled.
- Local licence titles (a vocational nurse in one state, a practical nurse in another province) often map to one Draup role; the setup shows the mapping so you can decide whether to pool them.

## Is my saved setup still current?

- **id:** `setup-saved-check`
- **What you get:** Every name in your saved MY DRAUP NAMES, MY DESK, MY LEVEL BANDS or STAND-INS block marked Same, Changed or Not found, the pay and talent-size refresh dates behind your roles, and an updated, dated block to paste back.
- **Use it when:** Once a quarter, after a library update, or when answers start saying a name wasn't recognised. Use "recheck my setup" in "Set up a Claude Project once" to rebuild names from ABOUT ME, and "Match your watch-list to Draup's names" to map new titles.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, Recruiter & Sourcer, Total Rewards & Compensation
- **Time:** 2–4 min
- **Inputs:** Saved block (e.g. Roles: Registered Nurse (= RN); Healthcare Assistant (= CNA). Places: Toronto Area, Canada; Hamilton Area, Canada. Companies: sinaihealth.ca → Sinai Health); Date saved (optional) (e.g. August 2026); Main place (optional) (e.g. Toronto)

### Detailed prompt

```text
Act as my talent-data librarian. Use Draup for Talent for every fact.

INPUTS (edit these)
- Saved block: [paste MY DRAUP NAMES, MY DESK, MY LEVEL BANDS or STAND-INS exactly as saved, e.g. "Roles: Registered Nurse (= RN); Healthcare Assistant (= CNA). Places: Toronto Area, Canada; Hamilton Area, Canada. Companies: sinaihealth.ca → Sinai Health"]
- Date saved (optional): [e.g. August 2026]
- Main place (optional): [the place most answers use, e.g. Toronto; default: the first place in the block]

STEPS
1. Read the block: list every role, skill, place and company, with what I originally wrote (the "=" notes) where given.
2. Roles: pull talent size for all saved roles in the main place in one lookup (up to 10 a lookup). A role that comes back is still valid; note its talent-size refresh date and the growth refresh date. A role that doesn't: search the saved name alone; if it is no longer an exact match, re-resolve from what I originally wrote (judge by the job; plain occupation if needed) and mark it Changed or Not found.
3. Pay stamp: pull base pay for the saved roles in the main place in one lookup; note each role's pay update date, confidence and salary count. A role with talent size but no pay: "no pay in this place".
4. Skills: search each saved skill name alone; an exact match is Same.
5. Places: resolve the saved names together. Any that comes back different (a country, wider region or another place): check it alone in Draup's place list before marking it Changed.
6. Companies: look up each by its saved website. Same needs the identical name from an exact website match, not a loose or suggested near match; a loose or suggested near-match hit, even with the same name, is "Changed: confirm". A different name, or none: retry by name, show both, mark it Changed.
7. Level bands and stand-ins: keep the text; recheck only the roles inside them, as in step 2.

OUTPUT
- Bottom line: 2 sentences: how many saved names still hold, how many changed, and whether the data behind them has refreshed since [Date saved].
- Recommended next step: what to replace in the saved block, where to paste it, and when to check again (editable default: in 3 months or after a library update).
- "What changed" (only rows that aren't Same, up to 10): Saved name | Now in Draup | Status (Changed, Changed: confirm, Not found, no pay in this place) | What to do.
- "Data freshness" (main place): Role | Pay updated | Talent size refreshed | Pay confidence (salaries); then the growth refresh date in one line.
- Updated block: the full saved block with changes applied and today's date on top, ready to paste back.
- Gaps: names worth adding and what this check doesn't date (postings, talent flow, employer brand).
- Detail: every saved name marked Same.

RULES
- Same means the identical Draup name came back from an exact match; anything else is Changed until I confirm.
- Never drop a saved name: every one appears in "What changed" or Detail.
- Flag a pay update or talent-size refresh older than 6 months, and pay resting on under 30 salaries (editable defaults); never rank anything on a flagged figure.
- Pull no market figures beyond the two stamping lookups: this checks names and dates, not the market.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, place and company to Draup's exact name and say which name was used. Check each came back: a missing row means an unrecognised name or no data there, not zero; say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency with Draup's confidence level; base pay only: not bonus, equity or total compensation.
- Keep to about 450 words including tables and the block. First pass: 20 names, roles first (about 12 lookups); offer to continue.
```

### Quick version

```text
Check my saved block against Draup today: [Saved block]. Mark each role, skill, place and company Same, Changed or Not found, stamp pay and talent-size refresh dates for my roles in [Main place], and give the updated block.
```

### Follow-ups

- Re-resolve the Changed names from what I originally wrote and show the options side by side.
- Stamp the same refresh dates for my roles in [Place 2].
- Show exactly which lines of my Project instructions to replace with the updated block.
- Run "Check Draup's coverage of your markets" for the roles whose pay was flagged.

### Tips

- Keep the "=" notes (what you originally wrote) in your saved block; they let a changed name be re-resolved without asking you again.
- Put the date on your saved block; the check then shows what has refreshed since.
- A name marked Changed isn't necessarily wrong: Draup sometimes adds a closer role. Confirm before you replace it.

## Brief your team on using Draup

- **id:** `setup-team-rollout`
- **What you get:** A one-page rollout note for your recruiters or HRBPs: what to ask Draup in your AI assistant, which starter prompts answer it, what Draup can't answer, the house rules on licences and people data, and a five-minute setup, with help-centre links.
- **Use it when:** You are rolling Draup in Claude, ChatGPT or Copilot out to a team and want one note that sets expectations and habits. Use "Ask how Draup calculates a number" instead to explain one metric in depth, and "Set up a Claude Project once" to build the shared Project the note points to. For one person choosing where to start, use "Pick your first five prompts".
- **Best for:** Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Audience (e.g. 25 recruiters and 6 HRBPs across our hospitals); Their most common questions (optional) (e.g. who else is hiring surgical techs here?); Starter prompts (optional) (e.g. Tell your AI your hiring context, Pay range for one role and city, Why is this role hard to hire?); Our own rules (optional) (e.g. no Draup figures in candidate-facing material without TA operations sign-off); Setup route (optional) (e.g. a shared Claude Project for TA)

### Detailed prompt

```text
Act as my HR-technology enablement lead. Use Draup's help centre, through the Draup for Talent connector, for every claim about what Draup covers; label anything that is our own house rule.

INPUTS (edit these)
- Audience: [e.g. 25 recruiters and 6 HRBPs across our hospitals]
- Their most common questions (optional): [e.g. "what should we pay a travel-nurse conversion?", "who else is hiring surgical techs here?"]
- Starter prompts (optional; blank = the defaults in RULES): [e.g. "Tell your AI your hiring context", "Pay range for one role and city", "Why is this role hard to hire?"]
- Our own rules (optional): [e.g. "no Draup figures in candidate-facing material without TA operations sign-off"]
- Setup route (optional): [e.g. "a shared Claude Project for TA" or "each person runs "Tell your AI your hiring context""]

STEPS
1. Ask Draup's help centre what Draup for Talent has and doesn't have, and where its data comes from. Keep the article titles and links.
2. Ask once more about the gaps my audience is most likely to hit (e.g. "Does Draup track time-to-hire?", "Does Draup show total compensation?"; for agency teams, "Does Draup show hourly or bill rates?"). If a lookup fails, retry once with a shorter question.
3. Turn their most common questions (or, if none, 5 typical ones for the audience) into ready-to-ask questions, each paired with the starter prompt that answers it best.
4. Draft the note.

OUTPUT
- Bottom line: 2 sentences: what Draup in our AI assistant is for, and the one habit that keeps answers trustworthy (Draup's exact names, a window and a unit on every number).
- Recommended next step: who sends the note, to whom, by when, and how people get set up (the Setup route).
- "Ask it things like": 5 questions | Starter prompt (by title) | What you get back.
- "What it can't answer": 3–5 bullets from the help centre (e.g. time-to-hire), plus our standing limits: base pay only, not bonus, equity or total compensation; people data in aggregate only.
- "House rules": 4–6 bullets: check your Draup licence before publishing Draup data externally (job ads, client decks, reports); never ask for or share named individuals' profiles; gender figures are Draup-inferred with an unknown share, and nobody infers ethnicity, age or other protected traits; "Not in Draup" is an answer, never a cue to guess; plus Our own rules.
- "Get set up in 5 minutes": 3 numbered steps for the Setup route.
- "Source": help-centre article titles and links.
- Gaps: what the help centre didn't answer; who in our team owns questions.

RULES
- Claims about Draup's coverage come only from the help centre; house rules and the library's limits are labelled "our rule".
- Skip headline database sizes (profile or role counts) unless I ask; they change. If included, cite the article and today's date.
- Name starter prompts by their exact titles; if I listed prompts, use mine. Defaults for in-house teams: "Tell your AI your hiring context", "Pay range for one role and city", "Why is this role hard to hire?", "Intake meeting brief for a new req", "Who we lose to and hire from". For staffing, RPO and search teams: "Set up your staffing or RPO desk", "Pay range for one role and city", "Who is hiring this role most", "How much hiring runs through agencies", "Find clients for my staffing desk". Never invent a title.
- Write for people who have never used Draup: no field names or jargon.
- One page: the note must fit on a phone screen in two scrolls.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- If I mention a role, city or company, use Draup's exact name and say which name was used.
- If the help centre has no answer, write "Not covered in Draup's help centre"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words plus links. Show the main note first, then offer a shorter chat-message version.
```

### Quick version

```text
Write a one-page note introducing Draup in our AI assistant to [Audience]: 5 example questions with the starter prompt for each, what Draup can't answer (from its help centre), house rules on licences and people data, and setup steps.
```

### Follow-ups

- Shorten the note into a 120-word chat message for our team channel.
- Turn "Ask it things like" into a one-slide cheat sheet. Check your Draup licence before publishing Draup data externally.
- Add a section for hiring managers: the three questions they should bring to an intake meeting.
- Write a 'Before you quote a Draup number' box covering talent size, hiring difficulty, base pay and talent flow.

### Tips

- Pair the note with a shared Claude Project: people who start from saved context usually get consistent answers from day one.
- List your team's real questions in the inputs; examples drawn from their own week tend to land better than generic ones.
- Revisit the note after a month and swap in the starter prompts your team actually used most.
- Staffing and RPO teams: say so in Audience and the note switches to agency starter prompts, such as client prospecting and competing agencies.
