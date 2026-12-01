[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Stop losing people to one rival

> **Goal:** Confirm which rival takes your people, find where and at what career stage you lose, decide whether pay or brand is the gap, and arm recruiters and managers with an honest response.

**For:** Talent Acquisition Leader, HR Business Partner, Recruiter & Sourcer, CHRO & HR Leadership · **Time:** About 20–30 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Who we lose to and hire from

Checks the hunch against job moves: your top destinations and sources with your own subsidiaries removed, the net balance with each and a coverage check. Carry forward the rival with the worst net balance; ignore a one-way bulk flow, which is usually a transfer, divestiture or layoff wave rather than competition.

Open the full prompt: [Who we lose to and hire from](../prompts/05-talent-competitors/lose-to-hire-from.md)

Quick version:

```text
From Draup talent flow for [Company] (found by website; if a brand or subsidiary also matches, use the parent and tell me which you used), filtered to [Location] and [Job families]: top 10 companies we lose people to and top 10 we hire from, with hires, exits and net per company. Print the 12-month window; counts are job moves, not people. Put our own parent and subsidiaries on a separate "Internal moves" line. Add coverage (people Draup tracks ÷ reported headcount). If the filters leave under 100 exits, say the list is too thin to rank and offer to widen the filters or run our largest subsidiary. End with one retention action.
```

## Step 2. Head-to-head with one rival

Splits every move between you and that rival by experience band, metro and job family. Carry forward the band, metro and family where you lose most: they set the role and place for the next four steps.

Open the full prompt: [Head-to-head with one rival](../prompts/05-talent-competitors/head-to-head.md)

Quick version:

```text
Head-to-head talent flow between [Our company] and [Rival] in Draup, latest tracked 12 months: hires, exits and net in total, by experience band, by metro and by [Job families], with a win/lose/even verdict per slice.
```

## Step 3. Brand problem or pay problem?

Pick the main role in the job family where you lose most and use the metro from step 2. It calls whether the gap looks like pay (base pay by employer against the market) or brand (themes where the rival's employees rate it higher). Carry the verdict: it decides whether you need step 4.

Open the full prompt: [Brand problem or pay problem?](../prompts/10-employer-brand/pay-or-brand.md)

Quick version:

```text
For [Role] in [Metro area], is losing people to [Rival] a pay problem or a brand problem? Put Draup employer base pay and the market range next to the brand themes where [Rival] leads [Our company]; give one verdict.
```

## Step 4. Who pays most for this role

Run it when the verdict is pay or unclear; skip it when it is clearly brand. It ranks employers by median base pay for the role and place, with the salaries behind each figure. Carry forward the rival's gap against the market and your own range, and treat any figure on very few salaries as anecdotal.

Open the full prompt: [Who pays most for this role](../prompts/03-pay-benchmarks/by-employer.md)

Quick version:

```text
Employers paying most for [Role] in [Place] per Draup: median base pay and salaries behind each, anecdotal rows (under 3 salaries) flagged, staffing firms set aside, [Competitors] placed against the market median. Base pay only.
```

## Step 5. Recruiter pitch card against a rival

Turns the findings into a one-screen card: up to three honest reasons to choose you, topics to handle with care and answers to likely objections. Give it to recruiters approaching the rival's people; if pay was the gap, take step 4's figure to reward first.

Open the full prompt: [Recruiter pitch card against a rival](../prompts/10-employer-brand/pitch-card.md)

Quick version:

```text
Build a recruiter pitch card for [Role] candidates at [Rival]: our 3 strongest honest reasons from Draup brand scores, topics to handle with care, answers to likely objections, and moves between [Our company] and [Rival].
```

## Step 6. Retention brief for a team's manager

Gives the manager of the team you lose most from a one-page brief for stay conversations: market pull on the role, who could recruit the team, where pay sits and five talking points. Use the role and metro from step 2 and, if pay was the gap, step 4's figure.

Open the full prompt: [Retention brief for a team's manager](../prompts/05-talent-competitors/team-retention-brief.md)

Quick version:

```text
Retention brief for my [Team's main role] team in [Team's city] at [Our company]: hiring difficulty, postings trend, top local employers, market pay vs team median [Team's median base pay], where our people go, brand vs top rival, pressure call, five talking points.
```

## What you finish with

A confirmed main talent competitor, the band, metro and family where you lose to it, a pay-or-brand verdict with evidence, , a pitch card recruiters can use this week and a retention brief for the manager of the team you lose most from.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
