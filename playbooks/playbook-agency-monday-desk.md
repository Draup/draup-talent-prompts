[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Run the Monday desk meeting

> **Goal:** For a staffing, RPO or search desk: agree which job orders to work this week, where to send available candidates and which new prospects to call.

**For:** Staffing & RPO Firms, Recruiter & Sourcer, Talent Acquisition Leader · **Time:** About 20–30 min · **Steps:** 5

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Set up your staffing or RPO desk](../prompts/00-start-here/agency-desk.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Which job orders to work first

Ranks your open job orders by expected fee or contract margin, weighted by hiring difficulty, pool size and whether the order is exclusive or shared. Carry forward the two orders to work first and the ones to renegotiate or park; take the renegotiation list to the account owners this week.

Open the full prompt: [Which job orders to work first](../prompts/02-hiring-difficulty/job-order-priority.md)

Quick version:

```text
Rank my job orders [Job orders] (code | role | place | openings | perm or contract | terms) by fee at [Perm fee rate] or margin at [Contract spread] over [Contract length], weighted by Draup's difficulty, pool and terms; flag what to renegotiate or park.
```

## Step 2. Which employers to market a candidate to

For up to 5 anonymised candidates on your bench or coming off assignment, lists the in-house employers posting that profile now in each candidate's city and which are ramping up. Leave out employers you must not approach. Carry forward the top two employers per candidate as this week's marketing calls.

Open the full prompt: [Which employers to market a candidate to](../prompts/07-recruiting-and-sourcing/market-candidate.md)

Quick version:

```text
For up to 5 anonymised candidate profiles (role, skills, city, years): in-house employers posting that role and skill pair in the city, last 6 months vs prior 6, momentum flags, hiring difficulty and a pitch line.
```

## Step 3. Trigger events that create staffing demand

Scores prospects in your market whose postings for the roles you place are rising, or who just announced funding, a new site or a deal, with an opening angle. Carry forward the top three that are not yet clients.

Open the full prompt: [Trigger events that create staffing demand](../prompts/15-talent-signals/agency-triggers.md)

Quick version:

```text
Draup prospect list for our staffing firm in [Market] for [Roles we place]: companies with rising postings (last 90 vs previous 90 days) or new funding, sites or deals; scored Hot/Warm/Watch with evidence, opening angle and rival suppliers.
```

## Step 4. Which prospect to pitch first

Scores the prospects from step 3 on postings, momentum, how open their recruiting-vendor bench is, in-house build signals and a dated why-now. Carry forward the one to call first and its why-now line for the opening email.

Open the full prompt: [Which prospect to pitch first](../prompts/13-company-workforce/prospect-rank.md)

Quick version:

```text
Rank [Prospects] for [What we place] in [Territory]: matching-title postings (12 months and last 3), recruiting-vendor fragmentation, in-house build signals in HR priorities, dated 90-day why-now. Score, mark ties, name who to pitch first.
```

## Step 5. Strike and contract talks to watch

Run it only for desks that place unionised roles, such as nursing; skip it otherwise. It lists strike votes, notices and new contracts at employers in your market. Treat any strike opening as a legal and reputational decision for existing clients only, and flag new contracts that limit agency staff as volume at risk.

Open the full prompt: [Strike and contract talks to watch](../prompts/15-talent-signals/labour-watch.md)

Quick version:

```text
In [Market (states, provinces or country)], list strike votes, notices, lockouts and new contracts for [Role] at [Industry] employers in the last [90] days: status, recent postings, an opening for each, and any contract that limits agency staff.
```

## What you finish with

This week's two priority job orders, a renegotiate-or-park list, two target employers per available candidate, and one prospect to call with a dated reason.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
