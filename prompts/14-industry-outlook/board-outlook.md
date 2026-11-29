[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Industry talent outlook for the board

> **A board-ready industry talent outlook on one page: where the industry sits in the hiring league, its pulse against the whole market, who is growing and shrinking (and why), what peers prioritise for people, three headline messages, the risks to your plan and a slide version.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a board, people-committee or ExCo meeting that needs the outside view of your industry's talent market. Use "Industry talent snapshot" for a working analyst view with fuller lists, and "Board brief on a talent market" when the board question is about specific roles and locations. | CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 6–10 min | Hiring demand, Industry ecosystem, News signals, Business context |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Life Sciences |
| `[Country for hiring figures (optional)]` | Germany |
| `[Decision the board faces (optional)]` | approve 120 new R&D hires next year |
| `[Context (optional)]` | we are Northwind Health, a hospital group with a growing diagnostics arm |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my people-strategy adviser preparing a board paper. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Country for hiring figures (optional): [full country name, e.g. Germany; default: global]
- Decision the board faces (optional): [e.g. "approve 120 new R&D hires next year"]
- Context (optional): [e.g. "we are Northwind Health, with a diagnostics arm"]

STEPS
1. Resolve [Industry] and the country to Draup's exact names and say which were used. Use a top-level industry (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. League position: job postings by industry, 12 most recent full months and the 12 before (job portals excluded; country if given). In each window, the market baseline sums industry-tagged rows, excluding unassigned postings and Professional Services (mostly recruiters and job boards). Give the industry's postings, change, change against the market (points), share and rank by size.
3. Biggest employers: Draup's list for the industry; top 5 in-house, flagging service providers and implausible names.
4. Growers: Draup's fastest-growing list; drop previous headcount under 100 or growth above 150% (editable defaults); top 5 by people added, tagged by segment where clear (e.g. broker, health plan).
5. Shrinkers and cuts: Draup's fastest-shrinking list (top 5 by people lost) and the industry's layoff news, last 90 days (country if given). Tag each: layoffs, sale or merger, or unexplained.
6. Priorities: Draup's industry priorities for Human Resources. If none, say so and pull the Human Resources priorities of the 2 biggest in-house employers (newest first, dated), labelled company priorities.

OUTPUT
- Bottom line: 2 sentences: is the industry's talent market tightening or loosening, and what it means for the board's decision.
- Recommended next step: the decision or action to ask the board for, and the single data point that justifies it.
- "Three headline messages": one sentence each, with one figure and its window.
- "Exhibit": Measure | Value | Window or source. Up to 8 rows: postings, change vs market, share and rank; top 3 growers (people added); top 3 shrinkers or cuts with cause; top 2 people priorities.
- "Risks to our plan": 3 bullets: rising competition for talent, talent being released, peer priorities we lack.
- "Slide version": a conclusion title (12 words or fewer), 3 bullets of 15 words or fewer, the 4 key exhibit rows and a source line with windows.
- Gaps: company lists have no country filter or stated period; postings are demand, not hires; industry priorities are undated.
- Detail: full figures, flagged rows and dropped news items.

RULES
- Market read, checked in this order (editable defaults): "Outperforming" if the industry's posting change beats the market's by 3 points or more; "Underperforming" if it trails by 3 points or more; "In line" otherwise. Over 30% of all postings unassigned: say industry figures cover only part of the market.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every industry, country and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "Draup-tracked workforce, current"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Growth = this 12 months vs the previous 12, from two explicit windows.
- In industry lists, flag defunct or implausible entries; growth lists have no stated period.
- News: state the window. The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Company financial and priority labels follow the company's fiscal calendar.
- Keep to about 600 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Board outlook for [Industry]: hiring league position and change vs market, biggest employers, top growers by people added, shrinkers with causes, people priorities, three headlines, risks and a slide version.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the slide version into speaker notes of about 120 words.
```

```text
Run "Fastest-growing companies in an industry" for the top grower's roles and add one line to the risks.
```

```text
Repeat the exhibit for [Second country] and show the two side by side.
```

```text
Draft a 150-word cover note to the board chair summarising the outlook. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Boards usually remember one number per message; choose the figure that best supports the decision you are asking for.
- Read the industry against the whole market first: a falling industry can still be gaining share when overall hiring cools.
- Refresh the outlook each quarter with the same inputs so the board sees movement, not just a snapshot.

## Related prompts

- [Industry talent snapshot](../../prompts/14-industry-outlook/snapshot.md): A one-page view of an industry's talent market: hiring volume and its change against the whole market, the biggest employers and biggest posters, the growers and shrinkers adding or losing the most people, the startups to watch and the departments hiring most.
- [People priorities of our industry's biggest employers](../../prompts/14-industry-outlook/peer-priorities.md): The dated HR priorities of your industry's three biggest employers (or three peers you name), grouped into shared themes such as AI upskilling, succession or launch hiring, each with its source month or quarter, what it means for your workforce and the questions it raises for your plan.
- [Board brief on a talent market](../../prompts/17-executive-briefings/board-market-brief.md): A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- [Industry shifts that change our plan](../../prompts/09-workforce-planning/industry-shifts.md): The headwinds and tailwinds in your industry for up to 3 critical roles: which industries are taking a bigger share of job postings for those roles, which companies in your industry are growing or shrinking, and recent layoffs that release talent, each turned into a plan adjustment.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `talent_demand_visualize_verticals_v3`, `ecosystem_get_vertical_organization_top_employers`, `ecosystem_get_organization_increasing_workforce`, `ecosystem_get_organization_decreasing_workforce`, `get_signal_news_v3`, `ecosystem_get_vertical_key_priorities`, `get_account_priorities_v3`

Status: **tested live**. Prompt id: `industry-board-outlook`.

</details>

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
