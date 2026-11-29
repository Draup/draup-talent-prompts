[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Quarterly business-unit talent review

> **Goal:** Give a business-unit leader a quarterly talent review: how the unit's workforce is moving, who it loses people to, which critical roles are at risk and what managers should do.

**For:** HR Business Partner, CHRO & HR Leadership · **Time:** About 30–40 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Quarterly talent review for my business unit

Builds the fixed-layout pack for one unit: the function's hires, exits and net, where leavers went, difficulty and pay for 3 critical roles and three asks. Paste last quarter's pack so the layout stays the same. Carry forward any section marked Red.

Open the full prompt: [Quarterly talent review for my business unit](../prompts/17-executive-briefings/bu-quarterly-review.md)

Quick version:

```text
Quarterly talent review for [Business unit] at [Our company]: hires, exits and net by quarter, where leavers went, difficulty and base pay for [Critical roles] in [Main country], who else is hiring, statuses and three asks.
```

## Step 2. Talent flow for one function

Shows who the unit's function leaves for and comes from, with its hiring and attrition rates against the company. Use the same job families every quarter (save them in [Tell your AI your hiring context](../prompts/00-start-here/about-me.md)). Carry forward the top destination.

Open the full prompt: [Talent flow for one function](../prompts/05-talent-competitors/function-flow.md)

Quick version:

```text
Draup talent flow for [Function] at [Company] ([Location] optional), latest tracked 12 months: function vs company-wide hiring and attrition rates, and the top 10 companies we trade this talent with (exits, hires, net).
```

## Step 3. Critical-role risk register

Scores up to 6 of the unit's critical roles on difficulty, pool depth, growth, pay and competing employers, with your bench and attrition if you paste them. Carry forward the Red roles.

Open the full prompt: [Critical-role risk register](../prompts/09-workforce-planning/critical-role-risk.md)

Quick version:

```text
Risk register for [Critical roles] in [Location]: hiring difficulty, pool size, projected supply growth, pay and rival posting employers (flag [Talent competitors]); add [Internal data]; score Red/Amber/Green with one mitigation per role.
```

## Step 4. Rank our teams by attrition pressure

Ranks 3–5 of the unit's teams by external pull against your baseline, with the company taking most leavers. Filter to the team's country first in a multinational. Carry forward the team rated High.

Open the full prompt: [Rank our teams by attrition pressure](../prompts/05-talent-competitors/team-attrition-pressure.md)

Quick version:

```text
Rank [Teams] at [Our company] (optional [Location]) by attrition pressure from Draup: each team's exits and rate vs our baseline, its biggest destination, demand trend for its main role, and a High / Elevated / Normal call.
```

## Step 5. Retention brief for a team's manager

Gives the manager of that team a one-page brief for stay conversations: market pull on the main role, who could recruit the team, where pay sits and five talking points. Send it to the manager before the review, not after.

Open the full prompt: [Retention brief for a team's manager](../prompts/05-talent-competitors/team-retention-brief.md)

Quick version:

```text
Retention brief for my [Team's main role] team in [Team's city] at [Our company]: hiring difficulty, postings trend, top local employers, market pay vs team median [Team's median base pay], where our people go, brand vs top rival, pressure call, five talking points.
```

## Step 6. Turn any answer into a slide

Turns the review into one slide for the unit's leadership team: the status, the Red roles, the team under most pressure and the three asks, with numbers re-checked.

Open the full prompt: [Turn any answer into a slide](../prompts/17-executive-briefings/answer-to-slide.md)

Quick version:

```text
Turn [Source answer] into one slide for [Audience]: action title with the key number, 5 bullets, one table (max 5 rows), source line, 100-word speaker notes; re-check up to 5 key numbers in Draup first.
```

## What you finish with

A consistent quarterly talent pack for the business unit, its top talent competitor, a rated critical-role list, a retention brief for the team under most pressure and one slide with three asks.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
