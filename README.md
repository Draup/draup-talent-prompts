<p align="center"><img src="assets/banner.svg" alt="Draup Talent Prompt Library: ask Draup the questions behind every hiring decision" width="100%"></p>

<p align="center"><a href="https://claude.ai/directory/draup-for-talent"><img src="https://img.shields.io/badge/Claude-Draup%20for%20Talent%20connector-D97757?logo=claude" alt="Claude: Draup for Talent connector"></a> <a href="https://chatgpt.com/plugins/plugin_asdk_app_6ad0b72ec66c8191a18824950ffe0a60"><img src="https://img.shields.io/badge/ChatGPT-Draup%20for%20Talent%20plugin-10A37F?logo=openai" alt="ChatGPT: Draup for Talent plugin"></a> <a href="https://marketplace.microsoft.com/en-us/product/wa200012890"><img src="https://img.shields.io/badge/Microsoft%20365%20Copilot%20%26%20Teams-Draup%20for%20Talent%20agent-4B53BC" alt="Microsoft 365 Copilot & Teams: Draup for Talent agent"></a> <img src="https://img.shields.io/badge/prompts-422-0b7476" alt="prompts: 422"> <img src="https://img.shields.io/badge/playbooks-28-0b7476" alt="playbooks: 28"> <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC%20BY%204.0-555" alt="license: CC BY 4.0"></a></p>

<p align="center"><b>Ready-to-use prompts for Claude, ChatGPT and Microsoft Copilot that turn Draup's talent intelligence into pool sizes, pay benchmarks, hiring-difficulty briefs, location shortlists and workforce plans.</b></p>

<p align="center"><a href="https://draup.github.io/draup-talent-prompts/"><b>Open the interactive library &rarr;</b></a></p>

<p align="center"><a href="https://claude.ai/directory/draup-for-talent"><b>Add to Claude</b></a> · <a href="https://chatgpt.com/plugins/plugin_asdk_app_6ad0b72ec66c8191a18824950ffe0a60"><b>Add to ChatGPT</b></a> · <a href="https://marketplace.microsoft.com/en-us/product/wa200012890"><b>Add to Teams &amp; Copilot</b></a> · <a href="guides/use-as-a-skill.md">Use as a skill</a> · <a href="guides/connect.md#option-4-any-mcp-client-custom-connector">Other MCP clients</a> · <a href="https://draup.github.io/draup-talent-prompts/">Interactive library</a> · <a href="#download-the-guides">PDF guides</a></p>

## Start in 3 steps

**1. Connect Draup to your AI.** About two minutes. You need a Draup account with Draup for Talent access.

| You use | Do this |
|---|---|
| **Claude** | [Add Draup for Talent from Claude's directory](https://claude.ai/directory/draup-for-talent), click **Connect** and sign in with your Draup account. |
| **ChatGPT** | [Add the Draup for Talent plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ad0b72ec66c8191a18824950ffe0a60) and sign in with your Draup account. |
| **Microsoft 365 Copilot or Teams** | [Get the Draup for Talent agent](https://marketplace.microsoft.com/en-us/product/wa200012890) from the Microsoft Marketplace (your admin may need to approve it). |
| **Claude Code, Cursor, VS Code or your own agent** | Add Draup as a custom MCP connector: [step-by-step setup](guides/connect.md#option-4-any-mcp-client-custom-connector). |

> **Want your AI to pick the prompt for you?** Add the whole library as a skill. [See below](#use-the-whole-library-as-a-skill).

**2. Tell your assistant about you, once.** Paste [Tell your AI your hiring context](prompts/00-start-here/about-me.md) at the top of a new chat with your organisation, critical roles, locations, talent competitors and pay policy. In Claude you can save it in a Project so it's always on: [Set up a Claude Project once](prompts/00-start-here/claude-project.md).

**3. Pick a task and fill in the boxes.** In the [interactive library](https://draup.github.io/draup-talent-prompts/), choose a task, type your details into the form and press **Copy prompt**; it remembers your details for next time. Then paste into your AI. Prefer GitHub? Open any prompt below and replace the `[brackets]`. No prompt fits? Use [Ask Draup anything](prompts/00-start-here/ask-anything.md).

Full walkthrough with tips and troubleshooting: [Getting started](guides/getting-started.md).

> Every answer opens with a two-line **bottom line** and closes with a **recommended next step** (what to do, who does it, by when) and the **gaps** to check in your own HR data.

<details>
<summary><b>How it works</b></summary>

```mermaid
flowchart LR
    A["1. You paste a prompt<br/>and fill in the role, place or company"] --> B["2. Claude, ChatGPT or Copilot<br/>plans the research"]
    B --> C["3. Draup for Talent<br/>returns live Draup data"]
    C --> D["4. You get a decision-ready answer:<br/>bottom line, tables,<br/>next step, gaps"]
```

</details>

## What you can do with it

| Job | What you get |
|---|---|
| **Size any talent market** | How many people do a role in a city, how fast the pool is growing, how experienced it is and where else it sits. |
| **Know how hard a role will be to fill** | Draup's hiring-difficulty score with its drivers, easier alternatives and a brief for the hiring manager. |
| **Benchmark pay with confidence** | Base-pay ranges by city and experience, with the salaries behind each figure and geo differentials. |
| **Choose where to hire or build a centre** | City shortlists, city profiles, country risk and where your competitors are building. |
| **Beat talent competitors** | Who you lose people to and hire from, rival hiring surges, and employer-brand head-to-heads. |
| **Plan the workforce** | Build-buy-borrow calls, hiring-plan feasibility, skills to build, and board-ready briefs. |

## Start here: pick your role

Each role page opens with the 5 prompts we recommend for that role, in order.

| Your role | Start with | Then try |
|---|---|---|
| [**Talent Acquisition Leader**](roles/talent-acquisition-leader.md) | [Rank open roles by hiring difficulty](prompts/02-hiring-difficulty/rank-open-roles.md) | [Intake meeting brief for a new req](prompts/07-recruiting-and-sourcing/intake-brief.md), [Who is hiring this role most](prompts/06-hiring-demand/top-hirers.md) |
| [**Recruiter & Sourcer**](roles/recruiter-sourcer.md) | [Intake meeting brief for a new req](prompts/07-recruiting-and-sourcing/intake-brief.md) | [Target companies to source from](prompts/07-recruiting-and-sourcing/target-companies.md), [Build a Boolean search string](prompts/07-recruiting-and-sourcing/boolean-string.md) |
| [**HR Business Partner**](roles/hr-business-partner.md) | [Quarterly talent review for my business unit](prompts/17-executive-briefings/bu-quarterly-review.md) | [Who we lose to and hire from](prompts/05-talent-competitors/lose-to-hire-from.md), [Rank our teams by attrition pressure](prompts/05-talent-competitors/team-attrition-pressure.md) |
| [**Workforce Planner & People Analytics**](roles/workforce-planner.md) | [How big is the talent pool?](prompts/01-talent-supply/pool-size.md) | [Can we hire this many here?](prompts/09-workforce-planning/hire-feasibility.md), [Which cities can absorb our hiring?](prompts/09-workforce-planning/cities-absorb.md) |
| [**Total Rewards & Compensation**](roles/total-rewards.md) | [Pay range for one role and city](prompts/03-pay-benchmarks/range-one-city.md) | [One role's pay across cities](prompts/03-pay-benchmarks/role-across-cities.md), [Pay by years of experience](prompts/03-pay-benchmarks/experience-ladder.md) |
| [**Location Strategy & GCC**](roles/location-strategy-gcc.md) | [Shortlist cities for a new hub](prompts/04-location-strategy/hub-shortlist.md) | [One-page city talent profile](prompts/04-location-strategy/city-profile.md), [Country risk screen](prompts/04-location-strategy/country-risk.md) |
| [**L&D & Skills**](roles/learning-and-skills.md) | [Define a role from market data](prompts/08-skills-and-roles/role-profile.md) | [Rising and fading skills for a role](prompts/08-skills-and-roles/rising-fading.md), [Reskilling path between two roles](prompts/08-skills-and-roles/reskilling-path.md) |
| [**DEI & Early Careers**](roles/dei-early-careers.md) | [Gender mix of a talent pool](prompts/11-diverse-talent/gender-mix.md) | [Is a balanced shortlist realistic here?](prompts/11-diverse-talent/slate-check.md), [Set a realistic representation goal](prompts/11-diverse-talent/goal-setting.md) |
| [**CHRO & HR Leadership**](roles/chro-hr-leadership.md) | [Board brief on a talent market](prompts/17-executive-briefings/board-market-brief.md) | [Quarterly talent report on rivals](prompts/17-executive-briefings/quarterly-rival-report.md), [Industry talent snapshot](prompts/14-industry-outlook/snapshot.md) |
| [**Staffing & RPO Firms**](roles/staffing-rpo-firms.md) | [Find clients for my staffing desk](prompts/16-contingent-and-vendors/agency-prospects.md) | [Trigger events that create staffing demand](prompts/15-talent-signals/agency-triggers.md), [Client hiring brief for a staffing pitch](prompts/13-company-workforce/client-brief.md) |

<details>
<summary><b>12 great prompts to start with</b></summary>

| Prompt | What you get | Time |
|---|---|---|
| [How big is the talent pool?](prompts/01-talent-supply/pool-size.md) | Draup's estimate of how many people do one role in one place, its likely range, projected yearly growth against the national trend, and how experienced and settled those people are. | 1–2 min |
| [Compare hiring difficulty across cities](prompts/02-hiring-difficulty/compare-places.md) | One role in 2–5 places side by side: Draup's 0–10 hiring-difficulty score and band, the two drivers behind each score, talent pool, supply growth and median base pay, with the place to hire first. | 2–4 min |
| [Pay range for one role and city](prompts/03-pay-benchmarks/range-one-city.md) | A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD. | 1–2 min |
| [One role's pay across cities](prompts/03-pay-benchmarks/role-across-cities.md) | A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first. | 1–2 min |
| [Shortlist cities for a new hub](prompts/04-location-strategy/hub-shortlist.md) | A ranked shortlist of up to 4 candidate cities (3 per pass if you give 3 roles) for a team of up to 3 roles, scored on talent supply, base pay, hiring difficulty and cost of living with weights you can change, and the one city to visit first. | 4–6 min |
| [Who we lose to and hire from](prompts/05-talent-competitors/lose-to-hire-from.md) | Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check. | 2–4 min |
| [Who is hiring this role most](prompts/06-hiring-demand/top-hirers.md) | A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label. | 2–4 min |
| [Intake meeting brief for a new req](prompts/07-recruiting-and-sourcing/intake-brief.md) | A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree. | 6–10 min |
| [Define a role from market data](prompts/08-skills-and-roles/role-profile.md) | A one-page role profile: Draup's definition, responsibilities, occupation code, automation label and nearby roles, plus the skills and job titles employers actually post for it in your market. | 2–4 min |
| [Build, buy or borrow a capability](prompts/09-workforce-planning/build-buy-borrow.md) | A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work. | 4–6 min |
| [Employer brand vs three rivals](prompts/10-employer-brand/head-to-head.md) | A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against. | 4–6 min |
| [Board brief on a talent market](prompts/17-executive-briefings/board-market-brief.md) | A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take. | 6–10 min |

</details>

## Find prompts by job

| Job | What it covers | Prompts |
|---|---|---|
| [**Start here**](prompts/00-start-here/README.md) | Tell your AI your hiring context once, match your roles and cities to Draup's names, and set up a Claude Project. | 14 |
| [**Talent supply**](prompts/01-talent-supply/README.md) | How many people do a role, where they sit, how fast the pool is growing and how experienced it is. | 16 |
| [**Hiring difficulty**](prompts/02-hiring-difficulty/README.md) | How hard a role is to hire, why, and easier roles, cities or experience bars to try instead. | 19 |
| [**Pay benchmarks**](prompts/03-pay-benchmarks/README.md) | Base-pay ranges by city and experience, geo differentials, employer pay, benefits and offer ranges. | 34 |
| [**Location and GCC strategy**](prompts/04-location-strategy/README.md) | City shortlists and profiles, country risk, competitors' footprints and centre openings. | 29 |
| [**Talent competitors**](prompts/05-talent-competitors/README.md) | Who you lose people to and hire from, rival hiring and attrition, and where rivals are growing. | 24 |
| [**Hiring demand**](prompts/06-hiring-demand/README.md) | Who is hiring what, whether demand is rising, and the skills, tools and certifications postings ask for. | 27 |
| [**Recruiting and sourcing**](prompts/07-recruiting-and-sourcing/README.md) | Target and feeder companies, schools, search strings, intake briefs and candidate pitch angles. | 27 |
| [**Skills and job architecture**](prompts/08-skills-and-roles/README.md) | Role definitions, rising and fading skills, job architecture, reskilling paths and job descriptions. | 32 |
| [**Workforce planning**](prompts/09-workforce-planning/README.md) | Build, buy or borrow; whether a hiring plan is feasible; scenarios, peer benchmarks and critical-role risk. | 31 |
| [**Employer brand**](prompts/10-employer-brand/README.md) | Employer-brand scorecards, head-to-heads with rivals, and messages that play to your strengths. | 17 |
| [**Diverse talent pipelines**](prompts/11-diverse-talent/README.md) | Gender mix of talent pools and cities, realistic slate goals and where to find diverse talent (aggregate data only). | 26 |
| [**Campus and early careers**](prompts/12-campus-and-early-careers/README.md) | Universities, graduate output, entry-level demand and pay, and campus programme plans. | 24 |
| [**Company workforce**](prompts/13-company-workforce/README.md) | The talent profile of any company: hiring, sites, function headcount, HR priorities and HR tech, plus acquisitions and restructuring, and client briefs for staffing and RPO firms. | 25 |
| [**Industry talent outlook**](prompts/14-industry-outlook/README.md) | How an industry is hiring: league tables, monthly trends, hiring mix, growers and shrinkers, startups, hard-to-fill roles, pay in two countries and a board-ready outlook. | 16 |
| [**Talent signals**](prompts/15-talent-signals/README.md) | Layoffs, centre openings, leadership moves and M&A, with a weekly sweep and signal-to-action plans. | 17 |
| [**Contingent workforce and vendors**](prompts/16-contingent-and-vendors/README.md) | Staffing, RPO and IT-services vendors, outsourced work, contract mix and vendor due diligence. | 19 |
| [**Executive briefings**](prompts/17-executive-briefings/README.md) | Board packs, quarterly talent reports, decision memos and slide versions of any answer. | 25 |

## Playbooks: complete workflows

Each playbook chains prompts into one end-to-end job. Run the steps in one chat.

| Playbook | Goal | Time |
|---|---|---|
| [**Open a hard-to-fill req**](playbooks/playbook-hard-to-fill-req.md) | Turn a new, urgent or unusual requisition into an agreed spec, an offer range, a target-company list, a pitch and a search string before sourcing starts. | About 25–35 min |
| [**Choose a city for a new hub**](playbooks/playbook-new-hub-city.md) | Go from a list of candidate cities to a signed-off location for a new hub or capability centre, with its staffing plan and annual base-pay cost. | About 40–50 min |
| [**Annual pay review for a job family**](playbooks/playbook-annual-pay-review.md) | Refresh a job family's pay ranges against the market and take a costed, prioritised recommendation to the remuneration committee. | About 35–45 min |
| [**Stop losing people to one rival**](playbooks/playbook-beat-talent-competitor.md) | Confirm which rival takes your people, find where and at what career stage you lose, decide whether pay or brand is the gap, and arm recruiters and managers with an honest response. | About 20–30 min |
| [**Plan next year's hiring**](playbooks/playbook-next-year-hiring-plan.md) | Turn headcount targets into a hiring plan that has been tested against the market, sourced build-buy-borrow where it won't fill, sized in scenarios and matched to recruiter capacity. | About 20–30 min |
| [**Launch a campus hiring programme**](playbooks/playbook-launch-campus-program.md) | Set up a graduate programme from scratch: size the competition, pick target schools, split the intake, set a competitive offer and write the campus pitch. | About 25–35 min |
| [**Build a gender-balanced shortlist**](playbooks/playbook-diverse-slate.md) | Test whether a gender-balanced shortlist is realistic for a requisition and widen the pool with evidence, using aggregate market data only. | About 15–20 min |
| [**Respond to a rival's layoffs**](playbooks/playbook-rival-layoffs.md) | Check whether a rival's job cuts are real, size the talent affected in your roles, and reach the people affected at the right time with a respectful, honest offer. | About 20–25 min |
| [**Quarterly board talent update**](playbooks/playbook-board-talent-update.md) | Produce the quarterly board talent pack: a peer scorecard, critical-role and enterprise talent risks, and answers ready for directors' questions. | About 30–45 min |
| [**Reskill roles exposed to AI**](playbooks/playbook-reskill-for-ai.md) | Find which of your roles are most exposed to automation, pick realistic destination roles and feeder teams, cost the reskilling against hiring and win leadership backing. | About 35–45 min |
| [**Set up in a new country**](playbooks/playbook-enter-new-country.md) | Decide whether and how you can staff a country you don't operate in yet, before any city is chosen. | About 25–35 min |
| [**Win a new client account**](playbooks/playbook-agency-win-client.md) | For a staffing, RPO or search firm: find the best prospective client in your market, build the account brief, lead with its hardest roles and price the work. | About 20–30 min |
| [**Quarterly competitor talent report**](playbooks/playbook-quarterly-competitor-report.md) | Produce a consistent quarterly read on up to three talent competitors: their hiring and attrition, what roles they're posting, their leadership and policy moves, and what it means for you. | About 20–30 min |
| [**Refresh our employer brand**](playbooks/playbook-employer-brand-refresh.md) | Rebuild your recruiting message on evidence: where your brand wins and loses against rivals, whether pay or brand is the real gap, which benefits to lead with and where to spend campaign budget. | About 20–30 min |
| [**Workforce plan for a new product line**](playbooks/playbook-new-product-line.md) | Tell the business what team a new product line needs, where to put it, what it will cost and how to source each role, before budgets are set. | About 25–35 min |
| [**Find and fix attrition hotspots**](playbooks/playbook-attrition-hotspots.md) | Find the teams and career stages under the most external pull, understand why people leave, and decide on fixes for pay, brand or individual stay conversations. | About 20–30 min |
| [**Annual review of our sites**](playbooks/playbook-annual-site-review.md) | Decide where next year's headcount goes across the sites you already run, find sites under supply or attrition pressure and set up a standing quarterly report. | About 30–40 min |
| [**Plan a workforce reduction responsibly**](playbooks/playbook-workforce-reduction.md) | Before roles are cut, make the case to redeploy people first, map the external market for those who leave, and give the board the evidence to set conditions. | About 20–30 min |
| [**Review our staffing suppliers**](playbooks/playbook-supplier-review.md) | Decide which staffing suppliers to keep, check their risk and rates, and shortlist and vet replacements where you need them. | About 20–30 min |
| [**Unblock stalled reqs this week**](playbooks/playbook-unblock-stalled-reqs.md) | Find out why several reqs are stuck, fix the process or the spec, widen the search and reset slate dates the hiring manager can trust. | About 15–25 min |
| [**Run the Monday desk meeting**](playbooks/playbook-agency-monday-desk.md) | For a staffing, RPO or search desk: agree which job orders to work this week, where to send available candidates and which new prospects to call. | About 20–30 min |
| [**Monthly book-of-business review**](playbooks/playbook-agency-book-review.md) | For a staffing or RPO firm: check every major client's hiring each month, protect accounts at risk, grow the ones expanding and prepare the next client review. | About 25–35 min |
| [**Scope and price an RPO bid**](playbooks/playbook-agency-rpo-bid.md) | When an RPO or project-recruiting request lands, size the work from market evidence, lead with the prospect's hardest roles and price the bid. | About 30–40 min |
| [**Quarterly business-unit talent review**](playbooks/playbook-hrbp-quarterly-bu-review.md) | Give a business-unit leader a quarterly talent review: how the unit's workforce is moving, who it loses people to, which critical roles are at risk and what managers should do. | About 30–40 min |
| [**Build a three-year workforce plan**](playbooks/playbook-three-year-workforce-plan.md) | Build a multi-year strategic workforce plan grounded in market evidence: locked names, external assumptions, which roles grow or change, the target shape, the hires needed and how to close each gap. | About 45–60 min |
| [**Plan the people side of an acquisition or merger**](playbooks/playbook-deal-people-diligence.md) | Assess the talent risks of an acquisition, merger or divestiture before signing, learn from comparable past deals and track integration after close. | About 25–35 min |
| [**Quarterly DEI council pack**](playbooks/playbook-dei-council-pack.md) | Produce a consistent quarterly pack for the DEI council: representation in key roles against the market, where the pipeline narrows, slate realism for open roles and inclusion against peers, using aggregate data only. | About 30–40 min |
| [**Annual academy refresh**](playbooks/playbook-annual-academy-refresh.md) | Refresh the learning academy each year: benchmark against peers, retire stale modules, decide what to teach, which certifications to fund, what to build or buy and how to staff delivery. | About 40–50 min |

## Use the whole library as a skill

Give your AI all the prompts at once. Then ask in plain words ("how hard is it to hire data engineers in Pune?") and it picks the right prompt, fills it in and follows it.

| You use | Do this |
|---|---|
| **Claude** | Download the [skill zip](dist/draup-talent-prompts-skill.zip), then in Claude go to *Customize → Skills → + → Create skill → Upload a skill*. |
| **Claude Code** | `/plugin marketplace add Draup/draup-talent-prompts` then `/plugin install draup-talent@draup-talent-prompts` (also connects Draup). |
| **ChatGPT** | Create a Project or custom GPT, upload [the one-file library](dist/draup-talent-prompts-all.md), and paste the [ready-made instructions](guides/use-as-a-skill.md#chatgpt-project-or-custom-gpt). |
| **Any AI that can browse** | Paste: *"Use the Draup Talent Prompt Library at https://draup.github.io/draup-talent-prompts/llms.txt for my request."* |

Step-by-step for each option, plus Claude Projects and Microsoft Copilot: [Use the library as a skill](guides/use-as-a-skill.md).

## Download the guides

Printable PDFs for sharing and offline reading:

| Guide | What's inside |
|---|---|
| [**Quick-start guide**](pdf/draup-talent-prompts-quick-start.pdf) | How to connect, the start-here prompt, the 12 most useful quick prompts, and tips. |
| [**Full prompt catalogue**](pdf/draup-talent-prompts-catalogue.pdf) | Every prompt in full, with inputs, follow-ups and tips. |
| [**Playbooks**](pdf/draup-talent-prompts-playbooks.pdf) | Step-by-step workflows for common talent jobs. |
| [**Brief for your IT team**](pdf/draup-for-talent-connector-it-brief.pdf) | One page to share when IT blocks external connectors: what the connector can reach, the reviews it has passed and the controls admins keep. |
| **Role cheat sheets** | Each role's top 5 with ready-to-paste quick prompts, then a table of more prompts for that role: [Talent Acquisition Leader](pdf/roles/talent-acquisition-leader.pdf) · [Recruiter & Sourcer](pdf/roles/recruiter-sourcer.pdf) · [HR Business Partner](pdf/roles/hr-business-partner.pdf) · [Workforce Planner & People Analytics](pdf/roles/workforce-planner.pdf) · [Total Rewards & Compensation](pdf/roles/total-rewards.pdf) · [Location Strategy & GCC](pdf/roles/location-strategy-gcc.pdf) · [L&D & Skills](pdf/roles/learning-and-skills.pdf) · [DEI & Early Careers](pdf/roles/dei-early-careers.pdf) · [CHRO & HR Leadership](pdf/roles/chro-hr-leadership.pdf) · [Staffing & RPO Firms](pdf/roles/staffing-rpo-firms.pdf) |
| [**Skill for Claude (zip)**](dist/draup-talent-prompts-skill.zip) · [**One-file library**](dist/draup-talent-prompts-all.md) | Use the whole library as a skill in Claude, ChatGPT or any AI. |

## How every prompt is built

Each prompt is written to get a decision-ready answer, not a data dump:

| Part | What it does |
|---|---|
| **Inputs** | The few things you fill in, each with an example. |
| **Steps** | Exactly which Draup data to pull, in what order, and how to narrow it. |
| **Output** | The tables and sections you get back, with columns, top N and units spelled out. |
| **Rules** | Guardrails that keep answers honest: every number is dated, and missing data says "Not in Draup" instead of a guess. |

422 of 422 prompts were tested end to end on live Draup data at least five times, by testers working as recruiters, HR business partners, workforce planners, total-rewards and location-strategy leads, CHROs and staffing firms, and refined after every round.

## The data behind the prompts

<details>
<summary>What Draup data the prompts use</summary>

| Draup data | What's in it |
|---|---|
| **Pay & rewards** | Annual base pay by role and city (median, 10th–90th percentile, confidence, salaries behind it), by experience band and by employer; benefits in postings. |
| **Talent supply** | Draup's modelled talent-pool size with a 95% range, projected supply growth (yearly average over the next 3 years), experience mix, gender mix and industry mix. |
| **Hiring difficulty** | Draup's relative 0–10 hiring-difficulty score per role and place, with its drivers. |
| **Hiring demand** | Job postings over the last 12 months: who is hiring, titles, skills, tools, certifications, industries, work type and monthly trend; real job descriptions. |
| **Roles & skills** | Role definitions, responsibilities, occupation codes, automation labels, peer roles, skill lists and company job architecture. |
| **Talent flow** | Moves into and out of a company: hires, exits and net change by company, metro and job family, over the 12 months ending about 3 months ago. |
| **Company workforce** | Company profile, hiring volume and trend, hiring mix, sites and function headcount, executive changes (counts). |
| **Employer brand** | Draup's 0–10 employer-brand index from employee reviews, with pillar and theme scores, by company, country or city. |
| **Talent pool profiles** | Aggregate views of matching professionals: current and past employers, schools, degrees, certifications, tenure and inferred gender. |
| **Location ecosystem** | Cost of living, tax, inflation, unemployment, governance and stability by city or country; top employers per place. |
| **Universities & graduates** | Universities with research and gender-diversity indices, and graduate completions by field, major and city. |
| **News signals** | Layoffs, centre setups and expansions, leadership changes, M&A and funding, up to the last 365 days. |
| **Industry ecosystem** | Biggest employers, growing and shrinking companies, startups, priorities and fast-growing technologies by industry. |
| **Company directory** | Company lists by industry, headquarters, size, centres and who is hiring for a title in a city. |
| **Business context** | Financials, strategic priorities (including HR priorities), acquisitions and tech stack (including HR tech). |
| **Vendors & contingent** | Draup-derived records of a company's work with outsourcing, staffing and RPO vendors, and providers' client lists. |

</details>

How to read each data type: [Data guide](guides/data-guide.md) · Terms explained: [Glossary](guides/glossary.md) · Connection details: [Draup's connection guide](https://draup.com/talent/data/model-context-protocol)

## Good to know

- **Your access applies.** Draup for Talent is read-only and shows what your Draup subscription covers.
- **Before you trust a number:**
  - Pay is annual base pay in local currency from Draup's salary data: not bonus, equity or total compensation. Check the salaries behind each figure; under 30 is indicative only.
  - Talent size is Draup's modelled estimate with a 95% range; growth is projected (yearly average over the next 3 years), not past growth.
  - Hiring difficulty is a relative 0–10 score (higher is harder). Scores within 0.3 points are a tie.
  - Talent flow counts job moves, not people, and lags about 3 months. Check coverage before comparing companies.
  - People data is aggregate only. Gender is inferred from profiles and includes an unknown share; the library never infers ethnicity or other protected traits.
  - Job postings cover about the last 12 months; job boards and staffing firms are removed or flagged before ranking employers.
- **Keep people data private.** The prompts use aggregate market data only. Don't paste confidential employee or candidate data into prompts unless your company's AI policy allows it.
- **Tested in Claude.** The prompts were tested in Claude and written in plain language so they work with ChatGPT and Microsoft Copilot too.

## Help and contributing

- **Connection or access questions:** see [Connect Draup to your AI](guides/connect.md#troubleshooting) or email support@draup.com.
- **A prompt that could be better, or a new idea:** open an issue, or see [CONTRIBUTING.md](CONTRIBUTING.md) to submit a change.

## License

Prompts and guides: [Creative Commons Attribution 4.0](LICENSE). Code: [MIT](LICENSE-CODE). "Draup" is a trademark of Draup, Inc.; "Claude" is a trademark of Anthropic, "ChatGPT" of OpenAI, and "Microsoft 365", "Copilot" and "Teams" of Microsoft. These licenses grant no trademark rights.

Free to use, share and adapt, including at work, as long as you credit *"Draup Talent Prompt Library by Draup, Inc."* and link back here. Data returned by Draup for Talent stays governed by your Draup agreement. Details: [NOTICE](NOTICE).

*Version 1.1.0 · updated 2026-12-01*
