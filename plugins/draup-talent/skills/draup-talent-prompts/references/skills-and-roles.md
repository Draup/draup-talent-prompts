# Skills and job architecture

Role definitions, rising and fading skills, job architecture, reskilling paths and job descriptions.

## Define a role from market data

- **id:** `skills-role-profile`
- **What you get:** A one-page role profile: Draup's definition, responsibilities, occupation code, automation label and nearby roles, plus the skills and job titles employers actually post for it in your market.
- **Use it when:** You are creating or refreshing a role in your job architecture, briefing a hiring manager, or checking what a title really means in a new market. Use "Draft a job description from postings" when you need a ready-to-edit job ad, "Rising and fading skills for a role" when the question is how the skill mix is changing, and "Same role, two markets" to compare two countries.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Product Owner); Location (e.g. Toronto); Our title or definition (optional) (e.g. Digital Product Owner, band 7, plus a pasted summary); Context (optional) (e.g. "new role for our Toronto digital hub")

### Detailed prompt

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the role to define, e.g. Product Owner]
- Location: [city or country for the posting data, e.g. Toronto; default: global]
- Our title or definition (optional): [your internal title, level or a pasted role summary, e.g. "Digital Product Owner, band 7"]
- Context (optional): [anything else, e.g. "new role for our Toronto digital hub"]

STEPS
1. Resolve the role to Draup's exact role name and the location to Draup's place name, and say which names were used. If only near matches exist, show the 3 closest and pick the best, saying why.
2. Pull Draup's role record: role family, occupation, description, responsibilities, occupation code (O*NET code and title), automation label and peer roles. Ignore any skill list inside the role record.
3. Pull job postings for the role in the location, last 12 months, leaving out job boards: the top 15 skills by number of postings, the top 8 job titles, and total postings (the total across all industries).
4. Pull Draup's ordered skill list for the role (top 20). Mark each posting skill "core" if it is also in Draup's list, or "market-specific" if it is not. List Draup-list skills missing from postings as "check".
5. Pick the 8 peer roles closest in work (same family first) and say in one line each how they differ, from their names and this role's record only.
6. If I gave our title or definition, compare it with steps 2–4 and list up to 5 gaps: skills or responsibilities the market expects that ours lacks, or the reverse.

OUTPUT
- Bottom line: 2 sentences: what this role is in this market and the one thing most role definitions miss.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Role at a glance": family, occupation, occupation code and title, automation label, and posting volume (postings, last 12 months, location).
- "What employers ask for": Skill | Postings (last 12 months) | Share of postings | Core or market-specific. Top 10 by postings; the next 5 under Detail.
- "What the role does": the responsibilities, tightened to 6–8 bullets.
- "Titles used": the top 8 titles with posting counts.
- "Nearby roles": 8 peer roles with a one-line difference each.
- "Gaps vs our definition": only if I gave one.
- Gaps: what Draup doesn't have here (e.g. level-by-level definitions, your internal grades) and what to check internally.
- Detail: skills 11–15, Draup's full ordered skill list and the "check" items.

RULES
- Share of postings = postings naming the skill ÷ total postings for the role in the same location and window. Under 50 total postings, widen to the country (or to global if I gave a country) and say so (editable default).
- If the role was matched to a near name, say so in the Bottom line.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Profile the [Role] role in [Location] from Draup: definition, responsibilities, occupation code, automation label, 8 nearby roles, top skills in job postings (last 12 months, share of postings) and the job titles used.
```

### Follow-ups

- Run "Rising and fading skills for a role" for this role and location.
- Turn this profile into a job description for our team. Check your Draup licence before publishing Draup data externally.
- Compare this role with the peer role that looks closest, skill by skill.
- Show the same profile for [Second location] and highlight what differs.

### Tips

- Give a city when hiring is local: skill mixes often differ between markets for the same title.
- Paste your current role summary into the optional input; the gap list is usually the most useful part for HRBPs.
- If the role name doesn't resolve, try the plainest version of the title ("Product Owner" rather than "Senior Digital Product Owner II").

## Same role, two markets

- **id:** `skills-two-markets`
- **What you get:** For one role in two countries or cities, what is the same and what differs in the skills, job titles and experience employers ask for, so you can write one global job template with local variants.
- **Use it when:** You are writing one global job description or competency profile with local variants, moving work between countries, or opening a second hub. Use "Compare our role with rivals' postings" to compare against named companies, "Draft a job description from postings" to write one market's ad, and "Two cities head to head" to compare whole cities for a site decision.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cyber Security Analyst); Market A (e.g. United Kingdom); Market B (e.g. India); Context (optional) (e.g. "Northwind Health is moving security monitoring to a second hub")

### Detailed prompt

```text
Act as my global job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Cyber Security Analyst]
- Market A: [country or city, e.g. United Kingdom]
- Market B: [country or city, e.g. India]
- Context (optional): [e.g. "Northwind Health is moving security monitoring to a second hub"]

STEPS
1. Resolve the role and both places. Compare like with like (two countries or two cities); if I mix them, say so. Write countries in full.
2. For each market (last 12 months, job boards left out), pull: total postings for the role (the total across all industries), the top 20 skills, the top 10 job titles, and the minimum experience asked (distribution, median, and how many postings state one).
3. Work out shares: postings naming the skill ÷ that market's total postings. A skill missing from one market's top 20 is "below top 20 (under X%)", X being that market's 20th skill's share; compare it as X and say so.
4. Classify each skill, first match wins (editable defaults): Thin market = under 50 postings in a market (for a city, retry the country; if still thin, say the comparison is weak and draw no verdicts); Role name = repeats the role's own name; Stronger in A = at least 10 points higher in A and at least 1.5 times B's share; Stronger in B = the mirror; Global core = 20%+ in both; Local only = in one market's top 20 and below the other's; Shared = the rest.
5. Titles: the 3 most common titles in each market, and whether the same wording or level words are used.
6. Experience: each market's median minimum (and its base), the gap in years, and the share of stated postings asking for 0–2 years.

OUTPUT
- Bottom line: 2 sentences: how similar the role is across the two markets and what that means for one global template.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills side by side": Skill | Market A share | Market B share | Gap (points) | Verdict. Up to 12 rows: Stronger in A or B first, then Local only, then Global core.
- "Titles and experience": one line per market: top 3 titles, median minimum years (postings stating one) and the share asking for 0–2 years.
- "Global template": the core requirements both markets share, plus one line of local additions per market, labelled as your judgement.
- Gaps: postings in different languages and job-board cultures name skills differently; postings carry no pay; check with local hiring managers before finalising.
- Detail: each market's total postings, top 20 skills with counts and shares, top 10 titles and experience distribution.

RULES
- Compare shares, never raw counts: the markets differ in size.
- Don't explain a difference (regulation, cost, culture) unless Draup shows it; label any reason as a hypothesis.
- If one market's top skills look generic or thin next to the other's, say the extraction may differ and treat gaps as directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Role] job postings in [Market A] and [Market B] (last 12 months): skills by share in each, what's global vs local, top titles and experience asked, and a global template with local variants.
```

### Follow-ups

- Draft the global job description with a local-variant box for each market. Check your Draup licence before publishing Draup data externally.
- Compare base pay for this role in both markets. Base pay only: not bonus, equity or total compensation.
- Add [Market C] to the comparison and show which skills hold in all three.
- Run "Skills by level for one role" in the market with the larger gap in experience asked.

### Tips

- Countries usually give steadier comparisons than cities; switch to cities when the decision is about a specific hub.
- The Global core list is a good backbone for one competency profile; keep local additions short so the template stays global.
- Large experience gaps between markets often reflect how employers advertise, not the work itself: check a few local postings before setting different levels.

## Rising and fading skills for a role

- **id:** `skills-rising-fading`
- **What you get:** A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- **Use it when:** You are refreshing a learning curriculum, a skills framework or an interview scorecard and need evidence of what is changing. Use "Define a role from market data" for a one-off snapshot of the role, "Learning priorities for a job family" to plan across several roles, and "AI skills in non-tech job postings" when the question is about AI across many functions.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Analyst); Location (e.g. United Kingdom); Window end (optional) (e.g. end of last month); Context (optional) (e.g. "refreshing our analyst academy curriculum for next year")

### Detailed prompt

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Analyst]
- Location: [country or city, e.g. United Kingdom; default: global]
- Window end (optional): [a date; default: the end of the last full month]
- Context (optional): [e.g. "refreshing our analyst academy curriculum for next year"]

STEPS
1. Resolve the role and location to Draup's exact names and say which were used.
2. Set two explicit windows: Recent = the 12 months ending at Window end; Previous = the 12 months before that. Print both date ranges.
3. For each window, pull the top 50 skills in job postings for the role in the location (job boards left out), with posting counts. Use identical filters in both pulls.
4. For each window, pull total postings for the role (the total across all industries) and report the % change separately.
5. Work out each skill's share of skill mentions: its postings ÷ the sum of postings across the top 50 skills in that window. This corrects for volume changes. Momentum = Recent share ÷ Previous share.
6. Merge only true duplicates (a product and its "(Generic Product)" form, spelling variants; keep near-synonyms separate but side by side) and drop items that aren't skills for this role. Two differently named skills whose counts are within 1% of each other in both windows are one tag counted twice: keep the larger and list the merge. If a platform the role clearly depends on (e.g. a cloud provider) is missing from both top 50s, say it is probably filed as a product rather than a skill and point to "Software and tools named in postings". List what you merged or dropped.
7. Classify (editable defaults): Emerging = momentum 1.25 or higher, or new to the top 50 with a Recent share of 0.5% or more; Fading = momentum 0.85 or lower, or dropped out of the top 50; Stable = the rest. Check low volume first, then Emerging, then Fading. The 5 largest Stable skills are the "foundation skills".

OUTPUT
- Bottom line: 2 sentences: the clearest shift and what it means for training or hiring for this role.
- Recommended next step: one action (who does what, by when) and the momentum figure behind it.
- "Emerging": Skill | Recent share | Previous share | Momentum | Recent postings. Top 8 by momentum, then one line for skills new to the top 50 with their Recent share.
- "Fading": same columns. Top 6, lowest momentum first.
- "Foundation skills": one line listing the 5 largest Stable skills with their Recent share.
- "Volume context": total postings in each window, the % change and one line on what it means.
- Gaps: postings show skills employers name, not proficiency levels; check your own assessment data and manager input.
- Detail: the full top-50 table for both windows, plus merges and drops.

RULES
- Never call a skill emerging because its raw postings rose: use momentum.
- Skip momentum for skills under 30 postings in either window and mark them "low volume" (editable default).
- A skill outside one window's top 50 is "below top 50" in that window, never zero.
- A fading broad label (e.g. "Data Analysis") often means postings now name specific tools: say so before suggesting content cuts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Location], compare the top 50 skills in job postings, last 12 months vs the previous 12: emerging, fading and foundation skills, using each skill's share of skill mentions so volume changes don't mislead.
```

### Follow-ups

- Which companies post the most for this role with the emerging skills? Show the top 10, in-house employers first.
- Run the same comparison for [Second location] and show where the two markets differ.
- Turn the emerging skills into a 3-module learning outline with the share of postings behind each module.
- Run "Which roles need this skill" for the top emerging skill.

### Tips

- A country usually gives steadier results than a city; use a city only when it has a few thousand postings for the role.
- Skills with high momentum but small shares are often early signals: worth a pilot module, not a full programme.
- Pair the fading list with your course catalogue: content built around fading skills is often the easiest budget to free up.

## Map a company's roles and skills

- **id:** `skills-company-architecture`
- **What you get:** A company's job architecture as its postings show it: hiring by function, the main roles in each function with their skills, tools and titles, and the skills it is ramping up or winding down.
- **Use it when:** You are benchmarking your job architecture against a peer, preparing a skills-based org redesign, or tracking a competitor's capability build-out. Use "Compare our role with rivals' postings" to compare one role across several companies, and "Define a role from market data" for the market-wide view of a single role.
- **Best for:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Company (e.g. adatumgoods.com); Functions (optional) (e.g. Sales & Marketing, ER&D); Context (optional) (e.g. "we're redesigning Fabrikam Manufacturing's R&D job families")

### Detailed prompt

```text
Act as my organisation-design analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. adatumgoods.com]
- Functions (optional): [up to 3, e.g. Sales & Marketing, ER&D (engineering and R&D); default: the company's top 3 by postings]
- Context (optional): [e.g. "we're redesigning Fabrikam Manufacturing's R&D job families"]

STEPS
1. Find the company by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Use Draup's exact name from then on.
2. Pull the company's job postings by business function (last 12 months, all functions) with the monthly trend. The first and last months are partial: leave them out when judging direction.
3. For each chosen function (up to 3), pull the company's roles in that function, ranked by posting volume: the top 8 roles with role family, top skills, tools, titles used and main work activities, plus the total number of distinct roles.
4. Pull the skills Draup labels "Trending Up" and "Declining" at this company, top 8 of each by postings, with their monthly trend.
5. Check each labelled skill's monthly trend: if more than half its postings fall in a single month, call it a "one-off batch", not a trend (editable default). Flag skills that don't fit the company's business; they can come from an acquired unit or mis-tagged postings.
6. Group the roles into job families and say which families look new or growing, using the trending skills as evidence.

OUTPUT
- Bottom line: 2 sentences: where the company is building capability and what that means for us, as a peer or as a talent competitor.
- Recommended next step: one action (who does what, by when, e.g. "R&D HRBP compares our process-engineer profile with theirs before the redesign workshop") and the data point behind it.
- "Where they hire": one line per function, top 6: postings (last 12 months), share of all function postings, and direction over the last 6 complete months (rising, flat, falling).
- "Roles that define [first function]": Role | Family | Top 3 skills | Top 2 tools. Up to 8 rows; other functions under Detail.
- "Ramping up and winding down": Skill | Draup label | Postings (last 12 months) | Pattern (steady or one-off batch). Up to 10 rows.
- Gaps: roles come ranked by posting volume with no count per role; postings show hiring, not current headcount; check your own role catalogue and grades before drawing conclusions.
- Detail: role tables for the other functions, titles and work activities per role, and flagged skills.

RULES
- Rank roles by order only; never invent a posting count per role.
- "Trending Up" and "Declining" are Draup's labels (given only when postings moved the same way in every recent quarter): report them as labels, not growth rates.
- Function shares use the sum across all functions returned; say if some postings carry no function.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings show hiring activity, not headcount, and carry no pay: never present posting counts as team size or headcount.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Map [Company]'s job architecture from its last 12 months of postings: postings by function, the top roles in up to 3 functions with skills, tools and titles, and skills Draup labels trending up or declining there.
```

### Follow-ups

- Run the same map for [Second company] and show which job families one has and the other doesn't.
- Which of these roles also appear in our job architecture? Here is our role list: [paste].
- Show the titles and work activities for the 3 roles that look newest.
- Turn this into a one-slide summary for our org-design steering group. Check your Draup licence before publishing Draup data externally.

### Tips

- Use the company website, not the name: it is the most reliable way to land on the parent company.
- Pick functions where you compete for talent; the default top 3 by postings is often dominated by sales or operations roles.
- Treat a "one-off batch" as a hiring event (a new site or a programme launch) worth checking in the news, not as a skills trend.

## New job titles in our industry

- **id:** `skills-new-titles-industry`
- **What you get:** The job titles that are new or rising fast in your industry's postings (and the ones fading), checked against the industry's own hiring trend, with one-employer spikes and simple renames flagged, so your job catalogue can add roles before hiring managers ask.
- **Use it when:** You maintain a job catalogue or job architecture and want early warning of roles your industry is starting to hire for. Use "Map a company's roles and skills" to see one named company's role structure, and "Rising and fading skills for a role" when the question is how one existing role's skills are changing.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Insurance); Location (e.g. United Kingdom); Function (optional) (e.g. IT); Context (optional) (e.g. "Contoso Retail is refreshing its job catalogue for next year")

### Detailed prompt

```text
Act as my job-architecture analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Location: [country or city, e.g. United Kingdom; default: global]
- Function (optional): [one department, e.g. IT, Finance & Accounting or Human Resources; default: all functions]
- Context (optional): [e.g. "Contoso Retail is refreshing its job catalogue for next year"]

STEPS
1. Resolve the industry, location and function to Draup's exact names; say which were used.
2. Set two explicit windows: Recent = the last 12 complete months; Previous = the 12 months before. Print both.
3. Pull total postings for the industry (and function) in the location for each window, job boards left out, and give the % change: this is the industry's own trend.
4. Pull the top 150 job titles in postings for each window with identical filters. Work on the Recent top 60.
5. Before classifying, merge spelling variants only where the work is the same; keep seniority levels separate. Say what you merged.
6. Classify (editable defaults): New = in the Recent top 60 with 20+ postings and not in the Previous top 150; Rising = 30+ Recent postings and a change at least 50 points above the industry's change; Fading = 30+ Previous postings and a change at least 30 points below the industry's change.
7. For up to 4 New or Rising titles (largest first), pull the top hiring companies in the Recent window. If one employer holds over half of the top 10 employers' combined postings in that view, label it "one employer", not a market trend.
8. Flag renames: a New title whose close synonym faded at the same time (e.g. "helpdesk analyst" giving way to "service desk analyst") is a relabel, not new work.

OUTPUT
- Bottom line: 2 sentences: the clearest new or rising role family and what it means for our job catalogue.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "New and rising titles": Title | Recent postings | Previous postings | Change | Note (one employer, rename or market). Up to 10 rows, New first.
- "Fading titles": up to 6, one line each with both counts and the change.
- "For our catalogue": 3 bullets (add, watch, merge or retire), labelled as your judgement.
- Gaps: titles are Draup's normalised posting titles, not roles in your architecture; check your catalogue and recent hiring-manager requests.
- Detail: both top-60 lists with counts, plus merges.

RULES
- Read every change against the industry's change in step 3.
- "New" means new to this industry's top list in this location, not new to the market.
- Companies whose main industry is this one can run other businesses (e.g. an insurer that also runs repair or care services). If those titles crowd the list, say so and offer to rerun with a function filter.
- A title missing from one window's top 150 is "below top 150", never zero. List titles with 100+ Previous postings now below the Recent top 150 as "dropped out", apart from Fading. If nothing is New, say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Industry] in [Location] (optionally one [Function]), compare job titles in postings, last 12 months vs the previous 12: new, rising and fading titles against the industry's own trend, flagging one-employer spikes and renames.
```

### Follow-ups

- Run "Define a role from market data" for the top new title so we can add it to our catalogue.
- Rerun this for the [Second function] function only.
- Which skills do postings for [New title] ask for most? Show the top 15 with share of postings.
- Turn the catalogue bullets into a one-page note for our job-architecture council. Check your Draup licence before publishing Draup data externally.

### Tips

- A function filter (IT, Finance, HR) usually gives a much cleaner list than the whole industry, which mixes frontline and corporate roles.
- One-employer spikes are worth knowing about, since they show where a rival is building, but they are not yet a market role for your catalogue.
- Country-level runs tend to be steadier than city runs for title trends; use a city only when it has thousands of postings for the industry.

## Compare our role with rivals' postings

- **id:** `skills-rival-role-compare`
- **What you get:** A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.
- **Use it when:** Before you rewrite a role profile or job ad, when offers keep going to a rival, or when a hiring manager insists on a skill nobody else asks for. Use "Map a company's roles and skills" for one company's whole job architecture, "Audit our job description against the market" to redline a full job description without named rivals, and "Draft a job description from postings" to write the new ad.
- **Best for:** Talent Acquisition Leader, HR Business Partner, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Brand Manager); Our spec (e.g. brand strategy, consumer insight, P&L ownership, media planning, agency management); Rivals (e.g. contosobeauty.com, vanarsdelhome.com, adatumgoods.com); Location (optional) (e.g. global); Context (optional) (e.g. "our offers keep losing to consumer-goods majors")

### Detailed prompt

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Brand Manager]
- Our spec: [paste your skills list or job ad, e.g. brand strategy, consumer insight, P&L ownership, media planning, agency management]
- Rivals: [2–3 company websites, e.g. contosobeauty.com, vanarsdelhome.com, adatumgoods.com — skip if you ran the start-here prompt and saved talent competitors]
- Location (optional): [country or city; default: global]
- Context (optional): [e.g. "our offers keep losing to consumer-goods majors"]

STEPS
1. Resolve the role, the location and each rival (by website; check the name returned is the company I meant, retry once by name if not, and merge its recruiting entities). Say which names were used.
2. Pull postings for the role at all rivals in one view: postings per rival, last 12 months. A rival with fewer than 20 postings is "thin": keep it, but don't describe its focus (editable default). If every rival is thin, widen to the country, then global, and say so; if still thin, say rivals may use another Draup role.
3. For each rival, pull the top 20 skills in its postings for the role, with counts. Then pull the market's top 20 (job boards left out) and the market's total postings for the role (the total across all industries).
4. Map each item in our spec to the closest Draup skill name; mark items with no close match "no Draup equivalent".
5. Work out shares: postings naming the skill ÷ that rival's (or the market's) postings for the role.
6. Sort skills, first match wins (editable defaults): Keep = in our spec and in 20%+ of postings at 2+ rivals or the market; Add = not in ours and in 20%+ at 2+ rivals or the market; Distinctive = 20%+ at one rival only; Rethink = in ours and under 5% or below every top 20; Check = other spec items. A market skill that replaces one of ours is an alternative, not an Add.

OUTPUT
- Bottom line: 2 sentences: how our spec differs from the market and the risk (screening out good candidates, or missing a skill rivals want).
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skill comparison": Skill (our wording) | In our spec? | Rivals' share (lowest–highest) | Market share | Verdict. Up to 10 rows: Add first, then Rethink, then Keep.
- "Add": up to 5 skills, one line each on why.
- "Rethink": spec items rarely seen in postings, each with a suggested rewording or move to "nice to have".
- "Distinctive by rival": one line per rival on what only they emphasise.
- Gaps: postings show what employers ask for, not what top performers have; check against your interview and performance data.
- Detail: each rival's postings and top-20 skills, the market top 20, and how each spec item was mapped.

RULES
- Compare shares, never raw counts. If a share comes out above 100%, show the count only.
- A rival's own products in its postings are Distinctive, never Add.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare our [Role] spec ([Our spec]) with the skills in [Rivals]' postings and the whole market, last 12 months: each skill's share of postings, and what to add, rethink or keep.
```

### Follow-ups

- Rewrite our spec with the Add items in and the Rethink items moved to nice-to-have.
- Run "Draft a job description from postings" using the updated spec. Check your Draup licence before publishing Draup data externally.
- Which other companies post most for this role with the Add skills? Show the top 10, in-house employers first.
- Repeat the comparison for [Location] only.

### Tips

- Paste the actual job ad, not the idealised profile: the gaps are usually in the wording candidates see.
- Choose rivals you lose candidates to, not only business competitors; they are often different companies.
- A Rethink item isn't automatically wrong: it can be a real differentiator, but it then belongs in the pitch, not the must-haves.

## Benchmark peers' hiring for a skill set

- **id:** `skills-peer-skill-benchmark`
- **What you get:** For 2–3 peer companies, the share of their job postings asking for a skill set you choose (e.g. data and AI skills), this year against last, so you can see who is building that capability fastest and how far ahead or behind your own build is.
- **Use it when:** You are making the case for a capability programme (data, AI, cloud, cyber) and need a peer benchmark, or a leader asks "are our peers hiring for this more than we are?". Use "Compare our role with rivals' postings" to compare one role's skills across companies, and "AI skills in non-tech job postings" to see AI terms across departments rather than companies.
- **Best for:** L&D & Skills, CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Companies (e.g. fabrikambank.com, wingtipbank.com, humongousbank.com); Skill set (e.g. SQL, Python, Machine Learning, Artificial Intelligence, Data Engineering); Location (e.g. United Kingdom); Context (optional) (e.g. "Woodgrove Bank's board wants to know if our data-skills build is keeping pace")

### Detailed prompt

```text
Act as my capability-benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [2–3 peers by website, e.g. fabrikambank.com, wingtipbank.com, humongousbank.com; add your own company if Draup tracks it]
- Skill set: [3–5 skills, e.g. SQL, Python, Machine Learning, Artificial Intelligence, Data Engineering]
- Location: [country or city, e.g. United Kingdom; default: global]
- Context (optional): [e.g. "Woodgrove Bank's board wants to know if our data-skills build is keeping pace"]

STEPS
1. Find each company by website. If the result is a subsidiary, a brand or a suggested near match, try the company name once and show what matched. A group can post under several entities (e.g. a group and its main domestic bank): include the main posting entities of the same group and say which. Resolve each skill to Draup's skill name and the location to Draup's name; say which names were used.
2. Set two explicit windows: Recent = the last 12 complete months; Previous = the 12 months before. Print both.
3. For each window, pull postings per company in one comparison (all postings), then again filtered to postings naming any skill in the set. A posting counts once however many of the skills it names.
4. Merge each group's entities, then work out Skill-set share = skill-set postings ÷ all postings, per company and window. Change = Recent share minus Previous share, in percentage points.
5. Rank companies by Recent share. Give the peer median share and, if our company is included, our gap to the median and to the leader.

OUTPUT
- Bottom line: 2 sentences: who is building this capability fastest and what that means for our programme.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skill-set demand by company": Company | Skill-set postings, recent | Share, recent | Share, previous | Change (points). Highest recent share first.
- "Volume context": each company's total postings in both windows and the % change, one line each.
- Gaps: a posting share shows hiring intent, not how many skilled people a company already has; a company that hired heavily last year can show a lower share now; check your own capability inventory and internal job postings.
- Detail: which entities were merged per company, and the raw counts behind every share.

RULES
- Compare shares, not raw counts: companies differ in size and total hiring.
- Under 300 total postings for a company in a window, call its share "directional" (editable default).
- Drop entities that share a name but are a different business (e.g. a venue or charity named after a sponsor).
- If one skill clearly drives most of a company's skill-set postings, say so: a broad skill such as SQL can mask a weak position in the rest of the set.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company postings carry no pay, and company headcount is not used here: shares come from postings only.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Companies] in [Location], show the share of each company's job postings asking for any of [Skill set], last 12 months vs the previous 12, with the change in points and who leads.
```

### Follow-ups

- For the leader, show the top 10 skills in its skill-set postings so we can see what drives its share.
- Rerun with only [Narrower skill set, e.g. Machine Learning, Artificial Intelligence] to separate AI from general data skills.
- Run "Compare our role with rivals' postings" for [Role] with the same companies.
- Turn this into a one-slide benchmark for our capability steering group. Check your Draup licence before publishing Draup data externally.

### Tips

- Keep the skill set tight (3–5 skills); a long list containing one very broad skill tends to flatten the differences between companies.
- Check the merged entities before reading the table: a group posting under two names can look half its real size if one entity is missed.
- Run the same set every six months: the change column is often more telling than the level.

## Reskilling path between two roles

- **id:** `skills-reskilling-path`
- **What you get:** The skill gap from a current role to a target role, built from job postings: the shared foundation, the skills to learn in waves, possible stepping-stone roles, and pay and talent-pool context for build vs buy.
- **Use it when:** You are planning an internal mobility or redeployment programme (e.g. moving network engineers into cloud roles) or testing whether reskilling beats hiring. Use "Which of our roles reskill best" when several current roles could feed one target, "Career ladder for a job family" for moves up within one family, "Which roles need this skill" when you start from a skill rather than a role, and "Behavioural skills for a role move" for the non-technical side of the same move.
- **Best for:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** From role (e.g. Network Engineer); To role (e.g. Cloud Engineer); Location (e.g. India); People in scope (optional) (e.g. 60 network engineers in Pune and Chennai); Context (optional) (e.g. "data-centre work moves to the cloud over two years")

### Detailed prompt

```text
Act as my internal-mobility and reskilling advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- From role: [current role, e.g. Network Engineer]
- To role: [target role, e.g. Cloud Engineer]
- Location: [country or city, e.g. India]
- People in scope (optional): [e.g. 60 network engineers in Pune and Chennai]
- Context (optional): [e.g. "data-centre work moves to the cloud over two years"]

STEPS
1. Resolve both roles and the location to Draup's exact names; say which were used.
2. Pull Draup's role record for both roles: family, description, automation label and peer roles. Any peer of either role whose work sits between the two is a possible stepping stone; across families, check the target's peers first.
3. Pull the top 25 skills in job postings for each role in the location (last 12 months, job boards left out) and both roles' total postings (the total across all industries).
4. Classify each target-role skill: Shared (also in the current role's top 25); Adjacent (a close relative of a current skill, with a one-line reason); Gap (neither). Rank by share of target-role postings.
5. Sequence the learning (editable defaults): wave 1 = Adjacent skills plus Gap skills in 50%+ of target postings; wave 2 = other Gap skills in 30%+; wave 3 = the rest.
6. Pull median base pay for both roles in the location (one comparison) and both talent pools' size and projected supply growth per year.

OUTPUT
- Bottom line: 2 sentences: how big the jump is and whether building looks better than buying.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skill bridge": Skill | Status | Share of target postings | Wave. Top 10 by share; the rest under Detail.
- "Coverage": % of the target's top 25 that is Shared, Adjacent and Gap, with a verdict: light (over 70% Shared + Adjacent), moderate (40–70%) or major (under 40%). (Editable rules of thumb, not Draup measures.)
- "Stepping stones": up to 3 peer roles, one line each.
- "Build vs buy": Role | Median annual base pay (local, USD) | 10th–90th percentile | Talent pool (95% range) | Growth/yr (projected).
- Gaps: posting skills show what employers ask for, not proficiency or learning time; Draup has no role-to-role move data here; check internal skills assessments; if the step-up is flagged, run "Keep the people we reskill" before the cohort finishes.
- Detail: both roles' full skill lists.

RULES
- If the target pays the same or less, say so: the case rests on demand and pool size; if it pays 15%+ more (editable default), flag the step-up and the retention risk it creates once people finish. If either median is Low confidence or rests on under 30 salaries, call the step-up indicative; it never decides build vs buy.
- Adjacent is your judgement: label it so.
- Under 100 postings for either role in the location, use the country and say so (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that both roles and the place came back in each answer; a missing row means Draup didn't recognise the name or has no data there, not zero: retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Reskilling path from [From role] to [To role] in [Location]: shared skills, gap skills ranked by share of target-role postings, stepping-stone roles, base pay for both roles, and both talent pools' size and growth.
```

### Follow-ups

- Turn waves 1 and 2 into a 12-week learning plan with milestones.
- Run "Rank our people for a reskilling cohort" for [To role] in [Location] with these anonymised skill lists: [paste list].
- Repeat this for the stepping-stone role as the target.
- Which companies hire the most [To role] in [Location]? Show in-house employers first.
- Run "Build, buy or borrow a capability" for [To role] in [Location] to add hiring difficulty to the build-vs-buy case.

### Tips

- Pick the city where the people actually sit if it has enough postings; skill mixes can differ between hubs.
- Stepping-stone roles often make the move feel smaller to employees and managers: a good way to frame the programme.
- When pay is similar, retention after reskilling usually depends on the work and career path, so pair the programme with a clear next role.

## Which of our roles reskill best

- **id:** `skills-best-feeder-roles`
- **What you get:** A ranking of 2–4 of your current roles by how much of a target role's posted skill set they already cover, so you know which teams to recruit into a reskilling programme first and what the best feeder still has to learn.
- **Use it when:** You have one role to fill from inside (e.g. business analysts or data analysts) and several teams that could supply people. Use "Reskilling path between two roles" once you have picked the feeder and need the full skill bridge, pay and pool sizes, "Rank our people for a reskilling cohort" to pick individuals once the team is chosen, and "Destination roles for an exposed role" when you start from one role that is going away and need somewhere to move its people.
- **Best for:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Target role (e.g. Business Analyst); Current roles (e.g. Claims Assessor, Business Operations Analyst, Reconciliation Specialist); Location (e.g. United Kingdom); People per current role (optional) (e.g. Claims Assessor 80, Business Operations Analyst 25, Reconciliation Specialist 40); Context (optional) (e.g. "staffing Northwind Health's new process team from operations")

### Detailed prompt

```text
Act as my internal-mobility analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [the role you want to fill from inside, e.g. Business Analyst]
- Current roles: [2–4 roles per pass, e.g. Claims Assessor, Business Operations Analyst, Reconciliation Specialist]
- Location: [country or city, e.g. United Kingdom]
- People per current role (optional): [e.g. Claims Assessor 80, Business Operations Analyst 25, Reconciliation Specialist 40]
- Context (optional): [e.g. "staffing Northwind Health's new process team from operations"]

STEPS
1. Resolve every role and the location to Draup's exact names; say which were used. Flag any of our roles mapped to a broader Draup role whose top posted skills describe other work, and treat its row as a proxy.
2. Pull the top 25 skills in job postings for the target role in the location (last 12 months, job boards left out) and its total postings (the total across all industries). A skill's share = its postings ÷ that total.
3. Pull the top 25 skills in postings for each current role, with the same location and filters. Drop items that aren't skills for the role.
4. For each current role, mark every target skill: Shared (also in that role's top 25), Adjacent (a close relative of one of its skills, with a one-line reason) or Gap.
5. Score each current role: Coverage = the number of Shared plus Adjacent skills out of the target's 25; Weighted coverage = (postings behind Shared skills + half the postings behind Adjacent skills) ÷ postings behind all 25 target skills. Rank by Weighted coverage; within 5 points is a tie (editable default).
6. For the top-ranked role, list the 5 Gap skills with the highest target share: these form the core of the programme.
7. If I gave headcount, total the people in the top two roles.

OUTPUT
- Bottom line: 2 sentences: which current role is the best feeder and how its gap compares with the others.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Feeder ranking": Current role | Shared | Adjacent | Weighted coverage | Verdict. One row per role, best first. Verdict (editable rules of thumb, not Draup measures): strong feeder (Weighted coverage 25% or more), possible (12–24%), long jump (under 12%).
- "What the best feeder must learn": Skill | Share of target postings | Status. The top 5 Gap skills, plus up to 3 Adjacent skills that need a refresher.
- "Headcount view" (only if I gave headcount): one line.
- Gaps: posted skills show what employers ask for, not your people's proficiency; Draup has no data on moves between roles; check internal skills assessments.
- Detail: each role's top 25 skills, marked.

RULES
- If a current role's most-named skill appears in fewer than 30 postings, mark it "thin evidence", retry it once at country level and say so (editable default).
- Adjacent is your judgement: label it so, and link each target skill to at most one current skill.
- Only identical Draup skill names count as Shared; near-synonyms (e.g. "Data Analysis" and "Data Analytics") are Adjacent.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank [Current roles] as feeders for [Target role] in [Location]: how much of the target's top 25 posted skills each already shares or is close to, weighted by demand, and the gap skills for the best feeder.
```

### Follow-ups

- Run "Reskilling path between two roles" from the top feeder to [Target role] in [Location].
- Add [Fourth current role] and [Fifth current role] to the ranking with the same target.
- Turn the best feeder's gap skills into a 10-week learning outline with the share of postings behind each module.
- Run "Rank our people for a reskilling cohort" for [Target role] in [Location] with these anonymised skill lists from the top feeder: [paste list].

### Tips

- Use the Draup role closest to what your people actually do, not their grade title; check the resolved names before reading the ranking.
- A feeder with lower coverage but many more people can still be the better first cohort: weigh the ranking against headcount and appetite.
- Roles in the same family often share generic tools (office software, ticketing systems); the gap skills usually matter more than the shared list.

## Draft a job description from postings

- **id:** `skills-jd-draft`
- **What you get:** An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for.
- **Use it when:** You need a fresh job description: a new role, a new location, or an old ad not worth saving. Use "Audit our job description against the market" to redline an existing one instead. Use "Compare our role with rivals' postings" first to benchmark against named companies, "Define a role from market data" when you need a role profile rather than an ad, and "Write a graduate job advert" for entry-level roles.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Human Resources Business Partner); Location (e.g. Singapore); Company and team (e.g. Northwind Health, HRBP for the Asia operations team); Must-haves (optional) (e.g. Mandarin; experience with unionised workforces); Tone (optional) (e.g. warm, plain English)

### Detailed prompt

```text
Act as my recruiting content partner. Use Draup for Talent for every fact about the market, and write the job description in your own words.

INPUTS (edit these)
- Role: [e.g. Human Resources Business Partner]
- Location: [e.g. Singapore]
- Company and team: [e.g. Northwind Health, HRBP for the Asia operations team — company part can be skipped if you ran the start-here prompt]
- Must-haves (optional): [e.g. Mandarin; experience with unionised workforces]
- Tone (optional): [e.g. warm, plain English; default: clear and inclusive]

STEPS
1. Resolve the role and location to Draup's exact names. If the role appears only as a suggested match, confirm it returns a Draup description before using it. Say which names were used.
2. Pull Draup's role description and responsibilities.
3. Pull postings for the role in the location (last 12 months, job boards left out): top 15 skills, top 8 soft skills, top 8 job titles, total postings (the total across all industries), and the distribution of minimum experience asked, with its median.
4. Read the 2–3 most recent full postings for the role in the location, for structure and common sections only. Prefer in-house employers; skip recruitment-agency ads if others exist. Never copy sentences, names or contact details from them.
5. Write the job description: title (the most common market title unless I gave one); a 2–3 sentence summary; 6–8 responsibilities; Must have (the top 3–5 skills in 20%+ of postings, leaving out the skill that repeats the role's name, plus my must-haves); Nice to have (the next skills, down to 10%); experience as a range around the market median (median minus 2 to median plus 2 years), never a hard floor; and a short "About the team" placeholder. Thresholds are editable defaults.
6. Run an inclusion check: remove gender-coded and age-coded words, unnecessary degree requirements and jargon; keep Must have to 8 items or fewer.

OUTPUT
- Bottom line: 2 sentences: how this draft compares with the market and the one choice the hiring manager must make (e.g. how much experience to require).
- Recommended next step: one action (who does what, by when) and the data point behind it.
- The job description draft, ready to edit (about 350 words).
- "Why each requirement is there": Requirement | Share of postings (last 12 months) | Must or Nice. Up to 10 rows.
- "Market notes": the most common title, the median minimum experience asked (and how many postings state one), and total postings in the window.
- Gaps: postings carry no pay, so benchmark pay before advertising; Draup doesn't show which requirements predict success.
- Detail: full skill, soft-skill and title lists with counts.

RULES
- Share of postings = postings naming the skill ÷ total postings for the role in the location and window. Under 50 postings, use the country and say so (editable default).
- Never put Draup figures, other companies' names or market statistics in the job description text.
- Check your Draup licence before publishing Draup data externally.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Soft-skill lists are raw extractions: drop items that aren't real soft skills (e.g. language wording). Don't report education requirements from postings.
- Keep to about 700 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Draft a [Role] job description for [Company and team] in [Location], grounded in Draup job postings from the last 12 months: skills by share of postings, typical experience asked, common titles, and recent example postings for structure.
```

### Follow-ups

- Shorten the job description to 150 words for a social post. Check your Draup licence before publishing Draup data externally.
- Write 6 structured interview questions that test the Must-have skills.
- What base pay range should we advertise for this role in [Location]? Base pay only: not bonus, equity or total compensation.
- Rewrite the draft for [Second location] using that market's postings. Check your Draup licence before publishing Draup data externally.

### Tips

- Give the real team context in Company and team; it is what makes the draft read like your job, not the market average.
- If the hiring manager wants more experience than the market median, ask what the extra years buy: it is often the single biggest cause of thin shortlists.
- Keep Must have short; long must-have lists often discourage qualified applicants who don't tick every box.

## Audit our job description against the market

- **id:** `skills-jd-audit`
- **What you get:** A redline of an existing job description against what employers in your market post for the role: the title, the experience asked, how common each requirement is, the in-demand skills it leaves out, and wording to fix.
- **Use it when:** You have an existing job description (yours, a hiring manager's or a client's) and want to know what to keep, cut or add before reposting it. Use "Draft a job description from postings" to write one from scratch, "Compare our role with rivals' postings" to benchmark against named companies, and "Are my must-have skills too narrow?" when the only question is whether the must-haves shrink the talent pool.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Role (e.g. UI/UX Designer); Location (e.g. London); Our job description (e.g. the full text, pasted); Context (optional) (e.g. the hiring manager says the shortlist is thin)

### Detailed prompt

```text
Act as my job-description reviewer. Use Draup for Talent for every market fact.

INPUTS (edit these)
- Role: [the Draup role closest to the job, e.g. UI/UX Designer]
- Location: [city or country, e.g. London]
- Our job description: [paste the full text]
- Context (optional): [e.g. "the hiring manager says the shortlist is thin"]

STEPS
1. Resolve the role and location.
2. List from our job description: the title, years of experience asked, and every requirement as written, keeping its required/preferred split.
3. Pull postings for the role in the location (last 12 months, job boards left out): the top 25 skills, the top 10 job titles, the minimum experience asked (distribution, median, and how many postings state one) and total postings (the total across all industries). Under 50 postings, use the country and say so.
4. Map each requirement to the closest Draup skill. Mark items with no close match "no Draup equivalent" and requirements that repeat the role's name "role name". Share = postings naming the skill ÷ total postings.
5. Verdict per requirement, first match wins (editable defaults): Role name; No Draup equivalent (keep only if the hiring manager can say why); Keep = 20%+ of postings; Make preferred = a required item at 5–19.9%; Question = a required item under 5% or below the market top 25 (show "under X%", X = the 25th skill's share); Fine as preferred = the rest.
6. List up to 5 market skills in 20%+ of postings that we never mention. An alternative to a tool we already name is not a gap.
7. Title: is our title among the market's top 10? If not, suggest the closest common title, keeping our seniority word.
8. Experience: compare the years we ask with the market median. Above = more than 2 years over; In line = within 2 years; Below = more than 2 years under (editable defaults).
9. Wording: flag gender- or age-coded words, "native speaker", degree requirements the work doesn't need, internal jargon, and a required list longer than 8 items. Quote only our own text.

OUTPUT
- Bottom line: 2 sentences: how far our job description sits from the market and the one change that matters most.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Redline": Our requirement (as written) | Draup skill | Share of postings (last 12 months) | Verdict. Up to 12 rows, Question first, then Make preferred.
- "Add or rethink": the missing skills with their shares; the title suggestion; the experience verdict with the market median and how many postings it rests on.
- "Wording fixes": up to 6, our phrase → suggested replacement.
- Gaps: postings show what employers ask for, not what predicts success, and carry no pay; check your applicant and interview data.
- Detail: market top 25 skills with shares, top 10 titles, experience distribution.

RULES
- Return a redline, not a rewrite, unless I ask. Never put Draup figures or other companies' names into job description text.
- Question does not mean cut: ask the hiring manager what the item buys first.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Audit our [Role] job description for [Location] against Draup job postings from the last 12 months: title, experience asked, each requirement's share of postings, missing in-demand skills and wording fixes, as a redline.
```

### Follow-ups

- Apply the redline and give me the clean job description. Check your Draup licence before publishing Draup data externally.
- Which of the Question items shrink the talent pool most in [Location]?
- What base pay range should we advertise for this role in [Location]? Base pay only: not bonus, equity or total compensation.
- Run the same audit for [Second location] and show what changes.
- Write a one-paragraph note to the hiring manager explaining the three biggest changes.

### Tips

- Paste the job description exactly as posted, including the requirements list; summaries hide the items that most often put candidates off.
- A required item that few postings mention is often a team-specific preference: moving it to preferred usually widens the shortlist without lowering the bar.
- If the market's common title differs from yours, consider using it in the advert title and keeping your internal title in the body.

## Which certifications to fund

- **id:** `skills-certifications-to-fund`
- **What you get:** A shortlist of certifications to fund for a team, ranked by how often employers ask for them in postings and how rare they are among people already in the role, so budget goes where hiring is hardest.
- **Use it when:** You are setting an annual learning or certification budget, designing a certification incentive, or deciding whether to sponsor a certification or hire for it. Use "Most requested certifications for a role" when you only need the demand ranking, "Rising and fading skills for a role" for skills rather than credentials, "Reskilling path between two roles" when people are changing roles, and "Learning priorities for a job family" for a whole learning plan.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Team roles (e.g. Project Manager, Scrum Master); Location (e.g. United Arab Emirates); Budget or headcount (optional) (e.g. 40 people, about USD 60,000); Context (optional) (e.g. "we're moving our project office to agile delivery")

### Detailed prompt

```text
Act as my learning-investment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Team roles: [up to 2 roles per pass (the lists are long), e.g. Project Manager, Scrum Master]
- Location: [country or city, e.g. United Arab Emirates]
- Budget or headcount (optional): [e.g. 40 people, about USD 60,000]
- Context (optional): [e.g. "we're moving our project office to agile delivery"]

STEPS
1. Resolve each role and the location to Draup's exact names; say which were used.
2. For each role (one at a time), pull the certifications named in job postings (last 12 months). Merge spelling variants into one certification (e.g. "PMP", "PMP certification" and the long form), drop junk and non-certifications (generic words, methods, degrees, tools, company programmes, other professions' designations, and credentials tied to another country's rules, such as US defence baseline certifications in a non-US market; list these as dropped), treat several certifications with near-identical counts as one employer's postings (flag, don't rank), show vague vendor mentions and bare tool names (e.g. "AWS certification", "Terraform") as one unranked row, and rank the top 10 by merged mentions (one posting can name several variants).
3. For each role, pull the certifications in the profiles of people currently holding the title in the location. Merge variants the same way, keep only exam-based credentials from vendors and professional bodies (drop course or specialisation certificates, bootcamps, badges, memberships and degrees), and rank the top 15.
4. For each certification in a role's postings top 10, find its profile rank (or "not in top 15"). Merge both lists the same way; mentions within 10% share a rank.
5. Classify each role's postings top 10, first match wins (editable defaults): Too rare to judge = under 20 merged mentions; Hire for = profile rank no more than 2 places below its postings rank (widely held); Fund first = not in the profile top 15, or ranked at least 8 places lower there (in demand, rarely held: worth building); Fund selectively = the rest. Give the verdict per role and say where roles differ.
6. If I gave a budget, show the amount per person and ask for certification prices (Draup has none).

OUTPUT
- Bottom line: 2 sentences: the 2–3 certifications to fund first and why.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Certification shortlist": Certification | Role(s) | Postings rank (merged mentions, last 12 months) | Profile rank | Verdict. Up to 10 rows, Fund first at the top.
- "Market standard": certifications high in both lists, one line per role.
- Gaps: profile certifications are self-declared and undated; Draup has no pass rates or course prices; check your own completion data.
- Detail: each role's merged postings top 10 and profile top 15, with what was merged or dropped.

RULES
- Never divide a posting count by a profile count: compare ranks only.
- Call profile lists "current profiles" (no time window).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Certification lists are raw text: merge spelling variants and drop junk before ranking.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Team roles] in [Location], rank certifications by demand in job postings (last 12 months) against how common they are in current professionals' profiles; flag in-demand, rarely held ones as the best to fund.
```

### Follow-ups

- For the Fund-first certifications, which companies in [Location] ask for them most? In-house employers first.
- Run the same check for [Second location] and show where the shortlist differs.
- Draft a one-paragraph business case for the certification budget using these ranks. Check your Draup licence before publishing Draup data externally.
- Which skills usually appear alongside the top Fund-first certification in postings?

### Tips

- Fund first is where a certification is hard to buy in the market; Hire for is usually cheaper to recruit than to build.
- Run one location at a time: certification norms often differ by country (chartered and regional bodies especially).
- Check the merged list before you act: a near-duplicate left unmerged can push the real leader down the ranking.

## Automation exposure for a role mix

- **id:** `skills-automation-labels`
- **What you get:** Your role mix grouped by Draup's automation label, with each role's two-year posting trend in your market, so you can see which exposed roles are already losing demand and where to start reskilling.
- **Use it when:** You are preparing an AI and automation workforce briefing, prioritising reskilling budgets, or sanity-checking an outside automation estimate. Use "Destination roles for an exposed role" to find where a flagged role's people could move, "Reskilling path between two roles" once you know the destination, and "AI skills in non-tech job postings" to see AI showing up inside roles rather than replacing them.
- **Best for:** L&D & Skills, Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Customer Service Agent, Accountant, Data Entry Operator, Financial Analyst); Location (e.g. Philippines); Headcount per role (optional) (e.g. Customer Service Agent 420, Accountant 85, Data Entry Operator 60); Context (optional) (e.g. "the board wants an automation view of our Manila shared-services centre")

### Detailed prompt

```text
Act as my future-of-work analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 roles per pass, e.g. Customer Service Agent, Accountant, Data Entry Operator, Financial Analyst]
- Location: [country or city, e.g. Philippines]
- Headcount per role (optional): [e.g. Customer Service Agent 420, Accountant 85, Data Entry Operator 60]
- Context (optional): [e.g. "the board wants an automation view of our Manila shared-services centre"]

STEPS
1. Resolve every role and the location to Draup's exact names; say which were used, list any role that didn't resolve, and flag any role mapped to a broader Draup role whose description doesn't match the work (e.g. mortgage vs insurance underwriting).
2. For each role, pull Draup's role record: automation label, family and responsibilities. Treat spelling variants of a label (e.g. different capitalisation) as the same label. A role with no label is "No label in Draup".
3. Order the labels from least to most exposed: Digital Natives, Digitally Influenced, Digitally Disrupted, Highly Automated. Group the roles by label.
4. For each role, pull monthly job postings in the location for the last 24 complete months and re-sort them by month. Compute Recent (last 12 months) and Previous (the 12 before) totals and the % change. Pull the same two totals once for all postings in the location; "vs market" = the role's % change minus the market's. If one month holds over a third of a role's Recent postings, call it a hiring burst, not a trend.
5. Flag (editable defaults): Act now = Digitally Disrupted or Highly Automated AND down 15+ points vs market; Watch = any other exposed role, or a less exposed role down 15+ points vs market; Stable = the rest.
6. For each Act-now role, pick the 2 responsibilities from its list most likely to change and say why in one line. Label this as your judgement, not Draup's.
7. If I gave headcount, total it by label.

OUTPUT
- Bottom line: 2 sentences: how much of the mix sits in the two most exposed labels and whether market demand is confirming it.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Role mix by label": Role | Automation label | Postings, last 12 months | Change vs previous 12 (vs market) | Flag. One row per role, most exposed first.
- "Headcount by label" (only if I gave headcount): Label | Roles | Headcount | Share of headcount.
- "Act-now notes": the 2 responsibilities likely to change for each flagged role.
- Gaps: the label is Draup's role-level view, not a task-level study or a job-loss forecast; check internal workload data and process-automation plans.
- Detail: monthly postings per role, in date order.

RULES
- Show the label only: never show, rank or average a numeric automation score.
- Never present a label as a prediction of job losses or a timeline.
- If a role has under 100 postings in either window, mark its trend "low volume" and don't flag on it (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Group [Roles] by Draup's automation label (labels only, no scores) and add each role's postings in [Location], last 12 months vs the previous 12 and vs the whole market; flag exposed roles falling faster than the market.
```

### Follow-ups

- Run "Destination roles for an exposed role" for [Act-now role] in [Location].
- Run "Reskilling path between two roles" from [Act-now role] to [Target role].
- Turn this into a one-page board note with the table and three recommendations. Check your Draup licence before publishing Draup data externally.
- Show which AI and automation terms appear in postings for [Act-now role] this year vs last.

### Tips

- Use your own role names in Roles, but expect Draup to map them to its market roles; check the resolved names before reading the table.
- A falling posting trend in an exposed role is a stronger signal than the label alone; a label with rising demand often means the work is changing, not disappearing.
- Keep the responsibilities step as a conversation starter with managers, not a decision.

## Destination roles for an exposed role

- **id:** `skills-exposed-role-destinations`
- **What you get:** For one role Draup labels as highly exposed to automation, up to 3 less exposed destination roles ranked by how much of their posted skill set your people already share, with the bridge skills for the top two.
- **Use it when:** A role is shrinking or flagged as exposed (e.g. tellers, data entry, claims processing) and you need realistic places to move its people. Use "Automation exposure for a role mix" first to find which roles are exposed, "Which of our roles reskill best" when you start from one target role and several sources, and "Reskilling path between two roles" for the full plan once a destination is chosen.
- **Best for:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Exposed role (e.g. Bank Teller); Location (e.g. India); Candidate destinations (optional) (e.g. Banking Relationship Manager, Retail Banking Specialist); People in scope (optional) (e.g. 300 tellers across 40 branches); Context (optional) (e.g. "branch transactions are moving to self-service")

### Detailed prompt

```text
Act as my redeployment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Exposed role: [e.g. Bank Teller]
- Location: [country or city, e.g. India]
- Candidate destinations (optional): [up to 3 roles you are already considering, e.g. Banking Relationship Manager, Retail Banking Specialist]
- People in scope (optional): [e.g. 300 tellers across 40 branches]
- Context (optional): [e.g. "branch transactions are moving to self-service"]

STEPS
1. Resolve the role, any candidates and the location to Draup's exact names; say which were used.
2. Pull the exposed role's record: automation label, family, responsibilities and peer roles. If its label is not Digitally Disrupted or Highly Automated, say so and ask whether to continue.
3. Build up to 3 candidates: my listed roles first, then peer roles whose work builds on the exposed role's responsibilities. If fewer than 2 candidates keep a less exposed label after step 4, propose up to 2 roles from neighbouring families that use the same core tasks, mark them "suggested beyond Draup's peer list" and confirm each exists in Draup.
4. Pull each candidate's record for its automation label and family. Order labels from least to most exposed: Digital Natives, Digitally Influenced, Digitally Disrupted, Highly Automated. Keep candidates with a less exposed label than the exposed role; list the rest as "also exposed".
5. Pull the top 20 skills in job postings for the exposed role and each kept candidate in the location (last 12 months, job boards left out). Drop items that aren't skills for the role. If the exposed role's top skill has under 30 postings, use the country or global for it and say so.
6. For each kept candidate, mark its 20 skills Shared (also in the exposed role's top 20), Adjacent (a close relative, with a one-line reason) or Gap. Overlap = (Shared + half the Adjacent) ÷ 20.
7. Rank candidates by Overlap. For the top 2, list the 3 Gap skills ranked highest in their postings.

OUTPUT
- Bottom line: 2 sentences: the most realistic destination and how big the move is.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Destinations": Candidate | Automation label | Shared | Adjacent | Overlap. Best first; mark "thin evidence" where it applies.
- "Bridge skills": the 3 Gap skills for each of the top 2 destinations, with their postings.
- "Also exposed": one line naming candidates dropped for their label.
- Gaps: Draup has no data on moves between roles; demand for each destination isn't checked here (run "Is demand rising or falling?"); check internal vacancies and managers' views.
- Detail: each role's top 20 skills with marks.

RULES
- Show the automation label as a label only, never a number, and never present it as a prediction of job losses or a timeline.
- Adjacent is your judgement: label it so, and link each candidate skill to at most one current skill.
- If a role's most-named skill appears in fewer than 30 postings, mark it "thin evidence" and don't rank it above a candidate with real evidence (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Exposed role] in [Location], find up to 3 destination roles with a less exposed automation label (from Draup's peer roles or my list), ranked by overlap with their top posted skills, plus bridge skills for the best two.
```

### Follow-ups

- Run "Reskilling path between two roles" from [Exposed role] to the top destination in [Location].
- Add [Another candidate role] to the comparison.
- Which companies in [Location] post most for the top destination? In-house employers first.
- Draft a one-page note for employees in [Exposed role] explaining the destination options. Check your Draup licence before publishing Draup data externally.

### Tips

- List the roles you can actually open internally as candidates; the best market match is only useful if you have vacancies in it.
- Customer-facing exposed roles often move best into advisory or relationship roles in the same family, where product and compliance knowledge carries over.
- Share the bridge skills with employees early: a named destination usually makes reskilling feel less like a threat.

## AI skills in non-tech job postings

- **id:** `skills-ai-in-non-tech`
- **What you get:** How fast AI is appearing in job postings outside tech: the share of postings mentioning AI terms by business function, this year vs last, plus the titles and skills behind it in the function you choose.
- **Use it when:** You are building an AI-literacy programme, updating competency frameworks for non-technical roles, or briefing leaders on how AI expectations are reaching their teams. Use "AI skills to add to each role" for AI skills in two named roles, "Rising and fading skills for a role" for the full skill shift in one role, and "Automation exposure for a role mix" for which roles are most exposed.
- **Best for:** L&D & Skills, HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Location (e.g. United Kingdom); Function to drill into (e.g. Human Resources); Industry or company (optional) (e.g. Banking & Financial Services); AI terms (optional) (e.g. Generative AI, GenAI, Artificial Intelligence, Machine Learning, LLM, Copilot, ChatGPT); Context (optional) (e.g. "designing an AI-literacy programme for Northwind Health's corporate functions")

### Detailed prompt

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Location: [country or city, e.g. United Kingdom]
- Function to drill into: [e.g. Human Resources; default: the non-tech function with the biggest rise]
- Industry or company (optional): [e.g. Banking & Financial Services, or a company website]
- AI terms (optional): [default: Generative AI, GenAI, Artificial Intelligence, Machine Learning, LLM, Large Language Model, Copilot, ChatGPT, Prompt Engineering, Agentic AI]
- Context (optional): [e.g. "designing an AI-literacy programme for Northwind Health's corporate functions"]

STEPS
1. Resolve the location (and the industry or company, if given) to Draup's exact names; say which were used. For a company, check the name returned is the company I meant; if not, retry once by name and ask me.
2. Set two explicit windows: Recent = the last 12 complete months; Previous = the 12 months before. Print both.
3. For each window, pull postings by business function twice, with identical filters: once with the AI terms as keywords and once with no keywords (top 20 functions each, job boards left out, plus the industry or company filter if I gave one).
4. AI share = AI-term postings ÷ all postings in that function and window. Change = Recent share minus Previous share (percentage points), plus the ratio Recent ÷ Previous.
5. Separate tech functions (IT, ER&D) from the rest, then rank non-tech functions by Recent share and by change.
6. For the chosen function, pull the top 10 job titles and top 12 skills in AI-term postings (Recent window). Flag recruitment-agency titles and AI products listed as skills.
7. Sanity-check the terms: if one term clearly pulls in unrelated postings, say which and suggest dropping it.

OUTPUT
- Bottom line: 2 sentences: how widespread AI mentions now are outside tech and which function is moving fastest.
- Recommended next step: one action (who does what, by when, e.g. "L&D adds an AI-tools module to the HR advisor curriculum next quarter") and the data point behind it.
- "AI in postings by function": Function | AI share, recent | AI share, previous | Change (points) | AI-term postings, recent. Non-tech functions, top 10 by recent share; IT and ER&D in one footnote line.
- "Inside [Function]": top titles and top skills in AI-term postings, two short lists with counts.
- Gaps: a keyword match means the posting mentions an AI term, not that the job requires AI skills; agency ads and company boilerplate can mention AI; Draup doesn't measure AI use on the job.
- Detail: the full function table for both windows, with and without the AI terms.

RULES
- Don't report a share for a function with fewer than 500 postings in either window (editable default).
- One posting counts once even if it names several terms: never add term counts together.
- A function missing from one window's top 20 is "not in top 20" for that window, never zero.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take skills from job postings (counted), never from a role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
In [Location], show the share of job postings mentioning AI terms by business function, last 12 months vs the previous 12, then the top titles and skills in AI-mentioning [Function to drill into] postings. Keep IT and R&D out of the headline.
```

### Follow-ups

- Run the same view for [Industry] only and compare it with the whole market.
- Which companies post the most AI-mentioning [Function] roles? Show the top 10, in-house employers first.
- Turn the top skills in AI-mentioning [Function] postings into a 4-module AI-literacy outline.
- Show the monthly trend of AI-mentioning postings in [Function] for the last 24 months.

### Tips

- Keep the term list short and specific; broad words can pull in unrelated postings.
- Recruitment-agency titles often lead HR results: drill into in-house titles before drawing conclusions for your HR team.
- Compare shares, not raw counts: total postings can fall while the AI share keeps rising.

## Which roles need this skill

- **id:** `skills-roles-for-a-skill`
- **What you get:** For one skill in your market: the job titles, functions and kinds of work that ask for it, and the skills most often paired with it, so you know who to train first and what to bundle into a learning pathway.
- **Use it when:** You are deciding who should take a new skills programme (e.g. SAP S/4HANA or Power BI), building a learning pathway, or scoping a skills-based hiring pool. Use "Reskilling path between two roles" when you start from a role, and "Rising and fading skills for a role" to see whether a skill is growing within one role.
- **Best for:** L&D & Skills, Talent Acquisition Leader, Recruiter & Sourcer
- **Time:** 2–4 min
- **Inputs:** Skill (e.g. SAP S/4HANA); Location (e.g. Germany); Industry (optional) (e.g. Industrial); Context (optional) (e.g. "Fabrikam Manufacturing moves to S/4HANA next year: who needs training first?")

### Detailed prompt

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Skill: [e.g. SAP S/4HANA]
- Location: [country or city, e.g. Germany; default: global]
- Industry (optional): [e.g. Industrial]
- Context (optional): [e.g. "Fabrikam Manufacturing moves to S/4HANA next year: who needs training first?"]

STEPS
1. Resolve the skill to Draup's skill name(s). A product can map to several Draup skills (e.g. cloud and on-premise editions): list them and use all of them unless I say otherwise. Resolve the location. Say which names were used.
2. Pull job postings asking for the skill in the location (and industry, if given), last 12 months, job boards left out: total postings (the total across all industries), the top 12 job titles, the top business functions and the top 6 kinds of work.
3. Pull the top 15 skills in the same postings. The skill itself and its variants usually come first: use them to confirm the match, then treat the next 12 as "paired skills" (the top 10 up front, the rest under Detail).
4. Group the titles into 4–6 role clusters (e.g. consultants, data-migration specialists, finance users, sales roles) and give each cluster's postings.
5. Split builders from users: clusters where the skill is the core of the job (consultants, architects, developers) vs clusters that use it as a tool (analysts, planners, managers).

OUTPUT
- Bottom line: 2 sentences: who the market expects to have this skill and what that means for who we train first.
- Recommended next step: one action (who does what, by when, e.g. "L&D offers migration training to the finance-systems team first") and the data point behind it.
- "Who asks for it": Role cluster | Example titles | Postings (last 12 months) | Builder or user. Up to 6 rows.
- "Where it sits": business functions and kinds of work, each with postings and share of the skill's postings.
- "Pair it with": Paired skill | Postings | Share of the skill's postings. Top 10: the natural bundle for a learning pathway.
- Gaps: postings show demand, not how many of your people already have the skill; titles are long-tailed, so clusters are approximate; check your skills inventory.
- Detail: the raw title list with counts and the Draup skill names matched.

RULES
- Share = postings in the row ÷ total postings asking for the skill, same window and location.
- Function and kind-of-work rows can overlap or miss postings (a posting may carry several or none): don't make them sum to 100%.
- Under 100 total postings, widen to the country or global and say so (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For the skill [Skill] in [Location], show job postings from the last 12 months by job title, business function and type of work, plus the 12 skills most often asked for alongside it.
```

### Follow-ups

- Which companies in [Location] post most for this skill? In-house employers first, staffing and IT-services firms flagged.
- Run "Rising and fading skills for a role" for the biggest builder cluster.
- Turn the paired skills into a 3-level learning pathway: foundation, practitioner, expert.
- Compare [Location] with [Second location] for this skill.

### Tips

- Name the product the way people say it; the answer lists every Draup skill name it matched, so you can drop editions you don't use.
- The builder/user split usually maps to two different programmes: deep certification for builders, short task-based training for users.
- Paired skills that cluster around migration or integration often signal a project wave, not a permanent need.

## Map our skills list to the market

- **id:** `skills-taxonomy-map`
- **What you get:** Each item in your internal skills framework matched to Draup's market skill name (exact, close, partial or no market equivalent), with postings demand, the skills employers pair it with, and a short list of items to rename or retire.
- **Use it when:** You are starting a skills-based organisation project, cleaning up a skills framework or connecting your learning catalogue to market language. Use "Which roles need this skill" to go deep on one skill, "Rising and fading skills for a role" to see which skills are growing within a role, and "Is our curriculum still current?" to check course modules against posting trends.
- **Best for:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Our skills (e.g. Stakeholder engagement, Data storytelling, Process automation, SQL, Customer empathy); Location (e.g. India); Context (optional) (e.g. "Fabrikam Manufacturing's new operations skills framework")

### Detailed prompt

```text
Act as my skills-taxonomy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our skills: [up to 5 items per pass, worded as in your framework, e.g. Stakeholder engagement, Data storytelling, Process automation, SQL, Customer empathy]
- Location: [country or city, e.g. India; default: global]
- Context (optional): [e.g. "Fabrikam Manufacturing's new operations skills framework"]

STEPS
1. Resolve the location to Draup's exact name and say which was used.
2. For each item, search Draup's skill names. Take the exact match if there is one; otherwise up to 2 of the closest Draup skills, with one line on how each differs in meaning. Mark the match: Exact; Close (same meaning, different wording); Partial (narrower or broader); or None (nothing close, or only role names come back).
3. For each matched Draup skill, pull job postings asking for it in the location (last 12 months, job boards left out) with the top 4 skills in those postings. The first row should be the skill itself: its count is the skill's postings and confirms the match. The next 3 rows are the skills employers most often pair it with. If the first row is a different skill, the match failed: say so and try the next candidate once.
4. Pull total postings in the location once (the total across all industries, job boards left out), then band each skill by its share of them (editable defaults): High = 0.1%+; Medium = 0.01–0.099%; Low = 0.002–0.0099%; Thin = under 0.002%.
5. Spot behaviours and values (e.g. "customer empathy", "ownership"): job-posting skill lists often don't carry them. Mark them "behaviour: not a posted skill" instead of forcing a match.
6. Build the rename-or-retire list: items with a Close match whose Draup wording is clearer, items marked None, and items with Thin demand.

OUTPUT
- Bottom line: 2 sentences: how much of our list maps cleanly to market language and the one change that would help most.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills map": Our skill | Draup skill | Match | Postings (last 12 months) | Demand band. One row per item (two rows if it maps to two Draup skills).
- "Often paired with": one line per mapped skill naming its 3 companion skills: useful wording for framework definitions.
- "Rename or retire": up to 5 items, each with a suggested market wording or the reason to retire it.
- Gaps: Draup's skill names reflect posting language, not proficiency levels or how a skill is used on the job; behaviours need your own definitions; check with framework owners and managers.
- Detail: every candidate Draup skill considered per item.

RULES
- Never force a match: if the closest Draup skill changes the meaning, mark it Partial and say why.
- Never add two skills' postings together: one posting can name both. Show each on its own row.
- Postings counts are not comparable between a broad skill (e.g. SQL) and a niche one; read the band, not the rank, when deciding what to keep.
- Work 5 items per pass, then offer to continue with the next 5.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a skill's demand from job postings (counted); never from a role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Map our skills list [Our skills] to Draup's skill names (exact, close, partial or none), with postings in [Location] over the last 12 months, the skills employers pair each with, and items to rename or retire.
```

### Follow-ups

- Continue with the next 5 items: [paste].
- For the items marked Close, rewrite our framework definitions using Draup's wording and their companion skills.
- Run "Which roles need this skill" for [Mapped skill] to see which roles should carry it in our framework.
- Compare postings for our High-demand skills last 12 months vs the previous 12 to see which are growing.

### Tips

- Paste items exactly as your framework words them; the match column is most useful when it shows where your wording drifts from the market's.
- Behaviours and values rarely map to posting skills; keep them in your framework, but define them yourself.
- Run the map in the country where most of your people sit; the same skill can sit in a different band elsewhere.

## Skills matrix for a cross-functional team

- **id:** `skills-team-matrix`
- **What you get:** For up to 4 roles that work in one team, the top skills employers ask for in each role, the skills the roles share and the ones only one role carries, as a matrix for team design, hiring order and a shared learning plan.
- **Use it when:** You are designing a new squad, planning cross-training, or building one learning plan for several roles in a team. Use "Reskilling path between two roles" for one move between two roles, "Map our skills list to the market" to match your own framework's wording, "Map a company's roles and skills" to see how a named company groups its roles, and "Learning priorities for a job family" for a trend-based learning plan.
- **Best for:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 4–6 min
- **Inputs:** Roles (e.g. Product Manager, UI/UX Designer, Software Test Engineer, Site Reliability Engineer); Location (e.g. Toronto); Team purpose (optional) (e.g. Contoso Retail's checkout and payments squad); Context (optional) (e.g. "we can hire two people this year and cross-train the rest")

### Detailed prompt

```text
Act as my team-design and skills analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 4 roles per pass, e.g. Product Manager, UI/UX Designer, Software Test Engineer, Site Reliability Engineer]
- Location: [city or country, e.g. Toronto; default: global]
- Team purpose (optional): [e.g. Contoso Retail's checkout and payments squad]
- Context (optional): [e.g. "we can hire two people this year and cross-train the rest"]

STEPS
1. Resolve each role and the location. Common job titles may not be Draup roles: use the nearest role, confirm a suggested match returns postings, and say so. If I list more than 4 roles, do the first 4 and offer the rest as a second pass.
2. For each role, pull the top 15 skills in postings in the location (last 12 months, job boards left out) and total postings (the total across all industries). If a role has under 50 postings, use the country for that role and say so (editable default).
3. Work out shares: postings naming the skill ÷ that role's total postings. A skill missing from a role's top 15 is "below top 15 (under X%)", X being that role's 15th skill's share.
4. Merge only true duplicates in Draup's naming (e.g. a skill and its "design" variant) and say what you merged.
5. Classify each skill, first match wins (editable defaults): Role name = repeats a role's own name (list it, keep it out of the matrix); Shared core = 20%+ of postings in 3 or more roles; Shared pair = 20%+ in exactly 2 roles; Owned = 20%+ in one role only; Supporting = in a role's top 15 but under 20% everywhere.
6. From the Owned skills, name the role whose skills no one else in the team covers most (the hardest seat to back up), and from the Shared core, the skills worth one joint learning programme.

OUTPUT
- Bottom line: 2 sentences: how much the roles overlap and what it means for hiring order and cross-training.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills matrix": Skill | one column per role (share of postings, last 12 months). Up to 10 rows: Shared core first, then Shared pair, then the largest Owned skills.
- "Shared learning plan": up to 3 shared skills, each with the roles and shares behind it.
- "Single owners": per role, up to 3 Owned skills, with cross-training ideas labelled as your judgement.
- Hiring order: one line on which seat to fill first and why, labelled as your judgement.
- Gaps: posting skills show demand, not proficiency or how work is split in your team; check with team leads and your own skills inventory.
- Detail: each role's top 15 skills with counts and shares, total postings per role, and merges.

RULES
- Compare shares, never raw counts: roles differ in posting volume.
- Never add shares across roles; one person can hold skills from several columns.
- With 4 roles the matrix has 5 columns; if I add a fifth role, split the matrix into two tables.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build a skills matrix for [Roles] in [Location] from job postings (last 12 months): each role's top skills by share, skills shared across roles, skills only one role carries, and a shared learning plan.
```

### Follow-ups

- Run the second pass for the remaining roles and merge them into one matrix.
- Turn the shared learning plan into a 3-module outline with the share of postings behind each module.
- For the hardest seat to back up, run "Reskilling path between two roles" from the closest other role.
- Show the same matrix for [Second location] and highlight what differs.

### Tips

- Pick roles that genuinely work together day to day; the matrix is most useful for one squad, not a whole department.
- Shared skills are usually the cheapest learning investment: one programme serves several roles.
- A role with many Owned skills is often the riskiest single point of failure; it is worth backing up before adding headcount elsewhere.

## Career ladder for a job family

- **id:** `skills-career-ladder`
- **What you get:** A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.
- **Use it when:** You are building or levelling a job family from several distinct roles, designing career paths for a function, or explaining promotion steps to employees. Use "Skills by level for one role" to level one role by experience, "Reskilling path between two roles" for a move across families, "Map a company's roles and skills" to see how one company structures its roles, and "Draft pay ranges for a job family" for pay ranges by grade.
- **Best for:** L&D & Skills, HR Business Partner, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Anchor role (e.g. Financial Analyst); Location (e.g. London); Roles to include (optional) (e.g. FP&A Analyst, Finance Business Partner, FP&A Manager, FP&A Director); Context (optional) (e.g. "levelling Northwind Health's finance family into 5 grades")

### Detailed prompt

```text
Act as my job-architecture and career-pathing analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Anchor role: [a role in the family, e.g. Financial Analyst]
- Location: [city or country, e.g. London]
- Roles to include (optional): [up to 5, e.g. FP&A Analyst, FP&A Manager, FP&A Director; default: picked from Draup's peer roles]
- Context (optional): [e.g. "levelling Northwind Health's finance family into 5 grades"]

STEPS
1. Resolve the anchor role, any listed roles and the location (standard rules below).
2. Pull the anchor's role record: family, description and peer roles. If I listed no roles, pick up to 5 peers that form a plausible path in the same specialism (entry, mid, manager, director). Peer roles are often specialisms, not levels: if fewer than 3 form a path, say so and offer pay by years of experience instead.
3. Pull base pay (median, 10th–90th percentile, confidence, reported salaries) for all ladder roles in one comparison. Keep roles with no pay data at the end as "Not in Draup"; never rank them.
4. For the 3 rungs used in step 6, pull the minimum experience asked in postings (last 12 months) and its median; mark others "not pulled".
5. Order the rungs by median pay; medians within 5% of each other are one level (editable default). If pay and experience disagree, keep the pay order and flag it.
6. For 3 rungs (lowest, middle, highest), pull the top 12 skills in postings; under 30 postings, use the nearest rung with more and say so. For each step up, list skills found at the higher rung but not the lower: these mark the move.

OUTPUT
- Bottom line: 2 sentences: the shape of the ladder (how many real steps, where the biggest pay jump is) and what it means for our grading.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "The ladder": Role | Median annual base pay (local, USD) | 10th–90th percentile | Confidence (salaries) | Median years asked. One row per role, lowest pay first.
- "What marks each move up": per step, 3–5 skills new at the higher rung.
- Flags: pay and experience disagreeing; roles that may sit in another track.
- Gaps: market roles, not your grades; Draup has no data on moves between them; check your promotion history.
- Detail: experience distributions and full skill lists.

RULES
- Call a pay figure "indicative only" if Draup's confidence is Low or it rests on fewer than 30 reported salaries, and show it below the ladder, not as a rung. No salary count, or a 10th percentile equal to the median or 90th, means a placeholder.
- Never invent a rung: under 3 roles with pay data, say the family is too thin and suggest the country.
- Experience comes from postings and pay from salary data: never combine them into one figure.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Build a career ladder around [Anchor role] in [Location]: up to 5 roles from its family ordered by median base pay, the median experience employers ask for at each, and the skills that appear at each step up.
```

### Follow-ups

- Map these rungs to our grades: [paste grade names and pay ranges].
- Show the same ladder for [Second location] and the pay gap at each rung.
- Draft a one-page career-path guide for employees in this family. Check your Draup licence before publishing Draup data externally.
- Which skills from the top rung are rising in postings? Run "Rising and fading skills for a role" for it.

### Tips

- List your own rungs in Roles to include when you know the path; Draup's peer list mixes specialisms and seniority.
- Overlapping pay ranges between rungs are common in market data; they often point to rungs your grading can merge.
- Use the skills that mark each move as promotion criteria drafts, then test them with managers.

## Skills by level for one role

- **id:** `skills-by-level`
- **What you get:** For one role and place, what employers ask for at four experience levels (0–2, 3–5, 6–9 and 10+ years' minimum experience): the skills that grow or fade with seniority and the titles used at each level, so junior, mid, senior and staff descriptions differ for real.
- **Use it when:** You are writing levelled job descriptions, a levelling guide or a competency framework for one role, or Draup's related roles for a family are specialisms rather than levels. Use "Career ladder for a job family" to compare pay across distinct roles, "How much experience postings ask for" for the experience bar alone, and "Skills employers want from juniors" for entry-level hiring.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Data Scientist); Location (e.g. Bengaluru); Level bands (optional) (e.g. 0–2, 3–5, 6–9, 10+ years); Context (optional) (e.g. "Fabrikam Manufacturing is splitting one data science grade into four levels")

### Detailed prompt

```text
Act as my job-levelling analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Scientist]
- Location: [city or country, e.g. Bengaluru; default: global]
- Level bands (optional): [minimum years of experience asked; default: 0–2, 3–5, 6–9, 10+]
- Context (optional): [e.g. "Fabrikam Manufacturing is splitting one data science grade into four levels"]

STEPS
1. Resolve the role and location. If the role is only a suggested match, check it returns postings before using it.
2. Pull the distribution of minimum experience asked in postings for the role in the location (last 12 months), with its median. Ignore values above 30 years (parsing noise). Add up the postings in each band: that is each band's base. Say how many postings state a minimum at all.
3. For each band, pull the top 15 skills and the top 6 job titles in postings asking for that minimum experience (job boards left out).
4. Work out shares: postings naming the skill in a band ÷ that band's base. A skill missing from a band's top 15 is "below top 15 (under X%)", X being that band's 15th skill's share; compare it as X and say so.
5. Classify each skill, first match wins (editable defaults): Thin = the band's base is under 50 postings: show its lists, but draw no signals from it; Core at every level = 30%+ in every band that isn't thin; Grows with level = at least 10 points higher in the most senior band than in the most junior (both not thin); Fades with level = at least 10 points lower; Level-specific = in one band's top 15 only; Steady = the rest.
6. Titles: for each band, the most common title and the level words employers use (e.g. junior, senior, lead, principal, staff).

OUTPUT
- Bottom line: 2 sentences: what really changes with seniority for this role and what it means for our levels.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Skills by level": Skill | 0–2 | 3–5 | 6–9 | 10+ (share of that band's postings, last 12 months). Up to 10 rows: Grows first, then Fades, then Core at every level.
- "What marks each level": one line per band: postings in the band, the common title, and 2–3 skills that are rising or level-specific there.
- Gaps: postings state a minimum experience, not a job level, and many state none; level words vary by employer; check against your own levelling and promotion criteria.
- Detail: each band's top 15 skills (counts and shares), top 6 titles, and the experience distribution.

RULES
- Compare shares, never raw counts: senior bands have far fewer postings.
- Never call a skill "senior" from one band alone; it must meet the Grows rule.
- Bands come from the minimum experience employers ask for, not the years people have: say so once.
- If I change the bands, keep them non-overlapping and apply the same bands to every pull.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms.
- Keep to about 550 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Location], compare job postings (last 12 months) asking for 0–2, 3–5, 6–9 and 10+ years' experience: each level's top skills by share, skills that grow or fade with seniority, and the titles used.
```

### Follow-ups

- Write a one-line level descriptor for each band from these results.
- Draft the senior-level job description using the 6–9 band's skills. Check your Draup licence before publishing Draup data externally.
- Run the same comparison for [Second location] and show where the levels differ.
- What base pay does Draup model for 2, 5 and 10 years' experience in this role here? Base pay only: not bonus, equity or total compensation.

### Tips

- Most skills appear at every level; the useful signal is usually a handful of skills whose share climbs with seniority.
- If the 10+ band is thin, try the country: senior postings are often too few in one city.
- Pair the title words with the skill shifts: when employers use "lead" or "principal" at the same band where ownership skills climb, that is a natural level boundary.

## Learning priorities for a job family

- **id:** `skills-learning-priorities`
- **What you get:** A ranked teach-now, teach-next and stop list for up to 3 roles in one job family, backed by two years of skill trends in job postings, each role's automation label, the certifications employers ask for and, if you paste them, your team's own skill counts.
- **Use it when:** You are building next year's learning plan or curriculum budget for a job family and need one evidence-based priority list. Use "Rising and fading skills for a role" to go deep on a single role, "Which certifications to fund" for a full fund-or-hire verdict on credentials, and "Build or buy each skill" when the question is whether to train or hire for specific skills.
- **Best for:** L&D & Skills, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Roles in the job family (e.g. Accountant, Financial Analyst, Payroll Analyst); Location (e.g. Canada); Certification role (optional) (e.g. Accountant); Team skill counts (optional) (e.g. Accountant 40 people: Payroll Processing 12, Enterprise Resource Planning 18, Variance Analysis 25); Context (optional) (e.g. "Northwind Health's finance academy")

### Detailed prompt

```text
Act as my learning-strategy advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles in the job family: [up to 3, e.g. Accountant, Financial Analyst, Payroll Analyst]
- Location: [country or city, e.g. Canada; default: global]
- Certification role (optional): [one of the roles; default: the first]
- Team skill counts (optional): [e.g. "Accountant 40 people: Payroll Processing 12, Variance Analysis 25"]
- Context (optional): [e.g. "Northwind Health's finance academy"]

STEPS
1. Resolve the roles, location and my team's skills to Draup's exact names; say which were used.
2. Windows: Recent = the last 12 full months; Previous = the 12 before. Print both.
3. For each role and window, pull the top 50 skills in job postings in the location (job boards left out, identical filters). Share = a skill's postings ÷ the sum across that window's top 50. Momentum = Recent share ÷ Previous share. Merge true duplicates and drop non-skills; list both.
4. For each role, note the automation label from Draup's role record ("No label in Draup" if none).
5. For the certification role only, pull certifications in its postings (last 12 months); merge variants, drop junk, degrees and other professions' designations; keep the top 5 as context, outside the ranking.
6. Coverage = people holding the skill ÷ the role's headcount; "unknown" without team counts.
7. Classify each skill per role, first match wins (editable defaults):
   a. Too thin: under 30 postings in either window (new skills: Recent only). If all of a role's skills are too thin, rerun it once wider (country or global) and label it.
   b. Stop (no new content): momentum 0.85 or lower, or dropped out of the top 50.
   c. Teach now: momentum 1.25+ (or new to the top 50), Recent share 1%+, coverage under 50% or unknown.
   d. Teach next: momentum 1.25+ (or new) with a share under 1% or coverage 50%+; or one of the role's 10 largest skills with known coverage under 50%.
   e. Maintain: the rest.
8. Rank Teach now: skills in 2+ roles first, then momentum. If roles disagree on a skill, show both verdicts. In a Digitally Disrupted or Highly Automated role, mark Teach-now skills also in a less exposed role's top 50 "transferable".

OUTPUT
- Bottom line: 2 sentences: the 2–3 skills to teach first, what to stop, and why.
- Recommended next step: one action (who, what, by when) and the momentum figure behind it.
- "Teach now": Skill | Roles | Recent share | Momentum | Coverage. Up to 8 rows.
- "Teach next and stop": Skill | Roles | Verdict | Momentum | Reason. Up to 8 rows.
- "Role context": per role, the automation label and its 3 largest Maintain skills.
- "Certifications employers ask for": top 5, merged mentions, last 12 months.
- Gaps: postings show demand, not proficiency; no course prices or completion data; check your learning system.
- Detail: both windows' top-50 tables, merges, drops, too-thin skills.

RULES
- A skill outside a window's top 50 is "below top 50", never zero.
- A fading broad label (e.g. "Data Analysis") often means postings now name tools: say so before Stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted), never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 600 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles in the job family] in [Location], compare skills in job postings, last 12 months vs the previous 12, add each role's automation label and top certifications, and give me a ranked teach-now, teach-next and stop list.
```

### Follow-ups

- Turn the Teach-now list into a 3-module curriculum outline, with the momentum figure behind each module.
- Run "Which certifications to fund" for [Certification role] in [Location] to decide which credentials to sponsor.
- Which companies in [Location] post most for [Role] with the Teach-now skills? In-house employers first.
- Draft a one-page learning-plan summary for our leadership team from these results. Check your Draup licence before publishing Draup data externally.
- Re-run the classification with these updated team skill counts: [counts].

### Tips

- Paste team skill counts if you have them, even rough ones from a skills survey: they turn a market trend list into a gap list.
- A country often gives steadier trends than a city; use a city only when each role has a few thousand postings there.
- Skills that rise in several roles of the family are often the cheapest wins, because one module serves everyone.
- Treat a high-momentum skill with a small share as a pilot module, not a full programme.

## Build or buy each skill

- **id:** `skills-build-or-buy`
- **What you get:** A build, buy or borrow call for each of up to 4 skills in one role and place, based on how much of the role's talent pool already lists the skill, how often job postings ask for it and whether that demand is rising.
- **Use it when:** You know the role and want to decide skill by skill whether to train your people, hire for the skill or bring in contractors. Use "Build, buy or borrow a capability" when the decision is about a whole role and a headcount, "Size a niche skill combination" when you need people who hold several skills at once, and "Learning priorities for a job family" for an annual learning plan across roles.
- **Best for:** L&D & Skills, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Role (e.g. Data Engineer); Location (e.g. Germany); Skills (e.g. Databricks, Apache Kafka, Terraform, Microsoft Fabric); Context (optional) (e.g. "25 data engineers)

### Detailed prompt

```text
Act as my skills-investment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Engineer]
- Location: [one city or country, e.g. Germany]
- Skills: [up to 4 per pass, e.g. Databricks, Apache Kafka, Terraform, Microsoft Fabric]
- Context (optional): [e.g. "25 data engineers; we hold Apache Kafka"]

STEPS
1. Resolve the role and location. Match each skill to Draup's skill list for the role, searching skill names only for misses (if several fit, show them and ask); show each Draup name. Never size an unrecognised skill: mark it "Not in Draup".
2. Pool: pull the role's talent size in the location with no skills, then the estimate requiring each skill on its own (one lookup per skill). Pool share = skill estimate ÷ base estimate.
3. Demand: Recent = the last 12 full months, Previous = the 12 before; print both. Per window, pull the top 100 skills in the role's postings in the location (job boards left out) and total postings (the total across all industries). Posting share = Recent skill postings ÷ Recent total. Momentum = the skill's share of top-100 skill mentions, Recent ÷ Previous.
4. Pressure = posting share ÷ pool share.
5. Verdict, first match wins (editable defaults). Scarce = pool share under 10% or pressure 1.5+. Abundant = pool share 20%+ and pressure under 1.0. Rising = momentum 1.25+, or new to the Recent top 100.
   a. Not enough data: Not in Draup, profile count masked or under 30, or under 30 Recent postings.
   b. Don't invest: momentum 0.85 or lower, or dropped out of the top 100 (if it sat within 20% of the cut-off, call it "low demand" instead).
   c. Build and borrow: scarce and rising (train from an adjacent skill; contractors meanwhile).
   d. Build: scarce.
   e. Buy now, build later: abundant and rising.
   f. Buy: abundant.
   g. Build selectively: rising.
   h. Buy or build: the rest.
   Below the top 100 in both windows: demand figures "unknown"; judge on pool share alone (under 10% Build, else Buy or build), mark "low demand", never list first.

OUTPUT
- Bottom line: 2 sentences: what to build, what to buy, and the deciding number.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Skill verdicts": Skill | Pool share | Posting share, last 12 months | Momentum | Verdict. Build and borrow first.
- "Why": one line per skill with the deciding number; for Build verdicts, the adjacent skill to build from; "redeploy first" for skills Context says we hold (your judgement).
- "Role baseline": talent size (95% range), projected supply growth, total postings per window and % change.
- Gaps: listing a skill is not proficiency; no training costs, time to proficiency or contractor rates.
- Detail: each skill's estimate (95% range, profiles) and postings per window.

RULES
- Compare shares only: never set a skill-filtered estimate against a posting count.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "% of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which filters were applied.
- Take a role's skills from job postings (counted) or Draup's skill list (ordered), never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Location], check each of [Skills]: share of the talent pool listing it, share of job postings asking for it, and its momentum (last 12 months vs previous 12). Give a build, buy or borrow verdict per skill.
```

### Follow-ups

- For each Build verdict, check the pool share of the adjacent skill you suggested and say whether it is wide enough to train from.
- Run "Size a niche skill combination" for [Role] in [Location] with the Buy skills as must-haves.
- Which companies in [Location] post most for [Role] with the Build-and-borrow skills? In-house employers first, staffing and IT-services firms flagged.
- Run the same check for [Second location] and show where the verdicts change.
- Draft a one-page build-versus-buy summary for the hiring manager. Check your Draup licence before publishing Draup data externally.

### Tips

- Pick skills the business is actually debating; foundation skills almost everyone lists usually come back as Buy and add little.
- A country gives steadier posting trends than a city; use a city when the role has at least a few thousand postings there.
- Pressure above 1 means employers ask for the skill more often than the pool lists it: a useful early warning even when the pool looks large.
- Borrow is often the bridge, not the answer: pair a contractor with a named internal learner so the skill stays when the contract ends.

## Is our curriculum still current?

- **id:** `skills-curriculum-audit`
- **What you get:** A module-by-module health check of your learning catalogue: which modules teach skills that job postings are dropping, which stay current, and which rising skills no module covers yet, based on two years of postings for the roles the curriculum serves.
- **Use it when:** You are running the annual review of an academy or learning catalogue and want to know which modules to refresh, retire or add. Use "Learning priorities for a job family" when you have no catalogue yet and want a priority list from scratch, and "Map our skills list to the market" to translate a skills framework into market wording without trends.
- **Best for:** L&D & Skills, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Audience roles (e.g. Financial Analyst); Location (e.g. United Kingdom); Modules and the skills each teaches (e.g. FP&A Foundations: Financial Planning, Variance Analysis; Excel for Finance: Microsoft Excel, VBA; Planning Systems: Oracle Hyperion, Anaplan); Context (optional) (e.g. "finance academy, refreshed every April")

### Detailed prompt

```text
Act as my curriculum analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Audience roles: [1–2 roles the curriculum serves, e.g. Financial Analyst]
- Location: [country or city, e.g. United Kingdom; default: global]
- Modules and the skills each teaches: [up to 8 modules per pass, e.g. "FP&A Foundations: Financial Planning, Variance Analysis; Excel for Finance: Microsoft Excel, VBA; Planning Systems: Oracle Hyperion, Anaplan"]
- Context (optional): [e.g. "finance academy, refreshed every April"]

STEPS
1. Resolve the roles and location to Draup's exact names; say which were used.
2. Windows: Recent = the last 12 full months; Previous = the 12 before. Print both.
3. For each audience role and window, pull the top 100 skills in job postings in the location (job boards left out, identical filters). Share = a skill's postings ÷ the sum across that window's top 100. Momentum = Recent share ÷ Previous share.
4. Map every module skill to a Draup skill: match the pulled lists first, then search the misses (at most 6; the rest "not checked yet"), retrying once with Draup's spelling. Mark each Exact, Close or None; behaviours (e.g. "resilience") are "not a posted skill".
5. Classify each mapped skill per role, first match wins (editable defaults):
   a. Not checked: no Draup match, or a behaviour.
   b. Niche: below the top 100 in both windows ("too niche to judge for this role"; never Fading).
   c. Thin: under 30 postings in the Recent window.
   d. Fading: momentum 0.85 or lower, or dropped out of the Recent top 100; if still in the Recent top 10, "core, easing" instead.
   e. Rising: momentum 1.25+, or new to the Recent top 100.
   f. Steady: the rest.
   If the roles disagree, show both.
6. Rate each module from its checked skills (editable defaults), first match wins: Refresh = half or more Fading; Current = at least one Rising and none Fading; Keep = the rest. No checked skills = "not rated".
7. Coverage gaps: Rising skills in either role's Recent top 30 that no module teaches, ranked by Recent share. Merge true duplicates and drop non-skills; list both.

OUTPUT
- Bottom line: 2 sentences: how current the curriculum is and which module to refresh first.
- Recommended next step: one action (who does what, by when) and the momentum figure behind it.
- "Module health": Module | Skills checked | Rising | Fading | Rating. One row per module, Refresh first.
- "Skills no module teaches": Skill | Role | Recent share | Momentum. Up to 8 rows.
- "Retire or shrink": one line per Fading skill with its module and momentum.
- Gaps: postings show employer demand, not course quality; Draup has no completion, rating or price data; check learner feedback.
- Detail: the mapping, both windows' shares, merges and drops.

RULES
- A skill outside a window's top 100 is "below top 100", never zero.
- Foundation tools (spreadsheets, office suites) often fade in share while staying essential: label them "foundation" and never rate a module Refresh on them alone.
- A fading broad label while its tools rise (e.g. "Data Analysis" down, Power BI up) is "renamed, not gone": say so before Retire.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted), never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Audience roles] in [Location], map the skills in each of my [Modules and the skills each teaches] to job postings, last 12 months vs the previous 12, and tell me which modules to refresh, which are current and which rising skills no module teaches.
```

### Follow-ups

- Draft a refreshed outline for the top Refresh module, replacing fading skills with the rising ones nearest to them, with the momentum figure behind each change.
- Run "Learning priorities for a job family" for [Audience roles] and a third role in [Location] to see what a new module should cover.
- Check the next 8 modules in the catalogue with the same roles and windows.
- Write a one-page curriculum review for our learning board from these results. Check your Draup licence before publishing Draup data externally.

### Tips

- List the skills a module actually teaches, not its title: a module called "Data for Finance" may be mostly spreadsheet work.
- Pick the role your learners are heading into, not only the one they hold today, if the curriculum is meant to move people.
- A country often gives steadier trends than a city; use a city only when the role has a few thousand postings there.
- Treat "Niche" as a prompt to check with subject experts, not as a reason to cut a module.

## Rank our people for a reskilling cohort

- **id:** `skills-cohort-readiness`
- **What you get:** A readiness ranking of up to 20 anonymised employees against one target role's posted skill set, with bands, a first-cohort list and the 5 modules the cohort most needs.
- **Use it when:** You have picked the target role and the team to draw from, and now need to choose individuals for the first reskilling cohort. Use "Which of our roles reskill best" to choose which team to draw from in the first place, and "Reskilling path between two roles" for the full skill bridge, pay and pool sizes between two roles.
- **Best for:** L&D & Skills, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Target role (e.g. Risk Analyst); Location (e.g. United Kingdom); People and their skills (e.g. E104: Microsoft Excel, Auditing, Internal Controls, Power BI; E117: Customer Service, Microsoft Office, Complaints Handling); Cohort size (optional) (e.g. 8 seats); Context (optional) (e.g. "Northwind Health operations staff moving into risk")

### Detailed prompt

```text
Act as my internal-mobility analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [the role the cohort will move into, e.g. Risk Analyst]
- Location: [country or city, e.g. United Kingdom]
- People and their skills: [up to 20 people per pass, employee codes only, e.g. "E104: Microsoft Excel, Auditing, Internal Controls, Power BI; E117: Customer Service, Microsoft Office, Complaints Handling"]
- Cohort size (optional): [e.g. 8 seats]
- Context (optional): [e.g. "Northwind Health operations staff moving into risk"]

STEPS
1. Resolve the target role and location to Draup's exact names; say which were used. If the list holds names, emails or anything beyond codes and skills, stop and ask me to remove it.
2. Pull the top 25 skills in job postings for the target role in the location (last 12 months, job boards left out). Drop non-skills. Weight = a skill's postings ÷ postings behind all 25. If the top skill has under 30 postings, use the country or global and say so.
3. Map each person's skills to the target's 25: Shared (same Draup skill, or an obvious spelling variant), Adjacent (a close relative, with a one-line reason) or not relevant. Look up unclear names only when they could change a match (at most 5); list the rest "not mapped".
4. Score each person: Readiness = weights of Shared skills + half the weights of Adjacent skills, as a %. Also count Shared skills.
5. Band each person, first match wins (editable defaults):
   a. List too short: fewer than 4 skills listed. Don't rank; ask for more.
   b. Ready now: Readiness 40%+.
   c. Ready with training: 20–39%.
   d. Long jump: under 20%.
   Within 3 points is a tie: say so rather than ordering them.
6. Build the first cohort: highest Readiness first, up to the cohort size (default: all Ready now or with training); ties go to more Shared skills. Then list the 5 heaviest target skills the cohort most often lacks: the core modules.

OUTPUT
- Bottom line: 2 sentences: how many are ready now or with training, and their shared gap.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Readiness ranking": Code | Shared | Adjacent | Readiness | Band. Top 10 up front, best first; the rest in Detail.
- "Cohort modules": Skill | Weight | People in the cohort missing it. 5 rows.
- Gaps: skill lists say nothing about proficiency; Draup has no data on your people or on moves between roles; check assessments and each person's interest before selecting.
- Detail: the target's 25 skills with weights; each person's marks; unmapped items.

RULES
- Adjacent is your judgement: label it so, and link each target skill to at most one of a person's skills.
- Never add a skill a person didn't list; rank only on the skills given.
- Never infer age, gender or any other protected trait from codes or skills.
- Readiness opens a conversation; it is not a selection decision: say so once.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- People data stays aggregate and anonymous: work only with the codes given and never ask for or output names or contact details.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Score each of [People and their skills] (employee codes only) against the top 25 posted skills for [Target role] in [Location], band them by readiness and pick a first cohort of [Cohort size] with its core modules.
```

### Follow-ups

- Turn the cohort modules into a 12-week learning outline with the weight of each skill behind every module.
- Re-score with these updated skill lists after the skills survey: [paste anonymised list].
- Run "Reskilling path between two roles" from [Current role] to [Target role] in [Location] to add pay and pool sizes.
- Score the same people against [Second target role] and show who fits either role better.

### Tips

- Ask people to list skills in the words their job uses; a short survey with a pick-list of the target's skills gives cleaner matches than free text.
- Use the same skill list format for everyone: one detailed list and one sparse list will rank on effort, not ability.
- A Long-jump person with strong interest can still join a later cohort; readiness is about the first module, not the ceiling.

## Reskilling cost case for one role

- **id:** `skills-reskill-cost-case`
- **What you get:** A first-year cost per filled seat for reskilling versus hiring into one role, built from your training cost and time to proficiency plus Draup's pay, hiring difficulty, talent pool and posting trend, ready to take to finance.
- **Use it when:** Finance asks whether reskilling people into a role is cheaper than hiring for it, and you have a training cost and a time-to-proficiency estimate. Use "Build, buy or borrow a capability" for the sourcing mix with vendors and adjacent roles, and "Reskilling path between two roles" for the skills bridge behind the training cost.
- **Best for:** L&D & Skills, Workforce Planner & People Analytics, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** Target role (e.g. Data Analyst); Feeder role (optional) (e.g. Accounts Payable Specialist); Location (e.g. Poland); Seats to fill (e.g. 12 in the next 12 months); Training cost per person (e.g. PLN 18,000); Months to proficiency (e.g. 6); Cost per external hire (optional) (e.g. 20% of first-year base); Context (optional) (e.g. "Contoso Retail's finance centre")

### Detailed prompt

```text
Act as my workforce-finance analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Target role: [e.g. Data Analyst]
- Feeder role (optional): [your people's current role, e.g. Accounts Payable Specialist]
- Location: [one country or city, e.g. Poland]
- Seats to fill: [e.g. 12 in 12 months]
- Training cost per person: [local currency, e.g. PLN 18,000]
- Months to proficiency: [e.g. 6]
- Cost per external hire (optional): [e.g. 20% of first-year base]
- Context (optional): [e.g. "Contoso Retail's finance centre"]

STEPS
1. Resolve the roles and location; say which names were used.
2. Pull base pay for both roles in one lookup: median, 10th–90th percentile, confidence, salaries.
3. Pull the target's hiring difficulty (with drivers) and talent size in the location.
4. Pull the target's total postings, last 12 full months and the 12 before (total across all industries, job boards left out); growth in %.
5. First-year cost per filled seat, local currency (editable model; show each line):
   - Build = training cost + lost output (months to proficiency ÷ 12 × feeder median × 50%) + pay step-up (target median minus feeder median, if positive; 0 without a feeder).
   - Buy = cost per external hire + ramp-up (3 months ÷ 12 × target median × 50%) + market premium (difficulty 5+: half the gap between the target's median and 90th percentile; else 0).
   Never invent a cost: write "not given".
6. Verdict, first match wins (editable defaults):
   a. Incomplete: a line is "not given", or a pay figure rests on under 30 salaries or Low confidence (show what you can).
   b. Build: Build at least 15% cheaper than Buy.
   c. Buy: Buy at least 15% cheaper than Build.
   d. Cost-neutral: decide on speed and risk.
7. Pressure flag: seats over 2% of the pool, difficulty 7+, or postings up 10%+. Over 5% of the pool, say hiring alone is unrealistic (editable).

OUTPUT
- Bottom line: 2 sentences: the cheaper route per seat, by how much, and the main risk.
- Recommended next step: one action (who, what, by when) and the figure behind it.
- "Cost per filled seat": Line | Build | Buy: each line, the total per seat and for all seats.
- "Market check": Measure | Value | Meaning: target and feeder median pay, difficulty (band, top driver), talent size, growth/yr (projected), postings growth.
- Gaps: Draup has no training prices or time-to-fill; the 50% factors are assumptions; check finance's loaded-cost rates.
- Detail: formulas with inputs; both posting windows.

RULES
- Base pay only: not bonus, equity or total compensation. The model is an estimate, not a budget.
- Show the Build total at half and double my months to proficiency.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, PLN"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Show how many salaries each figure rests on; under 30 is "indicative only".
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+, explained by its drivers.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Seats to fill] [Target role] seats in [Location], compare first-year cost per seat of reskilling [Feeder role] (training [Training cost per person], [Months to proficiency] months) with hiring, using Draup's pay, hiring difficulty, pool size and posting trend.
```

### Follow-ups

- Re-run the model with months to proficiency at [new figure] and a training cost of [new figure].
- Run "Reskilling path between two roles" from [Feeder role] to [Target role] in [Location] to check the training scope behind the cost.
- Compare the Buy cost in [Second location] to see whether hiring elsewhere changes the verdict.
- Draft a one-page memo for finance from this cost case. Check your Draup licence before publishing Draup data externally.

### Tips

- Ask finance for its loaded-cost factor before the meeting; replacing the model's 50% assumptions with their numbers makes the case theirs.
- Months to proficiency is usually the swing input: get an estimate from a manager who has trained people into the role before.
- A Build verdict with a pressure flag is often the strongest case: it is cheaper and hiring is getting harder.
- Base pay only: not bonus, equity or total compensation.

## AI skills to add to each role

- **id:** `skills-ai-skills-by-role`
- **What you get:** For two named roles, how much of each role's job postings now mention AI (this year vs last) and which AI tools and skills appear often enough to add to its role profile and learning path.
- **Use it when:** You are updating role profiles, competency frameworks or learning paths for specific roles and need to know which AI skills to add. Use "AI skills in non-tech job postings" to compare AI mentions across whole functions, and "Rising and fading skills for a role" for every skill shift in one role, not only AI.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Roles (e.g. Marketing Manager, Financial Analyst); Location (e.g. United States of America); AI terms (optional) (e.g. Generative AI, ChatGPT, Copilot, Prompt Engineering); Context (optional) (e.g. "updating Contoso Retail's role profiles and learning paths for 2027")

### Detailed prompt

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2 per pass, e.g. Marketing Manager, Financial Analyst]
- Location: [country or city, e.g. United States of America]
- AI terms (optional): [default: Generative AI, GenAI, Artificial Intelligence, Machine Learning, LLM, Large Language Model, Copilot, ChatGPT, Prompt Engineering, Agentic AI]
- Context (optional): [e.g. "updating Contoso Retail's role profiles and learning paths for 2027"]

STEPS
1. Resolve the roles and location to Draup's exact names; say which were used.
2. Windows: Recent = the last 12 full months; Previous = the 12 before. Print both.
3. For each role and window, count all postings and postings mentioning any AI term (the total across all industries, job boards left out, identical filters). AI share = AI-term postings ÷ all postings. Change = Recent minus Previous share (points) and the ratio Recent ÷ Previous.
4. For each role, Recent window only, pull the top 25 skills in its AI-term postings. Keep AI skills and AI tools (e.g. ChatGPT, Generative AI, Prompt Engineering); drop the role's ordinary skills. Flag a tool a term may have pulled in wrongly (e.g. a coding assistant matched by "Copilot" in a non-coding role) and keep it out of the verdicts. Skill share = its postings ÷ the role's Recent total postings.
5. Role verdict, first match wins (editable defaults):
   a. Too thin: under 500 postings in either window; rerun once at country or global level and label it.
   b. Mainstream: AI share 10%+.
   c. Emerging: AI share 3–9.9%.
   d. Early: under 3%.
6. Skill verdict per role, first match wins (editable defaults): Flagged (step 4); Add to profile = skill share 1%+; Watch = 0.3–0.99%; Not yet = under 0.3%.
7. Sanity-check the terms: if one term clearly pulls in unrelated postings, say which and suggest dropping it.

OUTPUT
- Bottom line: 2 sentences: how far AI has reached each role's postings and the one AI skill to add to profiles first.
- Recommended next step: one action (who does what, by when, e.g. "the L&D lead adds a generative-AI tools unit to the marketing path next quarter") and the share behind it.
- "AI in each role's postings": Role | AI share, recent | AI share, previous | Change (points) | Verdict.
- "AI skills to add": Skill | Role | Postings, recent | Skill share | Verdict. Up to 10 rows, Add to profile first.
- Gaps: a term match means the posting mentions AI, not that the job requires it; company boilerplate can mention AI; Draup doesn't measure AI use on the job; check with role owners which tools you license.
- Detail: both windows' counts per role, every AI item considered, flagged items.

RULES
- One posting counts once even if it names several terms: never add term counts together.
- Compare shares, never raw counts, across roles and windows: total postings move with the market.
- A skill outside the top 25 is "not in top 25", never zero.
- If IT-services, consulting and staffing employers hold over half a role's AI-term postings but under a third of its postings (editable default), show both AI shares, base the verdict on the one without them and say why: their postings often carry AI wording from company descriptions.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted), never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Roles] in [Location], show the share of job postings mentioning AI, last 12 months vs the previous 12, and which AI tools and skills appear often enough to add to each role's profile.
```

### Follow-ups

- Run the same check for [Third role] and [Fourth role].
- Draft the AI section of the [Role] profile from the Add-to-profile skills, with the share behind each line.
- Which companies in [Location] post most for [Role] with AI terms? In-house employers first, staffing firms flagged.
- Write a short note for role owners on the AI skills to add this year. Check your Draup licence before publishing Draup data externally.

### Tips

- Keep the AI terms specific: bare "AI" or "ML" often match unrelated words.
- Tool names (a chat assistant, a copilot) usually show up before broad skills; a profile can name the skill and list tools as examples.
- Run the check once a year with the same terms so the shares stay comparable.

## Industry-specific skills for a role

- **id:** `skills-industry-flavour`
- **What you get:** For one role, the skills employers in your industry ask for far more (or less) often than the wider market, so you know which modules to buy off the shelf and which to build in-house.
- **Use it when:** You are designing or refreshing a learning path for a role your industry shapes in its own way (e.g. cloud engineers at telecoms, data scientists at banks). Use "Same role, two markets" to compare two locations instead of two industries, "Compare our role with rivals' postings" for named competitors, and "Is our curriculum still current?" to rate existing modules.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Role (e.g. Cloud Engineer); Our industry (e.g. Telecommunications); Location (optional) (e.g. United Kingdom); Context (optional) (e.g. "our academy buys vendor courses and builds telecom modules in-house")

### Detailed prompt

```text
Act as my skills-curriculum analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the destination role your programme trains for, e.g. Cloud Engineer]
- Our industry: [e.g. Telecommunications]
- Location (optional): [country or city, e.g. United Kingdom; default: global]
- Context (optional): [e.g. "our academy buys vendor courses and builds telecom modules in-house"]

STEPS
1. Resolve the role, the industry and the location to Draup's exact names; say which were used. Use one of step 2's industry groups; map a sub-industry to its group (e.g. Pharmaceuticals → Life Sciences) and say so. An empty industry pull means a name mismatch, not zero: fix it and retry once.
2. Market baseline: pull the top 40 skills in job postings for the role in the location (last 12 months, job boards left out) and the role's total postings (the total across all industries in the same pull). Share = a skill's postings ÷ total postings.
3. Industry view: pull the top 25 skills in the role's postings from employers whose primary industry is my industry, same location and filters. Industry share = skill postings ÷ the industry's bucket total from step 2.
4. Thin check (editable defaults): if the industry has under 300 postings for the role in the location, or its top skill appears in under 100, rerun steps 2 and 3 at country or global level and label every figure with the level used.
5. Lift = industry share ÷ market share. A skill in the industry top 25 but outside the market top 40 gets "market share below X%", X being the 40th skill's share, and its lift is "at least" industry share ÷ X.
6. Merge true duplicates and drop non-skills; list both.
7. Classify each skill, first match wins (editable defaults):
   a. Thin: under 30 industry postings. Show it; draw no signal.
   b. Industry-specific: lift 1.5 or more.
   c. Less asked in our industry: lift 0.67 or less, and market share 10%+.
   d. Shared core: industry share 20%+ and lift between 0.67 and 1.5.
   e. Background: the rest.
8. For each Industry-specific skill, say in one line (your judgement) whether vendors usually teach it or it needs in-house content.

OUTPUT
- Bottom line: 2 sentences: how different the industry's version of the role is, and the one module to build in-house first. If the lifted skills are general tools, not domain skills, say so and that no in-house module is clearly justified; don't invent one.
- Recommended next step: one action (who does what, by when) and the lift behind it.
- "What our industry adds": Skill | Industry share | Market share | Lift | Class. Industry-specific first, up to 10 rows.
- "Shared core you can buy off the shelf": Skill | Industry share | Market share. Up to 8 rows.
- "Less asked in our industry": one line per skill with both shares.
- Gaps: postings show what employers ask for, not proficiency; industry follows the employer's primary industry, so IT-services firms serving it sit outside; check your vendor roadmap.
- Detail: both skill lists with counts, totals (incl. the untagged-industry share), merges, drops and the level used.

RULES
- Compare shares, never raw counts.
- A skill outside a list is "below top N", never zero.
- If the industry is a big share of the role's market (over 40%, editable default), say the comparison is muted and lifts will look small.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check the role, industry and place came back in each answer. A missing row means an unrecognised name or no data, not zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "% of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted); never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- Keep to about 550 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Role] in [Location], compare the skills employers in [Our industry] ask for with the whole market: which skills are industry-specific, which are shared core and which my industry asks for less.
```

### Follow-ups

- Run the same comparison for [Second role] in [Our industry] so both pathways share one in-house module list.
- Show which of the industry-specific skills are rising or fading in our industry's postings, last 12 months vs the 12 before.
- Build a reskilling path from [Feeder role] to [Role] that treats the industry-specific skills as wave 2.
- Turn the industry-specific list into a one-page brief for our learning vendors. Check your Draup licence before publishing Draup data externally.

### Tips

- Industry-specific skills are often where in-house content earns its cost; shared core skills are usually cheaper to buy from vendors.
- If your industry posts few roles in one country, the global comparison is often more stable and still tells you what to build.
- Run it for the destination role, not the feeder role: the point is what your people must learn for your version of the job.

## Keep the people we reskill

- **id:** `skills-reskilled-retention`
- **What you get:** A retention-pressure call for a cohort you are reskilling into a better-paid role: the pay step-up, how hard the role is to hire, which local employers post for it and whether they already recruit from you, with three levers to keep your graduates.
- **Use it when:** A reskilling cohort is about to finish, or you are budgeting a programme and finance asks what stops graduates leaving for higher pay. Use "Reskilling cost case for one role" for the cost per seat, "Talent flow for one function" for the full flow picture of a function, and "Will this offer compress our team?" to test the on-completion pay step against current staff.
- **Best for:** L&D & Skills, HR Business Partner, Total Rewards & Compensation
- **Time:** 4–6 min
- **Inputs:** Destination role (e.g. Site Reliability Engineer); Feeder role (e.g. Network Operations Engineer); Location (e.g. United Kingdom); Our company (e.g. northwindhealth.com); Planned pay after reskilling (optional) (e.g. GBP 52,000); Cohort (optional) (e.g. 25 people finishing in June)

### Detailed prompt

```text
Act as my reskilling-retention advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Destination role: [the role people are reskilled into, e.g. Site Reliability Engineer]
- Feeder role: [the role they come from, e.g. Network Operations Engineer]
- Location: [country or city, e.g. United Kingdom]
- Our company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Planned pay after reskilling (optional): [annual base, e.g. GBP 52,000]
- Cohort (optional): [e.g. 25 people finishing in June]

STEPS
1. Resolve both roles and the location; say which names were used. Find our company by website; if the match is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me.
2. Pay: base pay for both roles in one comparison (median, 10th–90th percentile, confidence, salaries). Step-up = destination median ÷ feeder median − 1. If I gave planned pay, Gap = planned pay ÷ destination median − 1, and versus the destination's 10th percentile (new joiners start low).
3. Destination role: hiring difficulty in the location (with drivers), talent size and growth/yr (projected).
4. Likely hirers: the top 20 companies posting for the destination role in the location (last 12 months, job boards left out). Drop boards still listed, merge name variants, tag each in-house, IT services or consulting, or staffing; keep the top 8 non-staffing employers (IT services and consulting stay in); if fewer than 8 remain, say so.
5. Our outflow: take the job family from the destination role's record; pull our talent flow in that family and location, top 10 companies by exits, with hires and exits. Drop our parent, subsidiaries and same-brand units. Under 30 moves in total: companies only.
6. Overlap: companies in both step 4's top 8 and step 5's list. Under 30 moves in step 5: overlap is "unknown", not zero.
7. Retention pressure, first match wins (editable defaults):
   a. Not enough data: pay is missing or indicative (Low confidence or under 30 salaries) and difficulty is missing.
   b. High: planned pay below the destination's 10th percentile, or difficulty High or Very High (5+), or 2+ overlap companies.
   c. Medium: step-up 20%+ with no planned pay given, or difficulty Moderate, or 1 overlap company.
   d. Low: the rest.
   Missing measures are "unknown", never zero.

OUTPUT
- Bottom line: 2 sentences: the cohort's retention pressure and its biggest driver.
- Recommended next step: one action (who does what, by when) and the number behind it.
- "Pull on the cohort": Measure | Figure | What it means. Rows: step-up, gap to planned pay, difficulty, pool and growth/yr (projected), overlap.
- "Employers most likely to call": Company | Postings, last 12 months | Type | Hires from us? Up to 8 rows.
- Three retention levers, each tied to one number.
- Gaps: Draup can't see your cohort, training agreements or internal moves; check your graduates' exits.
- Detail: pay rows, flow table, dropped companies.

RULES
- Never name individuals.
- Tie-in or repayment clauses depend on local law: suggest legal review; never recommend one as standard.
- A one-way flow of hundreds of moves to one company is likely a transfer: flag it, exclude it from overlap.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check both roles, the place and the company came back; a missing row means an unrecognised name or no data, not zero: retry once, else "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never use memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's exchange rate, the 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Keep to about 600 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
My cohort moves from [Feeder role] to [Destination role] in [Location]. Show the pay step-up, hiring difficulty, local employers posting for the role and whether they already hire from [Our company], then rate retention pressure.
```

### Follow-ups

- Test planned pay of [new figure] against the destination role's 10th–90th percentile and rerun the pressure call.
- Run "Will this offer compress our team?" for the on-completion pay step against our current [Destination role] staff.
- Show which career stage we lose most in this job family to the overlap companies.
- Draft a one-page note to the programme sponsor with the three levers and the numbers behind them.

### Tips

- Agreeing the on-completion pay step before the cohort starts often matters more than any tie-in clause.
- Banks and big tech often post heavily for cloud and reliability roles; if they top your list, an internal move into a stretch project can be a stronger retention lever than pay alone.
- Run it again three and six months after graduation with your own exits of programme graduates beside it.
- Base pay only: not bonus, equity or total compensation.

## Are we promoting faster than peers?

- **id:** `skills-promotion-pace-peers`
- **What you get:** For up to three levels of one job family, how much total experience people at each level have at your company against two peers (median years and share promoted early), with a Faster, Slower, Mixed or In line verdict per level for promotion calibration.
- **Use it when:** Before annual promotion calibration or a levelling review, or when leaders feel titles are inflating. Use "Turn our job levels into experience bands" to map your levels to market experience bands, "Career ladder for a job family" for pay and skills by rung, and "Skills by level for one role" for what employers ask for at each experience level.
- **Best for:** HR Business Partner, Total Rewards & Compensation, L&D & Skills
- **Time:** 2–4 min
- **Inputs:** Our company (e.g. fabrikam.com); Peers (e.g. litwareindustrial.com, alpineindustrial.com); Title family (e.g. software engineer); Levels (e.g. Engineer = no level word; Senior = senior; Lead = lead or principal); Early-promotion marks (optional) (e.g. Senior under 5 years, Lead under 8 years); Place (optional) (e.g. United States of America); Context (optional) (e.g. "we promote to Senior after about 4 years")

### Detailed prompt

```text
Act as my job-architecture and talent-review analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites, e.g. litwareindustrial.com, alpineindustrial.com — skip if you saved talent competitors]
- Title family: [the core words of the job title, e.g. "software engineer"]
- Levels: [up to 3, lowest first, each with the title word that marks it, e.g. "Engineer = no level word; Senior = senior; Lead = lead or principal"]
- Early-promotion marks (optional): [years below which a level counts as early, e.g. Senior under 5, Lead under 8; default as in the example]
- Place (optional): [one country, e.g. United States of America; default: worldwide]
- Context (optional): [e.g. "we promote to Senior after about 4 years"]

STEPS
1. Find each company by website. If the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Resolve the place.
2. Build one title filter per level: the title family plus that level's word. The lowest level excludes every higher level word plus intern, trainee, manager and director. Say which title words each level used.
3. For each company and level (at most 9 lookups), pull current profiles by total years of experience. Record profiles, median total years and the share below the level's early-promotion mark.
4. Companies use their own level words. A level with under 30 profiles at a company (editable default) is marked "level word may not be used here" and left out of the verdict: ask me for that company's word and offer to rerun. Every company under 100 profiles at a level (editable default): call its verdict directional.
5. For each level, compare our median with the peers' average median (years) and our early share with the peers' average (percentage points).
6. Verdict per level, first match wins: "Too thin" (we or both peers marked in step 4; one peer marked: compare with the other alone, say so); "Faster than peers" (our median 1+ year below the peer average and our early share 5+ points above it); "Slower than peers" (1+ year above and 5+ points below); "Mixed" (only one of the two); else "In line" (editable defaults). Medians are whole years, so a 1-year gap is the smallest that counts. The lowest level has no early mark: judge it on the median alone ("Less experienced" or "More experienced than peers" at a 1+ year gap, else "In line").
7. Step size: years between our lowest-level median and each higher level, against the same for each peer.

OUTPUT
- Bottom line: 2 sentences: whether we put people into each level with more or less experience than peers, and what it means for this year's calibration.
- Recommended next step: one action (who, what, by when) and the single figure behind it.
- "Experience at each level": Level | Us: median years (profiles) | Peer 1 | Peer 2 | Verdict. Lowest level first.
- "Early promotions": Level | Our early share % | Peer average % | Gap (points).
- Calibration notes: 3 bullets, each tied to one number.
- Gaps: public-profile titles and total experience, not your grades, promotion dates or performance; check time in grade in your HR system.
- Detail: title words per level, profile counts, shares by 0–4, 5–9, 10–14, 15+ years, step sizes.

RULES
- Title habits are not standards: when a peer's level word is rare, call the comparison weak, not faster or slower.
- Never pair these profile counts with talent size or headcount.
- Use the figures for calibration discussion, not individual promotion decisions.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check every company and place came back in each answer: a missing row means an unrecognised name or no data, not zero; say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- People data is aggregate only: counts by employer, title, location or experience; never individuals' names, profiles or contact details; never infer protected traits.
- Keep to about 450 words including tables, with at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For [Title family] at [Our company] vs [Peers], show median total experience and early-promotion share at each of [Levels], with a verdict per level for promotion calibration.
```

### Follow-ups

- For the level marked Faster or Slower, compare the median years in current title for us and the larger peer.
- Rerun with each peer's own level words (for example standard, advanced, principal) and say whether the verdicts change.
- Run the same check for our second job family and show both in one table.
- Turn the calibration notes into a one-page brief for the promotion committee.

### Tips

- Find a peer's level words by looking at its job ads or career pages before you run this; ladders differ a lot between companies.
- Use a country when your division is concentrated in one: experience at a level often differs between countries within the same company.
- Treat a one-year gap as a prompt for discussion, not a rule change: profile titles lag promotions by months.

## Quarterly check on our reskilling pathways

- **id:** `skills-pathway-check`
- **What you get:** A quarterly health check on up to three reskilling pathways in one place: the pay step-up, how hard the destination role is to hire and whether its demand is holding against the whole market, with a Keep investing, Hold steady or Rethink verdict for each and a retention flag where graduates will be in demand.
- **Use it when:** Every quarter before the L&D or reskilling steering committee, or when a cohort is about to start and you want to confirm the destination role still makes sense. Use "Reskilling path between two roles" to design one pathway's skills bridge, "Map our shift to future roles" for the annual portfolio decision, and "Keep the people we reskill" for a cohort's retention risk.
- **Best for:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Pathways (e.g. Network Operations Engineer → Site Reliability Engineer (SRE); Telecom Field Technician → Network Engineer); Location (e.g. India); Last quarter's table (optional) (e.g. paste last quarter's Pathway health table); Context (optional) (e.g. 40 people in the SRE cohort)

### Detailed prompt

```text
Act as my reskilling-programme analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Pathways: [up to 3 "from role → to role" pairs, at most 5 distinct roles, e.g. Network Operations Engineer → Site Reliability Engineer (SRE); Telecom Field Technician → Network Engineer]
- Location: [one country or city where the people sit, e.g. India]
- Last quarter's table (optional): [paste it]
- Context (optional): [e.g. "40 people in the SRE cohort"]

STEPS
1. Resolve every role (brackets included) and the location; say which names were used. If a title isn't a Draup role, use the nearest role and say so.
2. Pay: pull base pay for all distinct roles in one request: median, 10th–90th percentile, currency, confidence, salaries. Placeholder = two or more roles with the identical median, 10th percentile equal to the 90th, or Low confidence; under 30 salaries = "indicative only". City placeholder: retry once at country level.
3. Step-up = destination median ÷ source median − 1, as a %; "unknown" (say why) if either side is a placeholder or indicative only.
4. Difficulty: pull hiring difficulty for all distinct roles (one request), 0–10 with band.
5. Demand: per role (one request each, never combined), pull monthly postings for the last 24 complete months and re-sort by month. The monthly view can't exclude job boards; keep the baseline on that basis. Momentum = last 12 months ÷ previous 12 − 1.
6. Market baseline: monthly postings in the location, no role filter, same 24 months (one request), split into the two windows. Relative momentum = role momentum − market momentum, in points.
7. Verdict per pathway, first match wins (editable defaults):
   a. Not enough data: destination under 100 postings in the last 12 months, or no difficulty score.
   b. Rethink: destination relative momentum −15 points or lower.
   c. Keep investing: destination relative momentum 0 or higher, or 10+ points better than the source's.
   d. Hold steady: the rest.
   Separately, flag "Watch retention" where step-up is 40%+ and destination difficulty 5+ (graduates will be sought). An "unknown" step-up never gets the flag; never drop a pathway.
8. If I pasted last quarter's table, flag verdict changes and moves of 5+ points.

OUTPUT
- Bottom line: 2 sentences: which pathways still make sense, which need a rethink, and what it means for next cohorts.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Pathway health": Pathway | Pay step-up | Destination difficulty (band) | Destination vs source relative momentum | Verdict (+ retention flag). One row per pathway, Rethink first.
- "Role signals": Role | Median base pay (salaries, confidence) | Difficulty | Postings, last 12 months | Momentum vs market.
- What changed since last quarter (if pasted): one line per change.
- Gaps: no data on your cohorts, internal moves or retention; postings show external demand, not internal openings. Check placement rate and graduate leavers. Save this table each quarter.
- Detail: monthly postings per role, the market baseline and both windows.

RULES
- A whole-market fall is not a pathway problem: always judge momentum against the market baseline.
- Difficulty scores within 0.3 are a tie.
- Higher destination difficulty raises value and retention risk: say both.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role and place came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 complete months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Check one location at a time.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Check my reskilling pathways [Pathways] in [Location]: pay step-up, destination hiring difficulty, postings momentum of each role against the whole market, and a Keep investing / Hold steady / Rethink verdict per pathway, plus a retention flag.
```

### Follow-ups

- For any pathway flagged Watch retention, run "Keep the people we reskill" with our cohort size.
- For the pathway marked Rethink, run "Destination roles for an exposed role" for its source role to find a better destination.
- Run "Rising and fading skills for a role" for each destination role so the curriculum keeps up.
- Turn the Pathway health table into one slide for the steering committee.

### Tips

- Use the country rather than a city unless the city has plenty of postings for every role; pay for hybrid telecom roles is often thin at city level.
- Keep the same pathways and location every quarter and paste the last table in: the change is usually more useful than the level.
- A destination cooling with the whole market rarely justifies cancelling a cohort; a destination cooling faster than the market often does.

## Behavioural skills for a role move

- **id:** `skills-behavioural-shift`
- **What you get:** The behaviours a destination role asks for that the current role doesn't, from shares of real job postings, with the one to build first and a learning format for each.
- **Use it when:** You are designing the non-technical modules of a reskilling pathway or a manager's coaching plan for people changing roles (e.g. network operations into site reliability). Use "Reskilling path between two roles" for the technical skill bridge between the same two roles, and "Skills employers ask for in postings" for one role's skills without a comparison.
- **Best for:** L&D & Skills, HR Business Partner
- **Time:** 2–4 min
- **Inputs:** From role (e.g. Network Operations Engineer); To role (e.g. Site Reliability Engineer (SRE)); Location (e.g. United Kingdom); Our industry (optional) (e.g. Telecommunications); Context (optional) (e.g. "40 NOC engineers start the cloud pathway in March")

### Detailed prompt

```text
Act as my behavioural-skills analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- From role: [the role people hold today, e.g. Network Operations Engineer]
- To role: [the role they are moving into, e.g. Site Reliability Engineer (SRE)]
- Location: [country or city, e.g. United Kingdom; default: global]
- Our industry (optional): [e.g. Telecommunications, to check the To role inside our industry]
- Context (optional): [e.g. "40 NOC engineers start the cloud pathway in March"]

STEPS
1. Resolve both roles, the location and the industry to Draup's exact names; say which were used.
2. Window: the last 12 full months; print it.
3. For each role, pull the top 25 behavioural (soft) skills named in job postings in the location (job boards left out) and the role's total postings (the total across all industries). Share = postings naming the skill ÷ the role's total postings. If either role has under 100 postings, rerun that role at country level (or global) and label it.
4. Clean both lists before comparing: drop language wording (e.g. "Conversational Proficiency"), "Improvisation", items that are really technical in these roles (e.g. "Networking" in network roles) and anything that is not a behaviour; merge true synonyms only. List every drop and merge under Detail.
5. Classify each To-role skill, first match wins (editable defaults):
   a. Thin: under 5% of To-role postings or under 30 postings: context only, never a call.
   b. New for the move: not in the From role's cleaned top 25 and in 10%+ of To-role postings.
   c. Step up: To share at least 10 points above the From share (outside the From top 25: From = "under X%", X = that list's lowest share; gap from X).
   d. Carry over: the rest.
6. Less emphasised: From-role skills in 15%+ of its postings that are absent from the To list or at least 10 points lower.
7. Industry check (only if I gave one): repeat step 3 for the To role inside that industry (main industry only; total from step 3). Under 100 postings: skip and say so; otherwise flag New or Step-up skills whose share differs by 10+ points.
8. For the top 3 New or Step-up skills, suggest one learning format each (e.g. on-call simulations, pairing, peer review, coaching circles), labelled as your judgement.

OUTPUT
- Bottom line: 2 sentences: how big the behavioural shift is and the one behaviour to build first.
- Recommended next step: one action (who does what, by when) and the share gap behind it.
- "Behavioural shift": Skill | From share | To share | Gap (points) | Call. Up to 10 rows, New and Step up first, by To share.
- "Less emphasised in the new role": up to 3 lines with both shares.
- "Learning formats": one line per top-3 skill (your judgement).
- Gaps: postings name behaviours loosely and say nothing about proficiency; Draup has no assessment or 360 data; check with To-role hiring managers.
- Detail: both cleaned lists with shares, drops, merges and totals.

RULES
- Compare shares, never raw counts, and call gaps under 10 points "no meaningful difference".
- Take behavioural skills from job postings (counted), never from a role description's behaviour list.
- These are what employers ask for, not traits of the people in either role: never describe a group's personality.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare the behavioural skills in job postings for [From role] and [To role] in [Location] over the last 12 months: shares of postings, behaviours new or stepping up in the new role, and a learning format for the top three.
```

### Follow-ups

- Run the same comparison for the stepping-stone role from "Reskilling path between two roles" (or name one: [Stepping-stone role]).
- Turn the top three behaviours into a one-page coaching guide for managers of people in the pathway.
- Repeat the comparison at global level and tell me which gaps hold in both views.
- Write three behavioural interview questions for the To role that test the New-for-the-move skills.

### Tips

- Run "Reskilling path between two roles" first, then this one, so the pathway covers both the technical and the behavioural side.
- Small gaps are noise: posting wording varies by employer, so act on the New and Step-up rows, not on every difference.
- Behaviours often grow best on the job: pair the top one with a live-work format such as shadowing an on-call rotation.

## Staff our academy's trainers and designers

- **id:** `skills-academy-faculty`
- **What you get:** A hire, borrow or partner call for each academy seat (subject trainers, learning designers) from trainer pool sizes, the pay gap to practitioners and the training providers already employing subject trainers.
- **Use it when:** You are setting up or expanding an internal academy and must decide who teaches: hire instructors, use internal experts or bring in a training provider. Use "How peers invest in learning" to see which learning partners peer companies actually use, and "Build or buy each skill" when the question is the learners' skills rather than the faculty.
- **Best for:** L&D & Skills, HR Business Partner, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Location (e.g. United Kingdom); Subject skills (e.g. Kubernetes, Amazon Web Services (AWS), Microsoft Azure); Practitioner role (e.g. Site Reliability Engineer (SRE)); Delivery roles (e.g. Technical Instructor, Instructional Designer); Seats needed (optional) (e.g. 3 subject trainers, 2 designers); Context (optional) (e.g. "cloud academy opens in Q2")

### Detailed prompt

```text
Act as my academy capability planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Location: [where the academy delivers, e.g. United Kingdom]
- Subject skills: [up to 3 skills the faculty must teach, e.g. Kubernetes, Amazon Web Services (AWS), Microsoft Azure]
- Practitioner role: [role learners train for, e.g. Site Reliability Engineer (SRE)]
- Delivery roles: [default: Technical Instructor, Instructional Designer]
- Seats needed (optional): [e.g. 3 subject trainers, 2 designers]
- Context (optional): [e.g. "cloud academy opens in Q2"]

STEPS
1. Resolve the location, skills and roles.
2. For each delivery role, pull its postings by industry (last 12 months, job boards left out). If over half sit in education, government or unclassified postings, flag "broad or vocational pool" (editable default).
3. Pools: talent size for the delivery and practitioner roles (one lookup), then the instructor pool requiring any subject skill. Subject share = filtered ÷ base estimate. Under 30 profiles behind it: "too thin to size"; no profile count: say so, indicative.
4. Pay: one comparison of median annual base pay, delivery roles vs practitioner. Practitioner premium = practitioner median ÷ Technical Instructor median − 1.
5. Who employs subject trainers: the top 15 employers posting delivery roles with any subject skill. Type each: training provider; school or community-skilling body (context only); recruiter (flag, never a partner); employer training its own people.
6. Route each seat type, first match wins (editable defaults):
   a. Unknown: pool or pay missing.
   b. Subject trainers, practitioner-led: subject share under 5% or too thin to size. Internal experts teach with a designer, or a step-5 provider delivers. Premium 40%+ (both medians on 30+ salaries): add "hiring these trainers means near-practitioner pay; consider part-time internal faculty".
   c. Subject trainers, hire: the rest.
   d. Designers, hire in-house: pool at least 10 times the seats needed (or 500+ if I gave no seats) and pay confidence Medium or High.
   e. Designers, contract: the rest.
7. Partner longlist: providers from step 5 with 3+ postings (editable default).

OUTPUT
- Bottom line: 2 sentences: hire, borrow or partner per seat type, and the deciding number.
- Recommended next step: one action (who does what, by when) and the data point behind it.
- "Delivery bench": Role | Pool (95% range; growth/yr, projected) | With subject skills | Median base pay (local, USD) | Route.
- "Who employs subject trainers": Employer | Type | Postings (12 months). Up to 8 rows, training providers first.
- "Practitioner premium": one line with both medians and the gap.
- Gaps: Draup has no trainer quality, day rates or provider prices; get quotes.
- Detail: industry mix per role, filtered estimates, pay range, salary count and confidence per role, every employer typed.

RULES
- Employer rows are postings, not headcount: never rank providers by size.
- Under 30 salaries behind a median is indicative only and never decides a route.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which filters were applied.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking.
- Keep to about 550 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
For an academy in [Location] teaching [Subject skills] to future [Practitioner role]s: size the trainer and designer pools, the share with the subject skills, pay against practitioners, who employs subject trainers, and hire, borrow or partner per seat.
```

### Follow-ups

- Run the same check for a second delivery city and tell me where trainers are easier to hire.
- Profile the top two training providers from the list (who they are, size and hiring trend), using "Vet a staffing, RPO or IT vendor" as the template.
- Draft a part-time internal faculty proposal for our practitioners, using the practitioner premium as the case.
- Which certifications do postings for the practitioner role ask for most? I want the faculty to hold them.

### Tips

- General instructor roles often include vocational and further-education teaching: read the subject-skills column, not the headline pool.
- When the pay gap to practitioners is large, a blend of internal experts and one full-time designer is often cheaper than hiring subject trainers.
- Training providers that post many subject-trainer roles are both your competition for trainers and candidate delivery partners.
