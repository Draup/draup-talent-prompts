# Industry talent outlook

How an industry is hiring: league tables, monthly trends, hiring mix, growers and shrinkers, startups, hard-to-fill roles, pay in two countries and a board-ready outlook.

## Industry talent snapshot

- **id:** `industry-snapshot`
- **What you get:** A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- **Use it when:** Starting an industry-level conversation with leadership, entering a new industry, or refreshing your view of a sector you hire from. Use "Compare two industries for talent" when you are choosing between two sectors, "Fastest-growing companies in an industry" to go deep on the growers, "Compare an industry in two countries" for one industry side by side in two countries, and "Industry talent outlook for the board" when the answer goes into a board pack.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Location Strategy & GCC
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Medical Devices); Country for hiring figures (optional) (e.g. Germany); Context (optional) (e.g. we are Northwind Health, a hospital group hiring service engineers)

### Detailed prompt

```text
Act as my industry talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Medical Devices]
- Country for hiring figures (optional): [full country name, e.g. Germany; default: global; company lists stay global]
- Context (optional): [e.g. "we are Northwind Health, hiring service engineers"]

STEPS
1. Resolve [Industry] and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Hiring volume: pull job postings by industry for the 12 most recent full months and the 12 before (job portals excluded; in the country if given). In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Report the industry's postings, change and share of that baseline, plus the market's change.
3. Departments: up to 25 departments behind the industry's postings (latest 12 months); shares of all tagged postings.
4. Employers, two ways: (a) Draup's list of the industry's biggest employers by Draup-tracked workforce; (b) the top 20 posters in the industry (latest 12 months, country if given), keeping 10 after removing staffing firms. Note who is big but posting little, or the reverse.
5. Growers and shrinkers: pull Draup's fastest-growing and fastest-shrinking company lists for the industry. After the rules below, keep the top 8 of each by people added or lost.
6. Startups: keep Draup's top 8 startups for the industry by momentum score.

OUTPUT
- Bottom line: 2 sentences: is the industry heating or cooling against the market, and what it means for my plan.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Market pulse": Measure | Value | Window. Rows: industry postings, change, market baseline change, share of baseline, top 3 departments with shares.
- "Who matters": Company | Why listed (biggest employer, top poster, grower, shrinker, startup) | Figure with unit. Up to 10 rows.
- Gaps: company lists have no country filter; postings are demand, not hires; a shrinker may reflect a sale or acquisition, not cuts.
- Detail: top 10 employers and posters; growers and shrinkers (Company | Previous -> Current | People | %); startups; flagged rows.

RULES
- Flag and exclude growers with previous headcount under 100 or growth above 150% (editable defaults): usually a spin-off, rename or re-tagging.
- Flag conglomerates, companies mainly in another industry and service providers to it (contract research, contract manufacturing, IT services).
- Call the industry "outperforming" only if its posting change beats the market's by 3 percentage points or more (editable default). Over 30% of all postings unassigned: say industry figures cover only part of the market.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Talent snapshot of [Industry]: postings this year vs last against the industry-tagged market, biggest employers and posters, top 8 growers and shrinkers by people added or lost, top startups, departments hiring most. Flag implausible entries.
```

### Follow-ups

- Run "Fastest-growing companies in an industry" for this industry and show which roles the top growers post most.
- Repeat the snapshot for [Second industry] and put the two market pulse tables side by side.
- Which of the biggest employers post the most for [Role] in [Country]?
- Turn this into a five-bullet industry briefing for our leadership offsite.

### Tips

- Read an industry's posting change against the whole market: when overall hiring is cooling, a small fall can still mean the industry is gaining share.
- Growth lists lean towards small and mid-size firms, so a well-known giant can be hiring heavily without appearing there; look for it in the top posters list.
- Add a country to see local hiring volume; the company lists stay global.

## Which industries are hiring more

- **id:** `industry-league-table`
- **What you get:** Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.
- **Use it when:** Annual planning, choosing which sectors to recruit from or build desks for (agencies), or showing leadership whether a slowdown is your industry or the whole market. Use "Which industries hire for a skill" when you start from one skill or role, "Industry talent snapshot" for a deep look at one industry, and "Industry hiring month by month" when you need one industry's monthly slope.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Market (e.g. India); Our industry (optional) (e.g. Insurance); Context (optional) (e.g. we are Northwind Health and want to know which sectors our engineers are being pulled into)

### Detailed prompt

```text
Act as my labour-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Market: [a full country name or a metro, e.g. India; or "worldwide"]
- Our industry (optional): [e.g. Insurance]
- Context (optional): [e.g. "we are Northwind Health and want to know which sectors our engineers are being pulled into"]

STEPS
1. Resolve [Market] and [Our industry] to Draup's exact names and say which were used.
2. Pull job postings by industry for the 12 most recent full months and for the 12 before, job portals excluded, narrowed to [Market]. In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards); Professional Services is still ranked as an industry.
3. For each industry work out: postings now, change on the year (%), change against the market (the industry's change minus the market's, in percentage points), share of industry-tagged postings now and the change in that share (percentage points).
4. Label each industry, checked in this order, first match wins (editable defaults): "Small base" if it held under 0.1% of the market's postings in the earlier window (kept out of the rankings); "Gaining" if it beats the market by 5 points or more; "Losing" if it trails by 5 points or more; "Holding" otherwise.
5. If [Our industry] is given: show its rank by size and by change against the market. Then pull the top 6 departments behind postings in [Our industry] and in the 2 largest "Gaining" industries (latest 12 months) and name the departments they share, where competition for our people will be hardest.

OUTPUT
- Bottom line: 2 sentences: is hiring in [Market] growing or shrinking overall, which industries are taking share, and what that means for my plan or desks.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Industries gaining share": Industry | Postings (last 12 months) | Change | vs market (pts) | Share now. Top 8 by change against the market.
- "Industries losing share": same columns, the 5 furthest behind the market.
- "Where we sit" (only if Our industry is given): rank by size, change, change against the market, and the shared departments with the top 2 gainers on 2 lines.
- Gaps: an industry here is the employer's main industry (a bank's technology team counts as banking); postings are demand, not hires; one large employer can swing a small industry.
- Detail: the full table for both windows; in a note, the unassigned share and the all-postings change.

RULES
- Unassigned postings are never ranked; if they are above 30% of all postings (editable default), say industry figures describe only part of the market.
- If more than half of the ranked industries come out "Gaining", say the baseline is unusually weak and name what drives it.
- Mark IT Services, Professional Services and Product Engineering Services as "supplier": their postings often staff work for clients in other industries.
- For any industry whose change is beyond ±25% (editable default), say a few employers may drive it and offer to check its top posters.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and city to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "change vs market, percentage points"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Rank every industry in [Market] by job postings, last 12 months vs prior 12: change, change vs the industry-tagged market, share. Show gainers and losers, and where [Our industry] sits and who it competes with.
```

### Follow-ups

- Show the top 5 posting employers in the fastest-gaining industry, with staffing firms flagged.
- Run "Industry talent snapshot" for the industry gaining most share.
- Repeat this league table for [Second market] and show which industries gain in both.
- Write a short note for our leadership team explaining whether our hiring slowdown is industry-specific or market-wide.

### Tips

- A falling industry can still be gaining share when the whole market is cooling; the 'vs market' column is usually the one leaders need.
- Agencies: industries that are both large and gaining share are the safest new desks; fast growth on a small base is a test-and-learn bet.
- Run it for a country rather than worldwide when your hiring is local; industry mixes differ a lot between markets.

## Fastest-growing companies in an industry

- **id:** `industry-growers`
- **What you get:** The companies adding people fastest in an industry, cleaned of spin-off and re-tagging artefacts, with how much each is posting, the roles they hire most and which of them post for your role, so you know who will compete hardest for your talent (or, for agencies, who to approach).
- **Use it when:** You want to know which companies will compete hardest for your people next year, or (agencies) which growing companies to approach. Use "Shrinking companies in an industry, and why" for the opposite list, and "Startups competing for talent in a city" for young companies in one place.
- **Best for:** Talent Acquisition Leader, Workforce Planner & People Analytics, CHRO & HR Leadership, Recruiter & Sourcer
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Aerospace & Defense); Role focus (optional) (e.g. Electrical Engineer); Country for postings (optional) (e.g. United States of America); Context (optional) (e.g. we are Fabrikam Manufacturing, losing engineers to defence-tech firms)

### Detailed prompt

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Aerospace & Defense]
- Role focus (optional): [a role you hire, e.g. Electrical Engineer]
- Country for postings (optional): [full country name, e.g. United States of America; default: global]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, losing engineers to defence-tech firms"]

STEPS
1. Resolve [Industry], [Role focus] and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull Draup's list of companies with the fastest headcount growth in [Industry] (Draup-tracked workforce before and now; period not stated). Clean it with the rules below; list flagged rows.
3. Rank the rest by people added (current minus previous) and keep the top 10 (editable default).
4. Pull job postings for the latest 12 months for those 10 companies by name (country if given). Keep rows matching the company, merge variants of it and drop unrelated look-alikes.
5. Pull the top 20 job titles across the 5 companies with the most postings. Merge seniority and spelling variants and keep the top 8 roles.
6. If [Role focus] is given: pull the top 20 companies posting for that role within [Industry] (latest 12 months, job portals excluded, same country), keep 10 after removing staffing firms, and mark growers.
7. Tag each grower: in-house employer; supplier (IT services, consulting, contract research or manufacturing); or staffing.

OUTPUT
- Bottom line: 2 sentences: who is adding talent fastest, what they hire, and what it means for my retention or recruiting.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Growers that matter for talent": Company | Workforce previous -> current | People added | Postings (12 months, country if given) | Type. Top 10 by people added.
- "Roles they hire most": Role (variants merged) | Postings (12 months, top 5 growers combined). Top 8.
- "Who posts for [Role focus]" (only if given): top 5 with growers marked.
- For agencies: one line naming the 3 growers likeliest to buy recruiting help (fast growth, many postings).
- Gaps: no stated period for headcount change; workforce counts are people Draup tracks, not reported headcount; postings include reposts and multi-location ads.
- Detail: flagged rows with reasons; growers 11-20.

RULES
- Flag and leave out of the ranking any row with previous headcount under 100 or growth above 150% (editable defaults), and any division of a larger group that jumps sharply: usually a spin-off, reorganisation or re-tagging.
- Flag companies whose main business is outside [Industry].
- Never divide postings by headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, role, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- Company headcount comes in two forms (reported headcount vs people Draup tracks): say which one you show and never compare across them.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Fastest-growing companies in [Industry], artefacts removed: people added, postings last 12 months, roles they hire most, and who posts for [Role focus]. Tag each as in-house employer, supplier or staffing firm.
```

### Follow-ups

- Run "Who we lose to and hire from" for our company and check whether any of these growers appear.
- For the top 3 growers, show the cities where they post most for [Role focus].
- Draft a two-paragraph retention briefing for our engineering leaders on these growers.
- Agencies: write a 90-word introduction email to the fastest-growing in-house employer, built only from these figures. Check your Draup licence before publishing Draup data externally.

### Tips

- Rank by people added, not percentage: a firm going from 200 to 400 matters less to your pipeline than one adding 3,000.
- If a well-known name shows an implausible jump, it is often a reorganisation inside a group; check the news before treating it as a hiring surge.
- Add a Role focus to see which growers actually post for the people you employ.

## Shrinking companies in an industry, and why

- **id:** `industry-shrinkers`
- **What you get:** The companies in an industry whose workforce is falling, plus large employers announcing cuts, each with its likely cause (layoffs, sale of a business, merger, closure or unexplained) and a talent-release rating, so you can tell real talent supply from paper changes.
- **Use it when:** Before a sourcing push into an industry, when a sector is in the news for cuts, or to brief leaders on where talent is being released. Use "Layoff tracker for an industry or region" for a full layoff ledger, "Talent affected by recent layoffs" when you are sourcing one role in one place, and "Fastest-growing companies in an industry" for the growers.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Telecommunications); Region for news (optional) (e.g. United Kingdom); News window (optional) (e.g. 90 days); Context (optional) (e.g. we are Contoso Retail building a network-engineering team)

### Detailed prompt

```text
Act as my talent-supply analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Telecommunications]
- Region for news (optional): [a country or region, e.g. United Kingdom; default: global]
- News window (optional): [default 90 days, maximum 365]
- Context (optional): [e.g. "we are Contoso Retail building a network-engineering team"]

STEPS
1. Resolve [Industry] and the region to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull Draup's list of companies with the fastest headcount decline in [Industry] (previous and current Draup-tracked workforce; period not stated). Keep the top 12 by people lost (previous minus current).
3. Pull layoff news for [Industry] over the window (region if given). Merge the same event across outlets; drop items where the tagged company is not in the headline or highlights. For each event note jobs cut as reported, functions or sites, timing (immediate, phased, voluntary) and date captured.
4. For up to 3 of the biggest decliners with no layoff story, check each company's news over the last 12 months (one per lookup) for a sale, merger, acquisition, insolvency or closure.
5. Give every company one cause: Layoffs or restructuring; Sold or spun off a business; Merged or acquired; Insolvency or closure; Unexplained (checked, no news found); Not checked (no rating).
6. Talent-release rating (editable defaults): High = layoffs or closure with 500+ jobs as reported, or a decline of 20% or more caused by layoffs; Medium = smaller layoffs, or an unexplained decline of 15% or more; Low = a sale, spin-off or merger (people moved with the business) or a voluntary scheme only. No job number reported: Medium, marked "size not reported".

OUTPUT
- Bottom line: 2 sentences: where talent is genuinely being released and how soon, and what it means for my hiring.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Where talent is being released": Company | Decline (people and %, period not stated) or cut as reported (date) | Cause | Functions or sites | Release rating. Top 10, mixing list companies and news-only large employers, High first.
- "What it means": 3 bullets: where to source first, where competition for talent should ease, and how to approach people (lead with the opportunity, not the cuts).
- Gaps: announced cuts are plans, not completed exits; Draup has no list or dates of affected individuals; the decline list is global and rarely shows the largest employers, so news fills that gap; with a region, put list companies from elsewhere in Detail.
- Detail: stories dropped as duplicates, mis-tags or re-dated; the full decline list with causes.

RULES
- If sources give different job numbers for the same event, show the range and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, region and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs cut as reported, captured Nov"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Never list, search for or describe named individuals: counts only, with respectful wording about affected employees.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Who is shrinking in [Industry] and why: Draup's declining-headcount list plus [News window] of layoff news, each company tagged layoffs, sale, merger, closure or unexplained, with a High/Medium/Low talent-release rating.
```

### Follow-ups

- Run "Talent affected by recent layoffs" for [Role] in the region of the High-rated company.
- Extend the news window to 365 days and show which companies have cut more than once.
- For the High-rated companies, which cities hold the most of their workforce?
- Draft an 80-word outreach note for network engineers at restructuring telecom companies that never mentions the layoffs. Check your Draup licence before publishing Draup data externally.

### Tips

- Phased programmes can run for years; many affected employees are still in post and open to a low-pressure conversation.
- A big percentage drop at a mid-size firm is often a sale of one division; the news check usually tells you within a minute.
- Agencies: a High rating in a function you place is often a short window, so move early.

## Fast-growing tech and the skills it needs

- **id:** `industry-tech-skills`
- **What you get:** The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.
- **Use it when:** Planning L&D investment, refreshing job architecture, or checking whether your skills strategy keeps pace with your industry. Use "Rising and fading skills for a role" when you start from one role, and "AI hiring in my industry or company" when the question is only about AI.
- **Best for:** L&D & Skills, Workforce Planner & People Analytics, CHRO & HR Leadership
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Insurance); Technology focus (optional) (e.g. data and AI platforms); Country for postings (optional) (e.g. United Kingdom); Context (optional) (e.g. our claims teams move to a new cloud data platform next year)

### Detailed prompt

```text
Act as my skills strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Technology focus (optional): [e.g. data and AI platforms; default: all workforce-relevant technology]
- Country for postings (optional): [full country name, e.g. United Kingdom; default: global]
- Context (optional): [e.g. "our claims teams move to a new cloud data platform next year"]

STEPS
1. Resolve [Industry] and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull Draup's list of the fastest-growing technology products in [Industry] (ranked by companies newly adopting each). Clean it: drop generic rows, website plumbing (fonts, web libraries, browser add-ons), labels that are not products, and duplicate names. Keep the 8 products most relevant to workforce skills (narrowed to [Technology focus] if given).
3. Group the 8 into up to 5 capability themes (e.g. AI assistants; cloud data platform; automation). Name the skills and roles each implies; check up to 6 skill names against Draup's skill list and say which matched (no match = "product skill").
4. For the 3 products that best represent the themes (editable default), pull job postings that name the product, by industry, for the 12 most recent full months and the 12 before (job portals excluded; country if given). Read [Industry]'s postings and change, and note the 2 industries posting most for it.
5. Call each theme, checked in this order (editable defaults; rank industries without the suppliers): Build if [Industry]'s postings naming its product grew under 10% or [Industry] ranks below 15th for it (upskill your own staff first); Hire if they at least doubled and [Industry] ranks in the top 5 (competition is rising); Watch otherwise, including products with no earlier postings (mark "new").

OUTPUT
- Bottom line: 2 sentences: which technologies are reshaping skills here and whether to hire or build for them.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Technologies to plan for": Theme | Products | Skills and roles implied | Industry postings naming it (last 12 months, change) | Call. Up to 5 rows; unchecked themes say "not checked".
- "Where the experienced people are": one line per checked product: the 2 industries posting most for it, with counts.
- Gaps: the adoption list counts companies adopting, not users; postings name tools less often than teams use them; pair this with your own skills inventory.
- Detail: the cleaned product list with adoption counts; dropped items.

RULES
- Adoption counts rank products against each other only; never present them as user numbers or market share.
- Never infer a skills gap from adoption alone; postings show competition for people.
- Mark IT Services, Professional Services and Product Engineering Services as suppliers: their staff are often deployed to clients.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country, skill and product to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, skill and product I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings naming the product, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Technology and tool lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Fastest-growing technologies in [Industry], cleaned and grouped into themes, with the skills and roles they imply, industry postings naming each (last 12 months vs prior 12) and a hire, build or watch call.
```

### Follow-ups

- For the theme marked Hire, run "Which roles need this skill" for its main skill.
- Turn the Build themes into a 6-month learning plan outline for our claims and underwriting teams.
- Check two more products from the cleaned list: [Product 1] and [Product 2].
- Which of our industry's biggest employers post most for the Hire theme's product?

### Tips

- Tools spreading through an industry often reach job postings later; a Build call today is usually cheaper than a Hire call later.
- If the list is dominated by office and AI-assistant tools, add a Technology focus to surface the specialist platforms.
- The industries posting most for a product are good places to recruit experienced users from.

## Industry priorities and workforce impact

- **id:** `industry-priorities`
- **What you get:** What companies in an industry are focused on, filtered to HR and the functions you choose, turned into workforce implications (roles, skills, capacity) and checked against whether the industry's hiring by department actually backs them.
- **Use it when:** Preparing a CHRO strategy session, advising a business unit, or framing next year's workforce plan with an outside-in view. Use "People priorities of our industry's biggest employers" for dated HR priorities of named peers, "What a company's strategy means for talent" for one company, and "Industry shifts that change our plan" when the question is about demand for your critical roles.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Industry (e.g. Hospitals & Healthcare Services); Functions to cover (e.g. IT and Healthcare Operations (Human Resources is always included)); Country for hiring check (optional) (e.g. United States of America); Context (optional) (e.g. we are Northwind Health, a 12-hospital group planning next year's workforce)

### Detailed prompt

```text
Act as my workforce strategy adviser. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Hospitals & Healthcare Services]
- Functions to cover: [1–3 departments, e.g. IT and Healthcare Operations; Human Resources is always included]
- Country for hiring check (optional): [full country name, e.g. United States of America; default: global]
- Context (optional): [e.g. "we are Northwind Health, a 12-hospital group planning next year's workforce"]

STEPS
1. Resolve [Industry], the functions (Draup's department names, e.g. "IT", "Human Resources") and the country, and say which names were used. Use a top-level industry (e.g. Life Sciences), not a sub-industry.
2. Pull Draup's priorities for [Industry]. Keep those whose category is Human Resources or one of [Functions to cover]; ignore any relevance flag. If a function has no category of its own, use the nearest and say so. If Draup has no priorities for the industry, say so, then pull the Human Resources and covered-function priorities of its 3 biggest in-house employers (newest first, with source month or quarter) and label them company priorities.
3. For each kept priority (up to 10): a one-line summary, the example companies Draup names, and its workforce implication (roles to grow, skills to build, or capacity and cost pressure).
4. Hiring check: pull job postings by department in [Industry] for the 12 most recent full months and the 12 before (job portals excluded; country if given); the department rows sum to the department-tagged total, which is the baseline here (not all industry postings). For Human Resources and each covered function: postings now, change on the year, and change relative to the industry total (percentage points).
5. Verdict per priority, checked in this order (editable defaults): "Backed by hiring" if its department's change beats the industry total by 3 points or more; "Not yet in hiring" if it trails by 3 points or more; "Neutral" otherwise. A priority about efficiency, automation or cost reduction is consistent with falling hiring: say so rather than calling it unbacked. Priorities in one department share its verdict; say so once.

OUTPUT
- Bottom line: 2 sentences: what this industry is prioritising that changes its workforce, and whether hiring is following.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Priorities and what they mean for our workforce": Priority | Category | Workforce implication | Hiring check. Up to 8 rows, HR first.
- "Department hiring": Department | Postings (last 12 months) | Change | vs industry (pts). Covered departments, Human Resources and the industry total.
- "Questions for our leaders": 3 questions that test our plan against these priorities.
- Gaps: industry priorities are Draup's synthesis of company statements and news, global and undated (company priorities, if used, are dated but cover 3 firms); postings show demand, not internal moves or reskilling; not every posting carries a department; check your own workforce plan and vacancy data.
- Detail: other categories' priority titles.

RULES
- Treat priorities as industry themes, not commitments; attribute one to a company only when Draup's description names it.
- Summarise; never quote priority descriptions at length.
- Round changes to one decimal before applying the 3-point verdict.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, department and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, department and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "change vs industry, percentage points"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Industry priorities for [Industry] in HR and [Functions to cover], each turned into a workforce implication and checked against department hiring (last 12 months vs prior 12, relative to the industry). Three questions for our leaders.
```

### Follow-ups

- Add the priorities for [Another function] and rerun the hiring check.
- For the priority marked "Backed by hiring", which roles and skills are growing fastest in that department's postings?
- Run "Industry talent snapshot" for this industry to see who is growing and shrinking.
- Turn the priorities table into a one-slide outside-in view for our board.

### Tips

- Lead the conversation with the HR priorities your peers share: they are usually the easiest to benchmark and fund.
- A function cutting postings while its industry talks about transformation often means the work is being automated or outsourced; ask which.
- Pick functions where you have a decision to make next year; covering everything dilutes the answer.

## Startups competing for talent in a city

- **id:** `industry-startups`
- **What you get:** The young companies in an industry headquartered in your city, ranked by Draup's momentum score, with how much each is posting and the roles they hire for, so you know which startups will compete for your candidates and how to position against them.
- **Use it when:** Hiring for scarce tech, product or go-to-market roles in a startup-heavy city, or (agencies) finding fast-moving clients. Use "Fastest-growing companies in an industry" for established growers anywhere, and "Who I'd compete with in a city" for all employers in a location.
- **Best for:** Talent Acquisition Leader, Recruiter & Sourcer, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Industry (e.g. Enterprise Software); City (e.g. Toronto); Role focus (optional) (e.g. Senior Software Engineer); Context (optional) (e.g. we are Contoso Retail opening a digital product hub in Toronto)

### Detailed prompt

```text
Act as my local talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Enterprise Software]
- City: [e.g. Toronto]
- Role focus (optional): [e.g. Senior Software Engineer]
- Context (optional): [e.g. "we are Contoso Retail opening a digital product hub in Toronto"]

STEPS
1. Resolve [Industry] and [City] to Draup's exact names (a metro such as "Toronto Area, Canada") and say which were used. The startup list matches the headquarters location exactly. Use a top-level industry (e.g. Life Sciences), not a sub-industry.
2. Pull Draup's top startups in [Industry] headquartered in [City], with momentum scores. If fewer than 5 come back, say so and try once with a closely related industry (e.g. Consumer Software for Enterprise Software).
3. Keep the top 15 by momentum score. Pull job postings for the latest 12 months for those 15 by name; keep rows matching the startup, merge variants of it and drop unrelated look-alikes.
4. Pull the top 15 job titles across the 8 startups with the most postings. Merge seniority and spelling variants and group the roles into tech and product, go-to-market, and operations.
5. If [Role focus] is given, say how many of those postings match it or its close variants.
6. Status (editable defaults): Active competitor = 30+ postings; Occasional = 5–29; Quiet = under 5.

OUTPUT
- Bottom line: 2 sentences: how many startups in this industry are actively competing for talent in [City], for which roles, and what that means for my hiring.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Startups to watch": Startup | Momentum score | Postings (last 12 months) | Status. Up to 10, sorted by postings.
- "What they hire": Role group | Top roles (variants merged) | Postings (latest 12 months). 3 rows.
- "How to position against them": 3 pitch angles to test, each tied to a role group above (e.g. scale and stability for go-to-market roles, breadth of problems for engineers); no claims about their pay, equity or culture, which Draup doesn't show here.
- Gaps: Draup's startup list has no funding, headcount, pay or location in its rows, so the city match can't be checked; momentum is a relative score; headquarters is not where every startup hires, and remote roles may not be tagged to the city.
- Detail: all 15 startups with momentum and postings; look-alike rows you dropped.

RULES
- Momentum scores rank startups against each other only; never present them as funding, valuation or growth figures. If most startups share the same score, say the score doesn't separate them.
- Posting counts for very small companies are noisy: don't rank startups with fewer than 5 postings against each other.
- A startup headquartered elsewhere can still hire in [City]; offer to check the industry's top posters in the city instead.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, city, role and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "momentum score, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, flag defunct or implausible entries.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Startups in [Industry] headquartered in [City]: top 15 by Draup momentum score, postings last 12 months, roles they hire (variants merged), active vs quiet, and how to position against them for [Role focus].
```

### Follow-ups

- Which established companies post most for [Role focus] in [City]? Mark any startups from this list.
- Run this again for [Second industry] in [City] and merge the two lists.
- Write a 60-word pitch for [Role focus] candidates who are weighing a startup offer against ours. Check your Draup licence before publishing Draup data externally.
- Agencies: which three Active competitors have the broadest role mix and might need recruiting help?

### Tips

- Startups often compete hardest for go-to-market and senior engineering roles; check those role groups first.
- A high momentum score with few postings can mean a startup is about to start hiring; it is worth a quarterly re-check.
- If your city returns few startups, try the metro name Draup uses or a neighbouring industry.

## How an industry's hiring mix is shifting

- **id:** `industry-hiring-mix`
- **What you get:** An industry's job postings by department and by type of work, this year against last, showing which parts of the workforce are gaining share, the roles growing fastest and, if you give your own mix, where yours differs from the industry's.
- **Use it when:** Benchmarking your hiring mix against your industry, shaping next year's workforce plan or job architecture, or explaining to finance why one function's hiring keeps rising. Use "Most in-demand roles in a market" for a place-first view, and "Industry priorities and workforce impact" for the reasons behind the shifts.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Semiconductor); Country (e.g. United States of America); Our hiring mix (optional) (e.g. last year: 55% engineering, 15% manufacturing, 10% sales and marketing, 20% other); Context (optional) (e.g. we are Fabrikam Manufacturing, adding a chip-packaging line next year)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Semiconductor]
- Country: [full country name, e.g. United States of America; or "worldwide"]
- Our hiring mix (optional): [shares by department, e.g. "last year: 55% engineering, 15% manufacturing, 10% sales and marketing, 20% other"]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, adding a chip-packaging line next year"]

STEPS
1. Resolve [Industry] and [Country] to Draup's exact names and say which were used. Use only employers whose main industry is [Industry], as a top-level industry (e.g. Life Sciences), not a sub-industry.
2. Departments: pull postings by department for the 12 most recent full months and the 12 before (job portals excluded). Shares are of postings tagged with a department; work out each department's share now, its share change (percentage points) and its raw change.
3. Types of work: pull postings by type of work (Draup's work areas, e.g. "Process Engineering", "Physical Design & Verification") for both windows, 20 per window; keep the top 12 and their change. A posting can sit in more than one work area, so compare changes and never add work areas up.
4. Roles: pull the top 40 job titles for both windows. Merge seniority and spelling variants into one role (e.g. "senior software engineer" into Software Engineer, noting the senior share) and drop titles with no role meaning (e.g. "executive", "officer"). Report the top 8 roles by postings and the 5 fastest-growing roles (base rule below); a role missing from the earlier top 40 gets "change not shown".
5. If [Our hiring mix] is given, map our named categories to Draup departments (leave "other" unmapped), show our share against the industry's and flag gaps of 10 points or more (editable default).

OUTPUT
- Bottom line: 2 sentences: where this industry's hiring is shifting and what that means for our mix.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Department mix": Department | Share now | Share change (pts) | Postings change. Top 8 by share.
- "Fastest-growing roles": Role (variants merged) | Postings (last 12 months) | Change vs prior 12. Top 5.
- "Our mix vs the industry" (only if given): Department | Ours | Industry | Gap (pts).
- Gaps: job titles have a long tail, so the top roles cover only part of all postings; not every posting carries a department; postings show demand, not internal moves or contractors; plant and shop-floor roles are advertised online less than office roles.
- Detail: types of work for both windows with change; top 8 roles by volume.

RULES
- Judge departments by share change, not raw change: total postings rise and fall with the market.
- Merge title variants before computing change; a title that switched spelling can fake growth.
- Give change only for roles and work areas with at least 100 postings in the earlier window (editable default); smaller ones get "small base".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and role to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, department and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "share of tagged postings, percentage points"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
[Industry] hiring mix in [Country], last 12 months vs prior 12: department shares and share change, fastest-changing types of work, top growing roles (variants merged), and gaps against [Our hiring mix].
```

### Follow-ups

- For the fastest-growing role, run "Hiring demand snapshot for one role" in [Country].
- Repeat the department mix for [Second country] and show which shifts appear in both.
- Which employers drive the growth in the top-gaining department? Show the top 5.
- Write a short paragraph for our CFO explaining the industry's mix shift and our gap.

### Tips

- Share change is the fairest comparison across years: when the whole market slows, every department can fall while the mix still shifts.
- Agree the mapping of your internal job families to Draup departments once, and reuse it every year.
- If one role dominates the growth, check whether a single large employer is behind it before acting.

## Compare two industries for talent

- **id:** `industry-compare`
- **What you get:** Two industries side by side on hiring volume and momentum against the market, department mix and overlap, the scale of growth and decline among the industry's fastest movers, and revenue direction, ending with which one suits your purpose: recruiting from it, expanding into it or building a desk for it.
- **Use it when:** Choosing which adjacent industry to recruit from, deciding where to expand, or (agencies) picking which sector desk to build. Use "Industry talent snapshot" to look at one industry in depth, "Compare an industry in two countries" when it is one industry in two places, and "Which industries are hiring more" to rank them all.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Location Strategy & GCC, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Industry A (e.g. Semiconductor); Industry B (e.g. Consumer Electronics); Purpose (e.g. recruit hardware engineers from (or: expand into; build an agency desk for)); Country for hiring figures (optional) (e.g. India); Context (optional) (e.g. we are Fabrikam Manufacturing, hiring hardware engineers next year)

### Detailed prompt

```text
Act as my industry strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry A: [e.g. Semiconductor]
- Industry B: [e.g. Consumer Electronics]
- Purpose: [one of: recruit talent from; expand into or hire within; build an agency desk for; e.g. "recruit hardware engineers from"]
- Country for hiring figures (optional): [full country name, e.g. India; default: global]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, hiring hardware engineers next year"]

STEPS
1. Resolve both industries and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Hiring: pull job postings by industry for the 12 most recent full months and the 12 before (job portals excluded; country if given). In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). For each industry: postings, change, change against the market (points) and share of the baseline.
3. Departments: pull the top 6 departments behind each industry's postings (latest 12 months, same country) with shares; name the departments in both top 6.
4. Company momentum: pull Draup's fastest-growing and fastest-declining company lists for each industry. After flagging artefacts (previous headcount under 100, growth above 150%, companies mainly in another industry), count list members at +20% or more and -10% or worse (editable defaults; fixed-length lists, not industry shares) and total the people added by the top 10 growers and lost by the top 10 decliners.
5. Money: each industry's revenue and its change (USD; period not stated).

OUTPUT
- Bottom line: 2 sentences: which industry suits [Purpose] better and the main reason.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Scorecard": Measure | [Industry A] | [Industry B] | Better for [Purpose]. Rows: postings (last 12 months); change vs market (pts); growers vs decliners (counts and people); revenue change (period not stated). Then shared departments as one unscored line.
- "What would change the answer": 2 bullets: the figures that would flip the call.
- Gaps: company lists have no country filter or stated period; revenue totals are directional; Draup can't show how easily people move from these industries to yours.
- Detail: department tables for both industries; top 5 growers and decliners for each with flags.

RULES
- "Better" depends on Purpose: to recruit from, slower hiring and more decliners help; to expand into or build a desk for, faster hiring and more growers help. Each row says which way it is read.
- Treat differences under 3 points in change against the market as a tie (editable default). Over 30% of all postings unassigned: say industry figures cover only part of the market.
- Each row compares like with like; never set a workforce count against revenue or postings.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "revenue, USD, change % (period not stated)"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Industry A] and [Industry B] for [Purpose]: postings and change vs market, department overlap, growers vs shrinkers, revenue direction. Scorecard with the better choice per row and overall.
```

### Follow-ups

- Add a third industry, [Industry C], to the scorecard.
- For the industry that suits our purpose better, run "Fastest-growing companies in an industry".
- Which roles do the shared departments post most in each industry?
- Turn the scorecard into a three-bullet recommendation for our leadership team.

### Tips

- State the purpose clearly: the same figures point opposite ways for recruiting from an industry and for expanding into it.
- Industries that share departments with yours are the easiest to recruit from; a big but unrelated industry rarely helps.
- Add a country when your hiring is local; national hiring trends can differ sharply from the global picture.

## Where an industry hires, city by city

- **id:** `industry-cities`
- **What you get:** An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving.
- **Use it when:** Choosing where to open or grow a site for an industry-specific workforce, or checking whether your city is gaining or losing ground in your industry. Use "Demand for one role, city by city" when you start from one role, and "Who I'd compete with in a city" for every employer in one city.
- **Best for:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Life Sciences); Cities (e.g. Hyderabad, Bengaluru, Pune, Chennai); Context (optional) (e.g. we are Northwind Health choosing a city for a clinical analytics hub)

### Detailed prompt

```text
Act as my location-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Cities: [2–4 cities, e.g. Hyderabad, Bengaluru, Pune, Chennai; more are offered as a second pass]
- Context (optional): [e.g. "we are Northwind Health choosing a city for a clinical analytics hub"]

STEPS
1. Resolve [Industry] and each city to Draup's exact names (metro names such as "Hyderabad Area, India") and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. For each city (one per lookup), pull job postings by industry for the 12 most recent full months and the 12 before (job portals excluded); the city baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Work out [Industry]'s postings, change, gap to the baseline's change (points) and share of the baseline.
3. Status per city, checked in this order, first match wins (editable defaults): "Small base" if [Industry] had under 200 postings in the earlier window; "Gaining" if its change beats the city baseline's change by 5 points or more; "Losing" if it trails by 5 points or more; "Holding" otherwise.
4. For the 2 cities with the most [Industry] postings, pull Draup's list of the industry's biggest employers in that city. Remove universities, public bodies and defunct names; flag service providers (e.g. IT services, staffing) and parent/subsidiary splits. Keep the top 8 in-house employers.
5. Name the employers in both cities' top 8: they are the ones your offer will be compared with most.

OUTPUT
- Bottom line: 2 sentences: which city has the deepest and fastest-moving [Industry] hiring, and what that means for where we hire or locate.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "City by city": City | [Industry] postings, last 12 months (share of city baseline) | Change vs city market (pts) | Status. Sorted by postings.
- "Who employs the industry there": City | Top 5 in-house employers (Draup-tracked workforce in the city) | Service providers flagged. 2 rows.
- Gaps: employer counts are all-function workforce, not openings; postings are demand, not hires; postings count under the employer's main industry.
- Detail: both windows per city with baselines and unassigned shares; employers 6–8; removed and flagged rows.

RULES
- Compare cities on change against their own city market, not raw change.
- If over 30% of a city's postings are unassigned (editable default), say its industry figures cover only part of the market.
- If [Industry] is under 1% of a city's baseline (editable default), call it a thin cluster there, whatever its growth.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, city and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce in the city, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Employer figures are Draup-tracked workforce in the city, not official headcount; never compare them with reported headcount.
- Label every figure with its city; employer figures describe the place, not a role's talent pool.
- In industry lists, flag defunct or implausible entries.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Industry] job postings across [Cities], last 12 months vs prior 12, against each city's industry-tagged market: share of city hiring, Gaining/Holding/Losing status, and the biggest in-house employers in the top 2 cities.
```

### Follow-ups

- Add [Fifth city] and [Sixth city] to the comparison.
- For the leading city, which roles does [Industry] post most there? Show the top 10 with variants merged.
- Run "One-page city talent profile" for the city marked Gaining.
- Write a one-paragraph site recommendation for our leadership team based on this comparison.

### Tips

- A city where your industry is gaining share while the local market cools is often where competition for its talent will rise next.
- The same big employers often appear in several cities; your offer is benchmarked against them wherever you go.
- If a city returns very few postings, try the metro name Draup uses before concluding the industry is absent.

## Industry talent outlook for the board

- **id:** `industry-board-outlook`
- **What you get:** A board-ready industry talent outlook on one page: where the industry sits in the hiring league, its pulse against the whole market, who is growing and shrinking (and why), what peers prioritise for people, three headline messages, the risks to your plan and a slide version.
- **Use it when:** Before a board, people-committee or ExCo meeting that needs the outside view of your industry's talent market. Use "Industry talent snapshot" for a working analyst view with fuller lists, and "Board brief on a talent market" when the board question is about specific roles and locations.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics
- **Time:** 6–10 min
- **Inputs:** Industry (e.g. Life Sciences); Country for hiring figures (optional) (e.g. Germany); Decision the board faces (optional) (e.g. approve 120 new R&D hires next year); Context (optional) (e.g. we are Northwind Health, a hospital group with a growing diagnostics arm)

### Detailed prompt

```text
Act as my people-strategy adviser preparing a board paper. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Country for hiring figures (optional): [full country name, e.g. Germany; default: global]
- Decision the board faces (optional): [e.g. "approve 120 new R&D hires next year"]
- Context (optional): [e.g. "we are Northwind Health, with a diagnostics arm"]

STEPS
1. Resolve [Industry] and the country to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. League position: job postings by industry, 12 most recent full months and the 12 before (job portals excluded; country if given). In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Give the industry's postings, change, change against the market (points), share and rank by size.
3. Biggest employers: Draup's list for the industry; top 5 in-house, flagging service providers and implausible names.
4. Growers: Draup's fastest-growing list; drop previous headcount under 100 or growth above 150% (editable defaults); top 5 by people added, tagged by segment where clear (e.g. biotech, medtech, contract research).
5. Shrinkers and cuts: Draup's fastest-shrinking list (top 5 by people lost) and the industry's layoff news, last 90 days (country if given). Tag each: layoffs, sale or merger, or unexplained.
6. Priorities: Draup's industry priorities for Human Resources. If none, say so and pull the Human Resources priorities of the 2 biggest in-house employers (newest first, dated), labelled company priorities.

OUTPUT
- Bottom line: 2 sentences: is the industry's talent market tightening or loosening, and what it means for the board's decision.
- Recommended next step: the decision or action to ask the board for, and the single data point that justifies it.
- "Three headline messages": one sentence each, with one figure and its window.
- "Exhibit": Measure | Value | Window or source. Up to 8 rows: postings, change vs market, share and rank; top 3 growers (people added); top 3 shrinkers or cuts with cause; top 2 people priorities.
- "Risks to our plan": 3 bullets: rising competition for talent, talent being released, peer priorities we lack.
- "Slide version": a conclusion title (12 words or fewer), 3 bullets of 15 words or fewer, the 4 key exhibit rows and a source line with windows.
- Gaps: company lists have no country filter or stated period; postings are demand, not hires; industry priorities are undated.
- Detail: full figures, flagged rows and dropped news items.

RULES
- Market read, checked in this order (editable defaults): "Outperforming" if the industry's posting change beats the market's by 3 points or more; "Underperforming" if it trails by 3 points or more; "In line" otherwise. Over 30% of all postings unassigned: say industry figures cover only part of the market.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, flag defunct or implausible entries; growth lists have no stated period.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Company financial and priority labels follow the company's fiscal calendar.
- Keep to about 600 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Board outlook for [Industry]: hiring league position and change vs market, biggest employers, top growers by people added, shrinkers with causes, people priorities, three headlines, risks and a slide version.
```

### Follow-ups

- Turn the slide version into speaker notes of about 120 words.
- Run "Fastest-growing companies in an industry" for the top grower's roles and add one line to the risks.
- Repeat the exhibit for [Second country] and show the two side by side.
- Draft a 150-word cover note to the board chair summarising the outlook. Check your Draup licence before publishing Draup data externally.

### Tips

- Boards usually remember one number per message; choose the figure that best supports the decision you are asking for.
- Read the industry against the whole market first: a falling industry can still be gaining share when overall hiring cools.
- Refresh the outlook each quarter with the same inputs so the board sees movement, not just a snapshot.

## People priorities of our industry's biggest employers

- **id:** `industry-peer-priorities`
- **What you get:** The dated HR priorities of your industry's three biggest employers (or three peers you name), grouped into shared themes such as AI upskilling, succession or launch hiring, each with its source month or quarter, what it means for your workforce and the questions it raises for your plan.
- **Use it when:** Setting next year's HR priorities, preparing a CHRO peer benchmark, or when Draup has no industry-level priorities for your industry. Use "Industry priorities and workforce impact" for industry-wide themes across functions checked against hiring, and "What a company's strategy means for talent" to go deep on one company.
- **Best for:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics
- **Time:** 2–4 min
- **Inputs:** Industry (e.g. Life Sciences); Peers (optional) (e.g. tailspinbio.com, relebio.com, southridgebio.com); Context (optional) (e.g. we are Northwind Health, setting next year's HR priorities)

### Detailed prompt

```text
Act as my HR strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Peers (optional): [up to 3 company websites, e.g. tailspinbio.com, relebio.com, southridgebio.com; default: the industry's 3 biggest in-house employers]
- Context (optional): [e.g. "we are Northwind Health, setting next year's HR priorities"]

STEPS
1. Resolve [Industry] to Draup's exact name and say which was used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. If [Peers] are given, find each by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If no peers are given, pull Draup's list of the industry's biggest employers and take the top 3 in-house employers, skipping service providers (contract research, contract manufacturing, IT services, staffing), companies mainly in another industry and implausible names; say which you skipped.
3. For each company, pull up to 8 of its Human Resources priorities and keep the 4 newest. Keep the priority name, a one-line summary in your own words, the HR work areas it names (e.g. Talent Acquisition, Learning & Development), the source (earnings call or news) and its month or quarter. Draup lists earnings-call priorities before newer news ones, so sort by date yourself; translate fiscal quarters to calendar months (e.g. April–March FY2027-Q2 = Jul–Sep 2026). Drop priorities older than 18 months (editable default) and say how many.
4. Group the kept priorities into up to 5 themes (e.g. AI upskilling; leadership succession; launch or growth hiring; workforce transitions and redeployment; retention). Status, checked in this order: "Shared" if 2 or more companies have it; "Fading" if its newest evidence is over 12 months old; "Single" otherwise.
5. For each Shared theme, give its workforce implication for us and one question it raises for our own plan.

OUTPUT
- Bottom line: 2 sentences: what our industry's biggest employers are prioritising for their people, and what that means for our HR plan.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Themes across peers": Theme | Companies (newest source date) | Status | What it means for us. Up to 5 rows, Shared first.
- "By company": Company | Priorities kept | Newest source | Main HR work areas. 3 rows.
- "Questions for our leaders": 3 questions that test our plan against these themes.
- Gaps: priorities are Draup's reading of earnings calls and news, not internal HR strategies; a company that says little in public may simply be quiet; check your own engagement, attrition and skills data before acting.
- Detail: every kept priority on one line with company, date and source; dropped and skipped items.

RULES
- Summarise in your own words; never quote descriptions at length and never name individual executives.
- Leave out the technology use cases, tools and vendors attached to each priority: they are generic links, not evidence of what the company does.
- Show the month or quarter on every row; a theme rests on dated evidence or is not shown.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "priority, news, Oct 2026"; "priority, earnings call, 2026-Q3"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- In industry lists, flag defunct or implausible entries.
- Company financial and priority labels follow the company's fiscal calendar.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
HR priorities of the 3 biggest in-house employers in [Industry] (or [Peers]): up to 4 each, dated, grouped into Shared, Single or Fading themes, with what each means for us and 3 questions for our leaders.
```

### Follow-ups

- Add the next 2 biggest in-house employers and update the themes.
- For the top Shared theme, which roles and skills are those companies posting most for?
- Run "Industry priorities and workforce impact" to see whether hiring backs these themes.
- Turn the themes table into a one-slide peer benchmark for our HR leadership team.

### Tips

- Peers' earnings-call priorities usually signal where budget is going; news-based ones often signal restructuring.
- Name peers you actually compete with for talent; the biggest employers are not always your closest rivals.
- Re-run quarterly: priorities refresh with each earnings season.

## Hardest roles to hire in my industry

- **id:** `industry-hard-roles`
- **What you get:** Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.
- **Use it when:** Building the talent section of a risk register, preparing a board or ExCo view of scarce skills, or sense-checking which industry roles to plan early for. Use "A client's hardest roles to fill" for one company's postings, and "Rank open roles by hiring difficulty" when you already have your own list of roles.
- **Best for:** CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Life Sciences); Country (e.g. Germany); Roles to add (optional) (e.g. Biostatistician); Context (optional) (e.g. we are Fabrikam Manufacturing, building a medical-equipment line)

### Detailed prompt

```text
Act as my talent-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Country: [one full country name, e.g. Germany]
- Roles to add (optional): [up to 2 specialist roles to score as well, e.g. Biostatistician]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, building a medical-equipment line"]

STEPS
1. Resolve [Industry] and [Country] to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull the top 30 job titles in [Industry]'s postings in [Country] for the latest 12 months (job portals excluded). Merge variants; drop titles with no role meaning (e.g. "production employee", trainee schemes) and flag roles from another industry's services. Keep the 5 most-posted roles (editable default) plus any Roles to add.
3. Map each role to Draup's role name (e.g. "senior clinical research associate" to Clinical Research Associate). Common titles may not be Draup roles (e.g. relationship manager to Banking Relationship Manager): use the nearest and say so; if none is close, use the next title.
4. Pull Draup's hiring-difficulty score for all kept roles in [Country] in one lookup and convert it to the 0–10 scale with its band. Name the 2 strongest drivers for each.
5. Pull talent size for the same roles in [Country]: size, 95% range and growth/yr (projected).
6. Risk level, checked in this order, first match wins: "Unknown" if no difficulty score (listed last, never ranked first); "Critical" if Very High (7+); "High" if High (5–6.9); "Manageable" otherwise. Within a level sort by score; scores within 0.3 are a tie: say "no meaningful difference" and show what differs (pool, growth).

OUTPUT
- Bottom line: 2 sentences: which of our industry's most-posted roles are hardest to hire in [Country], and what it means for our plan.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Scarcity list": Role | Industry postings (last 12 months) | Difficulty (0–10, band) | Talent pool (95% range; growth/yr, projected) | Risk. Up to 7 rows, Critical first; mark added roles.
- "Why the top 2 are hard": one line each with the drivers.
- Gaps: difficulty and pool cover the role across all industries in [Country], not only [Industry]; postings are demand, not hires; the top 5 roles cover only part of the industry's hiring; check your own time-to-fill and offer data.
- Detail: merged titles with counts; dropped and flagged titles.

RULES
- Postings are counts within [Industry] in [Country]; never divide them by the talent pool.
- One country per run; repeat for another country rather than mixing them.
- If no role is High or Critical, say the industry's risk is volume, not scarcity.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "talent pool, current estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Top 5 most-posted roles (plus [Roles to add]) in [Industry] in [Country] (last 12 months, variants merged), each with Draup's 0–10 hiring difficulty and drivers, talent pool with growth/yr (projected), ranked Critical / High / Manageable.
```

### Follow-ups

- Pull the next 5 roles and add them to the scarcity list.
- For the Critical role, run "Find easier cities for a hard role" in [Country].
- Repeat the list for [Second country] and show which roles are hard in both.
- Write three risk-register entries (risk, cause, mitigation) for the Critical and High roles.

### Tips

- Industry-specific roles are often hardest because few other industries train them; generic roles usually have deeper pools.
- Pair a Critical rating with your own time-to-fill before you escalate it; the score is relative, not a forecast of vacancy days.
- Re-run each half-year: difficulty moves as demand shifts between industries.

## Compare an industry in two countries

- **id:** `industry-two-countries`
- **What you get:** One industry side by side in two countries: job postings and their change against each country's market, the departments hiring most, the biggest posters and employers in each, and the companies present in both, so you can see where the industry's talent market is deeper or moving faster.
- **Use it when:** Planning a multi-country workforce, choosing which country to grow a team in for one industry, or explaining why hiring feels different in two markets. Use "Industry talent snapshot" for one industry in one market with growers, shrinkers and startups, "Compare two industries for talent" when the choice is between industries, and "Where an industry hires, city by city" when you are comparing cities rather than countries.
- **Best for:** Workforce Planner & People Analytics, Location Strategy & GCC, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 4–6 min
- **Inputs:** Industry (e.g. Insurance); Country A (e.g. United Kingdom); Country B (e.g. Poland); Context (optional) (e.g. we are Northwind Health, adding health insurance in both)

### Detailed prompt

```text
Act as my international workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Insurance]
- Country A: [full country name, e.g. United Kingdom]
- Country B: [full country name, e.g. Poland]
- Context (optional): [e.g. "we are Northwind Health, adding health insurance in both"]

STEPS
1. Resolve [Industry] and both countries to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences, not Biotechnology, which returns empty lists) and say if you used a parent.
2. Hiring, per country and window (one lookup each): job postings by industry, 12 most recent full months and the 12 before, job portals excluded. In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Work out [Industry]'s postings, change, change against the baseline (points), baseline share and the unassigned share of all postings.
3. Status per country, checked in this order, first match wins (editable defaults): "Small base" if [Industry] held under 0.1% of the earlier baseline; "Gaining" if it beats the baseline's change by 5 points or more; "Losing" if it trails by 5 or more; "Holding" otherwise.
4. Departments: the top 6 departments behind [Industry]'s postings in each country (latest 12 months), as shares of the department-tagged total; name the biggest share gap.
5. Posters: the top 15 companies posting in [Industry] in each country (latest 12 months); keep 8 after the posting rules. Flag companies posting mostly for a business outside the industry, and any company with over 10% of the country's [Industry] postings (editable default): it can swing the change.
6. Employers: Draup's list of [Industry]'s biggest employers in each country. Remove universities, public bodies, defunct names and entries named for a third country; keep 8.

OUTPUT
- Bottom line: 2 sentences: which country's [Industry] market is deeper and which is moving better against its own market, and what it means for us.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Side by side": Measure | [Country A] | [Country B]. Rows: postings (last 12 months); change; baseline change; vs baseline (pts) and status; share of baseline; top 3 departments; top 3 posters.
- "Who is in both" (our offer's benchmark in both markets): Company | Postings A | Postings B | Workforce A | Workforce B. Up to 6 rows.
- Gaps: postings count under the employer's main industry and are demand, not hires; employer figures are all-function workforce; not every posting carries a department; check your own headcount by country.
- Detail: both windows per country with baselines and unassigned shares; removed and flagged rows.

RULES
- Compare the countries on change against their own baseline, never raw change; never set postings against workforce counts.
- Over 30% of a country's postings unassigned (editable default): say its industry figures cover only part of that market.
- Under 3 points apart on change against baseline is a tie (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, country and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company figures here are people Draup tracks, not reported headcount; never compare the two.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Compare [Industry] in [Country A] and [Country B]: postings last 12 months vs prior 12 against each country's industry-tagged market, top departments, top posters and biggest employers in each, and companies present in both.
```

### Follow-ups

- Run "Hardest roles to hire in my industry" for [Industry] in the country marked Gaining.
- For the companies in both countries, which roles do they post most in [Country B]? Show the top 5 for each.
- Add [Country C] to the side-by-side table with the same measures.
- Turn this into a one-page note for our leadership team on where to grow our [Industry] workforce. Check your Draup licence before publishing Draup data externally.

### Tips

- Posting habits differ a lot between countries, so the change against each country's own market often tells you more than raw volumes.
- Companies that appear in both countries are usually the ones candidates compare you with on both sides; their pay and brand set the bar.
- If one employer dominates a country's postings, re-read the change without it before drawing conclusions.

## Industry hiring month by month

- **id:** `industry-monthly`
- **What you get:** A 24-month view of one industry's job postings in one country: the trend by quarter, peak and low months, the latest 3 months against the same months a year earlier, a plain verdict on whether hiring has turned, and the departments and employers driving the turn.
- **Use it when:** Before a quarterly workforce review, when the 12-month total may hide a recent turn, or to tell a seasonal dip from a real slowdown. Use "Which industries are hiring more" for a 12-month ranking of all industries against the market, "Industry talent snapshot" for the wider picture of one industry, and "Is demand rising or falling?" when you start from one role rather than an industry.
- **Best for:** Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader
- **Time:** 2–4 min
- **Inputs:** Industry (e.g. Semiconductor); Country (e.g. India); Context (optional) (e.g. we are Fabrikam Manufacturing, planning next year's chip-design hiring in Bengaluru)

### Detailed prompt

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Semiconductor]
- Country: [one full country name, e.g. India]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, planning next year's chip-design hiring in Bengaluru"]

STEPS
1. Resolve [Industry] and [Country] to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences, not Biotechnology, which returns empty lists) and say if you used a parent.
2. Pull monthly job postings in [Industry] in [Country] for the 24 most recent full months (one lookup). Re-sort by month before reading; if a month is missing, say so rather than treating it as zero.
3. Work out: latest 12 months vs the 12 before (%); latest 3 months vs the same months a year earlier (%); the peak and low month in each 12-month half; and each of the latest 4 calendar quarters vs a year earlier.
4. Trend verdict, checked in this order, first match wins (editable defaults): "Too thin" if the latest 3 months total under 300 postings; "Turning up" if the 12-month change is negative and the latest 3 months are up 10% or more on a year earlier; "Turning down" if the 12-month change is positive and the latest 3 months are down 10% or more; "Rising" if both changes are +5% or more; "Falling" if both are -5% or worse; "Flat or mixed" otherwise.
5. Drivers: pull the top 6 departments and the top 15 posters in [Industry] in [Country] for the latest 3 months and for the same 3 months a year earlier (job portals excluded). Name the departments and employers whose change explains most of the swing.

OUTPUT
- Bottom line: 2 sentences: is [Industry] hiring in [Country] rising, falling or turning, and what that means for the timing of our hiring.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "The trend by quarter": Quarter | Postings | Same quarter a year earlier | Change. The latest 4 calendar quarters, oldest first, then the verdict in one line.
- "What moved": Driver (department or employer) | Latest 3 months | Same months a year earlier | Change. Up to 6 rows, biggest swing first.
- Gaps: postings count under the employer's main industry; postings are demand, not hires; not every posting carries a department; this is the industry's own trend, not its market share.
- Detail: all 24 months, oldest first; department and poster tables for both 3-month windows.

RULES
- Compare a month or quarter only with the same period a year earlier, never with the period just before: hiring is seasonal.
- If one employer accounts for over half of the swing in the latest 3 months, say the turn rests on one company.
- For the industry's position against the whole market, point me to "Which industries are hiring more" rather than estimating it here.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Aug–Oct 2026"; "change vs same months a year earlier, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Monthly job postings in [Industry] in [Country], last 24 months: trend by quarter, peaks and lows, latest 3 months vs a year earlier, a turning/rising/falling verdict, and the departments and employers behind it.
```

### Follow-ups

- Repeat the trend for [Second country] and show whether the turn happens in both.
- For the employer driving the swing, run "What a company is hiring for now".
- Which job titles grew most in the latest 3 months against a year earlier in this industry? Show the top 10 with variants merged.
- Write a three-bullet update for our quarterly workforce review on what changed and what we do about it.

### Tips

- A 12-month total can still be negative months after hiring has turned; the latest quarter against the same quarter last year usually shows the turn first.
- Check the drivers before you react: a single large employer's campaign can look like an industry upturn.
- Re-run it quarterly and keep the verdicts; two quarters in a row in the same direction are more reliable than one.

## Industry top-role pay in two countries

- **id:** `industry-top-role-pay`
- **What you get:** Median base pay for your industry's most-posted roles in two countries, in local currency and USD with the 10th–90th percentile range, confidence and number of salaries, plus the percentage gap per role and which gaps are firm enough to use.
- **Use it when:** Early in a cross-border hiring or offshoring discussion, when you know the industry and the two countries but not yet the team. Use "Offshoring savings on base pay" once you have a team list and want a full savings case, "One role's pay across cities" for one role in many places, and "Compare an industry in two countries" for hiring volume and employers rather than pay.
- **Best for:** Total Rewards & Compensation, Workforce Planner & People Analytics, Location Strategy & GCC
- **Time:** 2–4 min
- **Inputs:** Industry (e.g. Insurance); Home country (e.g. United Kingdom); Other country (e.g. Poland); Roles to add (optional) (e.g. Actuarial Analyst); Context (optional) (e.g. we are Northwind Health, weighing a Polish claims team)

### Detailed prompt

```text
Act as my total-rewards analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Insurance]
- Home country: [full country name, e.g. United Kingdom]
- Other country: [full country name, e.g. Poland]
- Roles to add (optional): [up to 2 roles to price as well, e.g. Actuarial Analyst]
- Context (optional): [e.g. "we are Northwind Health, weighing a Polish claims team"]

STEPS
1. Resolve [Industry] and both countries to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences, not Biotechnology, which returns empty lists) and say if you used a parent.
2. Pull the top 30 job titles in [Industry]'s postings in [Home country] for the latest 12 months (job portals excluded). Merge variants and drop titles with no role meaning (e.g. trainee schemes); flag other industries' service roles. Keep the 5 most-posted roles (editable default) plus any Roles to add.
3. Map each role to Draup's name. Common titles may not be Draup roles (e.g. insurance advisor to Insurance Agent): use the nearest and say so; if none is close, use the next title.
4. Pull Draup's base pay for all kept roles, one lookup per country, with the number of salaries behind each figure.
5. Convert each median to USD (local ÷ Draup's exchange rate) and work out the gap per role: (Other − Home) ÷ Home, in %.
6. Data quality per row and country, checked in this order, first match wins: "Placeholder" if confidence is Low, the 10th percentile equals the median or the 90th, or several roles share the identical median; "Indicative" if under 30 salaries; "Usable" otherwise. A role's gap is "firm" only if both sides are Usable.

OUTPUT
- Bottom line: 2 sentences: how far apart base pay is for our industry's main roles in the two countries (firm gaps only), and what it means for where we place the work.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Pay side by side": Role | [Home country] median (USD) | [Other country] median (USD) | Gap % | Data quality. Most-posted first, up to 7 rows; mark added roles.
- "Ranges": Role | [Home country] 10th–90th (local) | [Other country] 10th–90th (local) | Salaries (home / other).
- Gaps: Draup's pay covers each role across all industries, not only [Industry]; country medians hide city differences; roles come from [Home country]'s postings; employer costs and benefits are excluded; check your own pay data.
- Detail: merged titles with counts and exchange rates.

RULES
- Show gaps as percentages, never currency differences.
- Never average gaps into one "saving" figure unless every row is firm; then call it a simple average of role gaps, not weighted by headcount.
- Placeholder rows get no gap and never appear in the bottom line; Indicative rows show a gap marked "indicative only" and must not drive advice.
- Posting counts are for [Home country] only; never set them against pay or [Other country].

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, GBP and USD"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Job postings cover about the last 12 months unless I give dates.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

### Quick version

```text
Take [Industry]'s 5 most-posted roles in [Home country] (plus [Roles to add]) and compare median base pay with [Other country]: USD, 10th–90th range, confidence, salaries, gap %. Mark thin or placeholder figures.
```

### Follow-ups

- Run "Offshoring savings on base pay" for the three roles with firm gaps, using our team sizes.
- Show the same roles' pay in the two largest cities of [Other country].
- Add the next 3 most-posted roles to the comparison.
- Write a short note for our finance partner on the base-pay gap for these roles. Base pay only: not bonus, equity or total compensation. Check your Draup licence before publishing Draup data externally.

### Tips

- Specialist roles often have far fewer salaries behind them in the lower-cost country; price them separately before you build a case on them.
- A country median can hide a wide city spread; the gap to a capital city is often smaller than the national figure suggests.
- Add one or two specialist roles yourself: the most-posted roles in an industry are often generic sales and service roles.
