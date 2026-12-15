# Playbooks

Multi-step workflows. Run the steps in order in one conversation; each step names the prompt id to use.

## Open a hard-to-fill req

**Goal:** Turn a new, urgent or unusual requisition into an agreed spec, an offer range, a target-company list, a pitch and a search string before sourcing starts.
**For:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner · **Time:** About 25–35 min

1. **Intake meeting brief for a new req** (`sourcing-intake-brief`): Sets the baseline before you meet the manager: pool size and how much of it fits the experience ask, the hiring-difficulty band, pay against budget, who you'll compete with and three trade-offs to agree. Carry forward Draup's exact role and city names, the difficulty band and the asks it flags as tighter than the market. 
2. **Why is this role hard to hire?** (`difficulty-why-hard`): Run it when the intake brief shows High or Very High difficulty (5 or more on Draup's 0–10 scale); skip it for Low or Moderate. It explains each driver and gives a lever for each. Carry forward the one or two levers the manager agrees to (a wider experience band, a second city, one fewer must-have skill): they change the inputs for every later step. 
3. **Recommend an offer range for a req** (`pay-offer-range`): Turns the agreed spec into floor, target and stretch base pay. Enter the experience you agreed in step 2, not the original ask, and your pay policy. Carry forward the target figure: it is the pay line in your pitch and the number to check against what target employers pay. 
4. **Target companies to source from** (`sourcing-target-companies`): Lists the 15 employers where this talent works in your city, split into in-house employers and IT-services or consulting firms, with five to search first. Exclude your own sister companies and any clients you must not recruit from. Carry the top 2–3 names into the next step. 
5. **Candidate pitch versus target employers** (`sourcing-pitch-angles`): Builds three pitch lines per target employer from the themes its employees rate weakest where you score better, and checks your range against the local band. Paste the targets from step 4 and the target pay from step 3 so the pitch and the offer agree. 
6. **Build a Boolean search string** (`sourcing-boolean-string`): Turns real posting titles, profile titles and skills into narrow, balanced and broad strings with their measured reach. Start with the balanced string; if its reach is thin, rerun with the levers from step 2. Then use "Outreach volume for one req" to set a weekly contact target against your slate date. 

**Finish with:** An agreed spec with its trade-offs, an offer range with the approval flag, five target companies with a pitch line for each, and ready-to-paste search strings with their reach.

## Choose a city for a new hub

**Goal:** Go from a list of candidate cities to a signed-off location for a new hub or capability centre, with its staffing plan and annual base-pay cost.
**For:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Total Rewards & Compensation · **Time:** About 40–50 min

1. **Country risk screen** (`location-country-risk`): Run it first when the candidates sit in countries you don't operate in yet; skip it when they are all in your home country. It rates governance, stability, labour flexibility, fragility and inflation. Drop any Red country before you spend effort on its cities, and keep the Amber items for the risk section of the memo. 
2. **Shortlist cities for a new hub** (`location-hub-shortlist`): Scores up to 4 cities on talent supply, base pay, hiring difficulty and cost of living with weights you set. Agree the weights with the business before you run it. Carry forward the top two cities and the same weights. 
3. **Two cities head to head** (`location-head-to-head`): Gives a factor-by-factor verdict on the two finalists. Use the same roles, headcount and weights as step 2. Carry forward the winner and the factor that decided it; if neither city can carry the whole team, run "Split one team across two cities" before going on. 
4. **Can this city staff our new centre?** (`location-centre-staffing`): Checks role by role whether the winning city can fill your plan on your timeline (Staffable, Stretch or Place elsewhere) and drafts a hiring-wave plan. Carry forward the bottleneck role and any role you move to a fallback city: the business case should use the adjusted role mix. 
5. **One-city centre business case** (`location-centre-business-case`): Puts the annual base-pay bill (median and 10th–90th percentile bounds, local currency and USD), staffing verdicts, peers already in the city and country basics on one page for finance. Use the role mix as adjusted in step 4 and your own cost loading for benefits and employer taxes. To show which industry peers already run centres there, add "Industry peers with centres in a city" and "What peers run from their centres". 
6. **Peer centre ramp and attrition benchmarks** (`location-peer-ramp-attrition`): Optional, for the board version. Shows how fast up to 3 peers actually grew in your chosen city, their local attrition and hiring rates, and whether your planned ramp and attrition assumption sit within peer precedent. Carry forward any assumption it flags as outside precedent and fix the business case before the memo. 
7. **Check an adviser's city report** (`location-adviser-report-check`): Run it only when an outside adviser or investment agency has supplied figures for the city; skip it otherwise. It checks each claim against Draup and marks it Consistent, Directional or Material gap. Carry forward the material gaps so the memo explains them before the board sees two sets of numbers. 
8. **Location decision memo** (`exec-location-decision-memo`): Packages the choice for sign-off: the recommendation, the finalists compared side by side, the risks and the decision you're asking for. Enter the two finalists plus the location where the work sits today as the comparison, so leadership sees the case against the status quo. Once the city is chosen, if the hub takes over work from existing sites, "Which roles to move offshore first" sets the first-wave scope. 

**Finish with:** A one-page decision memo naming the recommended city, backed by a country risk screen, a role-by-role staffing plan with hiring waves and a base-pay business case finance can check.

## Annual pay review for a job family

**Goal:** Refresh a job family's pay ranges against the market and take a costed, prioritised recommendation to the remuneration committee.
**For:** Total Rewards & Compensation, HR Business Partner, CHRO & HR Leadership · **Time:** About 35–45 min

1. **Build our annual market data file** (`pay-market-data-file`): Builds this cycle's market cut once: median, 10th–90th percentiles, salaries, confidence and a usable, thin, indicative or placeholder flag per job code, as a table and a paste-ready block. Every later step should use these figures, and saving the block gives next year's "Market pay movement since our last review" a like-for-like baseline. If you also buy a salary survey, run "Check Draup against our salary survey" before this step so you know where the two sources disagree. 
2. **Market pay movement since our last review** (`pay-market-movement`): Skip it in your first cycle on Draup unless you can paste last year's survey medians. Shows how far Draup's current market medians sit from the figures you used last cycle, per role and place, and warns where the comparison isn't like for like. Carry forward the roles and places that moved beyond your threshold: they are where ranges most likely need to change. 
3. **Audit our pay ranges against market** (`pay-range-audit`): Tests today's ranges: each midpoint as a percentage of the market median, lag, match or lead flags, edges outside the market's 10th–90th percentile and the cost to bring lagging midpoints to market. Carry forward the lagging ranges and their cost. 
4. **Set pay positioning by hiring difficulty** (`pay-positioning-by-difficulty`): Recommends lead, match or lag per role from Draup's hiring difficulty, and which premium to drop first if budget is tight. This turns "pay everyone at market" into a policy. Carry forward the position per role for the next step's market-position input. 
5. **Draft pay ranges for a job family** (`pay-range-grid`): Drafts new minimum, midpoint and maximum by experience level from Draup's experience-level medians. Set the market position per role from step 4 and your house range spread. Carry forward the new midpoints. To check the new midpoints still fall in the right grade order, follow with "Slot roles into our grade structure". 
6. **Structure increase by country** (`pay-structure-increase`): Run it when the family spans several countries; skip it for one country. It gives one indicative structure increase per country from inflation and where the new midpoints sit against market, with the method shown so reward can adjust it. 
7. **Pay brief for the remuneration committee** (`exec-remco-pay-brief`): Condenses the work into a committee-ready brief for up to 5 critical roles: where pay sits against market, which hard-to-hire roles lag, the annual cost to close the gaps and the decision to ask for. Use your lagging-range costs from step 3 and the positioning from step 4. Base pay only: not bonus, equity or total compensation. 
8. **Explain new pay ranges to managers** (`pay-manager-range-brief`): Closes the cycle once the committee approves: a manager-ready sheet per role showing how each midpoint moved, where the new range sits against market, how hard the role is to hire and a talking point, with short answers to the questions managers ask. Use the approved ranges, not the drafts. 

**Finish with:** A saved market data file for this cycle, refreshed draft ranges for the job family, a per-country structure increase where needed, the cost of closing lagging midpoints, a committee brief with a clear decision to approve and a manager briefing sheet for the approved ranges.

## Stop losing people to one rival

**Goal:** Confirm which rival takes your people, find where and at what career stage you lose, decide whether pay or brand is the gap, and arm recruiters and managers with an honest response.
**For:** Talent Acquisition Leader, HR Business Partner, Recruiter & Sourcer, CHRO & HR Leadership · **Time:** About 20–30 min

1. **Who we lose to and hire from** (`rivals-lose-to-hire-from`): Checks the hunch against job moves: your top destinations and sources with your own subsidiaries removed, the net balance with each and a coverage check. Carry forward the rival with the worst net balance; ignore a one-way bulk flow, which is usually a transfer, divestiture or layoff wave rather than competition. 
2. **Head-to-head with one rival** (`rivals-head-to-head`): Splits every move between you and that rival by experience band, metro and job family. Carry forward the band, metro and family where you lose most: they set the role and place for the next four steps. 
3. **Brand problem or pay problem?** (`brand-pay-or-brand`): Pick the main role in the job family where you lose most and use the metro from step 2. It calls whether the gap looks like pay (base pay by employer against the market) or brand (themes where the rival's employees rate it higher). Carry the verdict: it decides whether you need step 4. 
4. **Who pays most for this role** (`pay-by-employer`): Run it when the verdict is pay or unclear; skip it when it is clearly brand. It ranks employers by median base pay for the role and place, with the salaries behind each figure. Carry forward the rival's gap against the market and your own range, and treat any figure on very few salaries as anecdotal. 
5. **Recruiter pitch card against a rival** (`brand-pitch-card`): Turns the findings into a one-screen card: up to three honest reasons to choose you, topics to handle with care and answers to likely objections. Give it to recruiters approaching the rival's people; if pay was the gap, take step 4's figure to reward first. 
6. **Retention brief for a team's manager** (`rivals-team-retention-brief`): Gives the manager of the team you lose most from a one-page brief for stay conversations: market pull on the role, who could recruit the team, where pay sits and five talking points. Use the role and metro from step 2 and, if pay was the gap, step 4's figure. 

**Finish with:** A confirmed main talent competitor, the band, metro and family where you lose to it, a pay-or-brand verdict with evidence, , a pitch card recruiters can use this week and a retention brief for the manager of the team you lose most from.

## Plan next year's hiring

**Goal:** Turn headcount targets into a hiring plan that has been tested against the market, sourced build-buy-borrow where it won't fill, sized in scenarios and matched to recruiter capacity.
**For:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership · **Time:** About 20–30 min

1. **Turn a headcount target into hires** (`planning-headcount-to-hires`): Turns today's and target headcount into the hires you actually need (growth plus backfill for attrition), with a first Green, Amber or Red check and base-pay cost. Use your own attrition rates where you have them. Carry forward the plan lines it produces ready to paste. 
2. **Stress-test our hiring plan** (`planning-plan-stress-test`): Checks each line (up to 8) against its talent pool, hiring difficulty and whether your budgeted salary lands inside the market range, plus three fixes. Paste the lines from step 1 with your budgets. Carry forward the Red and Amber lines. 
3. **Build, buy or borrow a capability** (`planning-build-buy-borrow`): Run it once for each Red line (one or two). It recommends a build, buy or borrow mix with adjacent roles to reskill and vendors you already use. Carry forward the revised number of external hires per line: work you build or borrow comes off the hiring plan. 
4. **Best, base and worst hiring cases** (`planning-plan-scenarios`): Use the revised external-hire numbers from step 3. For up to 3 contested lines in one location, shows Green, Amber or Red at three volumes and two timeframes and the tipping points. Use it to agree a base case with finance and a trigger for the worst case. 
5. **Recruiter capacity for our hiring plan** (`planning-recruiter-capacity`): Converts the agreed plan into recruiters needed per quarter, weighted by difficulty and competition, against your team today. Enter the base-case lines from step 4 by quarter. The gap tells you where to add sourcing or agency support. 

**Finish with:** An approved-ready hiring plan: hires per line with backfill, Red lines re-routed to build or borrow, a base and worst case with tipping points, and the recruiter capacity it needs by quarter.

## Launch a campus hiring programme

**Goal:** Set up a graduate programme from scratch: size the competition, pick target schools, split the intake, set a competitive offer and write the campus pitch.
**For:** DEI & Early Careers, Talent Acquisition Leader · **Time:** About 25–35 min

1. **When to open graduate applications** (`campus-application-calendar`): Sets launch dates before anything else: a month-by-month read, per country, of when employers post graduate, intern and entry-level jobs for your role. Carry forward the month each country's posting season starts and open applications before it. Posting months are a proxy: check them against college placement calendars where hiring runs through campuses. 
2. **Who is hiring entry-level talent** (`campus-entry-level-demand`): Shows how much of the market for the role is open to 0–2 years' experience, whether that share is growing and which employers post the most entry-level jobs. Carry forward the three biggest entry-level hirers: they are who you pitch against in step 7. 
3. **Build a target-school list across cities** (`campus-target-school-list`): Builds one tiered list of anchor, core and opportunistic universities across 2–4 cities from graduate output, where working juniors studied and gender balance. For a single city use "Top universities for a field" instead. Carry forward the anchor schools and the cities they sit in. 
4. **Split a graduate intake across cities** (`campus-split-intake`): Run it when you hire in more than one city; skip it for one. It splits the fixed intake across the cities from graduate supply and entry-level competition, with each adjustment shown. Carry forward the number per city. If the intake has several tracks, follow it with "Balance the intake across graduate tracks"; to size the intake against peers first, use "Career stages peers hire into a function". 
5. **Junior pay benchmark** (`campus-junior-pay`): Gives Draup's modelled base pay for 0–2 years next to the all-experience median and range, with a flag where no junior estimate exists. Carry forward the junior figure per city as the anchor for your offer. 
6. **Check our graduate offer package** (`campus-offer-check`): Tests the draft offer in your main city: base pay against the junior figure, the benefits juniors see most in postings and where rivals score weakest. Make the three changes it suggests that you can afford before offers go out. Name the three biggest entry-level hirers from step 2 as the rivals. 
7. **Graduate pitch against rival employers** (`campus-graduate-pitch`): Builds three campus pitch lines from where the biggest entry-level hirers score weakest on what graduates care about. Name the rivals from step 2. Follow with "Write a graduate job advert" to turn the pitch and offer into an advert. 

**Finish with:** A tiered target-school list, an intake split by city, a junior offer benchmarked against market, and campus pitch lines aimed at the employers you compete with for graduates.

## Build a gender-balanced shortlist

**Goal:** Test whether a gender-balanced shortlist is realistic for a requisition and widen the pool with evidence, using aggregate market data only.
**For:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader · **Time:** About 15–20 min

1. **Is a balanced shortlist realistic here?** (`diversity-slate-check`): Shows women's share of the qualified pool (inferred, with an unknown share), the odds a typical slate meets your target, the longlist you'd need and which lever helps most. Carry forward that baseline share and the strongest lever. 
2. **Requirements that narrow the women's pool** (`diversity-requirements-check`): Shows which must-have narrows the women's pool, which narrows everyone and which makes no difference. Take the requirement that narrows most to the hiring manager as the one to challenge first. 
3. **Adjacent roles with more women** (`diversity-adjacent-roles`): Finds neighbouring roles with more women and their pool sizes, for career-changer, internal-mobility or bridge-programme routes. Carry forward the roles marked worth adding: they become extra titles in your search. 
4. **Where women in a role work** (`diversity-women-employers`): Lists the 10–15 employers where the most women in the role work in your place, as aggregate counts, against the market share. Use it as a target-company list and pass it to "Candidate pitch versus target employers" for the message. 
5. **Explain our gender figures to a manager** (`diversity-explain-figures`): Writes a short, plain-language note for the hiring manager: what the figure means, what the unknown share is, why it is a market benchmark rather than a quota and why a small team's outcome is a range. Send it with your slate plan so expectations are agreed up front. 

**Finish with:** An honest slate target, the requirement to relax, extra roles and employers to search, and a note that sets the hiring manager's expectations, all from aggregate data with no individual profiles.

## Respond to a rival's layoffs

**Goal:** Check whether a rival's job cuts are real, size the talent affected in your roles, and reach the people affected at the right time with a respectful, honest offer.
**For:** Recruiter & Sourcer, Talent Acquisition Leader, CHRO & HR Leadership · **Time:** About 20–25 min

1. **Is this layoff rumour real?** (`signals-rumour-check`): Run it when the claim comes from a forum, social post or the grapevine; skip it when there is a company statement or credible news. Carry forward the verdict: if it is Disputed or Unverified, note the recheck date and stop here. 
2. **Turn a news item into actions** (`signals-signal-to-action`): For the confirmed item, shows how much talent in your roles is at stake, where it sits and a dated 30-day plan with owners. Carry forward the roles and places with the most people affected. Treat its dates as a draft: reset them with the timing from step 3 before anyone reaches out. 
3. **Talent affected by recent layoffs** (`sourcing-layoff-talent`): Adds other recent cuts touching the same role and place, and when the people affected are likely to be free (now, within weeks, after consultation or phased). Carry forward the timing and recheck dates: outreach before people are free often lands badly. 
4. **Which rivals are cutting, and who gains** (`rivals-cutting-who-gains`): Shows where that rival's leavers have been going, your share and rank, and who is beating you to them. Carry forward the companies ahead of you: compare your offer and pitch with theirs. 
5. **Recruiter pitch card against a rival** (`brand-pitch-card`): Builds a one-screen card for recruiters speaking with people from the company making cuts: honest reasons to choose you, topics to handle with care and answers to likely objections. Keep outreach respectful and lead with stability and the role, not the other company's troubles. 

**Finish with:** A verified picture of the cuts, the roles and places affected, an outreach calendar timed to when people are free, the companies you compete with for them and a respectful recruiter pitch.

## Quarterly board talent update

**Goal:** Produce the quarterly board talent pack: a peer scorecard, critical-role and enterprise talent risks, and answers ready for directors' questions.
**For:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner · **Time:** About 30–45 min

1. **Board workforce scorecard against peers** (`exec-peer-scorecard`): Builds the standing people-KPI page against 2–3 peers: hiring rate, exit rate, workforce growth, postings and employer-brand score. Paste last quarter's table so the layout and peers stay the same. Carry forward its three "so what" lines. 
2. **Revenue per employee against peers** (`exec-productivity-vs-peers`): Run it for the year-end or budget-cycle meeting; skip it in other quarters. It sets revenue and EBITDA per employee against your peers, next to revenue and workforce growth, with a verdict on whether headcount is growing faster than the business. Carry forward the verdict line: directors often ask it first when the plan asks for more headcount. 
3. **Critical-role risk register** (`planning-critical-role-risk`): Scores up to 6 critical roles in your main location on difficulty, pool depth, growth, pay and competing employers, combined with your bench and attrition. Carry forward the Red roles. 
4. **Enterprise talent risk register** (`exec-talent-risk-register`): Rates six standard enterprise talent risks by likelihood and trend, each with evidence, a mitigation and an owner. Enter the Red roles from step 3 as your critical roles so the register and the role view agree. 
5. **Assemble the quarterly board talent pack** (`exec-board-talent-pack`): Assembles two pages on fixed windows: scorecard, market call, three rated risks, the quarter's events and three asks. Paste the previous pack and run it in the same chat so it reuses steps 1–4. 
6. **Board Q&A prep for a talent paper** (`exec-board-qa-prep`): Gives the 8 questions directors are most likely to ask, each with a re-checked number or an "internal data needed" marker. Paste the pack from step 5, and fill the internal-data gaps before the paper goes out. 

**Finish with:** A two-page board talent pack with the peer scorecard, rated talent risks with owners, three asks, and prepared answers to the likely questions.

## Reskill roles exposed to AI

**Goal:** Find which of your roles are most exposed to automation, pick realistic destination roles and feeder teams, cost the reskilling against hiring and win leadership backing.
**For:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership · **Time:** About 35–45 min

1. **Automation exposure for a role mix** (`skills-automation-labels`): Groups your role mix by Draup's automation label with each role's two-year posting trend in your market. Carry forward the exposed roles whose demand is already falling: start with the one with the most people. 
2. **Destination roles for an exposed role** (`skills-exposed-role-destinations`): For that role, ranks up to 3 less exposed destination roles by how much of their posted skill set your people already share, with bridge skills for the top two. Carry forward the top destination role. 
3. **Which of our roles reskill best** (`skills-best-feeder-roles`): Treats the destination as the target and ranks 2–4 of your current teams (the exposed role plus others) by how much of its skill set they cover. Keep the exposed role as the first feeder if it covers enough of the skill set. If another team covers far more, add that team as a second feeder rather than replacing the exposed role. 
4. **Reskilling path between two roles** (`skills-reskilling-path`): Builds the full skill bridge from feeder to destination in learning waves, with stepping-stone roles, pay and pool context. Carry forward the months to proficiency and the skills to teach: they are inputs to the cost case. 
5. **Behavioural skills for a role move** (`skills-behavioural-shift`): Optional, straight after the skill bridge. Shows the behaviours the destination role asks for that the current role doesn't, from shares of real job postings. Carry forward the top new behaviour into the pathway design and add its learning time to the months to proficiency before the cost case. 
6. **Reskilling cost case for one role** (`skills-reskill-cost-case`): Compares first-year cost per filled seat for reskilling against hiring, from your training cost and time to proficiency plus Draup's pay, difficulty and pool. Use the months from step 4 (plus step 5's learning time if you ran it) and your real training quote. 
7. **Redeployment memo for roles at risk** (`exec-redeployment-memo`): Makes the redeploy-first case to leadership: the automation label, 2–3 destination roles with their demand and employers hiring them, peer layoffs and a recommendation. Name the destinations from step 2 and quote the cost case from step 6. 
8. **Quarterly check on our reskilling pathways** (`skills-pathway-check`): The standing step after launch: rerun it each quarter for the pathways you funded. It gives Keep investing, Hold steady or Rethink per pathway from the pay step-up, destination difficulty and demand against the whole market. Paste last quarter's table; for any pathway with a retention flag, run "Keep the people we reskill" before the cohort graduates. 

**Finish with:** A ranked list of exposed roles, the destination and feeder roles for the first programme, a skills and behaviours bridge in waves, a cost-per-seat case finance can test, a leadership memo backing redeployment and a quarterly check to keep the programme on track.

## Set up in a new country

**Goal:** Decide whether and how you can staff a country you don't operate in yet, before any city is chosen.
**For:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Total Rewards & Compensation · **Time:** About 25–35 min

1. **Country risk screen** (`location-country-risk`): Screens the new country against a benchmark country where you already operate on governance, stability, labour flexibility, fragility and inflation, plus recent centre and layoff news. Carry forward any Amber or Red item: it goes in the brief's risk section. 
2. **Where the talent sits in a country** (`supply-country-hotspots`): For your largest role, shows which metros hold the talent, each one's share of the national pool and median base pay. Carry forward the 2–3 leading metros. 
3. **Who I'd compete with in a city** (`location-local-competition`): In the leading metro, lists the biggest employers, the companies posting most for your roles and the overlap that marks your direct rivals. Carry forward those rivals. 
4. **Benefits norms across countries for a role** (`pay-benefits-by-country`): Compares the benefits employers name in postings for your role in the new country with your home country, banded norm, common or niche. Carry forward the local norms you don't offer yet: they belong in the cost model. 
5. **Who could build our centre for us?** (`location-build-partners`): Run it if a partner-led or build-operate-transfer start is on the table; skip it otherwise. Run it for the leading metro from step 2. It lists IT-services and outsourcing firms that could build the centre for you, with their local workforce and fit. 
6. **Talent brief for entering a new country** (`exec-country-entry-brief`): Pulls it together into a one-page verdict for up to 4 roles: pool, difficulty, pay, where people are, who you'd compete with, labour basics and recent news. Once leadership says go, run the "Choose a city for a new hub" playbook with the metros from step 2. 

**Finish with:** A one-page country-entry verdict with role-by-role staffing ratings, the leading metros, local rivals, benefits gaps, country risks and, if relevant, a partner shortlist.

## Win a new client account

**Goal:** For a staffing, RPO or search firm: find the best prospective client in your market, build the account brief, lead with its hardest roles and price the work.
**For:** Staffing & RPO Firms, Recruiter & Sourcer, Talent Acquisition Leader · **Time:** About 20–30 min

1. **Find clients for my staffing desk** (`vendors-agency-prospects`): Ranks employers in your market by postings for the roles you place, demand growth, how hard the roles are and which rival agencies already supply them. Carry forward the top 3 prospects' websites. 
2. **Which prospect to pitch first** (`company-prospect-rank`): Scores those 3 on postings, momentum, how open their recruiting-vendor bench is, in-house build signals and a dated why-now. Carry forward the one to call first. 
3. **Client hiring brief for a staffing pitch** (`company-client-brief`): Builds the account brief: hiring volume in your roles, metros, recruiting vendors already there, contingent use, a dated why-now and a fit rating. Choose the pitch type (staffing, project RPO or full RPO) before you run it. Carry forward the pitch angle. 
4. **A client's hardest roles to fill** (`difficulty-client-hard-roles`): Ranks what the client posted most in your market by Draup's hiring-difficulty score and shows who else competes for the hardest roles. Carry forward the two hardest roles: lead your pitch with them. 
5. **Price a hard-to-fill search** (`difficulty-search-pricing`): Builds the case for retained, exclusive or contingent terms on the hardest role, with your fee at three points of the base-pay range. For a batch of easier roles use "Quote a placement fee from market pay". If the client asks for a diverse shortlist, add "Pitch a client on a diverse slate". 

**Finish with:** A chosen prospect with a dated reason to call now, an account brief, the two hardest roles to lead with, and data-backed terms and fees ready for the proposal.

## Quarterly competitor talent report

**Goal:** Produce a consistent quarterly read on up to three talent competitors: their hiring and attrition, what roles they're posting, their leadership and policy moves, and what it means for you.
**For:** CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics · **Time:** About 20–30 min

1. **Hiring and attrition rates vs rivals** (`rivals-rates-vs-rivals`): Compares hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, with coverage flags. Carry forward the coverage warnings: a rival with thin coverage gets a caveat in the report. 
2. **Rival hiring for my roles** (`demand-rival-roles`): Shows each rival's postings for up to 3 of your roles this year against last, labelled New, Ramping, Steady, Slowing or Not posting. Carry forward the New and Ramping cells: they are the rivals competing hardest for your people now. 
3. **Leadership shake-ups at my watch-list** (`signals-leadership-shakeups`): Counts senior appointments and departures at the rivals over the quarter by function and level, with no names. Carry forward any new technology or HR leader: hiring often shifts in the two quarters after. 
4. **Workforce policy moves at my rivals** (`signals-policy-moves`): Reads the rivals' people-policy moves (office attendance, freezes, campus pauses, exit programmes) and what each means for your retention and pitch. Carry forward the ones candidates are likely to mention. 
5. **Quarterly talent report on rivals** (`exec-quarterly-rival-report`): Assembles the one-pager: postings quarter on quarter and year on year, tracked hires, exits and net change, talent flow with each rival and the quarter's events, each with a "so what". Run it in the same chat and paste last quarter's page so the layout stays the same. 

**Finish with:** A one-page quarterly competitor talent report with comparable rates, rival hiring by role, leadership and policy moves, and a "so what" for each, in the same layout every quarter.

## Refresh our employer brand

**Goal:** Rebuild your recruiting message on evidence: where your brand wins and loses against rivals, whether pay or brand is the real gap, which benefits to lead with and where to spend campaign budget.
**For:** Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner, Recruiter & Sourcer · **Time:** About 20–30 min

1. **Our employer-brand scorecard** (`brand-scorecard`): Sets the baseline: your 0–10 brand index, the reviews behind it, the five pillars and your strongest and weakest themes. If the review count is low the scores are directional; say so in anything you publish internally. 
2. **Employer brand vs three rivals** (`brand-head-to-head`): Compares your scores with up to three talent competitors and shows where you clearly win or lose; differences of 0.3 points or less are a tie. Carry forward the themes you clearly win and the rival to position against. 
3. **Brand problem or pay problem?** (`brand-pay-or-brand`): For the role where you lose most people to that rival (if you don't know it, run "Head-to-head with one rival" first), calls whether the gap is pay or brand. If it is pay, a message refresh alone won't fix it: take the evidence to reward before step 6. 
4. **Benefits rivals advertise for a role** (`pay-benefits-advertised`): Gives a lead, match or don't-lead call on each benefit area from what rivals advertise and how employees rate yours. Carry forward the benefits marked lead. 
5. **Where to focus brand campaigns** (`brand-campaign-cities`): Picks the two cities where a local brand or retention campaign is most likely to pay back. Carry forward the first city for the messages in step 6, and track the scorecard each quarter with "Quarterly brand tracker snapshot". 
6. **Turn brand strengths into recruiting messages** (`brand-messaging`): Writes three message pillars with evidence, headlines and draft copy for your channel, plus the claims to avoid. Feed it the winning themes from step 2 and the lead benefits from step 4, and write it for the first city from step 5. Check your Draup licence before publishing Draup data externally. 

**Finish with:** A brand baseline, the themes to lead with against named rivals, a pay-or-brand verdict, a benefits line-up, three message pillars with copy and the two cities to launch in.

## Workforce plan for a new product line

**Goal:** Tell the business what team a new product line needs, where to put it, what it will cost and how to source each role, before budgets are set.
**For:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner · **Time:** About 25–35 min

1. **Skills matrix for a cross-functional team** (`skills-team-matrix`): For up to 4 roles in the planned team, shows the top skills employers ask for, what the roles share and what only one role carries. Use it to confirm the role mix with the business. Carry forward Draup's exact role names; for a role the business can't yet name, first run "Define a role from market data". 
2. **Size several roles across several places** (`supply-role-city-grid`): Sizes every role in up to 5 candidate places in one grid, with ranges and projected yearly growth. Carry forward the 3 places with the deepest pools for your largest roles. 
3. **Difficulty heatmap: roles by places** (`difficulty-heatmap`): Scores up to 4 roles across up to 4 of those places on Draup's 0–10 hiring-difficulty scale. Carry forward the hardest role and the easiest place for it. 
4. **Team cost across three locations** (`planning-team-cost-scenario`): Costs the whole team in the 3 places (annual base payroll in local currency and USD) next to each role's share of the pool and difficulty, and recommends a location or split. Carry forward the chosen location. 
5. **Build, buy or borrow a capability** (`planning-build-buy-borrow`): For the hardest role in the chosen location, recommends a build, buy or borrow mix with adjacent roles to reskill and vendors you already use. Carry forward the route for that role. 
6. **Workforce plan memo for a new capability** (`exec-new-capability-memo`): Writes the leadership memo: role mix, pool and competition per role, sourcing route, base-pay budget with a contested-role case, a quarter-by-quarter hiring plan and the headcount ask. Enter the location from step 4 and any internal bench you could reskill. 

**Finish with:** A leadership-ready workforce memo for the new product line: confirmed role mix, chosen location with its cost, sourcing route per role, quarterly hiring plan and budget ask.

## Find and fix attrition hotspots

**Goal:** Find the teams and career stages under the most external pull, understand why people leave, and decide on fixes for pay, brand or individual stay conversations.
**For:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership, Total Rewards & Compensation · **Time:** About 20–30 min

1. **Rank our teams by attrition pressure** (`rivals-team-attrition-pressure`): Ranks 3–5 of your teams by external pull: exits and attrition rate against your baseline, the company taking most of their leavers and whether the market for their main role is heating up. Carry forward the High-pressure team and its main destination. 
2. **Which career stage we lose to rivals** (`rivals-career-stage-losses`): Splits your exits to your top destinations by experience band. Carry forward the band where rivals take the biggest share: it tells you whether this is a graduate, mid-career or senior problem. 
3. **Does brand explain losing people to rivals?** (`brand-attrition-rival`): Tests whether employer brand plausibly explains the losses to the destination from step 1, and which themes it outscores you on. Carry forward the themes and the retention fix they point to. 
4. **Check staff pay against market** (`pay-staff-market-check`): For the hot team, compares each person's base pay (by anonymised code) with the experience-band median and ranks retention fixes by hiring difficulty, with the cost to fix. Focus on the band from step 2. 
5. **Keep an employee leaving for a rival** (`rivals-keep-a-leaver`): Keep it for individual resignations to a named employer as they come in: a Counter, Retain without a counter or Let go call with talking points. Use the findings from steps 3 and 4 so each call is consistent with the team-level fix. 

**Finish with:** A ranked list of attrition hotspots, the career stage and rivals behind them, a brand verdict, a costed pay fix for the hottest team and a consistent way to handle individual resignations.

## Annual review of our sites

**Goal:** Decide where next year's headcount goes across the sites you already run, find sites under supply or attrition pressure and set up a standing quarterly report.
**For:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner · **Time:** About 30–40 min

1. **How concentrated is our workforce?** (`location-workforce-concentration`): Starts with your own footprint: each metro's and country's share of your people (Draup-tracked), hires and exits at the main metros and a concentration verdict. Carry forward the share at each site: weigh the later Grow, Hold or Reshape calls against how much of the workforce each site holds. 
2. **Grow or shrink each of our sites** (`location-grow-or-shrink`): Gives a Grow, Hold, Reshape or Exit-watch call for up to 4 sites from local pool growth, difficulty, pay against the national median, your own net hiring and other employers' postings. Carry forward any Reshape or Exit-watch site. 
3. **Supply risk at our existing sites** (`supply-site-risk`): Reads supply risk for 3–4 critical roles at each site: pool size, projected growth against the national trend and your share of each pool. Carry forward the site and role to act on first. 
4. **Where we lose people, site by site** (`rivals-site-by-site-losses`): Ranks your sites by attrition rate against the company rate and names who takes the most leavers at the two hottest. Carry forward any site that is both a supply risk and an attrition hot spot. 
5. **Is our current site getting harder?** (`location-site-health`): Goes deep on the one site flagged in the earlier steps: pool growth, difficulty, local pay, other employers' postings, your share of the pool, top local hirers and recent layoffs or openings nearby. Use it to agree the action for that site. 
6. **Can our centre take on higher-value work?** (`location-centre-next-capability`): Run it for any centre still marked Grow after the supply, attrition and health checks; skip it for the rest. It tests up to 4 higher-value roles you could add there (local pool share, difficulty, pay step-up, peers already hiring that work) and gives a two-year sequence. Carry forward the roles marked Add here into next year's site plan. 
7. **Quarterly centre report for leadership** (`exec-centre-quarterly-report`): Sets up the fixed one-page quarterly report for each site you are growing or watching, so the steering committee sees the same measures every quarter. Save the first page and paste it into next quarter's run. 

**Finish with:** A Grow, Hold, Reshape or Exit-watch call per site, the site and role to act on first, a deep diagnosis of the most pressured site and a standing quarterly report.

## Plan a workforce reduction responsibly

**Goal:** Before roles are cut, make the case to redeploy people first, map the external market for those who leave, and give the board the evidence to set conditions.
**For:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics · **Time:** About 20–30 min

1. **Destination roles for an exposed role** (`skills-exposed-role-destinations`): Finds up to 3 less exposed roles that people in the affected role could move into, ranked by shared skills, with bridge skills. Carry forward the destination roles: they are the redeployment options. If the cut is cost-driven rather than automation-driven, list your own destination roles in the prompt. 
2. **Redeployment memo for roles at risk** (`exec-redeployment-memo`): Makes the redeploy-first case to leadership with destination roles, their demand and the employers hiring them, and peer layoffs in your industry. Name the destinations from step 1. Carry forward how many people redeployment could realistically absorb. 
3. **Where can our affected staff find work?** (`planning-outplacement-map`): For people who can't be redeployed, maps current openings for each role, whether demand is rising, in-house employers hiring, adjacent roles and the local pay range, with a Tight, Workable or Absorbable outlook. Share it with your outplacement provider. 
4. **Workforce reduction brief for the board** (`exec-reduction-board-brief`): Gives the board the external picture: how easily the market can absorb each role, how peers handled recent reductions as reported, employer-brand exposure and the conditions to set. Use the reduced numbers after redeployment from step 2. 

**Finish with:** A redeploy-first memo, an outplacement map per role and city, and a board brief with absorption evidence, peer precedent and recommended conditions.

## Review our staffing suppliers

**Goal:** Decide which staffing suppliers to keep, check their risk and rates, and shortlist and vet replacements where you need them.
**For:** Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership · **Time:** About 20–30 min

1. **Which staffing suppliers to keep** (`vendors-supplier-keep`): Gives a Keep, Consolidate, Exit-candidate or Review call for each supplier from its work at your company, at two peers and its postings in your main role–market pairs. Carry forward the Keep list and the gaps any exits leave. 
2. **Risk sweep across my suppliers** (`vendors-supplier-risk-sweep`): Rates up to five suppliers Red, Amber or Green from recent news and workforce trends. Run it on the Keep list; a Red can move a supplier to Review. 
3. **Bill rate versus market pay** (`vendors-bill-rate-check`): Checks up to 4 bill rates against Draup's market base pay in one location, with a Lean, Mid or High band and which rates to challenge. Use it to set targets for the renewal negotiation. 
4. **Shortlist vendors for an RFP** (`vendors-rfp-shortlist`): Run it when step 1 leaves a gap: a longlist of vendors already delivering that workload from your city to companies in your industry, with the 4 strongest profiled. Leave out the suppliers you are exiting. 
5. **Vet a staffing, RPO or IT vendor** (`vendors-due-diligence`): Vets your preferred replacement on one page: scale, clients in your industry, delivery hubs, workforce stability, employer brand, conflicts with your competitors and risk news. Run it once per finalist before onboarding. 

**Finish with:** A keep-or-exit call per supplier, a risk rating for those you keep, rate targets for the renewal and a vetted replacement shortlist where needed.

## Unblock stalled reqs this week

**Goal:** Find out why several reqs are stuck, fix the process or the spec, widen the search and reset slate dates the hiring manager can trust.
**For:** Talent Acquisition Leader, Recruiter & Sourcer · **Time:** About 15–25 min

1. **Triage my stalled reqs** (`difficulty-triage-stalled-reqs`): Classes up to four stalled reqs as pay-blocked, spec-blocked, market-hard or likely process, ranked by how fast one change would unblock each. Carry forward the class and owner for each req, and the years of experience each req asks for: if you then run "Recommend an offer range for a req" on a pay-blocked req, give it the same years so both use the same experience-band figure. 
2. **Market problem or our process?** (`difficulty-market-or-process`): Run it for any req classed likely process, with your funnel numbers. It names the one funnel stage to fix and the number behind it; fix that before touching the spec. 
3. **Rescue a req that won't fill** (`difficulty-rescue-req`): For the req classed market-hard or spec-blocked, sizes every lever (skills, experience, pay, place, role), picks the two to pull first and gives a short script for the hiring manager. Carry forward the agreed changes. 
4. **Adjacent titles to widen the search** (`sourcing-adjacent-titles`): Widens the search for the rescued req: the titles employers post and people use, and peer roles sized in your city, each marked add, add with a screen or leave out. Carry forward the titles to add. 
5. **Outreach volume for one req** (`sourcing-outreach-volume`): Resets the plan: how many people to contact each week to reach your slate by the new date, using the widened titles and your own reply rates. Share the new slate date with the hiring manager. 

**Finish with:** Each stalled req classed with an owner, process fixes where the funnel is the problem, agreed spec changes where the market is, wider search titles and a realistic new slate date.

## Run the Monday desk meeting

**Goal:** For a staffing, RPO or search desk: agree which job orders to work this week, where to send available candidates and which new prospects to call.
**For:** Staffing & RPO Firms, Recruiter & Sourcer, Talent Acquisition Leader · **Time:** About 20–30 min

1. **Which job orders to work first** (`difficulty-job-order-priority`): Ranks your open job orders by expected fee or contract margin, weighted by hiring difficulty, pool size and whether the order is exclusive or shared. Carry forward the two orders to work first and the ones to renegotiate or park; take the renegotiation list to the account owners this week. 
2. **Which employers to market a candidate to** (`sourcing-market-candidate`): For up to 5 anonymised candidates on your bench or coming off assignment, lists the in-house employers posting that profile now in each candidate's city and which are ramping up. Leave out employers you must not approach. Carry forward the top two employers per candidate as this week's marketing calls. 
3. **Trigger events that create staffing demand** (`signals-agency-triggers`): Scores prospects in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with an opening angle. Carry forward the top three that are not yet clients. 
4. **Which prospect to pitch first** (`company-prospect-rank`): Scores the prospects from step 3 on postings, momentum, how open their recruiting-vendor bench is, in-house build signals and a dated why-now. Carry forward the one to call first and its why-now line for the opening email. 
5. **Strike and contract talks to watch** (`signals-labour-watch`): Run it only for desks that place unionised roles, such as nursing; skip it otherwise. It lists strike votes, notices and new contracts at employers in your market. Treat any strike opening as a legal and reputational decision for existing clients only, and flag new contracts that limit agency staff as volume at risk. 

**Finish with:** This week's two priority job orders, a renegotiate-or-park list, two target employers per available candidate, and one prospect to call with a dated reason.

## Monthly book-of-business review

**Goal:** For a staffing or RPO firm: check every major client's hiring each month, protect accounts at risk, grow the ones expanding and prepare the next client review.
**For:** Staffing & RPO Firms, Talent Acquisition Leader, Recruiter & Sourcer · **Time:** About 25–35 min

1. **Which of my clients are slowing?** (`company-client-book-health`): Rates up to 6 clients At risk, Slowing, Steady or Growing from their postings for the roles you place against last quarter, a year ago and the whole market, with dated news behind the moves. Carry forward one At risk and one Growing client for the next two steps. 
2. **Is a client bringing recruiting in-house?** (`company-recruiting-insourcing`): Run it for the At risk client. It reads whether the client is building its own recruiting team (recruiter postings, HR team moves, HR priorities) and how many recruiting vendors it still uses. Carry forward the verdict: if it is insourcing, plan the renewal conversation now rather than at contract end. 
3. **Grow an existing client account** (`company-grow-account`): Run it for the Growing client. It ranks the role groups the client posts most that your desk doesn't fill yet, with sites, vendors already there and your coverage share. Carry forward the top upsell role group and its sites. 
4. **When a client's hiring peaks** (`company-hiring-peaks`): Shows the client's 24-month posting calendar for up to 4 roles: repeating peaks, one-off bursts and quiet months. Use the next peak to time the upsell pitch from step 3 and to plan recruiter capacity on the account. 
5. **Client market pack for a business review** (`exec-client-qbr-pack`): Builds the client-ready one-pager: hiring momentum, postings for your roles, who the client loses talent to, and pay and difficulty in its main location, with three talking points and one proposal. Make the proposal the upsell from step 3, timed to the peak from step 4. Check your Draup licence before sharing Draup data with a client. 

**Finish with:** A health call on every major client, a renewal plan for the account at risk, an upsell timed to the client's next hiring peak and a client-ready review pack.

## Scope and price an RPO bid

**Goal:** When an RPO or project-recruiting request lands, size the work from market evidence, lead with the prospect's hardest roles and price the bid.
**For:** Staffing & RPO Firms, Talent Acquisition Leader · **Time:** About 30–40 min

1. **Client hiring brief for a staffing pitch** (`company-client-brief`): Builds the account brief with the pitch type set to full or project RPO: hiring volume in the roles you'd cover, metros, recruiting vendors already there, seasonal peaks, talent-acquisition leader changes and a fit rating. Carry forward the in-scope functions and metros. 
2. **Scope an RPO bid for a prospect** (`vendors-rpo-scope`): Turns the prospect's postings by function, monthly peaks and hiring difficulty into estimated hires and average and peak recruiter headcount, with an annual value if you give a price. Agree the hires-per-posting assumption with the prospect: it drives every number. Carry forward the peak recruiter count and the hardest function. 
3. **A client's hardest roles to fill** (`difficulty-client-hard-roles`): Ranks what the prospect posted most by Draup's 0–10 hiring-difficulty score and shows who else competes for the hardest roles. Carry forward the two hardest roles: lead the proposal with how you will fill them. 
4. **Contract rate card for a bid** (`vendors-rate-card`): Run it when the bid includes contract or project roles; skip it for permanent-only scope. It turns market base pay into floor, target and ceiling bill rates at your multipliers, and flags roles whose pay data is too thin to price. Base pay only: not bonus, equity or total compensation. 
5. **Quote a placement fee from market pay** (`pay-placement-fee`): Run it for permanent roles priced per hire. It gives a low-to-high fee per role from market base pay and your fee rate, and checks the prospect's salary budget against market. Carry forward any role where the budget sits below market: raise it in the proposal, not after the award. 
6. **Turn any answer into a slide** (`exec-answer-to-slide`): Turns the scope, the hard-role plan and the pricing into one proposal slide with re-checked numbers and speaker notes. Check your Draup licence before publishing Draup data in a client proposal. 

**Finish with:** An evidence-based RPO scope with estimated hires and recruiter headcount, a lead story built on the prospect's two hardest roles, a rate card or fee schedule and a proposal slide.

## Quarterly business-unit talent review

**Goal:** Give a business-unit leader a quarterly talent review: how the unit's workforce is moving, who it loses people to, which critical roles are at risk and what managers should do.
**For:** HR Business Partner, CHRO & HR Leadership · **Time:** About 30–40 min

1. **Quarterly talent review for my business unit** (`exec-bu-quarterly-review`): Builds the fixed-layout pack for one unit: the function's hires, exits and net, where leavers went, difficulty and pay for 3 critical roles and three asks. Paste last quarter's pack so the layout stays the same. Carry forward any section marked Red. 
2. **Talent flow for one function** (`rivals-function-flow`): Shows who the unit's function leaves for and comes from, with its hiring and attrition rates against the company. Use the same job families every quarter (save them in "Tell your AI your hiring context"). Carry forward the top destination. 
3. **Critical-role risk register** (`planning-critical-role-risk`): Scores up to 6 of the unit's critical roles on difficulty, pool depth, growth, pay and competing employers, with your bench and attrition if you paste them. Carry forward the Red roles. 
4. **Rank our teams by attrition pressure** (`rivals-team-attrition-pressure`): Ranks 3–5 of the unit's teams by external pull against your baseline, with the company taking most leavers. Filter to the team's country first in a multinational. Carry forward the team rated High. 
5. **Retention brief for a team's manager** (`rivals-team-retention-brief`): Gives the manager of that team a one-page brief for stay conversations: market pull on the main role, who could recruit the team, where pay sits and five talking points. Send it to the manager before the review, not after. 
6. **Turn any answer into a slide** (`exec-answer-to-slide`): Turns the review into one slide for the unit's leadership team: the status, the Red roles, the team under most pressure and the three asks, with numbers re-checked. 

**Finish with:** A consistent quarterly talent pack for the business unit, its top talent competitor, a rated critical-role list, a retention brief for the team under most pressure and one slide with three asks.

## Build a three-year workforce plan

**Goal:** Build a multi-year strategic workforce plan grounded in market evidence: locked names, external assumptions, which roles grow or change, the target shape, the hires needed and how to close each gap.
**For:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner · **Time:** About 45–60 min

1. **Match your watch-list to Draup's names** (`setup-watch-list`): Locks Draup's exact names for your roles, places, companies and job families once, so every later step and every quarterly refresh uses the same set. Carry forward the paste-ready block. 
2. **Market assumptions for our workforce model** (`planning-model-assumptions`): Produces the external assumptions for up to 4 role-location lines: pool and projected supply growth (a yearly average over the next 3 years, not history), posting trend, pay and exit rates against a peer. Load them into your workforce model and carry forward the lines with weak data. 
3. **Grow, hold or reshape our roles** (`planning-grow-hold-reshape`): Calls each current role Grow, Hold, Watch or Reshape from postings, supply, the digitisation label and pay. Carry forward the Reshape roles: they shrink or change in the plan. 
4. **Experience mix of a role at peers** (`planning-peer-experience-mix`): Shows how peers split a key role by experience and tenure against the market. Use it to set your target pyramid; to set the early-careers share, add "Career stages peers hire into a function". 
5. **Turn a headcount target into hires** (`planning-headcount-to-hires`): Turns today's and target headcount per role into the hires you need each year, including backfill for attrition, with a first Green, Amber or Red check. Carry forward the plan lines. 
6. **Three-year talent gap for critical roles** (`planning-three-year-gap`): Sets each line's planned hires against today's pool and the new talent Draup projects it will add each year, with a gap rating and one lever per stretched line. Carry forward the Red lines. To set the location mix, run "Peer location mix for one function" and then "Which cities can absorb our hiring?". 
7. **Build, buy or borrow a capability** (`planning-build-buy-borrow`): For each Red line, recommends a build, buy or borrow mix with adjacent roles to reskill and vendors you already use. Carry forward the revised hires per line. 
8. **Turn any answer into a slide** (`exec-answer-to-slide`): Turns the plan into a leadership slide: the gap by role, the levers and the asks, with numbers re-checked. Each quarter after, run "Which plan assumptions moved this quarter?" and rerun only the lines it reopens. 

**Finish with:** A locked name set, a market assumptions sheet, Grow/Hold/Reshape calls, a target pyramid, hires per year per role, rated multi-year gaps with build-buy-borrow levers and a leadership slide.

## Plan the people side of an acquisition or merger

**Goal:** Assess the talent risks of an acquisition, merger or divestiture before signing, learn from comparable past deals and track integration after close.
**For:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics · **Time:** About 25–35 min

1. **People due diligence for a deal** (`company-deal-diligence`): Rates integration risk for the buyer and target: momentum, capability and location overlap, culture gap, HR systems and who already recruits the target's people. Check both companies resolve to the right parent before you start. Carry forward the High-risk areas. 
2. **A company's acquisitions and talent impact** (`company-acquisitions`): Lists the buyer's acquisitions over the last 1–3 years and, for the largest, hires and exits before and after each deal. Carry forward the most comparable past deal. 
3. **Talent risk after a rival's acquisition** (`rivals-acquisition-talent`): For that comparable deal, shows whether the acquired company's people left faster than before (integration transfers excluded) and where they went. Use it to set a realistic retention assumption and to name the employers likely to recruit the target's people. 
4. **Turn any answer into a slide** (`exec-answer-to-slide`): Turns the risk scorecard and the retention assumption into one slide for the deal team or board, with numbers re-checked. Keep deal names out of shared files until the deal is public. 
5. **Is a deal's integration under way?** (`company-deal-integration`): After close, run it monthly for the first year: whether the target's job ads are winding down, how many people have moved to the buyer and integration news, with an integration stage. Carry forward any stage that is behind plan. 

**Finish with:** A rated people-risk scorecard for the deal, a retention assumption based on a comparable past deal, the employers likely to recruit the target's people, a monthly integration tracker and a deal-team slide.

## Quarterly DEI council pack

**Goal:** Produce a consistent quarterly pack for the DEI council: representation in key roles against the market, where the pipeline narrows, slate realism for open roles and inclusion against peers, using aggregate data only.
**For:** DEI & Early Careers, CHRO & HR Leadership, HR Business Partner · **Time:** About 30–40 min

1. **Quarterly representation snapshot for key roles** (`diversity-quarterly-snapshot`): Gives women's share (inferred, with an unknown share) for up to 4 key roles in 1–2 sites, with movement since last quarter and your own figures against the market. Paste last quarter's table so the roles and sites stay the same. 
2. **Women's share by career stage** (`diversity-career-stage`): For the role with the lowest share, shows women's share at each career stage and in its leadership title. Carry forward the stage where representation drops most: it sets whether the focus is hiring, promotion or retention. 
3. **Are we losing early-career women faster?** (`diversity-early-career-leavers`): Run it every second quarter (profile counts move slowly). It compares women's share among early-career leavers with current early-career staff and the market, so you know whether retention or intake is the bigger lever. 
4. **Slate odds for all open requisitions** (`diversity-slate-portfolio`): Gives slate odds for up to 5 open requisitions with a feasible, stretch or unrealistic verdict. Carry forward the unrealistic ones and their tested lever for the council's decision. 
5. **Inclusion scores against peers** (`diversity-inclusion-scores`): Sets your review scores on inclusion-related themes beside up to two peers, with review counts and thin scores flagged. Scores within 0.3 points are a tie, not a ranking. 
6. **Gender balance brief for the board** (`exec-gender-balance-brief`): Pulls it together into a council or board page: market share against your profiles per role, the senior pipeline and what it means for sourcing and retention. Gender is inferred and includes an unknown share; never infer other protected traits. Check local law before setting or publishing goals. 

**Finish with:** A like-for-like representation snapshot, the career stage where the pipeline narrows, a retention-or-intake verdict, slate realism for open roles, inclusion against peers and a council-ready page.

## Annual academy refresh

**Goal:** Refresh the learning academy each year: benchmark against peers, retire stale modules, decide what to teach, which certifications to fund, what to build or buy and how to staff delivery.
**For:** L&D & Skills, HR Business Partner · **Time:** About 40–50 min

1. **How peers invest in learning** (`company-learning-investments`): Shows what up to three peers invest in for learning: priorities, platforms and partners, grouped into shared themes. Carry forward the themes most peers share that your academy lacks. 
2. **How our people rate learning vs peers** (`brand-learning-scores`): Sets your employees' learning and career-growth scores beside the same peers, with the gap between learning and progression. Carry forward the story label: it frames the case in the budget paper. 
3. **Is our curriculum still current?** (`skills-curriculum-audit`): Checks each module against two years of postings for the roles it serves: which skills are fading, which stay current and which rising skills no module covers. Carry forward modules to retire and gaps to fill. 
4. **Learning priorities for a job family** (`skills-learning-priorities`): Gives a teach-now, teach-next and stop list for up to 3 roles in the job family. Paste your team's skill counts if you have them. Carry forward the teach-now skills. 
5. **Industry-specific skills for a role** (`skills-industry-flavour`): For the main audience role, shows which skills your industry asks for far more than the wider market. Run it on the teach-now skills from step 4: market-wide skills can use off-the-shelf courses; industry-specific skills need modules you write in-house. 
6. **Which certifications to fund** (`skills-certifications-to-fund`): Ranks certifications by how often postings ask for them and how rare they are in the current pool. Carry forward the top three for the budget line. 
7. **Build or buy each skill** (`skills-build-or-buy`): For up to 4 teach-now skills, decides whether to train your own people (build), hire people who already have the skill (buy) or use contractors (borrow), from how much of the pool already has them and whether demand is rising. Carry forward the skills marked build: they are what the academy must teach. 
8. **Staff our academy's trainers and designers** (`skills-academy-faculty`): Gives a hire, borrow or partner call for each academy seat (subject trainers, learning designers) from trainer pools and the pay gap to practitioners. Close with "Turn any answer into a slide" for the budget paper. 

**Finish with:** A peer benchmark, modules to retire and gaps to fill, a teach-now list split into off-the-shelf and in-house modules, the skills to train rather than hire, three certifications to fund and a staffing plan for the academy's trainers and designers.

