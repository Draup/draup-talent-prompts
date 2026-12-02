[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Prompts for Location Strategy & GCC

Pick and justify cities and centres, and track competitors' footprints.

95 prompts, grouped by job.

**First:** [connect Draup for Talent](../guides/connect.md), then run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) once per chat so every answer is tailored to your hiring context.

## Start with these 5

| # | Prompt | What you get | Time |
|---|---|---|---|
| 1 | [Shortlist cities for a new hub](../prompts/04-location-strategy/hub-shortlist.md) | A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first. | 4–6 min |
| 2 | [One-page city talent profile](../prompts/04-location-strategy/city-profile.md) | A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles. | 2–4 min |
| 3 | [Country risk screen](../prompts/04-location-strategy/country-risk.md) | A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country. | 4–6 min |
| 4 | [Where rivals are building sites](../prompts/04-location-strategy/rival-footprints.md) | For 2–3 named competitors: where their sites and capability centres are, which cities they're gaining people in, what they've announced in the last 12 months, and a Building / Scaling / Stable / Shrinking status per city set against your own cities. | 4–6 min |
| 5 | [Two cities head to head](../prompts/04-location-strategy/head-to-head.md) | A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall. | 4–6 min |

> **Before you trust a number**
> - Pay is annual base pay in local currency from Draup's salary data: not bonus, equity or total compensation. Check the salaries behind each figure; under 30 is indicative only.
> - Talent size is Draup's modelled estimate with a 95% range; growth is projected (yearly average over the next 3 years), not past growth.
> - Hiring difficulty is a relative 0–10 score (higher is harder). Scores within 0.3 points are a tie.
> - Talent flow counts job moves, not people, and lags about 3 months. Check coverage before comparing companies.
> - People data is aggregate only. Gender is inferred from profiles and includes an unknown share; the library never infers ethnicity or other protected traits.
> - Job postings cover about the last 12 months; job boards and staffing firms are removed or flagged before ranking employers.

## Everything for your role, by job

### Talent supply

| Prompt | What you get | Time |
|---|---|---|
| [How big is the talent pool?](../prompts/01-talent-supply/pool-size.md) | Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are. | 1–2 min |
| [Compare one role across cities](../prompts/01-talent-supply/compare-cities.md) | A ranked side-by-side of 2–6 places for one role: pool size with range, projected yearly growth, typical experience and tenure, with low-precision and country-level rows clearly flagged. | 2–4 min |
| [Size several roles across several places](../prompts/01-talent-supply/role-city-grid.md) | One grid of Draup's talent estimates for up to 5 roles across up to 5 places, with ranges and projected yearly growth, the deepest and thinnest place for each role, and an optional fit check for your hiring plan. | 2–4 min |
| [Where the talent sits in a country](../prompts/01-talent-supply/country-hotspots.md) | A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs. | 2–4 min |
| [Compare the senior bench across cities](../prompts/01-talent-supply/senior-bench.md) | For one role across up to 5 places: how many experienced people sit in one common senior band, what share of each pool that is, and a deep, workable or thin verdict for staffing leads and managers. | 2–4 min |
| [Can each place staff our team pyramid?](../prompts/01-talent-supply/team-pyramid.md) | For a planned team shape (roles × junior, mid and senior targets) in 2–3 places, the share of each level's local pool your targets would take, a Can staff / Staff with changes / Can't staff call per place, and the band or place swap that fixes each stretched cell. | 4–6 min |
| [Supply against hiring demand](../prompts/01-talent-supply/vs-demand.md) | For one role across up to 5 places: the talent pool next to job postings in the last 12 months, postings per 100 people, which place is tighter or looser than the group, and whether demand is rising or falling against supply growth. | 2–4 min |
| [Supply risk at our existing sites](../prompts/01-talent-supply/site-risk.md) | A Red/Amber/Green supply-risk read for 3–4 critical roles at each site you already run: pool size, projected yearly growth against the national trend, your headcount's share of each pool, and pools Draup can't size, with the site and role to act on first. | 2–4 min |
| [Track our critical pools quarter on quarter](../prompts/01-talent-supply/quarterly-tracker.md) | A quarter-on-quarter read of 4–6 critical role and place pools: each pool's movement with a "real change or noise" call against last quarter's 95% range, growth-forecast revisions, Draup's refresh dates, and ready-to-paste lines for next quarter. | 2–4 min |
| [Where a skill clusters in a country](../prompts/01-talent-supply/skill-hotspots.md) | For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities. | 4–6 min |
| [Compare a scarce skill across countries](../prompts/01-talent-supply/skill-countries.md) | For one role and one skill across 3–5 countries, how many people list the skill, its share of each country's role pool, the role's national base pay in USD, and which country is deepest and which is best value. | 4–6 min |
| [Talent market report for one role](../prompts/01-talent-supply/talent-market-report.md) | One shareable report on a role in one place: talent pool and projected growth, experience mix, hiring demand and its trend, base pay with range and confidence, hiring difficulty with its drivers, and the top employers hiring. | 4–6 min |

### Hiring difficulty

| Prompt | What you get | Time |
|---|---|---|
| [Compare hiring difficulty across cities](../prompts/02-hiring-difficulty/compare-places.md) | One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first. | 2–4 min |
| [Difficulty heatmap: roles by places](../prompts/02-hiring-difficulty/heatmap.md) | A grid of up to 4 roles × 4 places with Draup's 0–10 hiring-difficulty score and band in every cell, the easiest place for each role, a place summary and the drivers behind the hardest cells. | 2–4 min |
| [Find easier cities for a hard role](../prompts/02-hiring-difficulty/easier-places.md) | The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today. | 2–4 min |

### Pay benchmarks

| Prompt | What you get | Time |
|---|---|---|
| [One role's pay across cities](../prompts/03-pay-benchmarks/role-across-cities.md) | A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first. | 1–2 min |
| [City pay versus national pay](../prompts/03-pay-benchmarks/city-vs-national.md) | For up to 10 roles, the city median beside the national median with each role's premium or discount, a verdict per role and a suggested city differential, so you know whether a national pay structure works there. | 1–2 min |
| [Offshoring savings on base pay](../prompts/03-pay-benchmarks/offshoring-savings.md) | A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out. | 4–6 min |
| [Remote and relocation pay zones](../prompts/03-pay-benchmarks/remote-zones.md) | A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee. | 2–4 min |
| [Pay zones across our store network](../prompts/03-pay-benchmarks/national-zones.md) | A draft geographic pay-zone map for a national store network: each metro's median base pay for your main store roles as a percentage of the national median, a zone per metro, role-specific and placeholder metros flagged, and moves against your current zones. | 4–6 min |

### Location and GCC strategy

| Prompt | What you get | Time |
|---|---|---|
| [Shortlist cities for a new hub](../prompts/04-location-strategy/hub-shortlist.md) | A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first. | 4–6 min |
| [One-page city talent profile](../prompts/04-location-strategy/city-profile.md) | A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles. | 2–4 min |
| [Site-visit briefing for one city](../prompts/04-location-strategy/site-visit.md) | A one-page brief to take on a site visit: the talent picture for your roles, the employers and hirers you'd meet or compete with, the last 90 days' openings and layoffs, place facts, and questions to ask agencies, universities, peer employers and the city's investment agency. | 4–6 min |
| [Can this city staff our new centre?](../prompts/04-location-strategy/centre-staffing.md) | A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros. | 4–6 min |
| [Split one team across two cities](../prompts/04-location-strategy/team-split.md) | A role-by-role plan for splitting one team between two finalist cities: how many of each role to hire in each city, kept within a safe share of each local talent pool, with base pay, hiring difficulty, the cost of the split and the hires neither city can absorb. | 4–6 min |
| [Find a leader for the new centre](../prompts/04-location-strategy/site-leader.md) | The leadership bench in one candidate city: how deep the local pool is for 2–3 leadership roles and its senior band, how experienced and settled those people are, which employers hold the most senior leaders locally (counts only) and who else is recruiting leaders there. | 4–6 min |
| [Country risk screen](../prompts/04-location-strategy/country-risk.md) | A red/amber/green risk table for 2–4 countries across governance, political stability, labour-market flexibility, civil liberties, fragility and inflation, plus a recent-news check on centre openings and layoffs and an overall rating per country. | 4–6 min |
| [Who I'd compete with in a city](../prompts/04-location-strategy/local-competition.md) | The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard. | 2–4 min |
| [Where rivals are building sites](../prompts/04-location-strategy/rival-footprints.md) | For 2–3 named competitors: where their sites and capability centres are, which cities they're gaining people in, what they've announced in the last 12 months, and a Building / Scaling / Stable / Shrinking status per city set against your own cities. | 4–6 min |
| [Who could build our centre for us?](../prompts/04-location-strategy/build-partners.md) | A shortlist of IT-services, engineering-services and outsourcing firms that could build or run a centre for you in one city: each firm's local workforce, its footprint serving your industry, whether it is hiring your main role there now, and its delivery cities, customer industries and workloads. | 4–6 min |
| [Two cities head to head](../prompts/04-location-strategy/head-to-head.md) | A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall. | 4–6 min |
| [Industry peers with centres in a city](../prompts/04-location-strategy/industry-centres.md) | How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre. | 2–4 min |
| [Nearshore options for a high-cost home team](../prompts/04-location-strategy/nearshore.md) | For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country. | 4–6 min |
| [Cheaper second-tier cities in a country](../prompts/04-location-strategy/second-tier-cities.md) | The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen. | 4–6 min |
| [Monthly watch on our candidate cities](../prompts/04-location-strategy/city-watch.md) | A monthly update on 2–4 cities you are deciding between: last month's postings for your roles against each city's monthly average, 3-month momentum, new centre openings and layoffs in the last 45 days, a flag per city and whether anything should change the shortlist. | 2–4 min |
| [Is our current site getting harder?](../prompts/04-location-strategy/site-health.md) | A red/amber/green health check on a city where you already have a team: talent pool growth, hiring difficulty, local pay versus the national median, the postings trend from other employers, your share of the pool, top local hirers, and recent layoffs or openings nearby. | 4–6 min |
| [Grow or shrink each of our sites](../prompts/04-location-strategy/grow-or-shrink.md) | A Grow, Hold, Reshape or Exit-watch call for each of up to 4 sites you already run, from local pool growth, hiring difficulty, pay against the national median, your own net hiring in the metro and the trend in other employers' postings. | 6–10 min |
| [Language-skill demand across hub cities](../prompts/04-location-strategy/language-hubs.md) | A ranking of 3–5 hub cities by job postings tagged with a language such as German or French, the employers asking for it most, and whether a trend can be read yet. | 4–6 min |
| [Where local centre staff move to](../prompts/04-location-strategy/leaver-magnets.md) | For up to 3 peer centres in one city, the employers their local leavers moved to over the latest tracked year, combined into a ranked list of local talent magnets (who draws from several peers, and who is a net taker), with transfers and one-off bulk moves set aside. | 4–6 min |
| [Customer-hours coverage across hub cities](../prompts/04-location-strategy/customer-hours.md) | For 3–4 candidate service hubs, how many of your home market's business hours each city can cover in local daytime or evening, the shift it would need for full cover, plus language-tagged job postings and hiring difficulty for your service role, with a Full / Partial / Night-shift fit per city. | 4–6 min |
| [One-city centre business case](../prompts/04-location-strategy/centre-business-case.md) | A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics. | 4–6 min |
| [What peers run from their centres](../prompts/04-location-strategy/peer-centre-scope.md) | For up to 3 peers with a centre in one city: the people Draup tracks there, what functions and work types they hire for there, a scope label per peer and which of your planned functions are already proven locally. | 4–6 min |
| [Industry-experienced bench for a new centre](../prompts/04-location-strategy/domain-bench.md) | For up to 4 centre roles across up to 3 candidate cities: the all-industry pool, the pool already working in your industry, a call per role on whether to hire domain experience or train it, and the city with the deepest domain bench. | 4–6 min |
| [Peer centre ramp and attrition benchmarks](../prompts/04-location-strategy/peer-ramp-attrition.md) | For up to 3 peers with a centre in your candidate cities: how fast each actually grew there, its stage, its local attrition and hiring rates, and whether your planned ramp and attrition assumption sit within peer precedent. | 4–6 min |
| [Which roles to move offshore first](../prompts/04-location-strategy/transition-waves.md) | A wave plan for up to 6 roles you plan to move to a new centre: how much more (or less) often your industry already hires each role in the destination country than its overall norm, whether the city's pool can take your hires, the base-pay saving per head, and Wave 1, 2, 3 or Hold for each. | 4–6 min |
| [How concentrated is our workforce?](../prompts/04-location-strategy/workforce-concentration.md) | Your own people's share by metro and by country (Draup-tracked, one month), hires and exits at each main metro, an optional local talent bench for one critical role, and a Concentrated, Offshore-concentrated, Moderate or Distributed verdict for a risk-committee or board page. | 2–4 min |
| [Check an adviser's city report](../prompts/04-location-strategy/adviser-report-check.md) | A claim-by-claim check of a site-selection adviser's city report against Draup (talent pools, base pay, hiring difficulty, postings, peer centres and place figures), with a Consistent / Directional / Material gap verdict on each and the questions to send back. | 4–6 min |
| [Can our centre take on higher-value work?](../prompts/04-location-strategy/centre-next-capability.md) | For up to 4 higher-value roles you want to add to an existing centre: how much of the local pool your hires would take, hiring difficulty, the pay step-up over the role you hire most today, whether industry peers already hire that work in the city, and an Add here / Add with a pay plan / Stretch / Elsewhere call with a two-year sequence. | 4–6 min |
| [Talent landscape of a city or country](../prompts/04-location-strategy/talent-landscape.md) | A talent landscape of one city or country across up to four roles: pool sizes and projected growth, base pay, hiring difficulty, the largest employers, living cost and country-level context, and what the place is strong and thin in. | 4–6 min |

### Talent competitors

| Prompt | What you get | Time |
|---|---|---|
| [Which cities a rival is growing in](../prompts/05-talent-competitors/growth-by-city.md) | The metros where a rival added or lost the most people over the latest tracked year (hires, exits, net), the shrinking metros that open a recruiting window, and any overlap with your own sites. | 2–4 min |
| [Which rivals are growing in our city](../prompts/05-talent-competitors/city-race.md) | For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire. | 4–6 min |
| [Where we lose people, site by site](../prompts/05-talent-competitors/site-by-site-losses.md) | Your own sites ranked by attrition rate against the company rate, with the companies taking the most leavers at the two hottest sites and a Hot spot / Watch / Normal call per site. | 4–6 min |
| [A rival is opening near our site](../prompts/05-talent-competitors/rival-opening-near-us.md) | A High / Elevated / Low exposure call for one of your sites when a rival opens or grows nearby: the announcement checked, the rival's local hiring trend, your site's attrition, your job moves with that rival and a stay-plan trigger. | 4–6 min |

### Hiring demand

| Prompt | What you get | Time |
|---|---|---|
| [Demand for one role, city by city](../prompts/06-hiring-demand/by-city.md) | A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers. | 4–6 min |
| [Demand across one state or province](../prompts/06-hiring-demand/state-sweep.md) | Postings for one role across the main metros of one state or province, this year vs last, ranked, with the share of demand outside those metros and the top employers in the busiest and fastest-growing metro. | 4–6 min |
| [Most in-demand roles in a market](../prompts/06-hiring-demand/hot-roles.md) | What a city, country or industry is hiring for: departments ranked by postings with change on last year, the top roles inside the biggest and fastest-growing departments, and the largest employers posting there. | 4–6 min |
| [Demand grid for my roles and cities](../prompts/06-hiring-demand/role-city-grid.md) | One grid of up to 4 roles × 3 cities with 12-month postings, growth on last year, 6-month momentum and a Heating / Cooling / Turning / Flat status in every cell, plus each role's strongest city and each city's fastest-moving role. | 4–6 min |

### Workforce planning

| Prompt | What you get | Time |
|---|---|---|
| [Which cities can absorb our hiring?](../prompts/09-workforce-planning/cities-absorb.md) | A ranked shortlist of up to 5 cities in a country that could absorb your planned hires for one role, scored on talent pool, supply growth, hiring difficulty and median base pay, with your plan as a share of each pool and a suggested split. | 4–6 min |
| [Team cost across three locations](../prompts/09-workforce-planning/team-cost-scenario.md) | A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split. | 4–6 min |
| [Peer location mix for one function](../prompts/09-workforce-planning/peer-location-mix.md) | For you and up to two peers, what share of one function's people sits in each lower-cost country you test, how that share moved over 24 months, where each company hired the function last year, and your gap to the peer median. | 4–6 min |

### Employer brand

| Prompt | What you get | Time |
|---|---|---|
| [Employer brand in one city](../prompts/10-employer-brand/city.md) | How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust. | 2–4 min |
| [Position our brand in a new city](../prompts/10-employer-brand/new-city.md) | For a city where you have few or no employee reviews, how the local employers hiring your role score on employer brand, and the open position your company can credibly claim when you start recruiting there. | 4–6 min |
| [Compare our brand across our sites](../prompts/10-employer-brand/sites.md) | A ranking of your own locations by employer-brand score, showing which site lags the company, on which themes, and how much review evidence sits behind each one. | 4–6 min |
| [Where to focus brand campaigns](../prompts/10-employer-brand/campaign-cities.md) | The two cities where a local employer-brand or retention campaign is most likely to pay back: where you lose the most people, which local employer takes the biggest share, and whether its employees rate it higher than yours on themes your people talk about. | 4–6 min |

### Diverse talent pipelines

| Prompt | What you get | Time |
|---|---|---|
| [Compare gender mix across cities](../prompts/11-diverse-talent/compare-cities.md) | A side-by-side of 2–5 candidate locations for one role: women's share of the pool (inferred), how many women profiles you could reach, the unknown share and each country's women's workforce share, ranked for a hub or location decision. | 2–4 min |
| [Women's share of the workforce by country](../prompts/11-diverse-talent/country-workforce.md) | A side-by-side of 2–8 countries: women's share of the national workforce with its 5-year direction, labour-force size and unemployment, plus women's share of your role's pool in each, to judge where gender-balanced hiring is easiest. | 2–4 min |

### Campus and early careers

| Prompt | What you get | Time |
|---|---|---|
| [Top universities for a field](../prompts/12-campus-and-early-careers/top-universities.md) | A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look. | 2–4 min |
| [Build a target-school list across cities](../prompts/12-campus-and-early-careers/target-school-list.md) | One tiered list of anchor, core and opportunistic universities across 2–4 cities, built from graduates in the role's fields, where working juniors actually studied, and each school's gender diversity index. | 4–6 min |
| [Cities producing the most graduates](../prompts/12-campus-and-early-careers/graduate-cities.md) | The areas in one country that produce the most graduates in your field, set against entry-level job postings and junior base pay, with the top universities in the leading areas, so you can pick less contested graduate hubs for campus drives or a campus-led site. | 4–6 min |
| [Compare cities for graduate hiring](../prompts/12-campus-and-early-careers/compare-cities.md) | A side-by-side scorecard for 2–4 candidate cities, in any countries, on field graduates, entry-level postings, junior base pay in USD and the clearest trade-off between them. | 4–6 min |
| [Split a graduate intake across cities](../prompts/12-campus-and-early-careers/split-intake.md) | A proposed split of a fixed graduate intake across 2–4 cities, built from graduates in the major, entry-level competition and a stretch check, with every adjustment shown. | 2–4 min |
| [Campus plan for a new hub](../prompts/12-campus-and-early-careers/hub-plan.md) | A one-page early-careers plan for a new or growing site: junior talent pool, target universities, entry-level competition, junior pay and a 90-day campus plan, with a realism check on your graduate hiring target. | 6–10 min |
| [Technician pipeline from colleges and polytechnics](../prompts/12-campus-and-early-careers/technician-pipeline.md) | A tiered list of the colleges and polytechnics producing technicians in one city, who competes for junior technicians there, and where junior technician pay sits. | 4–6 min |

### Company workforce

| Prompt | What you get | Time |
|---|---|---|
| [Where a company's function team sits](../prompts/13-company-workforce/function-footprint.md) | How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work. | 2–4 min |
| [Map a company's sites and new locations](../prompts/13-company-workforce/site-map.md) | The site footprint of one to three companies, inferred from people's moves, postings, site tags and news: each metro rated core hub, growing, new or emerging, shrinking or stable, the openings and expansions announced in the last 12 months, and an optional overlap with your own cities. | 4–6 min |
| [Is a company moving work offshore?](../prompts/13-company-workforce/offshore-shift.md) | Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you. | 4–6 min |
| [Where a company's people are, by country](../prompts/13-company-workforce/country-footprint.md) | A company's top countries by the people Draup tracks: each country's share now vs 24 months ago, growth, hires and exits, and whether the company is building, holding or shrinking there. | 2–4 min |
| [A company's capability centres](../prompts/13-company-workforce/gcc-profile.md) | A profile of one company's capability centres: which metros host them, which functions sit where with Draup-tracked workforce, hiring and exits by site, and the kind of work each centre appears to do. | 4–6 min |

### Industry talent outlook

| Prompt | What you get | Time |
|---|---|---|
| [Industry talent snapshot](../prompts/14-industry-outlook/snapshot.md) | A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most. | 4–6 min |
| [Which industries are hiring more](../prompts/14-industry-outlook/league-table.md) | Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving. | 2–4 min |
| [Startups competing for talent in a city](../prompts/14-industry-outlook/startups.md) | The young companies in an industry headquartered in your city, ranked by Draup's momentum score, with how much each is posting and the roles they hire for, so you know which startups will compete for your candidates and how to position against them. | 2–4 min |
| [Compare two industries for talent](../prompts/14-industry-outlook/compare.md) | Two industries side by side on hiring volume and momentum against the market, department mix and overlap, the scale of growth and decline among the industry's fastest movers, and revenue direction, ending with which one suits your purpose: recruiting from it, expanding into it or building a desk for it. | 4–6 min |
| [Where an industry hires, city by city](../prompts/14-industry-outlook/cities.md) | An industry's job postings in up to 4 cities, this year against last and against each city's whole market, with its share of each city's hiring and the biggest in-house employers in the two leading cities, so you can see where the industry's talent clusters and where it is moving. | 4–6 min |
| [Compare an industry in two countries](../prompts/14-industry-outlook/two-countries.md) | One industry side by side in two countries: job postings and their change against each country's market, the departments hiring most, the biggest posters and employers in each, and the companies present in both, so you can see where the industry's talent market is deeper or moving faster. | 4–6 min |
| [Industry top-role pay in two countries](../prompts/14-industry-outlook/top-role-pay.md) | Median base pay for your industry's most-posted roles in two countries, in local currency and USD with the 10th–90th percentile range, confidence and number of salaries, plus the percentage gap per role and which gaps are firm enough to use. | 2–4 min |

### Talent signals

| Prompt | What you get | Time |
|---|---|---|
| [Centre openings by industry or place](../prompts/15-talent-signals/industry-centres.md) | New and expanded capability, technology, shared-services, delivery and contact centres announced over the last 6 months by companies in your industry, in a country or city you name, or both: seats or jobs as reported, a check of whether each company's hiring in that city has started, which cities are heating up, and what was filtered out as noise. | 4–6 min |

### Contingent workforce and vendors

| Prompt | What you get | Time |
|---|---|---|
| [Which vendors a company uses](../prompts/16-contingent-and-vendors/company-map.md) | A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is. | 2–4 min |
| [Shortlist vendors for an RFP](../prompts/16-contingent-and-vendors/rfp-shortlist.md) | A longlist of up to 10 vendors that already deliver one workload from one city to companies in your industry, rated by how proven they are, with the 4 strongest profiled and a question for each to put in the RFP. | 4–6 min |
| [Can a vendor staff this role?](../prompts/16-contingent-and-vendors/bench-check.md) | A comparison of up to 3 vendors on one role: how many of their tracked people hold that title and where, whether they are hiring for it now, and how big the local talent pool is, so you can test a vendor's staffing claims before signing. | 4–6 min |

### Executive briefings

| Prompt | What you get | Time |
|---|---|---|
| [Quarterly centre report for leadership](../prompts/17-executive-briefings/centre-quarterly-report.md) | A fixed one-page quarterly report on a centre you already run: our tracked hires, exits and postings there against the same quarter last year, local market demand for the centre's roles, hiring difficulty and pay, new centres opening nearby, and a Green, Amber or Red call. | 6–10 min |
| [Location decision memo](../prompts/17-executive-briefings/location-decision-memo.md) | A one-page decision memo choosing between 2–3 candidate cities for a planned team: the recommendation, options compared on talent pool, hiring difficulty, annual base-pay cost of the team, local competition and country basics, the risks, and the decision you're asking for. | 6–10 min |
| [Own centre or partner: decision memo](../prompts/17-executive-briefings/captive-or-partner-memo.md) | A one-page memo on whether to staff a block of work in one city with your own centre or an outsourcing partner: talent pool and difficulty per role, your own annual base-pay cost, how strongly service providers already hire these roles there, what peers do, a lean with the reasons, risks and the decision to take. | 6–10 min |
| [Talent brief for entering a new country](../prompts/17-executive-briefings/country-entry-brief.md) | A one-page brief on whether you can staff up to 4 roles in a new country: pool, hiring difficulty and base pay per role with a rating, where in the country the people are, who you would compete with, labour-market basics, 90 days of layoff and centre news, and an overall verdict. | 6–10 min |

## Playbooks for you

- [**Choose a city for a new hub**](../playbooks/playbook-new-hub-city.md): Go from a list of candidate cities to a signed-off location for a new hub or capability centre, with its staffing plan and annual base-pay cost.
- [**Set up in a new country**](../playbooks/playbook-enter-new-country.md): Decide whether and how you can staff a country you don't operate in yet, before any city is chosen.
- [**Annual review of our sites**](../playbooks/playbook-annual-site-review.md): Decide where next year's headcount goes across the sites you already run, find sites under supply or attrition pressure and set up a standing quarterly report.

Prefer paper? [Download the Location Strategy & GCC cheat sheet (PDF)](../pdf/roles/location-strategy-gcc.pdf).

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
