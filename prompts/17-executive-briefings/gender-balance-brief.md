[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Gender balance brief for the board

> **A board page on gender balance in up to 3 key roles: women's share of the market against our own profiles, a read-out per role, peers and the senior pipeline for the headline role, an optional goal check and what it means for sourcing and retention.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a board, people-committee or ESG review asks how our gender balance compares with the market. Use "Benchmark gender mix against rivals" for one role against several named peers in depth, "Women's share by career stage" for a full stage-by-stage view, and "Set a realistic representation goal" to size a goal for a hiring plan. | CHRO & HR Leadership, DEI & Early Careers, HR Business Partner | In-house HR & TA | 6–10 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Job titles]` | software engineer, data analyst, finance manager |
| `[Place]` | United Kingdom |
| `[Peers]` | Optional: adatumgoods.com, fabrikamlabs.com |
| `[Goal]` | Optional: 40% women in these roles by 2028 |
| `[Context]` | Optional: our HR system shows 31% women in engineering |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Job titles: [up to 3, as people write them on profiles, e.g. software engineer, data analyst, finance manager; the first is the headline role]
- Place: [country or city, e.g. United Kingdom]
- Peers (optional): [up to 2 websites, e.g. adatumgoods.com, fabrikamlabs.com — skip if you saved talent competitors]
- Goal (optional): [e.g. 40% women in these roles by 2028]
- Context (optional): [e.g. "our HR system shows 31% women in engineering"]

STEPS
1. Resolve the place. Find each company by website; if the name returned is a subsidiary, loose name match or different organisation, retry once by name, show both and ask me; drop any peer that is us. Use Draup's exact company names from then on.
2. Market: per title, Draup profiles in the place by inferred gender (women, men, unknown).
3. Us: the same counts for each title, for people currently at our company.
4. Peers: the same counts for the headline role only; offer the other titles afterwards.
5. Senior pipeline: for the headline role, the market and us at 10 or more years' experience.
6. For every row with 30+ profiles: women among known = women ÷ (women + men); the unknown share; our gap to the market in points.
7. Read-out per title (editable defaults), first match wins: "Too few to call" if we have under 30 profiles (show the count only); "Below market" if we are 3 or more points under the market; "Above market" if 3 or more points over; otherwise "In line". With a goal, per title: "Met" if we reach it; "Within the market" if the goal is at or below the market share; "Stretch" if up to 1.25 times it; otherwise "Beyond the market".

OUTPUT
- Bottom line: 2 sentences: where we sit against the market and peers for these roles, and the board's takeaway.
- Recommended next step: one action (owner, what, by when) and its number.
- "Where we stand": Title | Market, women among known % (profiles) | Us, women among known % (profiles) | Gap (pts) | Read-out.
- "Headline role: peers and senior pipeline": Row | Women among known % | Profiles. Rows: us; each peer; market at 10+ years; us at 10+ years.
- "What it means": 3 bullets: fact → implication for sourcing, retention or senior hiring; add the goal check if I gave one.
- Gaps: Draup profiles aren't HR headcount: our HR system is the source of truth; pay equity, promotion and exit rates by gender aren't in Draup; check local law before setting targets.
- Detail: raw counts (women, men, unknown) per row; names used.

RULES
- Use snapshot language: "a lower share among senior profiles", never "women leave" or "women aren't promoted".
- Use the same titles, place and experience filter for every compared row; say titles match loosely.
- Word peer gaps as internal benchmarking, never as a public claim about named companies.
- Goals are planning ranges for sourcing effort, never quotas or selection rules.
- Keep our HR-system figure (from Context) out of the tables; mention it once, in Gaps.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve the place and every company to Draup's exact name first and say which name was used.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A title, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with Draup's closest spelling, else write "Not in Draup".
- People data is aggregate only: counts by employer, title, location or experience. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Gender figures are shares of Draup profiles, not of the estimated talent pool; never divide a count from one list by a count from another.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Board page on gender balance for [Job titles] in [Place]: women's share of the market vs our profiles, a read-out per role, peers and the 10+ years pipeline for the headline role, and a check of [Goal].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show women's share by career stage for [Job title] in [Place], market and us side by side.
```

```text
Which cities in [Place] have the highest women's share for [Job title], with profile counts?
```

```text
Add [Peer] to the headline-role table on the same rules.
```

```text
Turn this page into one slide for the board. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Put your HR-system figure next to Draup's view of you once; the difference tells the board how far to trust the peer figures.
- Choose titles as people write them on profiles; a title that is too narrow can leave us under the 30-profile floor.
- A rising share among senior profiles is worth saying plainly; the weakest point may be entry hiring, not seniority.
- Keep the same titles and place each year so the board sees a trend, not a new cut.

## Related prompts

- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [Enterprise talent risk register](../../prompts/17-executive-briefings/talent-risk-register.md): A board-style talent risk register for your company: six standard risks (critical-skill scarcity, talent drain to competitors, exit trend, competing demand for your critical roles, labour-market exposure, market shocks), each rated by likelihood and trend with evidence, a mitigation and an owner.
- [Benchmark gender mix against rivals](../../prompts/11-diverse-talent/rival-benchmark.md): Women's share (inferred) of one role at up to 3 companies in one place, yours included if you wish, set against the market, so you can see who runs more balanced teams and where you stand, or learn early that Draup's counts are too thin to compare.
- [Women's share by career stage](../../prompts/11-diverse-talent/career-stage.md): Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
