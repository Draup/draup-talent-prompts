[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Talent risk after a rival's acquisition

> **For an acquisition a rival completed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| 6–24 months after a competitor buys a company whose talent you want, or to check retention after your own acquisition (run it with your company as the acquirer). Use "Where a rival's leavers go" when no acquisition is involved. | Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner | Everyone | 4–6 min | Business context, Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Acquirer]` | cohosoftware.com |
| `[Acquired company]` | Optional: Informatica |
| `[Job family]` | Optional: Software Developers |
| `[Context]` | Optional: we want their data-integration engineers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my M&A talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Acquirer: [website of the acquiring company, e.g. cohosoftware.com]
- Acquired company (optional): [name, e.g. Informatica; default: the largest acquisition in the last 3 years with a Draup company profile]
- Job family (optional): [e.g. Software Developers; default: all]
- Context (optional): [e.g. "we want their data-integration engineers"]

STEPS
1. Find the acquirer by website; pick the parent; use Draup's exact name.
2. Pull the acquirer's acquisitions from the last 3 years: date, company, size, stated intent. Some acquisitions are missing details; read each one in full. Show the 5 largest (newest first where size is missing).
3. Pick the acquired company I named, else the largest acquisition with a Draup company profile that closed at least 6 months before the end of the talent-flow window (about 3 months ago). Find its profile; if it has none, say so and offer the next acquisition.
4. Pull the acquired company's month-by-month talent flow from 12 months before the acquisition month to the end of the latest window (at most 36 months), with my filters.
5. Pull its destinations twice: for the 12 months before the acquisition, and for the months after it. In each, the acquirer's row (flagged as its parent) is integration transfer, not attrition: external exits = total exits − transfers to the acquirer.
6. Compute monthly averages before and after: external exits, hires under its own name, transfers to the acquirer; plus tracked workforce at the acquisition month and at the end. A one-month drop that matches a large transfer is an entity change, not a walk-out.
7. List the top 8 external destinations after the acquisition.

OUTPUT
- Bottom line: 2 sentences: are the acquired company's people leaving faster than before the acquisition, and is there a recruiting window for us.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Before vs after the acquisition": Measure | Before (monthly average) | After (monthly average). Rows: external exits, hires under its own name, transfers to the acquirer, tracked workforce (start → end).
- "Where external leavers go": Company | Exits | Net. Top 8.
- Gaps: Draup can't see retention bonuses or which teams were integrated. After integration, hiring often moves to the acquirer's name, so fewer hires under its own name is not a freeze.
- Detail: acquisition list; full monthly series; windows used; coverage of the acquired company (unfiltered tracked vs reported headcount; "not available" if no reported headcount, common after an acquisition).

RULES
- Call it a talent exodus when average monthly external exits after the acquisition are at least 1.5× the pre-acquisition average; 1.0–1.5× is "elevated"; below 1.0× is "stable" (editable defaults).
- If fewer than 6 months of post-acquisition data sit inside the window, say it is too early to judge.
- Acquisition prices are as reported, in USD; leave missing sizes blank rather than estimating.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and job family to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "external exits, job moves per month, Jun [year]–May [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never use months after it. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
After [Acquirer] acquired [Acquired company]: Draup external exits before vs after the acquisition (transfers into the acquirer removed), hires, tracked workforce, top external destinations, and whether there's a recruiting window.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for the acquirer's second-largest acquisition.
```

```text
Narrow it to Software Developers and show whether engineers leave faster than everyone else.
```

```text
For the top external destination, run "Where a rival's leavers go" to see who else recruits this talent.
```

```text
Draft a one-paragraph brief for our hiring managers on the window this acquisition opens. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Attrition at acquired companies often rises once retention packages vest, commonly 12–24 months after close; re-run at intervals.
- A sharp drop in the acquired company's headcount right after integration usually means people moved to the acquirer's payroll, not that they quit.
- Run it on your own acquisitions too: the external-exit trend is an early retention warning.

## Related prompts

- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.
- [Is a deal's integration under way?](../../prompts/13-company-workforce/deal-integration.md): For a deal closed in the last 12 months: whether the target's job ads are winding down, how many of its people have moved to the acquirer, talent-acquisition leader moves (counts only), integration news and an integration stage.
- [A company's acquisitions and talent impact](../../prompts/13-company-workforce/acquisitions.md): Every acquisition a company made in the last 1-3 years with size and intent, and for the largest deals Draup can track, hires and exits before and after the deal, where the acquired team's leavers went and a talent-impact label for each.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
