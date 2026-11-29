[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Unblock stalled reqs this week

> **Goal:** Find out why several reqs are stuck, fix the process or the spec, widen the search and reset slate dates the hiring manager can trust.

**For:** Talent Acquisition Leader, Recruiter & Sourcer · **Time:** About 15–25 min · **Steps:** 5

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Triage my stalled reqs

Classes up to four stalled reqs as pay-blocked, spec-blocked, market-hard or likely process, ranked by how fast one change would unblock each. Carry forward the class and owner for each req, and the years of experience each req asks for: if you then run [Recommend an offer range for a req](../prompts/03-pay-benchmarks/offer-range.md) on a pay-blocked req, give it the same years so both use the same experience-band figure.

Open the full prompt: [Triage my stalled reqs](../prompts/02-hiring-difficulty/triage-stalled-reqs.md)

Quick version:

```text
Triage my stalled reqs: [Stalled reqs] (role, place, years asked, budget, days open; up to 4). Class each as pay-blocked, spec-blocked, market-hard or likely process, and rank by which one change unblocks fastest.
```

## Step 2. Market problem or our process?

Run it for any req classed likely process, with your funnel numbers. It names the one funnel stage to fix and the number behind it; fix that before touching the spec.

Open the full prompt: [Market problem or our process?](../prompts/02-hiring-difficulty/market-or-process.md)

Quick version:

```text
My [Role] req in [Place] has been open [Days open] days. Funnel: [Funnel]; days per stage [Days per stage]; budget [Budget]. Check Draup's market signals against my funnel and tell me: market, process or both, and which stage to fix.
```

## Step 3. Rescue a req that won't fill

For the req classed market-hard or spec-blocked, sizes every lever (skills, experience, pay, place, role), picks the two to pull first and gives a short script for the hiring manager. Carry forward the agreed changes.

Open the full prompt: [Rescue a req that won't fill](../prompts/02-hiring-difficulty/rescue-req.md)

Quick version:

```text
My [Role] req in [Place] has been open [Days open] days: [Experience asked]+ years, must-haves [Must-have skills], budget [Budget]. Size each lever (skills, experience, pay, place, role), pick the two to pull, and write a hiring-manager script.
```

## Step 4. Adjacent titles to widen the search

Widens the search for the rescued req: the titles employers post and people use, and peer roles sized in your city, each marked add, add with a screen or leave out. Carry forward the titles to add.

Open the full prompt: [Adjacent titles to widen the search](../prompts/07-recruiting-and-sourcing/adjacent-titles.md)

Quick version:

```text
Titles employers post and titles people use for [Role] in [City], the gap between them, and up to 4 peer roles sized locally; classify each as add, add with a screen, or leave out.
```

## Step 5. Outreach volume for one req

Resets the plan: how many people to contact each week to reach your slate by the new date, using the widened titles and your own reply rates. Share the new slate date with the hiring manager.

Open the full prompt: [Outreach volume for one req](../prompts/07-recruiting-and-sourcing/outreach-volume.md)

Quick version:

```text
For [Role] in [City], size the reachable pool for [Titles to search], set aside people under 1 year in their job, apply my reply and screen rates and give weekly contacts needed for [Slate size and date].
```

## What you finish with

Each stalled req classed with an owner, process fixes where the funnel is the problem, agreed spec changes where the market is, wider search titles and a realistic new slate date.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
