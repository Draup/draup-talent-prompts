[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)

# Prompts for Total Rewards & Compensation

Benchmark base pay, set ranges and geo differentials, and build savings cases.

63 prompts, grouped by job.

**First:** [connect Draup for Talent](../guides/connect.md), then run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) once per chat so every answer is tailored to your hiring context.

## Start with these 5

| # | Prompt | What you get | Time |
|---|---|---|---|
| 1 | [Pay range for one role and city](../prompts/03-pay-benchmarks/range-one-city.md) | A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD. | 1–2 min |
| 2 | [One role's pay across cities](../prompts/03-pay-benchmarks/role-across-cities.md) | A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first. | 1–2 min |
| 3 | [Pay by years of experience](../prompts/03-pay-benchmarks/experience-ladder.md) | A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate. | 2–4 min |
| 4 | [Recommend an offer range for a req](../prompts/03-pay-benchmarks/offer-range.md) | Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req. | 2–4 min |
| 5 | [Audit our pay ranges against market](../prompts/03-pay-benchmarks/range-audit.md) | For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market. | 4–6 min |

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
| [Compare a scarce skill across countries](../prompts/01-talent-supply/skill-countries.md) | For one role and one skill across 3–5 countries, how many people list the skill, its share of each country's role pool, the role's national base pay in USD, and which country is deepest and which is best value. | 4–6 min |

### Pay benchmarks

| Prompt | What you get | Time |
|---|---|---|
| [Pay range for one role and city](../prompts/03-pay-benchmarks/range-one-city.md) | A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD. | 1–2 min |
| [One role's pay across cities](../prompts/03-pay-benchmarks/role-across-cities.md) | A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first. | 1–2 min |
| [Which of these roles pays more](../prompts/03-pay-benchmarks/compare-roles.md) | Up to 10 roles ranked by median base pay in one city or country, with ranges, confidence, salaries behind each and the gap to a reference role, ready for levelling, internal moves or reskilling pay jumps. | 1–2 min |
| [City pay versus national pay](../prompts/03-pay-benchmarks/city-vs-national.md) | For up to 10 roles, the city median beside the national median with each role's premium or discount, a verdict per role and a suggested city differential, so you know whether a national pay structure works there. | 1–2 min |
| [Pay by years of experience](../prompts/03-pay-benchmarks/experience-ladder.md) | A junior-to-senior base-pay ladder for one role in one place: Draup's experience bands for that market, the modelled median for each band and the step between bands, with the all-experience range kept separate. | 2–4 min |
| [Draft pay ranges for a job family](../prompts/03-pay-benchmarks/range-grid.md) | A draft salary-range grid (minimum, midpoint, maximum) for up to 4 roles × 3 experience levels in up to 2 places, built from Draup's experience-level medians, with floored or flat levels flagged, policy steps labelled and the range spread stated. | 6–10 min |
| [Who pays most for this role](../prompts/03-pay-benchmarks/by-employer.md) | Employers ranked by median base pay for one role in one city or country, each with the salaries behind it, anecdotal and staffing-firm rows flagged, and your named competitors placed against the market median. | 2–4 min |
| [Offshoring savings on base pay](../prompts/03-pay-benchmarks/offshoring-savings.md) | A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out. | 4–6 min |
| [Benefits rivals advertise for a role](../prompts/03-pay-benchmarks/benefits-advertised.md) | The top benefits employers advertise in job postings for a role and place, up to 3 competitors' benefits banded as standard, frequent or targeted, and a gap, match or lead call on each benefit, checked against how employees rate your benefits, flexibility, pay and learning when you add your company. | 4–6 min |
| [Recommend an offer range for a req](../prompts/03-pay-benchmarks/offer-range.md) | Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req. | 2–4 min |
| [Set pay positioning by hiring difficulty](../prompts/03-pay-benchmarks/positioning-by-difficulty.md) | For up to 8 roles in one place, a lead, match or lag recommendation per role from Draup's hiring difficulty, the target pay point it implies, the uplift versus the market median, and which premium to drop first if budget is tight. | 2–4 min |
| [Price a role we've never hired](../prompts/03-pay-benchmarks/new-role-price.md) | A starting base-pay benchmark for a new or emerging role in one place: whether Draup has the role itself, the 2–4 closest Draup roles chosen from its role family with the reason for each, their pay and evidence, a blended midpoint and a confidence label. | 2–4 min |
| [Remote and relocation pay zones](../prompts/03-pay-benchmarks/remote-zones.md) | A pay-zone map for up to 8 cities built from a basket of up to 4 benchmark roles: each city's index against your base, its zone, where roles disagree, and the adjusted salary for a relocating employee. | 2–4 min |
| [Is our posted pay range competitive?](../prompts/03-pay-benchmarks/posted-range-check.md) | How your posted pay range compares with the ranges rivals advertise in job postings for the same role and place: share of postings starting above your ceiling or topping out below your floor, who advertises above you, and a tested adjustment. | 2–4 min |
| [Audit our pay ranges against market](../prompts/03-pay-benchmarks/range-audit.md) | For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market. | 4–6 min |
| [Check staff pay against market](../prompts/03-pay-benchmarks/staff-market-check.md) | For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix. | 4–6 min |
| [Hourly equivalents for frontline roles](../prompts/03-pay-benchmarks/hourly-frontline.md) | Draup's annual base pay for store, warehouse and other frontline roles turned into hourly equivalents at your standard hours, by place, with the 10th–90th range, salaries behind each figure, a flag where part-time pay may drag the low end down, and your current rates placed against market. | 2–4 min |
| [Counter a competing offer](../prompts/03-pay-benchmarks/counter-offer.md) | A clear match, beat, escalate or hold recommendation when a candidate names a rival offer, placing the rival's figure against Draup's experience-band median, that employer's reported pay for the role (with salary count), hiring difficulty and your band. | 2–4 min |
| [Contract rates for a role](../prompts/03-pay-benchmarks/contract-rates.md) | Where the hourly or daily rates in contract job postings sit for one role and place, set against the employee base-pay equivalent from Draup's benchmark, and where your own contract rate falls. | 2–4 min |
| [Relocation offer for an international hire](../prompts/03-pay-benchmarks/international-move.md) | Destination-market offer points for a candidate moving between countries, with the origin and destination experience-band medians, the USD gap and what the move means against the candidate's current base. | 2–4 min |
| [Market pay movement since our last review](../prompts/03-pay-benchmarks/market-movement.md) | How far Draup's current market medians sit from the figures you used last cycle, per role and place, with a verdict on each, the midpoint each range needs to hold its position, and a clear warning where the comparison isn't like for like. | 2–4 min |
| [Will this offer compress our team?](../prompts/03-pay-benchmarks/offer-compression.md) | For one new-hire offer, which current employees in the same role and place would earn less than the newcomer despite equal or more experience, where each stands against Draup's experience-band median, and what each fix would cost. | 2–4 min |
| [Structure increase by country](../prompts/03-pay-benchmarks/structure-increase.md) | An indicative salary-structure increase for each of 2–4 countries, built from Draup's latest country inflation figure and where your midpoints sit against Draup's market medians, with the method shown so reward can adjust it. | 4–6 min |
| [Benefits norms across countries for a role](../prompts/03-pay-benchmarks/benefits-by-country.md) | The benefits employers name most in job postings for one role in 2–4 countries side by side, banded as norm, common or niche within each country, sorted into global and local norms, with your own gaps per country. | 2–4 min |
| [Contract rates across several cities](../prompts/03-pay-benchmarks/contract-rate-map.md) | For one role you place on contract, a map of up to 4 cities showing where posted hourly and weekly rates run richest or leanest against local staff base pay, so you know where to send available contractors and what to quote. | 4–6 min |
| [Pay quote sheet for my hubs](../prompts/03-pay-benchmarks/hub-quote-sheet.md) | One sheet of Draup base pay for up to 5 roles in up to 3 hub cities, at the experience level you hire, in local and one reporting currency, with every thin or placeholder figure flagged before a recruiter quotes it. | 2–4 min |
| [Country pay index for a global structure](../prompts/03-pay-benchmarks/country-index.md) | A pay index for up to 12 countries against your reference country, built separately for store and head-office benchmark roles, with a suggested multiplier per country, a flag where one multiplier cannot fit both groups, and a raise, lower or hold call against your current multipliers. | 4–6 min |
| [Pay zones across our store network](../prompts/03-pay-benchmarks/national-zones.md) | A draft geographic pay-zone map for a national store network: each metro's median base pay for your main store roles as a percentage of the national median, a zone per metro, role-specific and placeholder metros flagged, and moves against your current zones. | 4–6 min |
| [Slot roles into our grade structure](../prompts/03-pay-benchmarks/grade-slotting.md) | Each benchmark role placed in the grade whose midpoint is closest to Draup's market median in one place, with borderline and wide-market roles flagged, a fit, possible-move or regrade-review verdict against today's grade, and any roles whose market order contradicts your grade order. | 2–4 min |
| [Check Draup against our salary survey](../prompts/03-pay-benchmarks/survey-check.md) | For up to 10 role-and-place rows, your survey median beside Draup's market median with the gap, an agree, explainable-gap, divergent or check-job-match verdict, whether the differences are systematic or role-specific, and which rows Draup supports and which to price on the survey alone. | 2–4 min |
| [Build the case for higher rates](../prompts/03-pay-benchmarks/rate-increase-case.md) | For one contract role in one market, evidence for or against a rate increase at a client review: how far posted contract rates have moved past your current rate in a year, which test increase still keeps your market position, demand and hiring-difficulty pressure, and the counter-points the client will raise. | 4–6 min |
| [Build our annual market data file](../prompts/03-pay-benchmarks/market-data-file.md) | A fixed-column market data file for up to 10 job codes in one country and up to 2 cities: Draup's median, 10th–90th percentiles, salaries, confidence, refresh date and a usable, thin, indicative or placeholder flag per row, as a table and a paste-ready comma-separated block you can load and keep as next cycle's baseline. | 2–4 min |
| [Explain new pay ranges to managers](../prompts/03-pay-benchmarks/manager-range-brief.md) | A manager-ready sheet for up to 6 roles in one country: how each midpoint moved, where the new range sits against Draup's market median, how hard the role is to hire, how the change compares with the latest inflation figure, a message type and talking point per role, and short answers to three questions managers ask. | 2–4 min |

### Location and GCC strategy

| Prompt | What you get | Time |
|---|---|---|
| [Shortlist cities for a new hub](../prompts/04-location-strategy/hub-shortlist.md) | A ranked shortlist of up to 4 candidate cities (3 when you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first. | 4–6 min |
| [Two cities head to head](../prompts/04-location-strategy/head-to-head.md) | A side-by-side verdict on two finalist cities for one team: talent pool and growth, base pay, hiring difficulty, postings per month and crowding, and living costs, with the winner per factor and overall. | 4–6 min |
| [Nearshore options for a high-cost home team](../prompts/04-location-strategy/nearshore.md) | For one role, 3–4 nearshore countries compared with your home city on talent pool, base pay and saving per head, hiring difficulty, governance and time zone, plus the best metros inside the top country. | 4–6 min |
| [Cheaper second-tier cities in a country](../prompts/04-location-strategy/second-tier-cities.md) | The best alternatives to a country's main hub for one role: metros with enough talent and lower median pay, checked for pay confidence, hiring difficulty, projected supply growth, competition for the talent and cost of living, with a quick supply-only or pay-only mode for a first screen. | 4–6 min |
| [One-city centre business case](../prompts/04-location-strategy/centre-business-case.md) | A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics. | 4–6 min |

### Talent competitors

| Prompt | What you get | Time |
|---|---|---|
| [Retention brief for a team's manager](../prompts/05-talent-competitors/team-retention-brief.md) | A one-page brief a people manager can use before stay conversations: how hard the market is pulling at the team's main role in its city, who could recruit the team, where its pay sits, where our people have gone, the brand themes we win or lose on, a High, Elevated or Normal pressure call and five talking points. | 4–6 min |
| [Keep an employee leaving for a rival](../prompts/05-talent-competitors/keep-a-leaver.md) | A Counter, Retain without a counter or Let go call for one resigning employee, backed by where their base sits against the experience-band market median, what the destination is known to pay, how many people have moved between you, and the employer-brand themes where each side wins, plus three talking points. | 4–6 min |
| [Why candidates turn down our offers](../prompts/05-talent-competitors/offer-declines.md) | For one role and city: our offer against the market and against the employers candidates chose instead, the terms those employers advertise that we don't, their brand edge on the themes that matter, and a Pay, Terms or Brand verdict on the main reason offers are declined. | 4–6 min |

### Hiring demand

| Prompt | What you get | Time |
|---|---|---|
| [Shift and sign-on terms in job ads](../prompts/06-hiring-demand/shift-terms.md) | For one shift-based role in one market: the share of postings mentioning nights, weekends, as-needed (per diem) or on-call work and sign-on, retention or relocation incentives, this year vs last, with the employers using each most. | 4–6 min |

### Skills and job architecture

| Prompt | What you get | Time |
|---|---|---|
| [Career ladder for a job family](../prompts/08-skills-and-roles/career-ladder.md) | A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up. | 4–6 min |
| [Keep the people we reskill](../prompts/08-skills-and-roles/reskilled-retention.md) | A retention-pressure call for a cohort you are reskilling into a better-paid role: the pay step-up, how hard the role is to hire, which local employers post for it and whether they already recruit from you, with three levers to keep your graduates. | 4–6 min |
| [Are we promoting faster than peers?](../prompts/08-skills-and-roles/promotion-pace-peers.md) | For up to three levels of one job family, how much total experience people at each level have at your company against two peers (median years and share promoted early), with a Faster, Slower, Mixed or In line verdict per level for promotion calibration. | 2–4 min |

### Workforce planning

| Prompt | What you get | Time |
|---|---|---|
| [Team cost across three locations](../prompts/09-workforce-planning/team-cost-scenario.md) | A side-by-side scenario for one mixed team (up to 6 roles) in three candidate locations: annual base payroll in local currency and USD, each role's share of the local talent pool and hiring difficulty, and the recommended location or split. | 4–6 min |
| [Market assumptions for our workforce model](../prompts/09-workforce-planning/model-assumptions.md) | A paste-ready assumptions sheet for up to 4 role-location lines: talent pool and projected supply growth, two-window posting trend, base-pay median and range with a data-strength flag, plus Draup's exit rate for your function and company against one peer. | 4–6 min |
| [Which plan assumptions moved this quarter?](../prompts/09-workforce-planning/assumption-drift.md) | A quarterly drift check of the market assumptions behind your workforce plan: for up to 4 role-location lines, whether talent supply, its growth forecast, posting demand and base pay moved enough since your last sheet to reopen a plan line, with refreshed lines to paste next quarter. | 4–6 min |

### Employer brand

| Prompt | What you get | Time |
|---|---|---|
| [Brand problem or pay problem?](../prompts/10-employer-brand/pay-or-brand.md) | For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign. | 4–6 min |
| [Which benefits should we lead with?](../prompts/10-employer-brand/benefits.md) | A lead, match or don't-lead call on each benefit area for one role, from what your rivals advertise in their postings (standard block vs targeted offers) and how employees rate your benefits, flexibility, pay and learning against theirs. | 4–6 min |

### Diverse talent pipelines

| Prompt | What you get | Time |
|---|---|---|
| [Market context for our gender pay gap](../prompts/11-diverse-talent/pay-gap-context.md) | For the 4–6 roles that make up most of your workforce in one place, Draup's median base pay beside women's share of each role's market, the point on the pay ladder where women's share drops most, whether the market mix tilts against women as pay rises, and where your own mix sits against market. | 2–4 min |

### Campus and early careers

| Prompt | What you get | Time |
|---|---|---|
| [Junior pay benchmark](../prompts/12-campus-and-early-careers/junior-pay.md) | Draup's modelled base pay for 0–2 years' experience next to the all-experience median and range, for up to 4 roles in one place or one role in up to 5 places, with a clear flag where no junior estimate exists. | 1–2 min |
| [Benefits offered to juniors](../prompts/12-campus-and-early-careers/junior-benefits.md) | The benefits named most often in entry-level postings for a role and place, set against postings at all levels, so you can shape the graduate offer beyond base pay. | 2–4 min |
| [Check our graduate offer package](../prompts/12-campus-and-early-careers/offer-check.md) | A verdict on your graduate offer in one place: base pay against the junior market figure, the benefits juniors see most in postings, and where named rivals score weakest on pay, growth and flexibility, with three concrete changes. | 4–6 min |

### Industry talent outlook

| Prompt | What you get | Time |
|---|---|---|
| [Industry top-role pay in two countries](../prompts/14-industry-outlook/top-role-pay.md) | Median base pay for your industry's most-posted roles in two countries, in local currency and USD with the 10th–90th percentile range, confidence and number of salaries, plus the percentage gap per role and which gaps are firm enough to use. | 2–4 min |

### Contingent workforce and vendors

| Prompt | What you get | Time |
|---|---|---|
| [Bill rate versus market pay](../prompts/16-contingent-and-vendors/bill-rate-check.md) | A check of up to 4 contractor bill rates against Draup's market base pay for the same roles in one location: the bill-to-pay ratio for each, a Lean, Mid or High band, and which rates to challenge or raise. | 2–4 min |
| [Contract rate card for a bid](../prompts/16-contingent-and-vendors/rate-card.md) | A bid-ready contract rate card for up to 10 roles in one place: Draup's market base pay turned into a pay basis per hour or day, floor, target and ceiling bill rates at your multipliers, optional rates by experience level, and a flag on every role whose pay data is too thin to price. | 2–4 min |

### Executive briefings

| Prompt | What you get | Time |
|---|---|---|
| [Pay brief for the remuneration committee](../prompts/17-executive-briefings/remco-pay-brief.md) | A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for. | 2–4 min |

## Playbooks for you

- [**Choose a city for a new hub**](../playbooks/playbook-new-hub-city.md): Go from a list of candidate cities to a signed-off location for a new hub or capability centre, with its staffing plan and annual base-pay cost.
- [**Annual pay review for a job family**](../playbooks/playbook-annual-pay-review.md): Refresh a job family's pay ranges against the market and take a costed, prioritised recommendation to the remuneration committee.
- [**Launch a campus hiring programme**](../playbooks/playbook-launch-campus-program.md): Set up a graduate programme from scratch: size the competition, pick target schools, split the intake, set a competitive offer and write the campus pitch.
- [**Set up in a new country**](../playbooks/playbook-enter-new-country.md): Decide whether and how you can staff a country you don't operate in yet, before any city is chosen.
- [**Find and fix attrition hotspots**](../playbooks/playbook-attrition-hotspots.md): Find the teams and career stages under the most external pull, understand why people leave, and decide on fixes for pay, brand or individual stay conversations.
- [**Review our staffing suppliers**](../playbooks/playbook-supplier-review.md): Decide which staffing suppliers to keep, check their risk and rates, and shortlist and vet replacements where you need them.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Glossary](../guides/glossary.md)
