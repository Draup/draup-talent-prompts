[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Launch a campus hiring programme

> **Goal:** Set up a graduate programme from scratch: size the competition, pick target schools, split the intake, set a competitive offer and write the campus pitch.

**For:** DEI & Early Careers, Talent Acquisition Leader · **Time:** About 25–35 min · **Steps:** 7

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. When to open graduate applications

Sets launch dates before anything else: a month-by-month read, per country, of when employers post graduate, intern and entry-level jobs for your role. Carry forward the month each country's posting season starts and open applications before it. Posting months are a proxy: check them against college placement calendars where hiring runs through campuses.

Open the full prompt: [When to open graduate applications](../prompts/12-campus-and-early-careers/application-calendar.md)

Quick version:

```text
For [Graduate role] in [Countries], show by month over 24 months when graduate, intern and 0–1-year postings peak as a share of all postings, label each country's season and compare it with [Our current timing].
```

## Step 2. Who is hiring entry-level talent

Shows how much of the market for the role is open to 0–2 years' experience, whether that share is growing and which employers post the most entry-level jobs. Carry forward the three biggest entry-level hirers: they are who you pitch against in step 7.

Open the full prompt: [Who is hiring entry-level talent](../prompts/12-campus-and-early-careers/entry-level-demand.md)

Quick version:

```text
For [Role] in [Place]: what share of postings in the last 12 months ask for 0–2 years, is entry-level hiring growing or shrinking vs the year before, and who are the top 10 entry-level hirers?
```

## Step 3. Build a target-school list across cities

Builds one tiered list of anchor, core and opportunistic universities across 2–4 cities from graduate output, where working juniors studied and gender balance. For a single city use [Top universities for a field](../prompts/12-campus-and-early-careers/top-universities.md) instead. Carry forward the anchor schools and the cities they sit in.

Open the full prompt: [Build a target-school list across cities](../prompts/12-campus-and-early-careers/target-school-list.md)

Quick version:

```text
For [Role] across [Cities], tier universities into anchor, core and opportunistic using job-family graduates, where early-career [Job title for the feeder check] profiles studied, and each school's gender diversity index.
```

## Step 4. Split a graduate intake across cities

Run it when you hire in more than one city; skip it for one. It splits the fixed intake across the cities from graduate supply and entry-level competition, with each adjustment shown. Carry forward the number per city. If the intake has several tracks, follow it with [Balance the intake across graduate tracks](../prompts/11-diverse-talent/graduate-track-mix.md); to size the intake against peers first, use [Career stages peers hire into a function](../prompts/09-workforce-planning/peer-hiring-stage.md).

Open the full prompt: [Split a graduate intake across cities](../prompts/12-campus-and-early-careers/split-intake.md)

Quick version:

```text
Split [Total intake] graduate [Role]s across [Cities]: start from graduates in the major, cap any one city, adjust for entry-level competition, round to whole cohorts and flag any city where the number is a stretch.
```

## Step 5. Junior pay benchmark

Gives Draup's modelled base pay for 0–2 years next to the all-experience median and range, with a flag where no junior estimate exists. Carry forward the junior figure per city as the anchor for your offer.

Open the full prompt: [Junior pay benchmark](../prompts/12-campus-and-early-careers/junior-pay.md)

Quick version:

```text
Junior base pay (0–2 years) for [Roles] in [Places]: modelled junior median in local currency and USD, all-experience median and 10th–90th range, confidence, and where Draup has no junior estimate.
```

## Step 6. Check our graduate offer package

Tests the draft offer in your main city: base pay against the junior figure, the benefits juniors see most in postings and where rivals score weakest. Make the three changes it suggests that you can afford before offers go out. Name the three biggest entry-level hirers from step 2 as the rivals.

Open the full prompt: [Check our graduate offer package](../prompts/12-campus-and-early-careers/offer-check.md)

Quick version:

```text
Check our graduate offer for [Role] in [Place] ([Our offer]) against Draup's junior base pay, the top benefits in junior postings and [Rivals]' brand weak spots. Base pay only.
```

## Step 7. Graduate pitch against rival employers

Builds three campus pitch lines from where the biggest entry-level hirers score weakest on what graduates care about. Name the rivals from step 2. Follow with [Write a graduate job advert](../prompts/12-campus-and-early-careers/graduate-advert.md) to turn the pitch and offer into an advert.

Open the full prompt: [Graduate pitch against rival employers](../prompts/12-campus-and-early-careers/graduate-pitch.md)

Quick version:

```text
For [Role] in [City], take the top 3 entry-level hirers (or [Rivals]), compare their employer-brand scores on learning, career growth, pay and flexibility, and give three campus pitch lines that beat them.
```

## What you finish with

A tiered target-school list, an intake split by city, a junior offer benchmarked against market, and campus pitch lines aimed at the employers you compete with for graduates.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
