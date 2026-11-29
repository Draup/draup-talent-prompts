[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Annual pay review for a job family

> **Goal:** Refresh a job family's pay ranges against the market and take a costed, prioritised recommendation to the remuneration committee.

**For:** Total Rewards & Compensation, HR Business Partner, CHRO & HR Leadership · **Time:** About 35–45 min · **Steps:** 8

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Build our annual market data file

Builds this cycle's market cut once: median, 10th–90th percentiles, salaries, confidence and a usable, thin, indicative or placeholder flag per job code, as a table and a paste-ready block. Every later step should use these figures, and saving the block gives next year's [Market pay movement since our last review](../prompts/03-pay-benchmarks/market-movement.md) a like-for-like baseline. If you also buy a salary survey, run [Check Draup against our salary survey](../prompts/03-pay-benchmarks/survey-check.md) before this step so you know where the two sources disagree.

Open the full prompt: [Build our annual market data file](../prompts/03-pay-benchmarks/market-data-file.md)

Quick version:

```text
Build a market data file labelled [Cycle label] for [Roles] (with job codes) in [Country] and [Cities]: Draup median, 10th–90th, salaries, confidence, refresh date and a usability flag per row, plus a comma-separated block to paste and save. Base pay only.
```

## Step 2. Market pay movement since our last review

Skip it in your first cycle on Draup unless you can paste last year's survey medians. Shows how far Draup's current market medians sit from the figures you used last cycle, per role and place, and warns where the comparison isn't like for like. Carry forward the roles and places that moved beyond your threshold: they are where ranges most likely need to change.

Open the full prompt: [Market pay movement since our last review](../prompts/03-pay-benchmarks/market-movement.md)

Quick version:

```text
Compare my last-cycle market medians [Baseline] with Draup's current medians: movement % per role and place, a verdict, the midpoint that keeps each range's position, and where the comparison isn't like for like. Base pay only.
```

## Step 3. Audit our pay ranges against market

Tests today's ranges: each midpoint as a percentage of the market median, lag, match or lead flags, edges outside the market's 10th–90th percentile and the cost to bring lagging midpoints to market. Carry forward the lagging ranges and their cost.

Open the full prompt: [Audit our pay ranges against market](../prompts/03-pay-benchmarks/range-audit.md)

Quick version:

```text
Audit [Ranges] (code, role, place, minimum–maximum, headcount) against Draup: each midpoint as % of the market median or the [Levels] median, lag/match/lead, edges outside the 10th–90th, and the cost to fix lagging ranges. Base pay only.
```

## Step 4. Set pay positioning by hiring difficulty

Recommends lead, match or lag per role from Draup's hiring difficulty, and which premium to drop first if budget is tight. This turns "pay everyone at market" into a policy. Carry forward the position per role for the next step's market-position input.

Open the full prompt: [Set pay positioning by hiring difficulty](../prompts/03-pay-benchmarks/positioning-by-difficulty.md)

Quick version:

```text
For [Roles] in [Place], recommend lead, match or lag pay per role from Draup's hiring difficulty and pay spread, with the target pay point, uplift vs median and the first premium to drop. Base pay only.
```

## Step 5. Draft pay ranges for a job family

Drafts new minimum, midpoint and maximum by experience level from Draup's experience-level medians. Set the market position per role from step 4 and your house range spread. Carry forward the new midpoints. To check the new midpoints still fall in the right grade order, follow with [Slot roles into our grade structure](../prompts/03-pay-benchmarks/grade-slotting.md).

Open the full prompt: [Draft pay ranges for a job family](../prompts/03-pay-benchmarks/range-grid.md)

Quick version:

```text
Draft salary ranges for [Roles] in [Places]: minimum, midpoint and maximum per [Levels] from Draup's experience-level medians at a [Range spread] spread, with floored or flat levels flagged and policy steps labelled. Base pay only.
```

## Step 6. Structure increase by country

Run it when the family spans several countries; skip it for one country. It gives one indicative structure increase per country from inflation and where the new midpoints sit against market, with the method shown so reward can adjust it.

Open the full prompt: [Structure increase by country](../prompts/03-pay-benchmarks/structure-increase.md)

Quick version:

```text
For [Countries], suggest an indicative structure increase per country from Draup's latest inflation figure and my [Roles and midpoints] against Draup's medians, with the method shown. Country figures only. Base pay only.
```

## Step 7. Pay brief for the remuneration committee

Condenses the work into a committee-ready brief for up to 5 critical roles: where pay sits against market, which hard-to-hire roles lag, the annual cost to close the gaps and the decision to ask for. Use your lagging-range costs from step 3 and the positioning from step 4. Base pay only: not bonus, equity or total compensation.

Open the full prompt: [Pay brief for the remuneration committee](../prompts/17-executive-briefings/remco-pay-brief.md)

Quick version:

```text
Remuneration-committee brief: our base pay for [Critical roles] in [Locations] against Draup's median and 10th–90th percentile, Lag/Match/Lead, hiring difficulty, annual cost to fix hard-to-hire laggards, and the decision to request.
```

## Step 8. Explain new pay ranges to managers

Closes the cycle once the committee approves: a manager-ready sheet per role showing how each midpoint moved, where the new range sits against market, how hard the role is to hire and a talking point, with short answers to the questions managers ask. Use the approved ranges, not the drafts.

Open the full prompt: [Explain new pay ranges to managers](../prompts/03-pay-benchmarks/manager-range-brief.md)

Quick version:

```text
For [Country], explain new pay ranges for [Range changes] to [Audience]: midpoint change, position against Draup's market median, hiring difficulty, change against inflation, talking points and a manager Q&A. Base pay only.
```

## What you finish with

A saved market data file for this cycle, refreshed draft ranges for the job family, a per-country structure increase where needed, the cost of closing lagging midpoints, a committee brief with a clear decision to approve and a manager briefing sheet for the approved ranges.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
