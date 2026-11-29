[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Find and fix attrition hotspots

> **Goal:** Find the teams and career stages under the most external pull, understand why people leave, and decide on fixes for pay, brand or individual stay conversations.

**For:** HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership, Total Rewards & Compensation · **Time:** About 20–30 min · **Steps:** 5

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Rank our teams by attrition pressure

Ranks 3–5 of your teams by external pull: exits and attrition rate against your baseline, the company taking most of their leavers and whether the market for their main role is heating up. Carry forward the High-pressure team and its main destination.

Open the full prompt: [Rank our teams by attrition pressure](../prompts/05-talent-competitors/team-attrition-pressure.md)

Quick version:

```text
Rank [Teams] at [Our company] (optional [Location]) by attrition pressure from Draup: each team's exits and rate vs our baseline, its biggest destination, demand trend for its main role, and a High / Elevated / Normal call.
```

## Step 2. Which career stage we lose to rivals

Splits your exits to your top destinations by experience band. Carry forward the band where rivals take the biggest share: it tells you whether this is a graduate, mid-career or senior problem.

Open the full prompt: [Which career stage we lose to rivals](../prompts/05-talent-competitors/career-stage-losses.md)

Quick version:

```text
Split [Our company]'s exits to our top 5 talent destinations (or [Rivals]) by experience band from Draup talent flow, latest tracked 12 months: exits and net per band, each rival's pressure band, and the stage we lose most.
```

## Step 3. Does brand explain losing people to rivals?

Tests whether employer brand plausibly explains the losses to the destination from step 1, and which themes it outscores you on. Carry forward the themes and the retention fix they point to.

Open the full prompt: [Does brand explain losing people to rivals?](../prompts/10-employer-brand/attrition-rival.md)

Quick version:

```text
Who do we lose most people to, and does employer brand explain it? Show [Our company]'s top destinations ([Job family], [Country]), then compare our Draup brand themes with [Rival] and the top destination.
```

## Step 4. Check staff pay against market

For the hot team, compares each person's base pay (by anonymised code) with the experience-band median and ranks retention fixes by hiring difficulty, with the cost to fix. Focus on the band from step 2.

Open the full prompt: [Check staff pay against market](../prompts/03-pay-benchmarks/staff-market-check.md)

Quick version:

```text
For [Employees] (code, role, city, years, base pay), compare each with Draup's experience-band median for that role and market, flag below 90% or above 110%, add hiring difficulty and rank retention fixes with the cost to fix. Base pay only.
```

## Step 5. Keep an employee leaving for a rival

Keep it for individual resignations to a named employer as they come in: a Counter, Retain without a counter or Let go call with talking points. Use the findings from steps 3 and 4 so each call is consistent with the team-level fix.

Open the full prompt: [Keep an employee leaving for a rival](../prompts/05-talent-competitors/keep-a-leaver.md)

Quick version:

```text
[Employee code], a [Role] in [City] with [Years of experience] years on [Current base], is leaving for [Destination employer]. From Draup pay, job moves and brand scores, should we counter, retain without a counter or let go? Give three talking points.
```

## What you finish with

A ranked list of attrition hotspots, the career stage and rivals behind them, a brand verdict, a costed pay fix for the hottest team and a consistent way to handle individual resignations.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
