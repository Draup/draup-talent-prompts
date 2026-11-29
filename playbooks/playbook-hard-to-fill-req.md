[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Open a hard-to-fill req

> **Goal:** Turn a new, urgent or unusual requisition into an agreed spec, an offer range, a target-company list, a pitch and a search string before sourcing starts.

**For:** Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner · **Time:** About 25–35 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Intake meeting brief for a new req

Sets the baseline before you meet the manager: pool size and how much of it fits the experience ask, the hiring-difficulty band, pay against budget, who you'll compete with and three trade-offs to agree. Carry forward Draup's exact role and city names, the difficulty band and the asks it flags as tighter than the market.

Open the full prompt: [Intake meeting brief for a new req](../prompts/07-recruiting-and-sourcing/intake-brief.md)

Quick version:

```text
Intake brief for [Role] in [City], [Experience asked] years, budget [Budget], asks [Other asks]: pool and band share, difficulty, pay band, competitors, skills, asks vs market, three trade-offs and five questions. Optional forwardable version.
```

## Step 2. Why is this role hard to hire?

Run it when the intake brief shows High or Very High difficulty (5 or more on Draup's 0–10 scale); skip it for Low or Moderate. It explains each driver and gives a lever for each. Carry forward the one or two levers the manager agrees to (a wider experience band, a second city, one fewer must-have skill): they change the inputs for every later step.

Open the full prompt: [Why is this role hard to hire?](../prompts/02-hiring-difficulty/why-hard.md)

Quick version:

```text
Why is [Role] hard to hire in [Place]? Draup's 0–10 score with each driver and its evidence: pool and growth, posting trend vs last year, top competing employers, experience profile, pay vs national median. One lever per driver.
```

## Step 3. Recommend an offer range for a req

Turns the agreed spec into floor, target and stretch base pay. Enter the experience you agreed in step 2, not the original ask, and your pay policy. Carry forward the target figure: it is the pay line in your pitch and the number to check against what target employers pay.

Open the full prompt: [Recommend an offer range for a req](../prompts/03-pay-benchmarks/offer-range.md)

Quick version:

```text
Offer points for 1–5 reqs [Reqs] (role | place | years | ask, optional): floor, target and stretch base pay from Draup's benchmark, experience median and hiring difficulty, a flag per req, talking points for one req. Base pay only.
```

## Step 4. Target companies to source from

Lists the 15 employers where this talent works in your city, split into in-house employers and IT-services or consulting firms, with five to search first. Exclude your own sister companies and any clients you must not recruit from. Carry the top 2–3 names into the next step.

Open the full prompt: [Target companies to source from](../prompts/07-recruiting-and-sourcing/target-companies.md)

Quick version:

```text
Top 15 current employers of [Role] people in [City] from Draup profiles, split in-house vs IT services, flagged if also posting the role (last 12 months), plus 5 companies to source from first.
```

## Step 5. Candidate pitch versus target employers

Builds three pitch lines per target employer from the themes its employees rate weakest where you score better, and checks your range against the local band. Paste the targets from step 4 and the target pay from step 3 so the pitch and the offer agree.

Open the full prompt: [Candidate pitch versus target employers](../prompts/07-recruiting-and-sourcing/pitch-angles.md)

Quick version:

```text
Compare [My company] with [Target employers] on Draup employer-brand scores in [City]: each target's 3 weakest areas, where we're ahead, 3 pitch lines per target, and a pay check for [Role].
```

## Step 6. Build a Boolean search string

Turns real posting titles, profile titles and skills into narrow, balanced and broad strings with their measured reach. Start with the balanced string; if its reach is thin, rerun with the levers from step 2. Then use [Outreach volume for one req](../prompts/07-recruiting-and-sourcing/outreach-volume.md) to set a weekly contact target against your slate date.

Open the full prompt: [Build a Boolean search string](../prompts/07-recruiting-and-sourcing/boolean-string.md)

Quick version:

```text
Build Narrow, Balanced and Broad Boolean strings for [Role] in [City] from posting titles, profile titles, posting skills and peer roles, each with its measured reach in Draup profiles.
```

## What you finish with

An agreed spec with its trade-offs, an offer range with the approval flag, five target companies with a pitch line for each, and ready-to-paste search strings with their reach.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
