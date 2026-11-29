[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Workforce plan for a new product line

> **Goal:** Tell the business what team a new product line needs, where to put it, what it will cost and how to source each role, before budgets are set.

**For:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner · **Time:** About 25–35 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Skills matrix for a cross-functional team

For up to 4 roles in the planned team, shows the top skills employers ask for, what the roles share and what only one role carries. Use it to confirm the role mix with the business. Carry forward Draup's exact role names; for a role the business can't yet name, first run [Define a role from market data](../prompts/08-skills-and-roles/role-profile.md).

Open the full prompt: [Skills matrix for a cross-functional team](../prompts/08-skills-and-roles/team-matrix.md)

Quick version:

```text
Build a skills matrix for [Roles] in [Location] from job postings (last 12 months): each role's top skills by share, skills shared across roles, skills only one role carries, and a shared learning plan.
```

## Step 2. Size several roles across several places

Sizes every role in up to 5 candidate places in one grid, with ranges and projected yearly growth. Carry forward the 3 places with the deepest pools for your largest roles.

Open the full prompt: [Size several roles across several places](../prompts/01-talent-supply/role-city-grid.md)

Quick version:

```text
Build a Draup supply grid for [Roles] across [Places]: talent estimate per role and place with 95% range and projected yearly growth, deepest and thinnest place per role, and whether [Hiring plan] fits each pool.
```

## Step 3. Difficulty heatmap: roles by places

Scores up to 4 roles across up to 4 of those places on Draup's 0–10 hiring-difficulty scale. Carry forward the hardest role and the easiest place for it.

Open the full prompt: [Difficulty heatmap: roles by places](../prompts/02-hiring-difficulty/heatmap.md)

Quick version:

```text
Build a hiring-difficulty heatmap for [Roles] (up to 4) across [Places] (up to 4): Draup's 0–10 score and band per cell, easiest place per role, average per place and the drivers behind the 3 hardest cells.
```

## Step 4. Team cost across three locations

Costs the whole team in the 3 places (annual base payroll in local currency and USD) next to each role's share of the pool and difficulty, and recommends a location or split. Carry forward the chosen location.

Open the full prompt: [Team cost across three locations](../prompts/09-workforce-planning/team-cost-scenario.md)

Quick version:

```text
Cost [Team] in [Locations]: annual base payroll per location (local and [Summary currency]), each role's share of the local pool and hiring difficulty, and the recommended location or split. Base pay only.
```

## Step 5. Build, buy or borrow a capability

For the hardest role in the chosen location, recommends a build, buy or borrow mix with adjacent roles to reskill and vendors you already use. Carry forward the route for that role.

Open the full prompt: [Build, buy or borrow a capability](../prompts/09-workforce-planning/build-buy-borrow.md)

Quick version:

```text
Build, buy or borrow [Headcount needed] [Capability (role)] in [Location]? Score buying (pool, growth, difficulty, pay), building (our bench or 2–3 adjacent roles: skill overlap, pay gap) and borrowing (our vendors for this work); recommend a mix.
```

## Step 6. Workforce plan memo for a new capability

Writes the leadership memo: role mix, pool and competition per role, sourcing route, base-pay budget with a contested-role case, a quarter-by-quarter hiring plan and the headcount ask. Enter the location from step 4 and any internal bench you could reskill.

Open the full prompt: [Workforce plan memo for a new capability](../prompts/17-executive-briefings/new-capability-memo.md)

Quick version:

```text
Memo to stand up [Capability] in [Location] within [Timeline]: role mix, pool size and difficulty per role, build-buy-borrow route, annual base-pay budget (median and 90th-percentile case), quarterly hiring plan and the headcount ask.
```

## What you finish with

A leadership-ready workforce memo for the new product line: confirmed role mix, chosen location with its cost, sourcing route per role, quarterly hiring plan and budget ask.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
