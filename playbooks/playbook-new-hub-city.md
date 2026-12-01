[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Choose a city for a new hub

> **Goal:** Go from a list of candidate cities to a signed-off location for a new hub or capability centre, with its staffing plan and annual base-pay cost.

**For:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, Total Rewards & Compensation · **Time:** About 40–50 min · **Steps:** 8

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Country risk screen

Run it first when the candidates sit in countries you don't operate in yet; skip it when they are all in your home country. It rates governance, stability, labour flexibility, fragility and inflation. Drop any Red country before you spend effort on its cities, and keep the Amber items for the risk section of the memo.

Open the full prompt: [Country risk screen](../prompts/04-location-strategy/country-risk.md)

Quick version:

```text
Red/amber/green country risk for [Countries] against [Benchmark country]: rule of law, stability, corruption, labour freedom, civil liberties, fragility, inflation; plus centre openings and layoffs in [News window]; overall rating per country.
```

## Step 2. Shortlist cities for a new hub

Scores up to 4 cities on talent supply, base pay, hiring difficulty and cost of living with weights you set. Agree the weights with the business before you run it. Carry forward the top two cities and the same weights.

Open the full prompt: [Shortlist cities for a new hub](../prompts/04-location-strategy/hub-shortlist.md)

Quick version:

```text
Rank [Candidate cities] for a hub hiring [Roles] (hires per role: [Headcount mix]; weights: [Weights]; if not given, use supply 35, pay 25, difficulty 25, cost of living 15). Look up talent pool and hiring difficulty one city at a time (several cities in one lookup come back added together, or as one city only). Per city and role show the talent pool with its 95% range and projected growth, median annual base pay in local currency and USD with confidence, and hiring difficulty (0–10, higher = harder); per city show cost of living, labelled city or country. Never rank on LOW-confidence pay or pay whose 10th and 90th percentiles are equal. Scores within 0.5 points are a tie. If a city has no talent pool, pay or difficulty figure for a role, write "Not in Draup", keep that city out of the ranking and say it is a data gap, not a talent shortage. Flag pools under 10 times the hires, show how you scored, and name the city to visit first.
```

## Step 3. Two cities head to head

Gives a factor-by-factor verdict on the two finalists. Use the same roles, headcount and weights as step 2. Carry forward the winner and the factor that decided it; if neither city can carry the whole team, run [Split one team across two cities](../prompts/04-location-strategy/team-split.md) before going on.

Open the full prompt: [Two cities head to head](../prompts/04-location-strategy/head-to-head.md)

Quick version:

```text
[City A] vs [City B] for [Roles]: talent pool and growth, median base pay, hiring difficulty, postings per month, people per posting and cost of living; winner per factor and overall, weighted [Weights].
```

## Step 4. Can this city staff our new centre?

Checks role by role whether the winning city can fill your plan on your timeline (Staffable, Stretch or Place elsewhere) and drafts a hiring-wave plan. Carry forward the bottleneck role and any role you move to a fallback city: the business case should use the adjusted role mix.

Open the full prompt: [Can this city staff our new centre?](../prompts/04-location-strategy/centre-staffing.md)

Quick version:

```text
Can [City] staff our centre of [Role mix] within [Ramp]? Per role: planned hires vs talent pool, competing postings per month, hiring difficulty and a Staffable, Stretch or Place elsewhere verdict; name the bottleneck role and suggest hiring waves.
```

## Step 5. One-city centre business case

Puts the annual base-pay bill (median and 10th–90th percentile bounds, local currency and USD), staffing verdicts, peers already in the city and country basics on one page for finance. Use the role mix as adjusted in step 4 and your own cost loading for benefits and employer taxes. To show which industry peers already run centres there, add [Industry peers with centres in a city](../prompts/04-location-strategy/industry-centres.md) and [What peers run from their centres](../prompts/04-location-strategy/peer-centre-scope.md).

Open the full prompt: [One-city centre business case](../prompts/04-location-strategy/centre-business-case.md)

Quick version:

```text
Build a one-page business case for a centre in [City] with [Role mix]: annual base-pay bill per role (median, 10th–90th bounds, USD), staffing verdict per role, the bottleneck, top [Industry] peers in the city and country risk basics.
```

## Step 6. Peer centre ramp and attrition benchmarks

Optional, for the board version. Shows how fast up to 3 peers actually grew in your chosen city, their local attrition and hiring rates, and whether your planned ramp and attrition assumption sit within peer precedent. Carry forward any assumption it flags as outside precedent and fix the business case before the memo.

Open the full prompt: [Peer centre ramp and attrition benchmarks](../prompts/04-location-strategy/peer-ramp-attrition.md)

Quick version:

```text
For [Peers] in [Cities], show how fast each centre grew over 24 months, its stage, local attrition over the latest 12 months, and whether [Our plan] is within peer precedent.
```

## Step 7. Check an adviser's city report

Run it only when an outside adviser or investment agency has supplied figures for the city; skip it otherwise. It checks each claim against Draup and marks it Consistent, Directional or Material gap. Carry forward the material gaps so the memo explains them before the board sees two sets of numbers.

Open the full prompt: [Check an adviser's city report](../prompts/04-location-strategy/adviser-report-check.md)

Quick version:

```text
Check [Adviser's claims] (up to 8) for [City] against Draup's talent pools, base pay, difficulty, postings and peer-centre counts: gap and verdict per claim, and questions to send back to the adviser.
```

## Step 8. Location decision memo

Packages the choice for sign-off: the recommendation, the finalists compared side by side, the risks and the decision you're asking for. Enter the two finalists plus the location where the work sits today as the comparison, so leadership sees the case against the status quo. Once the city is chosen, if the hub takes over work from existing sites, [Which roles to move offshore first](../prompts/04-location-strategy/transition-waves.md) sets the first-wave scope.

Open the full prompt: [Location decision memo](../prompts/17-executive-briefings/location-decision-memo.md)

Quick version:

```text
Decision memo: put [Team] in one of [Candidate cities] within [Timeline]. Compare talent pool, hiring difficulty, annual base-pay cost vs [Comparison location], local competition and country basics; recommend one, list risks and the decision to take.
```

## What you finish with

A one-page decision memo naming the recommended city, backed by a country risk screen, a role-by-role staffing plan with hiring waves and a base-pay business case finance can check.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
