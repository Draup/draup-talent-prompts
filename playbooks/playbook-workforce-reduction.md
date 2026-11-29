[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Plan a workforce reduction responsibly

> **Goal:** Before roles are cut, make the case to redeploy people first, map the external market for those who leave, and give the board the evidence to set conditions.

**For:** CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics · **Time:** About 20–30 min · **Steps:** 4

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Destination roles for an exposed role

Finds up to 3 less exposed roles that people in the affected role could move into, ranked by shared skills, with bridge skills. Carry forward the destination roles: they are the redeployment options. If the cut is cost-driven rather than automation-driven, list your own destination roles in the prompt.

Open the full prompt: [Destination roles for an exposed role](../prompts/08-skills-and-roles/exposed-role-destinations.md)

Quick version:

```text
For [Exposed role] in [Location], find up to 3 destination roles with a less exposed automation label (from Draup's peer roles or my list), ranked by overlap with their top posted skills, plus bridge skills for the best two.
```

## Step 2. Redeployment memo for roles at risk

Makes the redeploy-first case to leadership with destination roles, their demand and the employers hiring them, and peer layoffs in your industry. Name the destinations from step 1. Carry forward how many people redeployment could realistically absorb.

Open the full prompt: [Redeployment memo for roles at risk](../prompts/17-executive-briefings/redeployment-memo.md)

Quick version:

```text
Redeploy-first memo for [Headcount affected] [Role at risk] in [Country]: automation label, 2–3 lateral destination roles with labels, 24-month demand trend and top employers, recent [Industry] layoffs, a rating per destination and the recommendation.
```

## Step 3. Where can our affected staff find work?

For people who can't be redeployed, maps current openings for each role, whether demand is rising, in-house employers hiring, adjacent roles and the local pay range, with a Tight, Workable or Absorbable outlook. Share it with your outplacement provider.

Open the full prompt: [Where can our affected staff find work?](../prompts/09-workforce-planning/outplacement-map.md)

Quick version:

```text
For [Affected roles and people] in [Cities]: openings in the last 6 months and the 12-month trend, in-house employers hiring now, adjacent roles worth pointing people to, local base pay, and a Tight/Workable/Absorbable outlook per role and city.
```

## Step 4. Workforce reduction brief for the board

Gives the board the external picture: how easily the market can absorb each role, how peers handled recent reductions as reported, employer-brand exposure and the conditions to set. Use the reduced numbers after redeployment from step 2.

Open the full prompt: [Workforce reduction brief for the board](../prompts/17-executive-briefings/reduction-board-brief.md)

Quick version:

```text
Board brief on reducing [Affected roles and places] at [Our company]: local postings and share per role, who else hires them, base pay, peer reductions in [Industry and country] as reported, our brand exposure, and an overall local-impact call.
```

## What you finish with

A redeploy-first memo, an outplacement map per role and city, and a board brief with absorption evidence, peer precedent and recommended conditions.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
