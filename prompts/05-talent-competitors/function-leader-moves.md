[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Leader moves in my function at rivals

> **Counts of leadership hires, exits and promotions in one function (HR and talent acquisition, engineering, product or any other) at up to 3 rivals over the last year, where departing leaders went, whether their teams followed, and what the pattern may signal. No names.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You want to know whether rivals' leadership in a function is stable, rebuilding or losing people to someone else. Pick HR and talent acquisition to read a rival's recruiting machine: a new or departing head of talent acquisition often comes before a change in how much it hires. Use "What's behind a rival's hiring surge" to check whether postings followed, "Where a rival's leavers go" for all of a rival's leavers rather than leaders, and "Leadership shake-ups at my watch-list" for announced senior changes in the news. | HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership | Everyone | 4–6 min | Company workforce, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rivals]` | cohobank.com, contosocredit.com, woodgrovebank.com |
| `[Function]` | HR and talent acquisition, or product management |
| `[Our company]` | Optional: contosoretail.com |
| `[Period]` | Optional: last 12 months |
| `[Context]` | Optional: we need two TA directors |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my leadership-talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 3 websites, e.g. cohobank.com, contosocredit.com, woodgrovebank.com — skip if you saved talent competitors]
- Function: [in plain words; preset: HR and talent acquisition; or e.g. product management, firmware and embedded engineering]
- Our company (optional): [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Period (optional): [default: last 12 months, in two halves]
- Context (optional): [e.g. "we need two TA directors"]

STEPS
1. Find each company by website; pick the parent; use Draup's exact names. Match my function to 1–2 Draup work areas and say which: HR and talent acquisition = "Talent Acquisition" + "HR Strategy & Governance" (add "Compensation & Benefits" or "Learning & Development" if I ask). If ambiguous, ask me.
2. For each rival, pull its leadership moves (hires, exits, promotions) in those work areas. Lookups are long: one rival at a time (both HR areas in one lookup; otherwise one area at a time); keep only counts.
3. Keep moves inside the period; note the latest move date (about 3 months' lag). Count by type, level (C-level, senior, mid-level leadership, director), work area and half-year.
4. Exits: the destination is the leader's current company; one with the rival's name, or a subsidiary, is "internal or re-filed". Hires: the source is the employer just before joining. Count both by company; group singles as "other".
5. For each destination taking 2+ of a rival's leaders, pull the rival's job moves to and from it, latest tracked 12 months (exact name in quotes; its row only): are teams following?
6. If I gave our company, count each rival's leaders who joined or left us.

OUTPUT
- Bottom line: 2 sentences: which rival's leadership in this function changed most and what it may mean for its hiring.
- Recommended next step: one action with an owner and a date and the count behind it.
- "Leadership moves": Rival | Hires | Exits | Promotions | Senior moves (C-level and senior leadership). Period totals.
- "Where leaders went, did teams follow": Rival to destination | Leaders moved | Job moves to it, 12 months | Moves back. 2+ leaders only, up to 6; list the rest in one line.
- "What it may signal": 2–3 bullets labelled "interpretation" (e.g. several new TA leaders = rebuilding recruiting; senior exits = strategy reset; promotions only = stable).
- Gaps: Draup sees publicly profiled leaders only; interim and unannounced changes may be missing.
- Detail: per rival: last 6 months vs the 6 before, level and work-area split, hire sources, internal moves, latest move date, moves involving us. For single moves, pair a company with the half-year only.

RULES
- Companies and counts only: never output a leader's name, an identifying title-plus-company combination, profile link or career history, even if I ask.
- A "signal" needs 3+ moves of one type at one rival within 6 months (editable default). Say "teams may be following" only when a destination took 2+ leaders and 30+ job moves from the rival (editable default); label it an interpretation.
- Promotions are internal mobility, not turnover; keep them out of exit counts.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and work area to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every rival and work area came back: empty means an unrecognised name or no recorded moves, not stability; say which and retry once with a broader work area.
- Put the window and the unit on every number (e.g. "leadership exits, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Leadership data are aggregate only: counts by type, level, work area and company. Never output names, profiles or contact details; never infer gender, ethnicity, age or other protected traits.
- Talent flow counts job moves, not people: print the window. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Count leadership hires, exits and promotions in [Function] at [Rivals] in Draup, last 12 months by half-year and level: where leavers went by company, whether teams followed, and what it may signal. No names.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a second work area (for example Compensation & Benefits) for the same rivals and show whether the pattern holds.
```

```text
For the rival with the most new talent-acquisition leaders, run "What's behind a rival's hiring surge".
```

```text
Run the same count for our own company so we can compare leadership stability.
```

```text
For the destination taking the most leaders, run "Where a rival's leavers go" to see who else recruits from this rival.
```

```text
Summarise the pattern in three bullets for our CHRO or function leadership team, without names. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Several new talent-acquisition or HR business-partner leaders in a short period often signal a reorganisation or a recruiting push; check the rival's postings a month or two later.
- Several leadership exits to the same company within a few months often come before a wider wave of moves from the same teams; recheck job moves a quarter later.
- Small or private rivals can show few or no recorded leadership moves, and moves surface with a lag; read an empty or quiet result as unknown, not stable.
- Keep outputs to counts and companies; that is enough to spot a pattern and safe to share internally.

## Related prompts

- [What's behind a rival's hiring surge](../../prompts/05-talent-competitors/hiring-surge.md): Which months a rival's job postings spiked, which functions, work areas, titles and skills drove it, and whether it is real growth against the same months last year or a seasonal peak.
- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- [Leadership shake-ups at my watch-list](../../prompts/15-talent-signals/leadership-shakeups.md): Counts of senior leadership appointments, promotions and departures announced at up to 8 companies over the last quarter, by function and level, with the patterns worth acting on (for example a new technology or HR head) and what each may mean for their hiring. No names.
- [How fast are peers growing this function?](../../prompts/09-workforce-planning/peer-function-growth.md): A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
