[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Annual academy refresh

> **Goal:** Refresh the learning academy each year: benchmark against peers, retire stale modules, decide what to teach, which certifications to fund, what to build or buy and how to staff delivery.

**For:** L&D & Skills, HR Business Partner · **Time:** About 40–50 min · **Steps:** 8

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. How peers invest in learning

Shows what up to three peers invest in for learning: priorities, platforms and partners, grouped into shared themes. Carry forward the themes most peers share that your academy lacks.

Open the full prompt: [How peers invest in learning](../prompts/13-company-workforce/learning-investments.md)

Quick version:

```text
For [Peers], show dated learning and reskilling priorities, learning platforms Draup detects (by usage) and learning partners with active engagements, grouped into shared themes; focus on [Focus] and compare with [Our company] if given.
```

## Step 2. How our people rate learning vs peers

Sets your employees' learning and career-growth scores beside the same peers, with the gap between learning and progression. Carry forward the story label: it frames the case in the budget paper.

Open the full prompt: [How our people rate learning vs peers](../prompts/10-employer-brand/learning-scores.md)

Quick version:

```text
Compare how employees rate learning, career advancement, managers and innovation at [Our company] versus [Peers] in Draup, with review counts, share of talk, the learning-to-career gap and a story label; add a [Country or city] view if given.
```

## Step 3. Is our curriculum still current?

Checks each module against two years of postings for the roles it serves: which skills are fading, which stay current and which rising skills no module covers. Carry forward modules to retire and gaps to fill.

Open the full prompt: [Is our curriculum still current?](../prompts/08-skills-and-roles/curriculum-audit.md)

Quick version:

```text
For [Audience roles] in [Location], map the skills in each of my [Modules and the skills each teaches] to job postings, last 12 months vs the previous 12, and tell me which modules to refresh, which are current and which rising skills no module teaches.
```

## Step 4. Learning priorities for a job family

Gives a teach-now, teach-next and stop list for up to 3 roles in the job family. Paste your team's skill counts if you have them. Carry forward the teach-now skills.

Open the full prompt: [Learning priorities for a job family](../prompts/08-skills-and-roles/learning-priorities.md)

Quick version:

```text
For [Roles in the job family] in [Location], compare skills in job postings, last 12 months vs the previous 12, add each role's automation label and top certifications, and give me a ranked teach-now, teach-next and stop list.
```

## Step 5. Industry-specific skills for a role

For the main audience role, shows which skills your industry asks for far more than the wider market. Run it on the teach-now skills from step 4: market-wide skills can use off-the-shelf courses; industry-specific skills need modules you write in-house.

Open the full prompt: [Industry-specific skills for a role](../prompts/08-skills-and-roles/industry-flavour.md)

Quick version:

```text
For [Role] in [Location], compare the skills employers in [Our industry] ask for with the whole market: which skills are industry-specific, which are shared core and which my industry asks for less.
```

## Step 6. Which certifications to fund

Ranks certifications by how often postings ask for them and how rare they are in the current pool. Carry forward the top three for the budget line.

Open the full prompt: [Which certifications to fund](../prompts/08-skills-and-roles/certifications-to-fund.md)

Quick version:

```text
For [Team roles] in [Location], rank certifications by demand in job postings (last 12 months) against how common they are in current professionals' profiles; flag in-demand, rarely held ones as the best to fund.
```

## Step 7. Build or buy each skill

For up to 4 teach-now skills, decides whether to train your own people (build), hire people who already have the skill (buy) or use contractors (borrow), from how much of the pool already has them and whether demand is rising. Carry forward the skills marked build: they are what the academy must teach.

Open the full prompt: [Build or buy each skill](../prompts/08-skills-and-roles/build-or-buy.md)

Quick version:

```text
For [Role] in [Location], check each of [Skills]: share of the talent pool listing it, share of job postings asking for it, and its momentum (last 12 months vs previous 12). Give a build, buy or borrow verdict per skill.
```

## Step 8. Staff our academy's trainers and designers

Gives a hire, borrow or partner call for each academy seat (subject trainers, learning designers) from trainer pools and the pay gap to practitioners. Close with [Turn any answer into a slide](../prompts/17-executive-briefings/answer-to-slide.md) for the budget paper.

Open the full prompt: [Staff our academy's trainers and designers](../prompts/08-skills-and-roles/academy-faculty.md)

Quick version:

```text
For an academy in [Location] teaching [Subject skills] to future [Practitioner role]s: size the trainer and designer pools, the share with the subject skills, pay against practitioners, who employs subject trainers, and hire, borrow or partner per seat.
```

## What you finish with

A peer benchmark, modules to retire and gaps to fill, a teach-now list split into off-the-shelf and in-house modules, the skills to train rather than hire, three certifications to fund and a staffing plan for the academy's trainers and designers.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
