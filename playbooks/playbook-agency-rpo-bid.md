[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Scope and price an RPO bid

> **Goal:** When an RPO or project-recruiting request lands, size the work from market evidence, lead with the prospect's hardest roles and price the bid.

**For:** Staffing & RPO Firms, Talent Acquisition Leader · **Time:** About 30–40 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Set up your staffing or RPO desk](../prompts/00-start-here/agency-desk.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Client hiring brief for a staffing pitch

Builds the account brief with the pitch type set to full or project RPO: hiring volume in the roles you'd cover, metros, recruiting vendors already there, seasonal peaks, talent-acquisition leader changes and a fit rating. Carry forward the in-scope functions and metros.

Open the full prompt: [Client hiring brief for a staffing pitch](../prompts/13-company-workforce/client-brief.md)

Quick version:

```text
[Pitch type] brief on [Target client] for [What we place]: matching roles and momentum, top metros, recruiting vendors and fragmentation, contingent workforce, dated why-now, fit rating; for RPO add peak months, talent-acquisition leader changes and the pitch angle.
```

## Step 2. Scope an RPO bid for a prospect

Turns the prospect's postings by function, monthly peaks and hiring difficulty into estimated hires and average and peak recruiter headcount, with an annual value if you give a price. Agree the hires-per-posting assumption with the prospect: it drives every number. Carry forward the peak recruiter count and the hardest function.

Open the full prompt: [Scope an RPO bid for a prospect](../prompts/16-contingent-and-vendors/rpo-scope.md)

Quick version:

```text
Scope an RPO bid for [Prospect], [Scope]: postings by function, monthly peak, top metros and difficulty, turned into estimated hires and recruiters (average and peak) at [Hires per posting], priced at [Pricing model].
```

## Step 3. A client's hardest roles to fill

Ranks what the prospect posted most by Draup's 0–10 hiring-difficulty score and shows who else competes for the hardest roles. Carry forward the two hardest roles: lead the proposal with how you will fill them.

Open the full prompt: [A client's hardest roles to fill](../prompts/02-hiring-difficulty/client-hard-roles.md)

Quick version:

```text
For [Company] in [Market you serve]: its top posting titles in the last 12 months, merged and mapped to Draup roles, ranked by 0–10 hiring-difficulty score with pool size, plus who else hires the 2 hardest roles. Give pitch angles.
```

## Step 4. Contract rate card for a bid

Run it when the bid includes contract or project roles; skip it for permanent-only scope. It turns market base pay into floor, target and ceiling bill rates at your multipliers, and flags roles whose pay data is too thin to price. Base pay only: not bonus, equity or total compensation.

Open the full prompt: [Contract rate card for a bid](../prompts/16-contingent-and-vendors/rate-card.md)

Quick version:

```text
Contract rate card for up to 10 [Roles] in [Place]: Draup's market base pay per [Rate unit and hours], floor, target and ceiling bill rates at [Multipliers], rates by [Levels] if given, thin-data roles flagged. Base pay only.
```

## Step 5. Quote a placement fee from market pay

Run it for permanent roles priced per hire. It gives a low-to-high fee per role from market base pay and your fee rate, and checks the prospect's salary budget against market. Carry forward any role where the budget sits below market: raise it in the proposal, not after the award.

Open the full prompt: [Quote a placement fee from market pay](../prompts/03-pay-benchmarks/placement-fee.md)

Quick version:

```text
Placement-fee estimates for up to 5 [Roles] (with years where known) in [Place] at [Fee rate] of base: Draup's market base, expected and low-to-high fee, confidence per role, and a check of [Client's base budget]. Base pay only.
```

## Step 6. Turn any answer into a slide

Turns the scope, the hard-role plan and the pricing into one proposal slide with re-checked numbers and speaker notes. Check your Draup licence before publishing Draup data in a client proposal.

Open the full prompt: [Turn any answer into a slide](../prompts/17-executive-briefings/answer-to-slide.md)

Quick version:

```text
Turn [Source answer] into one slide for [Audience]: action title with the key number, 5 bullets, one table (max 5 rows), source line, 100-word speaker notes; re-check up to 5 key numbers in Draup first.
```

## What you finish with

An evidence-based RPO scope with estimated hires and recruiter headcount, a lead story built on the prospect's two hardest roles, a rate card or fee schedule and a proposal slide.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
