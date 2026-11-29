[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Quarterly board talent update

> **Goal:** Produce the quarterly board talent pack: a peer scorecard, critical-role and enterprise talent risks, and answers ready for directors' questions.

**For:** CHRO & HR Leadership, Workforce Planner & People Analytics, HR Business Partner · **Time:** About 30–45 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Board workforce scorecard against peers

Builds the standing people-KPI page against 2–3 peers: hiring rate, exit rate, workforce growth, postings and employer-brand score. Paste last quarter's table so the layout and peers stay the same. Carry forward its three "so what" lines.

Open the full prompt: [Board workforce scorecard against peers](../prompts/17-executive-briefings/peer-scorecard.md)

Quick version:

```text
Board scorecard for [Our company] vs [Peers]: tracked hiring rate, exit rate, workforce growth, postings (12 months, year-on-year change) and employer-brand score with reviews; same layout every quarter, ranks, movement and three so-whats.
```

## Step 2. Revenue per employee against peers

Run it for the year-end or budget-cycle meeting; skip it in other quarters. It sets revenue and EBITDA per employee against your peers, next to revenue and workforce growth, with a verdict on whether headcount is growing faster than the business. Carry forward the verdict line: directors often ask it first when the plan asks for more headcount.

Open the full prompt: [Revenue per employee against peers](../prompts/17-executive-briefings/productivity-vs-peers.md)

Quick version:

```text
Compare revenue and EBITDA per employee for [Our company] and [Peers] (up to 2), with each company's revenue growth against its tracked workforce growth, and say who is adding people faster than revenue.
```

## Step 3. Critical-role risk register

Scores up to 6 critical roles in your main location on difficulty, pool depth, growth, pay and competing employers, combined with your bench and attrition. Carry forward the Red roles.

Open the full prompt: [Critical-role risk register](../prompts/09-workforce-planning/critical-role-risk.md)

Quick version:

```text
Risk register for [Critical roles] in [Location]: hiring difficulty, pool size, projected supply growth, pay and rival posting employers (flag [Talent competitors]); add [Internal data]; score Red/Amber/Green with one mitigation per role.
```

## Step 4. Enterprise talent risk register

Rates six standard enterprise talent risks by likelihood and trend, each with evidence, a mitigation and an owner. Enter the Red roles from step 3 as your critical roles so the register and the role view agree.

Open the full prompt: [Enterprise talent risk register](../prompts/17-executive-briefings/talent-risk-register.md)

Quick version:

```text
Talent risk register for [Our company]: rate scarcity of [Critical roles] in [Main country], talent drain to rivals, exit trend, competing demand, labour-market exposure and [Industry] shocks by likelihood and trend, with evidence, mitigation and owner.
```

## Step 5. Assemble the quarterly board talent pack

Assembles two pages on fixed windows: scorecard, market call, three rated risks, the quarter's events and three asks. Paste the previous pack and run it in the same chat so it reuses steps 1–4.

Open the full prompt: [Assemble the quarterly board talent pack](../prompts/17-executive-briefings/board-talent-pack.md)

Quick version:

```text
Quarterly board talent pack for [Our company] vs [Peers] in [Main country]: one scorecard (hiring, exit rate, growth, postings), a market call, scarcity, exit-trend and talent-drain ratings for [Critical roles], the quarter's events and three asks.
```

## Step 6. Board Q&A prep for a talent paper

Gives the 8 questions directors are most likely to ask, each with a re-checked number or an "internal data needed" marker. Paste the pack from step 5, and fill the internal-data gaps before the paper goes out.

Open the full prompt: [Board Q&A prep for a talent paper](../prompts/17-executive-briefings/board-qa-prep.md)

Quick version:

```text
Prepare me for directors' questions on [Paper] for [Audience]: the 8 likeliest questions, a one-line answer each with a re-checked Draup number or an internal-data marker, and 2 fixes to make before it goes out.
```

## What you finish with

A two-page board talent pack with the peer scorecard, rated talent risks with owners, three asks, and prepared answers to the likely questions.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
