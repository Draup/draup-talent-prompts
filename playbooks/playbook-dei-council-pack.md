[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Quarterly DEI council pack

> **Goal:** Produce a consistent quarterly pack for the DEI council: representation in key roles against the market, where the pipeline narrows, slate realism for open roles and inclusion against peers, using aggregate data only.

**For:** DEI & Early Careers, CHRO & HR Leadership, HR Business Partner · **Time:** About 30–40 min · **Steps:** 6

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Quarterly representation snapshot for key roles

Gives women's share (inferred, with an unknown share) for up to 4 key roles in 1–2 sites, with movement since last quarter and your own figures against the market. Paste last quarter's table so the roles and sites stay the same.

Open the full prompt: [Quarterly representation snapshot for key roles](../prompts/11-diverse-talent/quarterly-snapshot.md)

Quick version:

```text
For [Roles] in [Sites], show women's share (inferred, among known gender) from Draup in one table, with change since [Last quarter's figures] and [Our figures] against the market; mark thin rows and data refreshes.
```

## Step 2. Women's share by career stage

For the role with the lowest share, shows women's share at each career stage and in its leadership title. Carry forward the stage where representation drops most: it sets whether the focus is hiring, promotion or retention.

Open the full prompt: [Women's share by career stage](../prompts/11-diverse-talent/career-stage.md)

Quick version:

```text
Show women's share (inferred, among known gender) of [Job title] in [Place] by career stage, 0–3, 4–9 and 10+ years, plus [Leadership title], and say where the share is lowest and where it changes most.
```

## Step 3. Are we losing early-career women faster?

Run it every second quarter (profile counts move slowly). It compares women's share among early-career leavers with current early-career staff and the market, so you know whether retention or intake is the bigger lever.

Open the full prompt: [Are we losing early-career women faster?](../prompts/11-diverse-talent/early-career-leavers.md)

Quick version:

```text
For [Our company] in [Place], compare women's share (inferred, among known) of current staff with 0–4 years' experience against early-career people who left us, and the market; give a verdict and where women leavers work now, grouped by type.
```

## Step 4. Slate odds for all open requisitions

Gives slate odds for up to 5 open requisitions with a feasible, stretch or unrealistic verdict. Carry forward the unrealistic ones and their tested lever for the council's decision.

Open the full prompt: [Slate odds for all open requisitions](../prompts/11-diverse-talent/slate-portfolio.md)

Quick version:

```text
For each open requisition [Requisitions] (role · titles · place · band · slate target), up to 5, show women's share (Draup, inferred), the chance a slate meets its target, the longlist needed, a verdict, and one lever for the hardest.
```

## Step 5. Inclusion scores against peers

Sets your review scores on inclusion-related themes beside up to two peers, with review counts and thin scores flagged. Scores within 0.3 points are a tie, not a ranking.

Open the full prompt: [Inclusion scores against peers](../prompts/11-diverse-talent/inclusion-scores.md)

Quick version:

```text
Compare [Our company] with [Peers] on Draup's employee-review scores for inclusion themes (inclusivity, well-being and leave, flexibility, career advancement, recognition, leadership), with review counts, ties and thin scores flagged.
```

## Step 6. Gender balance brief for the board

Pulls it together into a council or board page: market share against your profiles per role, the senior pipeline and what it means for sourcing and retention. Gender is inferred and includes an unknown share; never infer other protected traits. Check local law before setting or publishing goals.

Open the full prompt: [Gender balance brief for the board](../prompts/17-executive-briefings/gender-balance-brief.md)

Quick version:

```text
Board page on gender balance for [Job titles] in [Place]: women's share of the market vs our profiles, a read-out per role, peers and the 10+ years pipeline for the headline role, and a check of [Goal].
```

## What you finish with

A like-for-like representation snapshot, the career stage where the pipeline narrows, a retention-or-intake verdict, slate realism for open roles, inclusion against peers and a council-ready page.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
