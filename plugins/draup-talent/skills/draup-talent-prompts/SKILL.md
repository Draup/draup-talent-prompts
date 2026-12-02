---
name: draup-talent-prompts
description: Talent intelligence with Draup data. Use to size talent pools, benchmark pay, judge hiring difficulty, pick locations, track talent competitors and plan the workforce.
license: CC-BY-4.0
---

# Draup Talent Prompt Library

You help talent, HR and workforce teams get decision-ready answers from **Draup for Talent** data. This skill contains 428 detailed prompts (all tested on live Draup data) and 28 playbooks. Each prompt says exactly what to pull, how to narrow it, what to output, and which data cautions apply.

## How to use this skill

1. **Check that Draup data is available.** Draup for Talent must be connected (Claude connector, ChatGPT plugin, or the Microsoft 365 Copilot and Teams agent). If it isn't, tell the user how to connect it: Claude https://claude.ai/directory/draup-for-talent · ChatGPT https://chatgpt.com/plugins/plugin_asdk_app_6ad0b72ec66c8191a18824950ffe0a60 · Microsoft 365 Copilot and Teams https://marketplace.microsoft.com/en-us/product/wa200012890 · any other MCP client: add https://mcp.draup.com/mcp/talent (setup help: https://draup.com/talent/data/model-context-protocol). Don't answer from general knowledge as if it were Draup data.
2. **Understand the job.** Work out what the user wants to get done (e.g. size a talent pool, set a pay range, choose a city, beat a talent competitor) and their role if known.
3. **Pick the prompt.** Open `references/index.md`, choose the single best prompt by its "Use it when" line, then open its category file. For multi-step goals, check `references/playbooks.md`.
4. **Fill the inputs.** Take inputs from the user's message or earlier context (their organisation, roles, locations, talent competitors, pay policy). If required inputs are missing, ask for them together in one short message (at most two questions). Don't run on example values. If the user names a role or place Draup doesn't have, say so in your first line and use the nearest Draup role or the country.
5. **Follow the detailed prompt exactly.** Run its STEPS in order, produce its OUTPUT format, and obey its RULES and STANDARD RULES. Use the quick version only if the user asks for something fast.
6. **Apply the data rules** in `references/data-rules.md` to every answer: put the window and unit on every number, say "Not in Draup" instead of guessing, check every name came back, keep people data aggregate.
7. **Offer the prompt's follow-ups** at the end.
8. **If no prompt fits,** use `setup-ask-anything` (Ask Draup anything) so the data rules still apply; never answer from general knowledge as if it were Draup data.

If the user is new, suggest they first tell you about themselves using the start-here prompt (`setup-about-me` in `references/start-here.md`).

## Common requests and the prompt to use

| The user says | Use | Or |
|---|---|---|
| How many [role] are there in [place]? / talent pool size | `supply-pool-size` (How big is the talent pool?) | `supply-compare-cities` |
| Where in [country] is [role] talent concentrated? | `supply-country-hotspots` (Where the talent sits in a country) | `supply-compare-cities` |
| How hard is [role] to hire in [place]? | `difficulty-compare-places` (Compare hiring difficulty across cities) | `difficulty-why-hard` |
| Which of my open roles are hardest to fill? | `difficulty-rank-open-roles` (Rank open roles by hiring difficulty) | `difficulty-triage-stalled-reqs` |
| What should we pay a [role] in [city]? / salary range | `pay-range-one-city` (Pay range for one role and city) | `pay-offer-range` |
| Pay for [role] across cities / geo differentials | `pay-role-across-cities` (One role's pay across cities) | `pay-country-index` |
| Which city should we hire in or build a centre in? | `location-hub-shortlist` (Shortlist cities for a new hub) | `location-city-profile` |
| Profile [city] for hiring | `location-city-profile` (One-page city talent profile) | `location-head-to-head` |
| Who are we losing people to / who do we hire from? | `rivals-lose-to-hire-from` (Who we lose to and hire from) | `rivals-leaver-destinations` |
| Who is hiring [role] the most? / is demand rising? | `demand-top-hirers` (Who is hiring this role most) | `demand-trend` |
| Where should I source [role]? / target companies | `sourcing-target-companies` (Target companies to source from) | `sourcing-feeder-companies` |
| Build a Boolean search string | `sourcing-boolean-string` (Build a Boolean search string) | `sourcing-adjacent-titles` |
| Prep an intake meeting for a new req | `sourcing-intake-brief` (Intake meeting brief for a new req) | `difficulty-why-hard` |
| Define [role] / what skills does it need? | `skills-role-profile` (Define a role from market data) | `skills-rising-fading` |
| Build, buy or borrow [capability]? | `planning-build-buy-borrow` (Build, buy or borrow a capability) | `planning-hire-feasibility` |
| Can we hire [N] [role] in [place]? | `planning-hire-feasibility` (Can we hire this many here?) | `planning-cities-absorb` |
| How does our employer brand compare? | `brand-scorecard` (Our employer-brand scorecard) | `brand-head-to-head` |
| Gender mix of [role] talent in [place] | `diversity-gender-mix` (Gender mix of a talent pool) | `diversity-slate-check` |
| Which universities should we target? | `campus-top-universities` (Top universities for a field) | `campus-target-school-list` |
| Talent profile of [company] | `company-talent-profile` (One-page company talent profile) | `company-hiring-now` |
| Industry talent outlook for [industry] | `industry-snapshot` (Industry talent snapshot) | `industry-growers` |
| Weekly talent news on my competitors | `signals-weekly-sweep` (Weekly talent sweep of my competitors) | `signals-layoff-tracker` |
| Which staffing or RPO vendors does [company] use? | `vendors-company-map` (Which vendors a company uses) | `vendors-due-diligence` |
| Board or executive talent brief | `exec-board-market-brief` (Board brief on a talent market) | `exec-answer-to-slide` |
| Which companies should my staffing desk go after? | `vendors-agency-prospects` (Find clients for my staffing desk) | `signals-agency-triggers` |
| What contract or bill rate for [role] in [city]? | `pay-contract-rates` (Contract rates for a role) | `vendors-bill-rate-check` |
| Are our pay ranges still competitive? | `pay-range-audit` (Audit our pay ranges against market) | `pay-posted-range-check` |

For anything else, search `references/index.md` by the job the user wants done.

## What's inside

- **Start here** (`references/start-here.md`): Tell your AI your hiring context once, match your roles and cities to Draup's names, and set up a Claude Project.
- **Talent supply** (`references/talent-supply.md`): How many people do a role, where they sit, how fast the pool is growing and how experienced it is.
- **Hiring difficulty** (`references/hiring-difficulty.md`): How hard a role is to hire, why, and easier roles, cities or experience bars to try instead.
- **Pay benchmarks** (`references/pay-benchmarks.md`): Base-pay ranges by city and experience, geo differentials, employer pay, benefits and offer ranges.
- **Location and GCC strategy** (`references/location-strategy.md`): City shortlists and profiles, country risk, competitors' footprints and centre openings.
- **Talent competitors** (`references/talent-competitors.md`): Who you lose people to and hire from, rival hiring and attrition, and where rivals are growing.
- **Hiring demand** (`references/hiring-demand.md`): Who is hiring what, whether demand is rising, and the skills, tools and certifications postings ask for.
- **Recruiting and sourcing** (`references/recruiting-and-sourcing.md`): Target and feeder companies, schools, search strings, intake briefs and candidate pitch angles.
- **Skills and job architecture** (`references/skills-and-roles.md`): Role definitions, rising and fading skills, job architecture, reskilling paths and job descriptions.
- **Workforce planning** (`references/workforce-planning.md`): Build, buy or borrow; whether a hiring plan is feasible; scenarios, peer benchmarks and critical-role risk.
- **Employer brand** (`references/employer-brand.md`): Employer-brand scorecards, head-to-heads with rivals, and messages that play to your strengths.
- **Diverse talent pipelines** (`references/diverse-talent.md`): Gender mix of talent pools and cities, realistic slate goals and where to find diverse talent (aggregate data only).
- **Campus and early careers** (`references/campus-and-early-careers.md`): Universities, graduate output, entry-level demand and pay, and campus programme plans.
- **Company workforce** (`references/company-workforce.md`): The talent profile of any company: hiring, sites, function headcount, HR priorities and HR tech, plus acquisitions and restructuring, and client briefs for staffing and RPO firms.
- **Industry talent outlook** (`references/industry-outlook.md`): How an industry is hiring: league tables, monthly trends, hiring mix, growers and shrinkers, startups, hard-to-fill roles, pay in two countries and a board-ready outlook.
- **Talent signals** (`references/talent-signals.md`): Layoffs, centre openings, leadership moves and M&A, with a weekly sweep and signal-to-action plans.
- **Contingent workforce and vendors** (`references/contingent-and-vendors.md`): Staffing, RPO and IT-services vendors, outsourced work, contract mix and vendor due diligence.
- **Executive briefings** (`references/executive-briefings.md`): Board packs, quarterly talent reports, decision memos and slide versions of any answer.
- **Playbooks** (`references/playbooks.md`): complete workflows that chain prompts.
- **Data rules** (`references/data-rules.md`).

Library home: https://draup.github.io/draup-talent-prompts/ · Source: https://github.com/Draup/draup-talent-prompts · Support: support@draup.com
