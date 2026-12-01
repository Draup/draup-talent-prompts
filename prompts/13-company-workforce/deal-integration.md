[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is a deal's integration under way?

> **For a deal closed in the last 12 months: whether the target's job ads are winding down, how many of its people have moved to the acquirer, talent-acquisition leader moves (counts only), integration news and an integration stage.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A peer or client closed an acquisition in the last year and you want to know whether the target's hiring and people are being folded into the acquirer, before targeting its people or pitching integration support. Use "People due diligence for a deal" before the deal closes, "Talent risk after a rival's acquisition" 6-24 months on for a full leaver analysis, and "A company's acquisitions and talent impact" to screen all of an acquirer's deals. | HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership | Everyone | 2–4 min | Business context, Company workforce, Talent flow, Talent pool profiles, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Acquirer]` | cohosoftware.com |
| `[Target]` | litwareinc.com |
| `[Deal month]` | Nov 2025 |
| `[Our angle]` | Optional: we recruit from the target's engineering team |
| `[Context]` | Optional: we want to time outreach to the target's engineers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my integration-watch analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Acquirer: [website, e.g. cohosoftware.com]
- Target: [website, e.g. litwareinc.com]
- Deal month: [closing month, else announcement month, e.g. Nov 2025]
- Our angle (optional): [e.g. "we recruit from the target's engineering team"]
- Context (optional): [e.g. "we want to time outreach to the target's engineers"]

STEPS (about 9 lookups)
1. Find both companies by website; if a name isn't the company I meant, retry by name, show both and ask me. Say if the target's profile names the acquirer as parent.
2. Timing: under 2 months since the deal month, run step 6 only and stop; over 12, suggest "Talent risk after a rival's acquisition" and carry on.
3. Target's job ads: monthly postings, complete months. Average a month before vs since the deal month (deal month before the window: first 3 vs last 3 complete months). Flag any month above twice the average: often a bulk re-post.
4. Target's people: monthly talent flow from 6 months before the deal month to about 3 months ago: hires, exits, people tracked.
5. Where they went: destinations by exits, deal month to flow-window end, top 10. Split into the acquirer and its units (flagged parent or same brand) and outside employers; share of exits to the acquirer.
6. News since the deal month, acquirer or target as actor: integration, cuts, site consolidation (empty? retry without the company filter, keeping stories naming the target).
7. Leadership: talent-acquisition leader moves at the target since the deal month, counted by type (hires, exits, promotions) and destination (acquirer, other).
8. Stage (first match wins; editable defaults):
   - "Too early to tell": under 3 complete flow months since the deal, or under 30 exits since.
   - "Absorbed": 40%+ of exits since the deal went to the acquirer.
   - "Leaking": outside employers took most exits and the exit rate a month since the deal is at least 1.5x the before rate (leave bulk-transfer months out).
   - "Merging": 15-40% of exits to the acquirer, or target postings since the deal under half the before average.
   - "Running separately": everything else.

OUTPUT
- Bottom line: 2 sentences: the stage, its biggest number, and what it means for us.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Integration signals": Signal | Reading | Window. Rows: target postings a month (before → since); people tracked (deal month → latest); exits to the acquirer (count, share); exits a month (before → since); leader moves; news.
- "Where leavers went": Destination | Exits since the deal | Acquirer or outside. Top 6.
- Gaps: Draup can't see retention packages, role mapping or internal transfers.
- Detail: monthly postings and flow; news kept and dropped.

RULES
- Moves to the acquirer and its units are integration, not attrition; never call them losses.
- A one-way move of hundreds in one or two months is usually a staff transfer: report its month and size.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings cover about the last 12 months; the first and last months are partial; they carry no pay.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- People data is aggregate only: never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits.
- News: state the window (deal month to today). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Acquirer]'s integration of [Target] under way since [Deal month]? Target postings before vs since, moves to the acquirer, exits, talent-acquisition leader moves (counts), news, an integration stage and one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which outside employers took the target's people since the deal? Top 10 by exits, with the acquirer and its units removed.
```

```text
Show the target's postings by business function before vs since the deal month: which functions stopped hiring first?
```

```text
Run "Recruit from one target company" for [Target] in profile-only mode for [role].
```

```text
Write a 120-word note for our sourcing team on whether the target's people are worth approaching now. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- When a target's job ads stop while its people move to the acquirer in one or two months, hiring and payroll have usually been merged; outreach then goes through the acquirer's teams.
- A spike in the target's postings right after the deal is often a bulk re-post or a system move, not new hiring.
- Leavers who skip the acquirer and go to rivals in rising numbers are often the best moment to approach the target's specialists.

## Related prompts

- [People due diligence for a deal](../../prompts/13-company-workforce/deal-diligence.md): An integration-risk scorecard for an acquirer and a target: momentum, capability overlap, location overlap, culture gap, HR systems and the employers already recruiting the target's people, rated Low, Medium or High with the evidence.
- [A company's acquisitions and talent impact](../../prompts/13-company-workforce/acquisitions.md): Every acquisition a company made in the last 1-3 years with size and intent, and for the largest deals Draup can track, hires and exits before and after the deal, where the acquired team's leavers went and a talent-impact label for each.
- [Talent risk after a rival's acquisition](../../prompts/05-talent-competitors/acquisition-talent.md): For an acquisition a rival completed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.
- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
