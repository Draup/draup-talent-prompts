[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Reskill roles exposed to AI

> **Goal:** Find which of your roles are most exposed to automation, pick realistic destination roles and feeder teams, cost the reskilling against hiring and win leadership backing.

**For:** L&D & Skills, HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership · **Time:** About 35–45 min · **Steps:** 8

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Automation exposure for a role mix

Groups your role mix by Draup's automation label with each role's two-year posting trend in your market. Carry forward the exposed roles whose demand is already falling: start with the one with the most people.

Open the full prompt: [Automation exposure for a role mix](../prompts/08-skills-and-roles/automation-labels.md)

Quick version:

```text
Group [Roles] by Draup's automation label (labels only, no scores) and add each role's postings in [Location], last 12 months vs the previous 12 and vs the whole market; flag exposed roles falling faster than the market.
```

## Step 2. Destination roles for an exposed role

For that role, ranks up to 3 less exposed destination roles by how much of their posted skill set your people already share, with bridge skills for the top two. Carry forward the top destination role.

Open the full prompt: [Destination roles for an exposed role](../prompts/08-skills-and-roles/exposed-role-destinations.md)

Quick version:

```text
For [Exposed role] in [Location], find up to 3 destination roles with a less exposed automation label (from Draup's peer roles or my list), ranked by overlap with their top posted skills, plus bridge skills for the best two.
```

## Step 3. Which of our roles reskill best

Treats the destination as the target and ranks 2–4 of your current teams (the exposed role plus others) by how much of its skill set they cover. Keep the exposed role as the first feeder if it covers enough of the skill set. If another team covers far more, add that team as a second feeder rather than replacing the exposed role.

Open the full prompt: [Which of our roles reskill best](../prompts/08-skills-and-roles/best-feeder-roles.md)

Quick version:

```text
Rank [Current roles] as feeders for [Target role] in [Location]: how much of the target's top 25 posted skills each already shares or is close to, weighted by demand, and the gap skills for the best feeder.
```

## Step 4. Reskilling path between two roles

Builds the full skill bridge from feeder to destination in learning waves, with stepping-stone roles, pay and pool context. Carry forward the months to proficiency and the skills to teach: they are inputs to the cost case.

Open the full prompt: [Reskilling path between two roles](../prompts/08-skills-and-roles/reskilling-path.md)

Quick version:

```text
Reskilling path from [From role] to [To role] in [Location]: shared skills, gap skills ranked by share of target-role postings, stepping-stone roles, base pay for both roles, and both talent pools' size and growth.
```

## Step 5. Behavioural skills for a role move

Optional, straight after the skill bridge. Shows the behaviours the destination role asks for that the current role doesn't, from shares of real job postings. Carry forward the top new behaviour into the pathway design and add its learning time to the months to proficiency before the cost case.

Open the full prompt: [Behavioural skills for a role move](../prompts/08-skills-and-roles/behavioural-shift.md)

Quick version:

```text
Compare the behavioural skills in job postings for [From role] and [To role] in [Location] over the last 12 months: shares of postings, behaviours new or stepping up in the new role, and a learning format for the top three.
```

## Step 6. Reskilling cost case for one role

Compares first-year cost per filled seat for reskilling against hiring, from your training cost and time to proficiency plus Draup's pay, difficulty and pool. Use the months from step 4 (plus step 5's learning time if you ran it) and your real training quote.

Open the full prompt: [Reskilling cost case for one role](../prompts/08-skills-and-roles/reskill-cost-case.md)

Quick version:

```text
For [Seats to fill] [Target role] seats in [Location], compare first-year cost per seat of reskilling [Feeder role] (training [Training cost per person], [Months to proficiency] months) with hiring, using Draup's pay, hiring difficulty, pool size and posting trend.
```

## Step 7. Redeployment memo for roles at risk

Makes the redeploy-first case to leadership: the automation label, 2–3 destination roles with their demand and employers hiring them, peer layoffs and a recommendation. Name the destinations from step 2 and quote the cost case from step 6.

Open the full prompt: [Redeployment memo for roles at risk](../prompts/17-executive-briefings/redeployment-memo.md)

Quick version:

```text
Redeploy-first memo for [Headcount affected] [Role at risk] in [Country]: automation label, 2–3 lateral destination roles with labels, 24-month demand trend and top employers, recent [Industry] layoffs, a rating per destination and the recommendation.
```

## Step 8. Quarterly check on our reskilling pathways

The standing step after launch: rerun it each quarter for the pathways you funded. It gives Keep investing, Hold steady or Rethink per pathway from the pay step-up, destination difficulty and demand against the whole market. Paste last quarter's table; for any pathway with a retention flag, run [Keep the people we reskill](../prompts/08-skills-and-roles/reskilled-retention.md) before the cohort graduates.

Open the full prompt: [Quarterly check on our reskilling pathways](../prompts/08-skills-and-roles/pathway-check.md)

Quick version:

```text
Check my reskilling pathways [Pathways] in [Location]: pay step-up, destination hiring difficulty, postings momentum of each role against the whole market, and a Keep investing / Hold steady / Rethink verdict per pathway, plus a retention flag.
```

## What you finish with

A ranked list of exposed roles, the destination and feeder roles for the first programme, a skills and behaviours bridge in waves, a cost-per-seat case finance can test, a leadership memo backing redeployment and a quarterly check to keep the programme on track.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
