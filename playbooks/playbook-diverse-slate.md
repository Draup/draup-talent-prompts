[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)

# Build a gender-balanced shortlist

> **Goal:** Test whether a gender-balanced shortlist is realistic for a requisition and widen the pool with evidence, using aggregate market data only.

**For:** DEI & Early Careers, Recruiter & Sourcer, Talent Acquisition Leader · **Time:** About 15–20 min · **Steps:** 5

**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run [Tell your AI your hiring context](../prompts/00-start-here/about-me.md) so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.

## Step 1. Is a balanced shortlist realistic here?

Shows women's share of the qualified pool (inferred, with an unknown share), the odds a typical slate meets your target, the longlist you'd need and which lever helps most. Carry forward that baseline share and the strongest lever.

Open the full prompt: [Is a balanced shortlist realistic here?](../prompts/11-diverse-talent/slate-check.md)

Quick version:

```text
Can we get [Slate target] for [Role] in [Place] at [Experience band]? Use Draup's inferred gender counts to show women's share of the qualified pool, the odds a slate meets the target, the longlist needed, and the best lever.
```

## Step 2. Requirements that narrow the women's pool

Shows which must-have narrows the women's pool, which narrows everyone and which makes no difference. Take the requirement that narrows most to the hiring manager as the one to challenge first.

Open the full prompt: [Requirements that narrow the women's pool](../prompts/11-diverse-talent/requirements-check.md)

Quick version:

```text
Test [Job titles] in [Place]: women's share (inferred, among known) with each must-have ([Experience must-have], up to 4 [Skill must-haves]) alone and all together, against the whole pool; show which requirement narrows the women's pool or everyone.
```

## Step 3. Adjacent roles with more women

Finds neighbouring roles with more women and their pool sizes, for career-changer, internal-mobility or bridge-programme routes. Carry forward the roles marked worth adding: they become extra titles in your search.

Open the full prompt: [Adjacent roles with more women](../prompts/11-diverse-talent/adjacent-roles.md)

Quick version:

```text
For [Role] in [Place], compare women's share (inferred) in the closest Draup peer roles and [Extra roles to test], with pool size, and flag which adjacent roles offer a wider, more balanced route into the role.
```

## Step 4. Where women in a role work

Lists the 10–15 employers where the most women in the role work in your place, as aggregate counts, against the market share. Use it as a target-company list and pass it to [Candidate pitch versus target employers](../prompts/07-recruiting-and-sourcing/pitch-angles.md) for the message.

Open the full prompt: [Where women in a role work](../prompts/11-diverse-talent/women-employers.md)

Quick version:

```text
List the top 10 employers of women (inferred) titled [Job title] in [Place] from Draup profiles, with women's share of each employer's team against the market; flag training institutes and staffing firms; exclude [Exclude].
```

## Step 5. Explain our gender figures to a manager

Writes a short, plain-language note for the hiring manager: what the figure means, what the unknown share is, why it is a market benchmark rather than a quota and why a small team's outcome is a range. Send it with your slate plan so expectations are agreed up front.

Open the full prompt: [Explain our gender figures to a manager](../prompts/11-diverse-talent/explain-figures.md)

Quick version:

```text
Write a plain-language note for [Audience] explaining Draup's gender figure for [Figures to explain]: what it measures, the unknown share, benchmark not quota, and the likely range for [Hires or team size]; add 3 likely questions.
```

## What you finish with

An honest slate target, the requirement to relax, extra roles and employers to search, and a note that sets the hiring manager's expectations, all from aggregate data with no individual profiles.

---

[Home](../README.md) · [Connect Draup](../guides/connect.md) · [Use as a skill](../guides/use-as-a-skill.md) · [All prompts](../README.md#find-prompts-by-job) · [Playbooks](../playbooks/README.md) · [Getting started](../guides/getting-started.md) · [Glossary](../guides/glossary.md)
