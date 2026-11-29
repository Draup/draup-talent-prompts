[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Set up in a new country

> **Goal:** Decide whether and how you can staff a country you don't operate in yet, before any city is chosen.

**For:** Location Strategy & GCC, CHRO & HR Leadership, Workforce Planner & People Analytics, Total Rewards & Compensation · **Time:** About 25–35 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Country risk screen

Screens the new country against a benchmark country where you already operate on governance, stability, labour flexibility, fragility and inflation, plus recent centre and layoff news. Carry forward any Amber or Red item: it goes in the brief's risk section.

Open the full prompt: [Country risk screen](../prompts/04-location-strategy/country-risk.md)

Quick version:

```text
Red/amber/green country risk for [Countries] against [Benchmark country]: rule of law, stability, corruption, labour freedom, civil liberties, fragility, inflation; plus centre openings and layoffs in [News window]; overall rating per country.
```

## Step 2. Where the talent sits in a country

For your largest role, shows which metros hold the talent, each one's share of the national pool and median base pay. Carry forward the 2–3 leading metros.

Open the full prompt: [Where the talent sits in a country](../prompts/01-talent-supply/country-hotspots.md)

Quick version:

```text
Where in [Country] do [Role] work? Rank the top 10 metros by Draup talent size with share of the national pool and median base pay, show how concentrated it is, and growth in the top 3.
```

## Step 3. Who I'd compete with in a city

In the leading metro, lists the biggest employers, the companies posting most for your roles and the overlap that marks your direct rivals. Carry forward those rivals.

Open the full prompt: [Who I'd compete with in a city](../prompts/04-location-strategy/local-competition.md)

Quick version:

```text
In [City], who will I compete with for [Roles]? Biggest local employers in [Industry], top posting companies in the last 12 months, the overlap as direct rivals, and whether their local sites are hiring hard.
```

## Step 4. Benefits norms across countries for a role

Compares the benefits employers name in postings for your role in the new country with your home country, banded norm, common or niche. Carry forward the local norms you don't offer yet: they belong in the cost model.

Open the full prompt: [Benefits norms across countries for a role](../prompts/03-pay-benchmarks/benefits-by-country.md)

Quick version:

```text
For [Role] in [Countries], which benefits do job postings (last 12 months) name most in each country, which are global versus local norms, and where do [Our benefits by country] fall short? Ranks, not raw counts.
```

## Step 5. Who could build our centre for us?

Run it if a partner-led or build-operate-transfer start is on the table; skip it otherwise. Run it for the leading metro from step 2. It lists IT-services and outsourcing firms that could build the centre for you, with their local workforce and fit.

Open the full prompt: [Who could build our centre for us?](../prompts/04-location-strategy/build-partners.md)

Quick version:

```text
Which IT- or engineering-services firms could build a centre for us in [City]? Cross their local workforce with their [Industry] outsourcing footprint and current [Main role] postings; rate fit and show the top 3's delivery cities, customer industries and workloads.
```

## Step 6. Talent brief for entering a new country

Pulls it together into a one-page verdict for up to 4 roles: pool, difficulty, pay, where people are, who you'd compete with, labour basics and recent news. Once leadership says go, run the "Choose a city for a new hub" playbook with the metros from step 2.

Open the full prompt: [Talent brief for entering a new country](../prompts/17-executive-briefings/country-entry-brief.md)

Quick version:

```text
Can we staff [Roles and headcount] in [Country] within [Timeline]? One page: pool, difficulty and base pay per role vs [Comparison location], top metros, competing employers, labour-market basics, 90 days of layoff and centre news, verdict.
```

## What you finish with

A one-page country-entry verdict with role-by-role staffing ratings, the leading metros, local rivals, benefits gaps, country risks and, if relevant, a partner shortlist.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
