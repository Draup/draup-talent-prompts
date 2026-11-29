[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Prompts for Recruiter & Sourcer

Know where the people are, who to target, what to pay and how to pitch.

136 prompts, grouped by job.

Work at a staffing or RPO firm? See [Prompts for Staffing & RPO Firms](staffing-rpo-firms.md).

**First:** [connect Draup for Talent](../guides/connect.md), then run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) once per chat so every answer is tailored to your hiring context.

## Start with these 5

| # | Prompt | What you get | Time |
|---|---|---|---|
| 1 | [Intake meeting brief for a new req](../prompts/07-recruiting-and-sourcing/intake-brief.md) | A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree. | 6–10 min |
| 2 | [Target companies to source from](../prompts/07-recruiting-and-sourcing/target-companies.md) | The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first. | 2–4 min |
| 3 | [Build a Boolean search string](../prompts/07-recruiting-and-sourcing/boolean-string.md) | Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city. | 4–6 min |
| 4 | [Recommend an offer range for a req](../prompts/03-pay-benchmarks/offer-range.md) | Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req. | 2–4 min |
| 5 | [Candidate pitch versus target employers](../prompts/07-recruiting-and-sourcing/pitch-angles.md) | Three pitch lines per target employer, built from where its employees rate it weakest and where your company scores better or has a real strength, plus a check of your pay range against the local market band. | 4–6 min |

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
| [Where the talent sits in a country](../prompts/01-talent-supply/country-hotspots.md) | A ranked list of the metros holding a role's talent in one country, with each metro's share of the national pool, median base pay, how concentrated the market is, and growth in the top hubs. | 2–4 min |
| [Which industries hold the talent](../prompts/01-talent-supply/industries.md) | The industries where a role's talent works in one place, set against where the job postings are, so you can see which industries are under-tapped recruit-from pools and which are contested, plus the biggest local employers in the best pools. | 2–4 min |
| [Talent with our industry experience](../prompts/01-talent-supply/industry-experience.md) | For one role across up to 5 places: how many people already work in your industry (and adjacent ones), what share of each pool that is, where your industry ranks, and how much wider the pool gets if industry experience becomes a nice-to-have. | 2–4 min |
| [Size a niche skill combination](../prompts/01-talent-supply/skill-combo.md) | How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up. | 2–4 min |
| [Where a skill clusters in a country](../prompts/01-talent-supply/skill-hotspots.md) | For one role and one scarce skill, the metros in a country where people in that role most often list the skill: the skill-filtered pool with its range, its share of each metro's role pool against the national share, and median base pay, so you find skill clusters rather than just big cities. | 4–6 min |

### Hiring difficulty

| Prompt | What you get | Time |
|---|---|---|
| [Rank open roles by hiring difficulty](../prompts/02-hiring-difficulty/rank-open-roles.md) | Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time. | 2–4 min |
| [Why is this role hard to hire?](../prompts/02-hiring-difficulty/why-hard.md) | A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each. | 4–6 min |
| [Easier roles to hire instead](../prompts/02-hiring-difficulty/easier-roles.md) | Up to 8 adjacent roles ranked by how much easier they are to hire than your target role in the same place, with talent pool, score, shared skills and the bridge skills a hire would need to learn. | 4–6 min |
| [Will lowering the experience bar help?](../prompts/02-hiring-difficulty/experience-bar.md) | How much the talent pool grows if you lower the minimum experience for a role (e.g. 8+ to 5+ years), what local postings typically ask, the modelled pay difference, and a lower, consider or keep verdict. | 2–4 min |
| [Are my must-have skills too narrow?](../prompts/02-hiring-difficulty/must-have-skills.md) | How far each must-have skill shrinks the talent pool for a role in one place, the pool if candidates need all of them, how often local postings ask for each, and the largest must-have set that still leaves a workable pool. | 4–6 min |
| [Score a niche role Draup doesn't name](../prompts/02-hiring-difficulty/niche-title.md) | For an internal or niche title Draup doesn't list, the closest Draup role and its difficulty score, the skills that set the niche apart, the niche's share of the pool and of postings, and whether it is harder than the parent role suggests. | 4–6 min |
| [Hardest roles across a company's sites](../prompts/02-hiring-difficulty/multi-site.md) | For one company across 2–3 of its sites: its most-posted roles in the last 12 months, each scored on Draup's 0–10 hiring-difficulty scale site by site and sorted into hard everywhere, a local problem or manageable, with the action each pattern calls for. | 4–6 min |
| [Rescue a req that won't fill](../prompts/02-hiring-difficulty/rescue-req.md) | Every lever on a stalled requisition sized against the req as it stands (must-have skills, experience, pay, place and role), the two to pull first, and a short script to agree them with the hiring manager. | 4–6 min |
| [Market problem or our process?](../prompts/02-hiring-difficulty/market-or-process.md) | A clear verdict on whether a slow req is held back by the market (difficulty, pool, demand, pay) or by your own hiring process, with the one funnel stage to fix and the number behind it. | 2–4 min |
| [Triage my stalled reqs](../prompts/02-hiring-difficulty/triage-stalled-reqs.md) | Up to four stalled reqs across up to three places, each classed as pay-blocked, spec-blocked, market-hard or likely process, ranked by how fast one change would unblock it, with an owner and a check-back date for each. | 4–6 min |
| [How hard is this skill to hire?](../prompts/02-hiring-difficulty/skill-hard.md) | For one skill in one place (often a new AI skill), how many people in the roles that hold it list it, what share of those pools that is, how fast postings asking for it are growing, and a plain verdict with the best role to hire from or build on. | 4–6 min |
| [Set fill-time targets by role difficulty](../prompts/02-hiring-difficulty/fill-time-targets.md) | Tiered days-to-fill targets for up to 10 roles in one place, built from your own history and Draup's hiring difficulty, pool pressure and posting momentum, with the roles that are slower than the market explains flagged for a process review. | 4–6 min |

### Pay benchmarks

| Prompt | What you get | Time |
|---|---|---|
| [Pay range for one role and city](../prompts/03-pay-benchmarks/range-one-city.md) | A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD. | 1–2 min |
| [One role's pay across cities](../prompts/03-pay-benchmarks/role-across-cities.md) | A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first. | 1–2 min |
| [Pay by years of experience](../prompts/03-pay-benchmarks/experience-ladder.md) | A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate. | 2–4 min |
| [Who pays most for this role](../prompts/03-pay-benchmarks/by-employer.md) | Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median. | 2–4 min |
| [Benefits rivals advertise for a role](../prompts/03-pay-benchmarks/benefits-advertised.md) | The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company. | 4–6 min |
| [Recommend an offer range for a req](../prompts/03-pay-benchmarks/offer-range.md) | Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req. | 2–4 min |
| [Price a role we've never hired](../prompts/03-pay-benchmarks/new-role-price.md) | A starting base-pay benchmark for a new or emerging role in one place: whether Draup has the role itself, the 2–4 closest Draup roles chosen from its role family with the reason for each, their pay and evidence, a blended midpoint and a confidence label. | 2–4 min |
| [Is our posted pay range competitive?](../prompts/03-pay-benchmarks/posted-range-check.md) | How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment. | 2–4 min |
| [Hourly equivalents for frontline roles](../prompts/03-pay-benchmarks/hourly-frontline.md) | Draup's annual base pay for store, warehouse and other frontline roles turned into hourly equivalents at your standard hours, by place, with the 10th–90th range, salaries behind each figure, a flag where part-time pay may drag the low end down, and your current rates placed against market. | 2–4 min |
| [Counter a competing offer](../prompts/03-pay-benchmarks/counter-offer.md) | A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band. | 2–4 min |
| [Contract rates for a role](../prompts/03-pay-benchmarks/contract-rates.md) | Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls. | 2–4 min |
| [Relocation offer for an international hire](../prompts/03-pay-benchmarks/international-move.md) | Destination-market offer points for a candidate moving between countries, with the origin and destination experience-band medians, the USD gap and what the move means against the candidate's current base. | 2–4 min |
| [Pay quote sheet for my hubs](../prompts/03-pay-benchmarks/hub-quote-sheet.md) | One sheet of Draup base pay for up to 5 roles in up to 3 hub cities, at the experience level you hire, in local and one reporting currency, with every thin or placeholder figure flagged before a recruiter quotes it. | 2–4 min |

### Location and GCC strategy

| Prompt | What you get | Time |
|---|---|---|
| [Find a leader for the new centre](../prompts/04-location-strategy/site-leader.md) | The leadership bench in one candidate city: how deep the local pool is for 2–3 leadership roles and its senior band, how experienced and settled those people are, which employers hold the most senior leaders locally (counts only) and who else is recruiting leaders there. | 4–6 min |
| [Who I'd compete with in a city](../prompts/04-location-strategy/local-competition.md) | The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard. | 2–4 min |

### Talent competitors

| Prompt | What you get | Time |
|---|---|---|
| [What's behind a rival's hiring surge](../prompts/05-talent-competitors/hiring-surge.md) | Which months a rival's job postings spiked, which functions, work areas, titles and skills drove it, and whether it is real growth against the same months last year or a seasonal peak. | 4–6 min |
| [Where a rival's leavers go](../prompts/05-talent-competitors/leaver-destinations.md) | The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool. | 2–4 min |
| [Is a rival targeting our team?](../prompts/05-talent-competitors/targeting-our-team.md) | An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict. | 4–6 min |
| [Which rivals are cutting, and who gains](../prompts/05-talent-competitors/cutting-who-gains.md) | One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent. | 4–6 min |
| [Why candidates turn down our offers](../prompts/05-talent-competitors/offer-declines.md) | For one role and city: our offer against the market and against the employers candidates chose instead, the terms those employers advertise that we don't, their brand edge on the themes that matter, and a Pay, Terms or Brand verdict on the main reason offers are declined. | 4–6 min |

### Hiring demand

| Prompt | What you get | Time |
|---|---|---|
| [Hiring demand snapshot for one role](../prompts/06-hiring-demand/snapshot.md) | A one-page read on demand for one role in one market: postings and growth, who is hiring, the skills and experience asked for, and the contract and remote mix. | 4–6 min |
| [Who is hiring this role most](../prompts/06-hiring-demand/top-hirers.md) | A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label. | 2–4 min |
| [Is demand rising or falling?](../prompts/06-hiring-demand/trend.md) | A 24-month view of postings for one role or skill in one market: this 12 months vs the previous 12, the latest quarter vs a year earlier, peak and low months, the industries driving the change, and a plain verdict. | 2–4 min |
| [Demand for one role, city by city](../prompts/06-hiring-demand/by-city.md) | A side-by-side of up to 5 cities for one role: 12-month postings, growth vs the previous 12, 6-month momentum, a Heating / Cooling / Turning / Flat status per city, the biggest employers in each and the employers that drove the change in the two biggest movers. | 4–6 min |
| [Demand across one state or province](../prompts/06-hiring-demand/state-sweep.md) | Postings for one role across the main metros of one state or province, this year vs last, ranked, with the share of demand outside those metros and the top employers in the busiest and fastest-growing metro. | 4–6 min |
| [Compare demand across several roles](../prompts/06-hiring-demand/compare-roles.md) | Up to 4 related roles side by side in one market: 12-month postings, growth on last year, latest-quarter momentum and a verdict for each, plus the experience bar, the top in-house employer, the staffing share and the employers competing for the whole team. | 4–6 min |
| [Demand by specialty within a role](../prompts/06-hiring-demand/specialties.md) | For one role in one market: postings grouped into up to 5 specialties, units or practice areas from posted titles (e.g. ICU, emergency and operating room for nurses; audit, tax and cost for accountants), this year vs last, with the top employers in the largest and fastest-growing specialty. | 4–6 min |
| [Skills employers ask for in postings](../prompts/06-hiring-demand/top-skills.md) | The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list. | 4–6 min |
| [Which industries hire for a skill](../prompts/06-hiring-demand/industries.md) | Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most. | 2–4 min |
| [Contract, part-time and remote mix](../prompts/06-hiring-demand/work-mix.md) | How employers hire for one role in up to 3 markets: the full-time, contract, temporary, part-time and intern split, how the contract share moved in a year, the explicitly remote share, and who posts the contract roles. | 2–4 min |
| [How much hiring runs through agencies](../prompts/06-hiring-demand/agency-share.md) | The share of postings placed by staffing and recruitment firms for up to 4 roles in one market (or one role in up to 4 markets), this year vs last, with the agencies behind it, untagged posters that look like agencies and, optionally, each rival agency's trend and key clients. | 4–6 min |
| [Shift and sign-on terms in job ads](../prompts/06-hiring-demand/shift-terms.md) | For one shift-based role in one market: the share of postings mentioning nights, weekends, as-needed (per diem) or on-call work and sign-on, retention or relocation incentives, this year vs last, with the employers using each most. | 4–6 min |
| [How much experience postings ask for](../prompts/06-hiring-demand/experience-bar.md) | The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares. | 2–4 min |
| [Most requested certifications for a role](../prompts/06-hiring-demand/certifications.md) | The top 10 certifications named in postings for one role in one market, with spelling variants merged, a floor-to-ceiling share of postings for each, and a must-ask, common or niche verdict. | 2–4 min |
| [Software and tools named in postings](../prompts/06-hiring-demand/tools.md) | The top 15 software products, platforms and AI assistants named in postings for one role in one market, merged across Draup's product and skill lists, grouped by type, with each one's share of postings. | 2–4 min |
| [What top employers' job ads ask for](../prompts/06-hiring-demand/read-jds.md) | A side-by-side read of recent real job descriptions from 2–3 top employers for one role: years asked, must-haves, tools, scope and selling points, set against the skills the whole market asks for. | 4–6 min |
| [Job titles employers use for a role](../prompts/06-hiring-demand/job-titles.md) | The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role. | 2–4 min |
| [Most in-demand roles in a market](../prompts/06-hiring-demand/hot-roles.md) | What a city, country or industry is hiring for: departments ranked by postings with change on last year, the top roles inside the biggest and fastest-growing departments, and the largest employers posting there. | 4–6 min |
| [Rival hiring for my roles](../prompts/06-hiring-demand/rival-roles.md) | For up to 3 named competitors and up to 3 of your roles in one market: each rival's postings per role this year vs last, a New / Ramping / Steady / Slowing / Not posting label per cell, a recent-quarter turn flag and where your company ranks among them. | 2–4 min |
| [Remote employers competing for a role](../prompts/06-hiring-demand/remote-employers.md) | The employers posting explicitly remote roles for one role across a country, this year vs last, with a New / Ramping / Steady / Slowing label each, and the explicitly remote share of all postings, so you know who competes with every local market for your candidates. | 2–4 min |
| [Industry peers hiring my role, by hub](../prompts/06-hiring-demand/industry-peers.md) | For one role in up to 3 hub cities: how much of the hiring comes from your own industry, which industry peers are posting now, how that compares with your industry's share of the talent pool, and which other industries to recruit from. | 4–6 min |
| [Monthly scorecard for my critical roles](../prompts/06-hiring-demand/critical-roles-scorecard.md) | One monthly page for up to 4 critical roles in one market: posting momentum against a year ago, hiring difficulty, your pay against the median, who is hiring now and an Act now / Watch / Hold priority for each role. | 4–6 min |

### Recruiting and sourcing

| Prompt | What you get | Time |
|---|---|---|
| [Target companies to source from](../prompts/07-recruiting-and-sourcing/target-companies.md) | The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first. | 2–4 min |
| [Feeder companies behind a role](../prompts/07-recruiting-and-sourcing/feeder-companies.md) | The employers today's people in your role and city worked at before, compared with where they work now, so you can spot the companies that train this talent and then lose it, and add them as a second ring to your search. | 2–4 min |
| [Schools that produce this talent](../prompts/07-recruiting-and-sourcing/schools.md) | The universities, colleges and training programmes most listed by people already in your role and city, cleaned and labelled by type, with three picks for alumni outreach and three for early-career or skills-based pipelines. | 2–4 min |
| [Profile the talent pool](../prompts/07-recruiting-and-sourcing/pool-profile.md) | An aggregate profile of the people doing a role in one place: where they work now and how concentrated that is, where they studied, the credentials they hold, and how long they stay, ready to turn into a target list. | 4–6 min |
| [How movable is this talent pool](../prompts/07-recruiting-and-sourcing/approachability.md) | How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message. | 4–6 min |
| [Adjacent titles to widen the search](../prompts/07-recruiting-and-sourcing/adjacent-titles.md) | The titles employers post and the titles people actually use for your role, the gap between the two, and up to four peer roles sized in your city, each marked add, add with a screen, or leave out. | 2–4 min |
| [Build a Boolean search string](../prompts/07-recruiting-and-sourcing/boolean-string.md) | Three ready-to-paste Boolean strings (narrow, balanced, broad) built from real posting titles, profile titles, the skills employers ask for and Draup's peer roles, each with its measured reach in Draup's profiles for your city. | 4–6 min |
| [Intake meeting brief for a new req](../prompts/07-recruiting-and-sourcing/intake-brief.md) | A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree. | 6–10 min |
| [Candidate pitch versus target employers](../prompts/07-recruiting-and-sourcing/pitch-angles.md) | Three pitch lines per target employer, built from where its employees rate it weakest and where your company scores better or has a real strength, plus a check of your pay range against the local market band. | 4–6 min |
| [Credential stack for a role](../prompts/07-recruiting-and-sourcing/credential-stack.md) | The certifications employers ask for in postings next to the ones people in the role actually hold, merged and ranked, so you know which to filter on, which to make nice-to-have, and which shrink the pool. | 2–4 min |
| [Talent affected by recent layoffs](../prompts/07-recruiting-and-sourcing/layoff-talent.md) | Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals. | 4–6 min |
| [Recruit from one target company](../prompts/07-recruiting-and-sourcing/company-deep-dive.md) | A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from. | 4–6 min |
| [Other cities to source from](../prompts/07-recruiting-and-sourcing/other-cities.md) | A ranked list of other cities in the country where people in your role live, with Draup profile counts and local base pay against your home city, so you can open remote or relocation searches where the pool is deep and pay expectations fit. | 2–4 min |
| [Source countries for international recruitment](../prompts/07-recruiting-and-sourcing/source-countries.md) | For one role, up to 3 source countries per pass compared on talent pool and projected growth, base pay in USD against your destination market, how hard the role is to hire at home, and labour-market basics, with a verdict per country and the ethical-recruitment checks to run first. | 6–10 min |
| [Where people with a skill stack work](../prompts/07-recruiting-and-sourcing/skill-stack-employers.md) | Where people who list your must-have skill combination work today, the job titles they actually use, and (for a country) the cities they live in, so you can search on skills when the job title is too generic to find them. | 2–4 min |
| [Sourcing plan for one req](../prompts/07-recruiting-and-sourcing/req-plan.md) | A one-page day-one sourcing plan for a single req: five companies to search first, the titles to use, a ready-to-paste Boolean string with its reach, two or three back-up cities, and one pitch line, each tied to the number behind it. | 6–10 min |
| [Find a specialty inside a broad role](../prompts/07-recruiting-and-sourcing/specialty-pool.md) | The size and location of a specialty that Draup files under a broader role (e.g. ICU nurses inside Registered Nurse): the employers that hold it, who posts for it, the titles in use and the credential that marks it. | 4–6 min |
| [Where credential holders work and live](../prompts/07-recruiting-and-sourcing/credential-holders.md) | Where people who list a given certification (e.g. CCRN, CISSP, PMP) live by metro and work by employer, what jobs they hold, and which employers ask for it in postings. | 4–6 min |
| [Degree mix of the talent pool](../prompts/07-recruiting-and-sourcing/degree-mix.md) | The share of people in a role and place whose highest degree is a bachelor's, master's or doctorate, for the whole pool and for the experience band you are hiring, plus the schools they come from, so you can tell whether a degree requirement is realistic. | 2–4 min |
| [Outreach volume for one req](../prompts/07-recruiting-and-sourcing/outreach-volume.md) | How many people to contact each week to reach a slate of a given size by your date, built from the measured reach of your search, the share of that pool likely to move and your own response and conversion rates, with a warning when the plan would exhaust the market. | 2–4 min |
| [Phone-screen kit for one req](../prompts/07-recruiting-and-sourcing/screen-kit.md) | A one-page phone-screen kit for one role and city: the skills most job postings demand (knock-outs) and the ones that only set people apart, interchangeable skill groups, the experience employers ask for, titles that count as a match, eight screening questions, and a check of your pay range against Draup's band. | 2–4 min |
| [Are we hiring from the right companies?](../prompts/07-recruiting-and-sourcing/hire-source-check.md) | A side-by-side of the companies your last year's hires for one role came from and the companies where that role's talent actually works in your city, showing the big employers you never recruit from, how much you lean on two or three sources, and three companies to add next quarter. | 2–4 min |
| [How a target company levels a role](../prompts/07-recruiting-and-sourcing/target-levels.md) | A level map for up to two target companies in your city: which titles they use for the work, how many years of experience sit behind each title against the market, and which titles to search for the level you are hiring. | 4–6 min |
| [Find talent with military experience](../prompts/07-recruiting-and-sourcing/military-talent.md) | Where people in a role whose work history includes military service live, the metros where they are concentrated against the overall pool, which employers they work for now, and three outreach angles for a military or veteran hiring programme. | 2–4 min |

### Skills and job architecture

| Prompt | What you get | Time |
|---|---|---|
| [Draft a job description from postings](../prompts/08-skills-and-roles/jd-draft.md) | An editable job description grounded in what employers in your market post for the role, plus an evidence table showing how common each requirement is and the experience level the market typically asks for. | 2–4 min |
| [Audit our job description against the market](../prompts/08-skills-and-roles/jd-audit.md) | A redline of an existing job description against what employers in your market post for the role: the title, the experience asked, how common each requirement is, the in-demand skills it leaves out, and wording to fix. | 2–4 min |
| [Which roles need this skill](../prompts/08-skills-and-roles/roles-for-a-skill.md) | For one skill in your market: the job titles, functions and kinds of work that ask for it, and the skills most often paired with it, so you know who to train first and what to bundle into a learning pathway. | 2–4 min |

### Employer brand

| Prompt | What you get | Time |
|---|---|---|
| [Rivals whose people we can win](../prompts/10-employer-brand/win-rivals.md) | A short, ranked list of the companies you already hire from whose employees rate them lowest on the themes you are strongest on, with the theme to pitch and the hiring evidence for each, ready to hand to sourcers. | 4–6 min |
| [Employer brand in one city](../prompts/10-employer-brand/city.md) | How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust. | 2–4 min |
| [Position our brand in a new city](../prompts/10-employer-brand/new-city.md) | For a city where you have few or no employee reviews, how the local employers hiring your role score on employer brand, and the open position your company can credibly claim when you start recruiting there. | 4–6 min |
| [Turn brand strengths into recruiting messages](../prompts/10-employer-brand/messaging.md) | Three recruitment message pillars built from what your employees rate highly, each with its evidence, a headline and draft copy for your channel, plus the claims to avoid and the benefits candidates in that market already see everywhere. | 2–4 min |
| [Which benefits should we lead with?](../prompts/10-employer-brand/benefits.md) | A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs. | 4–6 min |
| [Recruiter pitch card against a rival](../prompts/10-employer-brand/pitch-card.md) | A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two. | 2–4 min |
| [News that could hurt our employer brand](../prompts/10-employer-brand/news.md) | A 90-day read of layoffs, restructuring, centre openings, hiring plans and HR leadership news about you and up to two talent rivals, with the stories candidates are most likely to raise and an honest recruiter answer for each. | 2–4 min |

### Diverse talent pipelines

| Prompt | What you get | Time |
|---|---|---|
| [Gender mix of a talent pool](../prompts/11-diverse-talent/gender-mix.md) | The inferred gender split of one role in one place from two Draup views, set against the same role in the country and worldwide and against women's share of the national workforce, with the pool size alongside for scale. | 2–4 min |
| [Cities with more women in a role](../prompts/11-diverse-talent/women-hotspots.md) | A ranked list of cities in one country where people in a role work, with the number of women (inferred) and their share in each city against the national share, so you can see where to source beyond the main hub. | 2–4 min |
| [Is a balanced shortlist realistic here?](../prompts/11-diverse-talent/slate-check.md) | A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most. | 2–4 min |
| [Where women in a role work](../prompts/11-diverse-talent/women-employers.md) | The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams. | 4–6 min |
| [Where women in a role studied](../prompts/11-diverse-talent/women-schools.md) | The top universities and colleges attended by women currently in a role in one place (inferred, aggregate), with variants merged and non-degree rows removed, and women-only colleges and diploma routes flagged, to focus campus and outreach partnerships. | 4–6 min |
| [Big STEM campuses with gender balance](../prompts/11-diverse-talent/campus-women.md) | A shortlist of universities and colleges in a place that combine large STEM graduate output with a high share of women graduates (Draup's 0–10 gender diversity index), optionally narrowed to the field you hire into, plus women-only colleges worth adding and a check of whether early-career people in the role are more gender-balanced than experienced ones. | 2–4 min |
| [Adjacent roles with more women](../prompts/11-diverse-talent/adjacent-roles.md) | Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate. | 2–4 min |
| [Women's share by industry for a role](../prompts/11-diverse-talent/industry-mix.md) | For one role in one place, which industries employ most of the talent and women's share (inferred) of the role in each, so sourcing can point at industries with a more balanced pool, not just individual companies. | 2–4 min |
| [Specialisms with more women in a role](../prompts/11-diverse-talent/specialisms.md) | Women's share (inferred) across up to 5 specialisms inside one role in one place (for example compliance-focused vs testing-focused security analysts), against the role as a whole, so you know which specialism to lead sourcing and job ads with, or that the mix is much the same throughout. | 2–4 min |
| [Where women in a role worked before](../prompts/11-diverse-talent/worked-before.md) | The 10–15 earlier employers that women now in a role in one place most often came from (inferred gender, aggregate counts), grouped by type, so you can recruit from proven feeders and spot routes in from other industries. | 4–6 min |
| [Slate odds for all open requisitions](../prompts/11-diverse-talent/slate-portfolio.md) | One table of gender-balanced slate odds across up to 5 open requisitions (inferred gender, Draup profiles): women's share of each qualified pool, the chance a slate meets its target, the longlist needed, a feasible, stretch or unrealistic verdict, and one tested lever for the hardest requisitions. | 4–6 min |
| [Requirements that narrow the women's pool](../prompts/11-diverse-talent/requirements-check.md) | For one role in one place, women's share (inferred) among profiles that meet each must-have on its own (experience and up to 4 skills) and all of them together, against the whole pool, so you can show a hiring manager which requirement narrows the women's pool, which narrows everyone, and which make no difference. | 2–4 min |
| [Bootcamp and community routes into a role](../prompts/11-diverse-talent/nondegree-routes.md) | The community and technical colleges, bootcamps, non-profit training programmes and certificate programmes that appear most on the profiles of women currently in a role in one place (inferred gender, aggregate counts), ranked as partner channels for routes in that don't need a four-year degree. | 4–6 min |

### Campus and early careers

| Prompt | What you get | Time |
|---|---|---|
| [Brief me before a campus visit](../prompts/12-campus-and-early-careers/visit-brief.md) | A one-page profile of one named university: graduates, field strength and rank in its city, research and gender indices, how many early-career people in your role studied there, and which employers and cities its alumni now work in. | 2–4 min |
| [Write a graduate job advert](../prompts/12-campus-and-early-careers/graduate-advert.md) | A ready-to-edit graduate or intern advert grounded in entry-level postings for the role: the title students search for, must-have and nice-to-have skills with their market shares, and an eligibility line that names adjacent degrees. | 2–4 min |
| [Internship and graduate-scheme postings](../prompts/12-campus-and-early-careers/intern-postings.md) | How much of a role's hiring in a place is internships, which employers run the most internships and graduate schemes, and the intern titles they use, with job boards and training providers separated out. | 2–4 min |
| [When to open graduate applications](../prompts/12-campus-and-early-careers/application-calendar.md) | A month-by-month read, per country, of when employers post graduate, intern and entry-level jobs for your role, so you can time application launches before the peak rather than after it. | 4–6 min |
| [Schools early-career hires come from](../prompts/12-campus-and-early-careers/feeder-schools.md) | The universities that people in their first three years in a role, in a city or at a named competitor, actually studied at, set against each university's graduate output to show under-tapped and over-performing campuses. | 2–4 min |
| [Where early-career talent works now](../prompts/12-campus-and-early-careers/early-career-employers.md) | The employers and cities where people with 0–3 years in a role currently work, so you know who you compete with for graduates and where to recruit juniors with a first job behind them. | 2–4 min |
| [Graduate pitch against rival employers](../prompts/12-campus-and-early-careers/graduate-pitch.md) | The employer-brand scores of the three biggest entry-level hirers for your role in a city, where each is weakest on what graduates care about, and three campus pitch lines that play to those gaps. | 4–6 min |
| [Graduate job titles by country](../prompts/12-campus-and-early-careers/graduate-titles.md) | The titles early-career people actually hold and the titles entry-level postings use for one graduate role in up to 3 places, merged into a paste-ready title set per place for sourcing, adverts and every gender, school or employer check. | 2–4 min |

### Company workforce

| Prompt | What you get | Time |
|---|---|---|
| [What a company is hiring for now](../prompts/13-company-workforce/hiring-now.md) | The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for. | 2–4 min |
| [Decode a company's job ads](../prompts/13-company-workforce/job-ads.md) | How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads. | 2–4 min |

### Industry talent outlook

| Prompt | What you get | Time |
|---|---|---|
| [Fastest-growing companies in an industry](../prompts/14-industry-outlook/growers.md) | The companies adding people fastest in an industry, cleaned of spin-off and re-tagging artefacts, with how much each is posting, the roles they hire most and which of them post for your role, so you know who will compete hardest for your talent (or, for agencies, who to approach). | 4–6 min |
| [Startups competing for talent in a city](../prompts/14-industry-outlook/startups.md) | The young companies in an industry headquartered in your city, ranked by Draup's momentum score, with how much each is posting and the roles they hire for, so you know which startups will compete for your candidates and how to position against them. | 2–4 min |

### Talent signals

| Prompt | What you get | Time |
|---|---|---|
| [Weekly talent sweep of my competitors](../prompts/15-talent-signals/weekly-sweep.md) | A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week. | 2–4 min |
| [Hiring pace alerts for my watch-list](../prompts/15-talent-signals/hiring-pace-alerts.md) | For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it. | 2–4 min |
| [New roles my rivals started posting](../prompts/15-talent-signals/new-rival-roles.md) | For up to 4 rivals: the role themes that appeared in the last 30 days' job postings but not in the 90 days before, or that suddenly doubled, with example titles and any news that explains them. | 2–4 min |
| [Talent news on one company](../prompts/15-talent-signals/company-news.md) | A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update. | 2–4 min |
| [Turn a news item into actions](../prompts/15-talent-signals/signal-to-action.md) | For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners. | 4–6 min |
| [Deals that move talent in my market](../prompts/15-talent-signals/deals-that-move-talent.md) | Recent acquisitions, mergers and take-privates in your industry or watch-list ranked by talent impact, with the acquired company's size and hiring trend, the deal type and the likely recruiting window or retention risk for you. | 2–4 min |
| [What changed this month for my role](../prompts/15-talent-signals/role-market-monthly.md) | A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves. | 2–4 min |
| [What's new since last week](../prompts/15-talent-signals/whats-new.md) | Paste last week's sweep or brief and get only what changed: new items, updates on open items (rumours confirmed or denied, cuts sized, deals closed) and items to retire, so the weekly read stays short. | 2–4 min |
| [Is this layoff rumour real?](../prompts/15-talent-signals/rumour-check.md) | For one layoff claim from a forum, a social post or the grapevine: a Confirmed, Partly confirmed, Disputed or Unverified verdict from Draup news and any company statement, the company's hiring trend in that team and place, and what would settle it. | 2–4 min |
| [This week's talent moves in my city](../prompts/15-talent-signals/city-week.md) | A weekly read of one metro: which companies are releasing people and which are opening or growing teams there, each tagged release, demand or capacity, with recent postings for the biggest movers and the one event that matters most for you. | 4–6 min |

### Contingent workforce and vendors

| Prompt | What you get | Time |
|---|---|---|
| [Contract rate card for a bid](../prompts/16-contingent-and-vendors/rate-card.md) | A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price. | 2–4 min |

## Playbooks for you

- [**Open a hard-to-fill req**](../playbooks/playbook-hard-to-fill-req.md): Turn a new, urgent or unusual requisition into an agreed spec, an offer range, a target-company list, a pitch and a search string before sourcing starts.
- [**Stop losing people to one rival**](../playbooks/playbook-beat-talent-competitor.md): Confirm which rival takes your people, find where and at what career stage you lose, decide whether pay or brand is the gap, and arm recruiters and managers with an honest response.
- [**Build a gender-balanced shortlist**](../playbooks/playbook-diverse-slate.md): Test whether a gender-balanced shortlist is realistic for a requisition and widen the pool with evidence, using aggregate market data only.
- [**Respond to a rival's layoffs**](../playbooks/playbook-rival-layoffs.md): Check whether a rival's job cuts are real, size the talent affected in your roles, and reach the people affected at the right time with a respectful, honest offer.
- [**Refresh our employer brand**](../playbooks/playbook-employer-brand-refresh.md): Rebuild your recruiting message on evidence: where your brand wins and loses against rivals, whether pay or brand is the real gap, which benefits to lead with and where to spend campaign budget.
- [**Unblock stalled reqs this week**](../playbooks/playbook-unblock-stalled-reqs.md): Find out why several reqs are stuck, fix the process or the spec, widen the search and reset slate dates the hiring manager can trust.

Prefer paper? [Download the Recruiter & Sourcer cheat sheet (PDF)](../pdf/roles/recruiter-sourcer.pdf).

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
