[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Plan next year's hiring

> **Goal:** Turn headcount targets into a hiring plan that has been tested against the market, sourced build-buy-borrow where it won't fill, sized in scenarios and matched to recruiter capacity.

**For:** Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership · **Time:** About 20–30 min · **Steps:** 5

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Turn a headcount target into hires

Turns today's and target headcount into the hires you actually need (growth plus backfill for attrition), with a first Green, Amber or Red check and base-pay cost. Use your own attrition rates where you have them. Carry forward the plan lines it produces ready to paste.

Open the full prompt: [Turn a headcount target into hires](../prompts/09-workforce-planning/headcount-to-hires.md)

Quick version:

```text
Turn my [Headcount plan] (role | location | today | target | attrition %) over [Timeframe] into hires (growth plus backfill), check each line against pool and difficulty, cost it at median base pay, and give paste-ready plan lines.
```

## Step 2. Stress-test our hiring plan

Checks each line (up to 8) against its talent pool, hiring difficulty and whether your budgeted salary lands inside the market range, plus three fixes. Paste the lines from step 1 with your budgets. Carry forward the Red and Amber lines.

Open the full prompt: [Stress-test our hiring plan](../prompts/09-workforce-planning/plan-stress-test.md)

Quick version:

```text
Stress-test my hiring plan [Hiring plan] (role | location | hires | budgeted base) over [Timeframe]: per line, plan as % of the talent pool, hiring difficulty and budget vs Draup's base-pay range; rate Red/Amber/Green and give 3 fixes.
```

## Step 3. Build, buy or borrow a capability

Run it once for each Red line (one or two). It recommends a build, buy or borrow mix with adjacent roles to reskill and vendors you already use. Carry forward the revised number of external hires per line: work you build or borrow comes off the hiring plan.

Open the full prompt: [Build, buy or borrow a capability](../prompts/09-workforce-planning/build-buy-borrow.md)

Quick version:

```text
Build, buy or borrow [Headcount needed] [Capability (role)] in [Location]? Score buying (pool, growth, difficulty, pay), building (our bench or 2–3 adjacent roles: skill overlap, pay gap) and borrowing (our vendors for this work); recommend a mix.
```

## Step 4. Best, base and worst hiring cases

Use the revised external-hire numbers from step 3. For up to 3 contested lines in one location, shows Green, Amber or Red at three volumes and two timeframes and the tipping points. Use it to agree a base case with finance and a trigger for the worst case.

Open the full prompt: [Best, base and worst hiring cases](../prompts/09-workforce-planning/plan-scenarios.md)

Quick version:

```text
Test [Hiring lines] in [Location] at best, base and worst volumes over two timeframes: plan as % of pool, yearly supply growth and postings, plus difficulty; rate each case and show where each line turns Amber and Red.
```

## Step 5. Recruiter capacity for our hiring plan

Converts the agreed plan into recruiters needed per quarter, weighted by difficulty and competition, against your team today. Enter the base-case lines from step 4 by quarter. The gap tells you where to add sourcing or agency support.

Open the full prompt: [Recruiter capacity for our hiring plan](../prompts/09-workforce-planning/recruiter-capacity.md)

Quick version:

```text
How many recruiters does [Hiring plan] need each quarter? Weight each line by hiring difficulty, pool pressure and competing employers, compare with [Recruiters today], and say where to add sourcing or agency support.
```

## What you finish with

An approved-ready hiring plan: hires per line with backfill, Red lines re-routed to build or borrow, a base and worst case with tipping points, and the recruiter capacity it needs by quarter.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
