[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Build a three-year workforce plan

> **Goal:** Build a multi-year strategic workforce plan grounded in market evidence: locked names, external assumptions, which roles grow or change, the target shape, the hires needed and how to close each gap.

**For:** Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner · **Time:** About 45–60 min · **Steps:** 8

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Match your watch-list to Draup's names

Locks Draup's exact names for your roles, places, companies and job families once, so every later step and every quarterly refresh uses the same set. Carry forward the paste-ready block.

Open the full prompt: [Match your watch-list to Draup's names](../prompts/00-start-here/watch-list.md)

Quick version:

```text
Match these to Draup's exact names: roles or job titles [Roles or internal job titles], skills [Skills], places [Places], companies [Companies]. Set levels aside, list what needs my decision with options, then give one paste-ready MY DRAUP NAMES block.
```

## Step 2. Market assumptions for our workforce model

Produces the external assumptions for up to 4 role-location lines: pool and projected supply growth (a yearly average over the next 3 years, not history), posting trend, pay and exit rates against a peer. Load them into your workforce model and carry forward the lines with weak data.

Open the full prompt: [Market assumptions for our workforce model](../prompts/09-workforce-planning/model-assumptions.md)

Quick version:

```text
For [Role-location lines], give model-ready assumptions: talent pool and projected growth, postings this 12 months vs last, median base pay with range, and exit rates at [Our company website] (for [Function for exit rates] and company-wide) and [Peer website].
```

## Step 3. Grow, hold or reshape our roles

Calls each current role Grow, Hold, Watch or Reshape from postings, supply, the digitisation label and pay. Carry forward the Reshape roles: they shrink or change in the plan.

Open the full prompt: [Grow, hold or reshape our roles](../prompts/09-workforce-planning/grow-hold-reshape.md)

Quick version:

```text
For [Current roles] in [Location], compare 24 months of job postings, projected supply growth, Draup's automation label and base pay, call each role Grow, Hold, Watch or Reshape, and say how to handle next year's backfills.
```

## Step 4. Experience mix of a role at peers

Shows how peers split a key role by experience and tenure against the market. Use it to set your target pyramid; to set the early-careers share, add [Career stages peers hire into a function](../prompts/09-workforce-planning/peer-hiring-stage.md).

Open the full prompt: [Experience mix of a role at peers](../prompts/09-workforce-planning/peer-experience-mix.md)

Quick version:

```text
For [Role] at [Peers] versus the [Market baseline] market: share of people with 0–5, 6–14 and 15+ years' experience, median experience and time at current employer, and a shape verdict per company.
```

## Step 5. Turn a headcount target into hires

Turns today's and target headcount per role into the hires you need each year, including backfill for attrition, with a first Green, Amber or Red check. Carry forward the plan lines.

Open the full prompt: [Turn a headcount target into hires](../prompts/09-workforce-planning/headcount-to-hires.md)

Quick version:

```text
Turn my [Headcount plan] (role | location | today | target | attrition %) over [Timeframe] into hires (growth plus backfill), check each line against pool and difficulty, cost it at median base pay, and give paste-ready plan lines.
```

## Step 6. Three-year talent gap for critical roles

Sets each line's planned hires against today's pool and the new talent Draup projects it will add each year, with a gap rating and one lever per stretched line. Carry forward the Red lines. To set the location mix, run [Peer location mix for one function](../prompts/09-workforce-planning/peer-location-mix.md) and then [Which cities can absorb our hiring?](../prompts/09-workforce-planning/cities-absorb.md).

Open the full prompt: [Three-year talent gap for critical roles](../prompts/09-workforce-planning/three-year-gap.md)

Quick version:

```text
For my plan [Plan lines] (role | location | hires per year) over [Plan years]: each line's 3-year share of the talent pool, share of projected new supply per year and hiring difficulty; rate Red/Amber/Green with one lever each.
```

## Step 7. Build, buy or borrow a capability

For each Red line, recommends a build, buy or borrow mix with adjacent roles to reskill and vendors you already use. Carry forward the revised hires per line.

Open the full prompt: [Build, buy or borrow a capability](../prompts/09-workforce-planning/build-buy-borrow.md)

Quick version:

```text
Build, buy or borrow [Headcount needed] [Capability (role)] in [Location]? Score buying (pool, growth, difficulty, pay), building (our bench or 2–3 adjacent roles: skill overlap, pay gap) and borrowing (our vendors for this work); recommend a mix.
```

## Step 8. Turn any answer into a slide

Turns the plan into a leadership slide: the gap by role, the levers and the asks, with numbers re-checked. Each quarter after, run [Which plan assumptions moved this quarter?](../prompts/09-workforce-planning/assumption-drift.md) and rerun only the lines it reopens.

Open the full prompt: [Turn any answer into a slide](../prompts/17-executive-briefings/answer-to-slide.md)

Quick version:

```text
Turn [Source answer] into one slide for [Audience]: action title with the key number, 5 bullets, one table (max 5 rows), source line, 100-word speaker notes; re-check up to 5 key numbers in Draup first.
```

## What you finish with

A locked name set, a market assumptions sheet, Grow/Hold/Reshape calls, a target pyramid, hires per year per role, rated multi-year gaps with build-buy-borrow levers and a leadership slide.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
