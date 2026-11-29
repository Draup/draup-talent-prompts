[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Talent risk after a rival's acquisition

> **For a deal a rival closed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| 6–24 months after a competitor buys a company whose talent you want, or to check retention after your own deal (run it with your company as the buyer). Use "Where a rival's leavers go" when no deal is involved. | Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner | Everyone | 4–6 min | Business context, Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Buyer]` | salesforce.com |
| `[Acquired company (optional)]` | Informatica |
| `[Job family (optional)]` | Software Developers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my M&A talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Buyer: [website of the acquiring company, e.g. salesforce.com]
- Acquired company (optional): [name, e.g. Informatica; default: the largest deal in the last 3 years with a Draup company profile]
- Job family (optional): [e.g. Software Developers; default: all]
- Context (optional): [e.g. "we want their data-integration engineers"]

STEPS
1. Find the buyer by website; pick the parent; use Draup's exact name.
2. Pull the buyer's acquisitions from the last 3 years: date, company, size, stated intent. Rows can have missing fields: read by content. Show the 5 largest (newest first where size is missing).
3. Pick the acquired company I named, else the largest deal with a Draup company profile that closed at least 6 months before the end of the talent-flow window (about 3 months ago). Find its profile; if it has none, say so and offer the next deal.
4. Pull the acquired company's month-by-month talent flow from 12 months before the deal month to the end of the latest window (at most 36 months), with my filters.
5. Pull its destinations twice: for the 12 months before the deal, and for the months after it. In each, the buyer's row (flagged as its parent) is integration transfer, not attrition: external exits = total exits − transfers to the buyer.
6. Compute monthly averages before and after: external exits, hires under its own name, transfers to the buyer; plus tracked workforce at the deal month and at the end. A one-month drop that matches a large transfer is an entity change, not a walk-out.
7. List the top 8 external destinations after the deal.

OUTPUT
- Bottom line: 2 sentences: are the acquired company's people leaving faster than before the deal, and is there a recruiting window for us.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Before vs after the deal": Measure | Before (monthly average) | After (monthly average). Rows: external exits, hires under its own name, transfers to the buyer, tracked workforce (start → end).
- "Where external leavers go": Company | Exits | Net. Top 8.
- Gaps: Draup can't see retention bonuses or which teams were integrated. After integration, hiring often moves to the buyer's name, so fewer hires under its own name is not a freeze.
- Detail: deal list; full monthly series; windows used; coverage of the acquired company (unfiltered tracked vs reported headcount; "not available" if no reported headcount, common after a deal).

RULES
- Call it a talent exodus when average monthly external exits after the deal are at least 1.5× the pre-deal average; 1.0–1.5× is "elevated"; below 1.0× is "stable" (editable defaults).
- If fewer than 6 months of post-deal data sit inside the window, say it is too early to judge.
- Deal sizes are as reported, in USD; leave missing sizes blank rather than estimating.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company and job family to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "external exits, job moves per month, Jun [year]–May [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never use months after it. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
After [Buyer] acquired [Acquired company]: Draup external exits before vs after the deal (transfers into the buyer removed), hires, tracked workforce, top external destinations, and whether there's a recruiting window.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for the buyer's second-largest deal.
```

```text
Narrow it to Software Developers and show whether engineers leave faster than everyone else.
```

```text
For the top external destination, run "Where a rival's leavers go" to see who else recruits this talent.
```

```text
Draft a one-paragraph brief for our hiring managers on the window this deal opens. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Attrition at acquired companies often rises once retention packages vest, commonly 12–24 months after close; re-run at intervals.
- A sharp drop in the acquired company's headcount right after integration usually means people moved to the buyer's payroll, not that they quit.
- Run it on your own acquisitions too: the external-exit trend is an early retention warning.

## Related prompts

- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.
- [Is a deal's integration under way?](../../prompts/13-company-workforce/deal-integration.md): For a deal closed in the last 12 months: whether the target's job ads are winding down, how many of its people have moved to the buyer, talent-acquisition leader moves (counts only), integration news and an integration stage.
- [A company's acquisitions and talent impact](../../prompts/13-company-workforce/acquisitions.md): Every acquisition a company made in the last 1-3 years with size and intent, and for the largest deals Draup can track, hires and exits before and after the deal, where the acquired team's leavers went and a talent-impact label for each.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `get_account_acquisitions`, `get_account_details_v3`, `accounts_talent_flow_workforce_trends_v3`, `accounts_talent_flow_insights_companies_v3`

Status: **tested live**. Prompt id: `rivals-acquisition-talent`.

</details>

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
