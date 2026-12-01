[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Shrinking companies in an industry, and why

> **The companies in an industry whose workforce is falling, plus large employers announcing cuts, each with its likely cause (layoffs, sale of a business, merger, closure or unexplained) and a talent-release rating, so you can tell real talent supply from paper changes.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a sourcing push into an industry, when a sector is in the news for cuts, or to brief leaders on where talent is being released. Use "Layoff tracker for an industry or region" for a full layoff ledger, "Talent affected by recent layoffs" when you are sourcing one role in one place, and "Fastest-growing companies in an industry" for the growers. | Workforce Planner & People Analytics, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 4–6 min | Industry ecosystem, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Telecommunications |
| `[Region for news]` | Optional: United Kingdom |
| `[News window]` | Optional: 90 days |
| `[Context]` | Optional: we are Contoso Retail building a network-engineering team |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-supply analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Telecommunications]
- Region for news (optional): [a country or region, e.g. United Kingdom; default: global]
- News window (optional): [default 90 days, maximum 365]
- Context (optional): [e.g. "we are Contoso Retail building a network-engineering team"]

STEPS
1. Resolve [Industry] and the region to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull Draup's list of companies with the fastest headcount decline in [Industry] (previous and current Draup-tracked workforce; period not stated). Keep the top 12 by people lost (previous minus current).
3. Pull layoff news for [Industry] over the window (region if given). Merge the same event across outlets; drop items where the tagged company is not in the headline or highlights. For each event note jobs cut as reported, functions or sites, timing (immediate, phased, voluntary) and date captured.
4. For up to 3 of the biggest decliners with no layoff story, check each company's news over the last 12 months (one per lookup) for a sale, merger, acquisition, insolvency or closure.
5. Give every company one cause: Layoffs or restructuring; Sold or spun off a business; Merged or acquired; Insolvency or closure; Unexplained (checked, no news found); Not checked (no rating).
6. Talent-release rating (editable defaults): High = layoffs or closure with 500+ jobs as reported, or a decline of 20% or more caused by layoffs; Medium = smaller layoffs, or an unexplained decline of 15% or more; Low = a sale, spin-off or merger (people moved with the business) or a voluntary scheme only. No job number reported: Medium, marked "size not reported".

OUTPUT
- Bottom line: 2 sentences: where talent is genuinely being released and how soon, and what it means for my hiring.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Where talent is being released": Company | Decline (people and %, period not stated) or cut as reported (date) | Cause | Functions or sites | Release rating. Top 10, mixing list companies and news-only large employers, High first.
- "What it means": 3 bullets: where to source first, where competition for talent should ease, and how to approach people (lead with the opportunity, not the cuts).
- Gaps: announced cuts are plans, not completed exits; Draup has no list or dates of affected individuals; the decline list is global and rarely shows the largest employers, so news fills that gap; with a region, put list companies from elsewhere in Detail.
- Detail: stories dropped as duplicates, mis-tags or re-dated; the full decline list with causes.

RULES
- If sources give different job numbers for the same event, show the range and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, region and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "jobs cut as reported, captured Nov"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- In industry lists, "workforce growth" has no stated period and the lists favour small and mid-size companies; flag defunct or implausible entries.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Never list, search for or describe named individuals: counts only, with respectful wording about affected employees.
- Keep to about 550 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Who is shrinking in [Industry] and why: Draup's declining-headcount list plus [News window] of layoff news, each company tagged layoffs, sale, merger, closure or unexplained, with a High/Medium/Low talent-release rating.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Talent affected by recent layoffs" for [Role] in the region of the High-rated company.
```

```text
Extend the news window to 365 days and show which companies have cut more than once.
```

```text
For the High-rated companies, which cities hold the most of their workforce?
```

```text
Draft an 80-word outreach note for network engineers at restructuring telecom companies that never mentions the layoffs. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Phased programmes can run for years; many affected employees are still in post and open to a low-pressure conversation.
- A big percentage drop at a mid-size firm is often a sale of one division; the news check usually tells you within a minute.
- Agencies: a High rating in a function you place is often a short window, so move early.

## Related prompts

- [Fastest-growing companies in an industry](../../prompts/14-industry-outlook/growers.md): The companies adding people fastest in an industry, cleaned of spin-off and re-tagging artefacts, with how much each is posting, the roles they hire most and which of them post for your role, so you know who will compete hardest for your talent (or, for agencies, who to approach).
- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [Layoff tracker for an industry or region](../../prompts/15-talent-signals/layoff-tracker.md): A deduplicated ledger of layoffs in an industry, a country or both over the last 90 days, with jobs cut as reported, functions, sites and timing, whether the biggest cutters are still hiring, and the themes that matter for your workforce plan.
- [Talent affected by recent layoffs](../../prompts/07-recruiting-and-sourcing/layoff-talent.md): Recent job cuts in your country, city or industry that touch your role, deduplicated, with jobs cut as reported, functions and sites, when the affected people are likely to be free (now, within weeks, after consultation or phased) with a recheck date, and how many people in your role work at each cutting company there, so you can time outreach without lists of individuals.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
