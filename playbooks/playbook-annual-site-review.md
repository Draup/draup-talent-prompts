[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Annual review of our sites

> **Goal:** Decide where next year's headcount goes across the sites you already run, find sites under supply or attrition pressure and set up a standing quarterly report.

**For:** Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner · **Time:** About 30–40 min · **Steps:** 7

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. How concentrated is our workforce?

Starts with your own footprint: each metro's and country's share of your people (Draup-tracked), hires and exits at the main metros and a concentration verdict. Carry forward the share at each site: weigh the later Grow, Hold or Reshape calls against how much of the workforce each site holds.

Open the full prompt: [How concentrated is our workforce?](../prompts/04-location-strategy/workforce-concentration.md)

Quick version:

```text
For [Our company], show what share of our Draup-tracked people sit in each of our top 4 metros and top 2 countries, hires and exits there, the local bench for [Critical role], and a concentration verdict.
```

## Step 2. Grow or shrink each of our sites

Gives a Grow, Hold, Reshape or Exit-watch call for up to 4 sites from local pool growth, difficulty, pay against the national median, your own net hiring and other employers' postings. Carry forward any Reshape or Exit-watch site.

Open the full prompt: [Grow or shrink each of our sites](../prompts/04-location-strategy/grow-or-shrink.md)

Quick version:

```text
Grow, Hold, Reshape or Exit-watch for each of [Our company]'s sites [Sites to review] using [Benchmark role]: pool growth, hiring difficulty, pay vs national median, our net hiring in the metro and competing postings trend; ranked.
```

## Step 3. Supply risk at our existing sites

Reads supply risk for 3–4 critical roles at each site: pool size, projected growth against the national trend and your share of each pool. Carry forward the site and role to act on first.

Open the full prompt: [Supply risk at our existing sites](../prompts/01-talent-supply/site-risk.md)

Quick version:

```text
For [Critical roles] at our sites [Sites], rate supply risk Red/Amber/Green: pool size, projected yearly growth versus national, our [Our headcount] as a share of each pool, and pools Draup can't size. Name the site to act on first.
```

## Step 4. Where we lose people, site by site

Ranks your sites by attrition rate against the company rate and names who takes the most leavers at the two hottest. Carry forward any site that is both a supply risk and an attrition hot spot.

Open the full prompt: [Where we lose people, site by site](../prompts/05-talent-competitors/site-by-site-losses.md)

Quick version:

```text
Rank our sites at [Our company] (optional [Sites], [Job families]) by attrition rate against our company rate from Draup talent flow, with the top destinations at the two hottest sites and a Hot spot / Watch / Normal call.
```

## Step 5. Is our current site getting harder?

Goes deep on the one site flagged in the earlier steps: pool growth, difficulty, local pay, other employers' postings, your share of the pool, top local hirers and recent layoffs or openings nearby. Use it to agree the action for that site.

Open the full prompt: [Is our current site getting harder?](../prompts/04-location-strategy/site-health.md)

Quick version:

```text
Health check on our [Site city] site for [Roles at the site]: pool growth, hiring difficulty, pay vs national median, other employers' postings trend, top local hirers, our share of the pool, layoffs and openings nearby; red/amber/green.
```

## Step 6. Can our centre take on higher-value work?

Run it for any centre still marked Grow after the supply, attrition and health checks; skip it for the rest. It tests up to 4 higher-value roles you could add there (local pool share, difficulty, pay step-up, peers already hiring that work) and gives a two-year sequence. Carry forward the roles marked Add here into next year's site plan.

Open the full prompt: [Can our centre take on higher-value work?](../prompts/04-location-strategy/centre-next-capability.md)

Quick version:

```text
Our [City] centre wants to add [New capabilities] (up to 4): share of local pool, hiring difficulty, pay step-up over [Current anchor role], industry peers already hiring it here, and a call and two-year sequence per role.
```

## Step 7. Quarterly centre report for leadership

Sets up the fixed one-page quarterly report for each site you are growing or watching, so the steering committee sees the same measures every quarter. Save the first page and paste it into next quarter's run.

Open the full prompt: [Quarterly centre report for leadership](../prompts/17-executive-briefings/centre-quarterly-report.md)

Quick version:

```text
Quarterly page for our [Centre city] centre: our tracked hires, exits and postings vs a year ago, market demand for [Centre roles], hiring difficulty, pay, nearby centre openings (90 days) and a Green/Amber/Red call.
```

## What you finish with

A Grow, Hold, Reshape or Exit-watch call per site, the site and role to act on first, a deep diagnosis of the most pressured site and a standing quarterly report.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
