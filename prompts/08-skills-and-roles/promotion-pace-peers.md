[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Are we promoting faster than peers?

> **For up to three levels of one job family, how much total experience people at each level have at your company against two peers (median years and share promoted early), with a Faster, Slower, Mixed or In line verdict per level for promotion calibration.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before annual promotion calibration or a levelling review, or when leaders feel titles are inflating. Use "Turn our job levels into experience bands" to map your levels to market experience bands, "Career ladder for a job family" for pay and skills by rung, and "Skills by level for one role" for what employers ask for at each experience level. | HR Business Partner, Total Rewards & Compensation, L&D & Skills | In-house HR & TA | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Peers]` | litwareindustrial.com, alpineindustrial.com |
| `[Title family]` | software engineer |
| `[Levels]` | Engineer = no level word; Senior = senior; Lead = lead or principal |
| `[Early-promotion marks]` | Optional: Senior under 5 years, Lead under 8 years |
| `[Place]` | Optional: United States of America |
| `[Context]` | Optional: "we promote to Senior after about 4 years" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my job-architecture and talent-review analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Peers: [up to 2 websites, e.g. litwareindustrial.com, alpineindustrial.com — skip if you saved talent competitors]
- Title family: [the core words of the job title, e.g. "software engineer"]
- Levels: [up to 3, lowest first, each with the title word that marks it, e.g. "Engineer = no level word; Senior = senior; Lead = lead or principal"]
- Early-promotion marks (optional): [years below which a level counts as early, e.g. Senior under 5, Lead under 8; default as in the example]
- Place (optional): [one country, e.g. United States of America; default: worldwide]
- Context (optional): [e.g. "we promote to Senior after about 4 years"]

STEPS
1. Find each company by website. If the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Resolve the place.
2. Build one title filter per level: the title family plus that level's word. The lowest level excludes every higher level word plus intern, trainee, manager and director. Say which title words each level used.
3. For each company and level (at most 9 lookups), pull current profiles by total years of experience. Record profiles, median total years and the share below the level's early-promotion mark.
4. Companies use their own level words. A level with under 30 profiles at a company (editable default) is marked "level word may not be used here" and left out of the verdict: ask me for that company's word and offer to rerun. Every company under 100 profiles at a level (editable default): call its verdict directional.
5. For each level, compare our median with the peers' average median (years) and our early share with the peers' average (percentage points).
6. Verdict per level, first match wins: "Too thin" (we or both peers marked in step 4; one peer marked: compare with the other alone, say so); "Faster than peers" (our median 1+ year below the peer average and our early share 5+ points above it); "Slower than peers" (1+ year above and 5+ points below); "Mixed" (only one of the two); else "In line" (editable defaults). Medians are whole years, so a 1-year gap is the smallest that counts. The lowest level has no early mark: judge it on the median alone ("Less experienced" or "More experienced than peers" at a 1+ year gap, else "In line").
7. Step size: years between our lowest-level median and each higher level, against the same for each peer.

OUTPUT
- Bottom line: 2 sentences: whether we put people into each level with more or less experience than peers, and what it means for this year's calibration.
- Recommended next step: one action (who, what, by when) and the single figure behind it.
- "Experience at each level": Level | Us: median years (profiles) | Peer 1 | Peer 2 | Verdict. Lowest level first.
- "Early promotions": Level | Our early share % | Peer average % | Gap (points).
- Calibration notes: 3 bullets, each tied to one number.
- Gaps: public-profile titles and total experience, not your grades, promotion dates or performance; check time in grade in your HR system.
- Detail: title words per level, profile counts, shares by 0–4, 5–9, 10–14, 15+ years, step sizes.

RULES
- Title habits are not standards: when a peer's level word is rare, call the comparison weak, not faster or slower.
- Never pair these profile counts with talent size or headcount.
- Use the figures for calibration discussion, not individual promotion decisions.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check every company and place came back in each answer: a missing row means an unrecognised name or no data, not zero; say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- People data is aggregate only: counts by employer, title, location or experience; never individuals' names, profiles or contact details; never infer protected traits.
- Keep to about 450 words including tables, with at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Title family] at [Our company] vs [Peers], show median total experience and early-promotion share at each of [Levels], with a verdict per level for promotion calibration.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the level marked Faster or Slower, compare the median years in current title for us and the larger peer.
```

```text
Rerun with each peer's own level words (for example standard, advanced, principal) and say whether the verdicts change.
```

```text
Run the same check for our second job family and show both in one table.
```

```text
Turn the calibration notes into a one-page brief for the promotion committee.
```

## Tips for better results

- Find a peer's level words by looking at its job ads or career pages before you run this; ladders differ a lot between companies.
- Use a country when your division is concentrated in one: experience at a level often differs between countries within the same company.
- Treat a one-year gap as a prompt for discussion, not a rule change: profile titles lag promotions by months.

## Related prompts

- [Career ladder for a job family](../../prompts/08-skills-and-roles/career-ladder.md): A market-based career ladder for one job family: roles in the family ordered by base pay, the experience employers ask for at each step, and the skills that mark each move up.
- [Skills by level for one role](../../prompts/08-skills-and-roles/by-level.md): For one role and place, what employers ask for at four experience levels (0–2, 3–5, 6–9 and 10+ years' minimum experience): the skills that grow or fade with seniority and the titles used at each level, so junior, mid, senior and staff descriptions differ for real.
- [Turn our job levels into experience bands](../../prompts/00-start-here/job-levels.md): Each of your internal levels (I–IV, Senior, Lead) mapped to a years-of-experience range for your critical roles in one place, sense-checked against Draup's talent size and modelled pay per band, plus a paste-ready block so later prompts filter by level.
- [Check staff pay against market](../../prompts/03-pay-benchmarks/staff-market-check.md): For up to 10 employees (code, role, city, years, base pay), each person's pay as a percentage of Draup's experience-band median, flagged below or above market, with hiring difficulty to rank retention fixes and the cost to fix.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
