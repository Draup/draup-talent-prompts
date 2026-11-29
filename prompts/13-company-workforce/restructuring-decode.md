[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# What a peer's restructuring really cuts

> **What a company's announced job cuts actually hit: reported numbers and dates, which functions' postings fell, which job families and metros lost people, where the leavers are going, and which of your roles are exposed.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| When a peer or rival announces job cuts or a restructuring and a leader asks what it really means for your people and hiring. Use "Spot a hiring freeze or spike" to test whether a company has paused or ramped hiring without a known announcement, "Workforce moves at two peer companies" to set two peers side by side, and "Is a deal's integration under way?" when the cuts follow an acquisition. | HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 4–6 min | News signals, Company workforce, Hiring demand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | bayer.com |
| `[Announced cut (optional)]` | management layers cut, announced Jan 2026 |
| `[Our roles (optional)]` | sales managers, regulatory affairs specialists |
| `[News window (optional)]` | 12 months |
| `[Context (optional)]` | leaders ask if their people will come to market |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my restructuring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. bayer.com]
- Announced cut (optional): [with the month, e.g. "management layers cut, announced Jan 2026"; default: latest in the news]
- Our roles (optional): [e.g. sales managers, regulatory affairs specialists]
- News window (optional): [default 12 months]
- Context (optional): [e.g. "leaders ask if their people will come to market"]

STEPS (about 11 lookups)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. The announcement: news in my window, company as actor: layoffs, restructuring, closures (empty? retry without the company filter, keeping stories naming it). Per story: date, jobs as reported, functions, places. Reference month = my announced cut's month, else the largest reported cut, else the newest; none: say so; use 6 months ago.
3. Postings by business function (top 8, monthly, last 12 months). Per function: average per complete month before vs after the reference month (skip partial edge months). Under 3 complete months on a side: first 3 vs last 3, and say so.
4. People tracked: monthly talent flow, 24 months ending about 3 months ago: hires, exits, people tracked. Compare the 6 months before the reference month with the latest 6.
5. Job families: for the company's top 3, people tracked at the start and end of the 24 months.
6. Places: talent flow by metro, latest window, the 8 with the largest net loss.
7. Where leavers go: destinations by exits, latest window, top 15, minus its own units and parent (flagged or same brand) and flagged one-way bulk moves (hundreds out, almost none back); keep the top 8.
8. Cut profile per function (first match wins; editable defaults):
   - "Cut": postings down 25%+ and its closest job family fell 3%+.
   - "Paused": postings down 25%+, no family fall yet.
   - "Growing": postings up 25%+.
   - "Protected": everything else.
   Under 20 postings a month on average: add "small base".
9. Our exposure: per role I named, "Exposed" if its function is Cut or Paused and its family or metro lost people; "Watch" if one; else "Not visible".

OUTPUT
- Bottom line: 2 sentences: what the cut really hits versus what was announced, and what it means for us.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Announced vs visible": Function | Postings a month, before → after | Cut profile | Closest family, tracked start → end. Top 8.
- "Leaving and going": 3 lines: biggest metro losses; top 5 outside destinations; my roles' exposure.
- Gaps: a recent cut may not show in flow yet; Draup can't see severance, voluntary exits or work moved to vendors.
- Detail: monthly postings and flow; destinations; news kept and dropped.

RULES
- Compare reported job numbers only with each other, never with people Draup tracks.
- Postings that fell before the reference month: say when (earlier cut or seasonal).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings cover about the last 12 months; the first and last months are partial; they carry no pay.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- News: state the window (12 months here). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Decode [Company]'s announced cuts: reported jobs and dates, function postings before vs after, job families and metros losing people, where leavers go, which of [Our roles] are exposed, and one action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the function marked "Cut", which job titles fell most in postings? Top 8, before vs after the reference month.
```

```text
Which metros near our sites lost the most of [Company]'s people? Top 5 with hires, exits and net.
```

```text
Run "Recruit from one target company" for [Company] in profile-only mode for our most exposed role.
```

```text
Write a 120-word note for our business leaders on what this restructuring means for our hiring and retention. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Announcements often run months ahead of the data: if postings already fell but people tracked hasn't, the exits are usually still to come.
- Leavers going to one or two outside employers in bulk often mark a sale or spin-out, not a market of available talent.
- A cut that spares a function's postings is often a reshaping, not a retreat: check which titles are still advertised.

## Related prompts

- [Spot a hiring freeze or spike](../../prompts/13-company-workforce/freeze-or-spike.md): A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.
- [Workforce moves at two peer companies](../../prompts/13-company-workforce/peer-moves.md): A side-by-side brief on two (optionally three) peer companies: net talent flow and data coverage, which functions' postings are rising or falling, the newest HR priority and reported cuts or openings, a verdict for each and what it means for you.
- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- [Is a rival growing or shrinking?](../../prompts/05-talent-competitors/workforce-trend.md): A 24-month view of one rival's hires, exits and tracked workforce, with spike and freeze months flagged, matched against layoff and restructuring news, and what it means for recruiting from them.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`get_account_id`, `build_news_filters_v3`, `get_signal_news_v3`, `accounts_hiring_demand_category_v3`, `accounts_talent_flow_workforce_trends_v3`, `get_talent_flow_job_family_suggestions`, `accounts_talent_flow_insights_locations_v3`, `accounts_talent_flow_insights_companies_v3`

Status: **tested live**. Prompt id: `company-restructuring-decode`.

</details>

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
