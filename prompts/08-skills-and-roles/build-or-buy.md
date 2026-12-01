[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Build or buy each skill

> **A build, buy or borrow call for each of up to 4 skills in one role and place, based on how much of the role's talent pool already lists the skill, how often job postings ask for it and whether that demand is rising.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You know the role and want to decide skill by skill whether to train your people, hire for the skill or bring in contractors. Use "Build, buy or borrow a capability" when the decision is about a whole role and a headcount, "Size a niche skill combination" when you need people who hold several skills at once, and "Learning priorities for a job family" for an annual learning plan across roles. | L&D & Skills, Workforce Planner & People Analytics, HR Business Partner | Everyone | 4–6 min | Talent supply, Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Engineer |
| `[Location]` | Germany |
| `[Skills]` | Databricks, Apache Kafka, Terraform, Microsoft Fabric |
| `[Context]` | Optional: "25 data engineers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-investment advisor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [e.g. Data Engineer]
- Location: [one city or country, e.g. Germany]
- Skills: [up to 4 per pass, e.g. Databricks, Apache Kafka, Terraform, Microsoft Fabric]
- Context (optional): [e.g. "25 data engineers; we hold Apache Kafka"]

STEPS
1. Resolve the role and location. Match each skill to Draup's skill list for the role, searching skill names only for misses (if several fit, show them and ask); show each Draup name. Never size an unrecognised skill: mark it "Not in Draup".
2. Pool: pull the role's talent size in the location with no skills, then the estimate requiring each skill on its own (one lookup per skill). Pool share = skill estimate ÷ base estimate.
3. Demand: Recent = the last 12 full months, Previous = the 12 before; print both. Per window, pull the top 100 skills in the role's postings in the location (job boards left out) and total postings (the total across all industries). Posting share = Recent skill postings ÷ Recent total. Momentum = the skill's share of top-100 skill mentions, Recent ÷ Previous.
4. Pressure = posting share ÷ pool share.
5. Verdict, first match wins (editable defaults). Scarce = pool share under 10% or pressure 1.5+. Abundant = pool share 20%+ and pressure under 1.0. Rising = momentum 1.25+, or new to the Recent top 100.
   a. Not enough data: Not in Draup, profile count masked or under 30, or under 30 Recent postings.
   b. Don't invest: momentum 0.85 or lower, or dropped out of the top 100 (if it sat within 20% of the cut-off, call it "low demand" instead).
   c. Build and borrow: scarce and rising (train from an adjacent skill; contractors meanwhile).
   d. Build: scarce.
   e. Buy now, build later: abundant and rising.
   f. Buy: abundant.
   g. Build selectively: rising.
   h. Buy or build: the rest.
   Below the top 100 in both windows: demand figures "unknown"; judge on pool share alone (under 10% Build, else Buy or build), mark "low demand", never list first.

OUTPUT
- Bottom line: 2 sentences: what to build, what to buy, and the deciding number.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Skill verdicts": Skill | Pool share | Posting share, last 12 months | Momentum | Verdict. Build and borrow first.
- "Why": one line per skill with the deciding number; for Build verdicts, the adjacent skill to build from; "redeploy first" for skills Context says we hold (your judgement).
- "Role baseline": talent size (95% range), projected supply growth, total postings per window and % change.
- Gaps: listing a skill is not proficiency; no training costs, time to proficiency or contractor rates.
- Detail: each skill's estimate (95% range, profiles) and postings per window.

RULES
- Compare shares only: never set a skill-filtered estimate against a posting count.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "% of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years). Skill filters shrink the pool and remove the growth figure: say which filters were applied.
- Take a role's skills from job postings (counted) or Draup's skill list (ordered), never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 550 words including tables, at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Location], check each of [Skills]: share of the talent pool listing it, share of job postings asking for it, and its momentum (last 12 months vs previous 12). Give a build, buy or borrow verdict per skill.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For each Build verdict, check the pool share of the adjacent skill you suggested and say whether it is wide enough to train from.
```

```text
Run "Size a niche skill combination" for [Role] in [Location] with the Buy skills as must-haves.
```

```text
Which companies in [Location] post most for [Role] with the Build-and-borrow skills? In-house employers first, staffing and IT-services firms flagged.
```

```text
Run the same check for [Second location] and show where the verdicts change.
```

```text
Draft a one-page build-versus-buy summary for the hiring manager. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pick skills the business is actually debating; foundation skills almost everyone lists usually come back as Buy and add little.
- A country gives steadier posting trends than a city; use a city when the role has at least a few thousand postings there.
- Pressure above 1 means employers ask for the skill more often than the pool lists it: a useful early warning even when the pool looks large.
- Borrow is often the bridge, not the answer: pair a contractor with a named internal learner so the skill stays when the contract ends.

## Related prompts

- [Learning priorities for a job family](../../prompts/08-skills-and-roles/learning-priorities.md): A ranked teach-now, teach-next and stop list for up to 3 roles in one job family, backed by two years of skill trends in job postings, each role's automation label, the certifications employers ask for and, if you paste them, your team's own skill counts.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [Build, buy or borrow a capability](../../prompts/09-workforce-planning/build-buy-borrow.md): A recommended build/buy/borrow mix for one capability in one location, scored on market supply, hiring difficulty and pay, the adjacent roles you could reskill (with their skill overlap), and the vendors you already use for that work.
- [Size a niche skill combination](../../prompts/01-talent-supply/skill-combo.md): How many people in a role and place have your exact must-have skill combination, a step-by-step view of how each skill shrinks the pool, the bottleneck skill, and what relaxing it would open up.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
