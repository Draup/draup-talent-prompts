[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# People priorities of our industry's biggest employers

> **The dated HR priorities of your industry's three biggest employers (or three peers you name), grouped into shared themes such as AI upskilling, succession or launch hiring, each with its source month or quarter, what it means for your workforce and the questions it raises for your plan.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Setting next year's HR priorities, preparing a CHRO peer benchmark, or when Draup has no industry-level priorities for your industry. Use "Industry priorities and workforce impact" for industry-wide themes across functions checked against hiring, and "What a company's strategy means for talent" to go deep on one company. | CHRO & HR Leadership, HR Business Partner, Workforce Planner & People Analytics | In-house HR & TA | 2–4 min | Industry ecosystem, Business context |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Life Sciences |
| `[Peers]` | Optional: tailspinbio.com, relebio.com, southridgebio.com |
| `[Context]` | Optional: we are Northwind Health, setting next year's HR priorities |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Peers (optional): [up to 3 company websites, e.g. tailspinbio.com, relebio.com, southridgebio.com; default: the industry's 3 biggest in-house employers]
- Context (optional): [e.g. "we are Northwind Health, setting next year's HR priorities"]

STEPS
1. Resolve [Industry] to Draup's exact name and say which was used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. If [Peers] are given, find each by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If no peers are given, pull Draup's list of the industry's biggest employers and take the top 3 in-house employers, skipping service providers (contract research, contract manufacturing, IT services, staffing), companies mainly in another industry and implausible names; say which you skipped.
3. For each company, pull up to 8 of its Human Resources priorities and keep the 4 newest. Keep the priority name, a one-line summary in your own words, the HR work areas it names (e.g. Talent Acquisition, Learning & Development), the source (earnings call or news) and its month or quarter. Draup lists earnings-call priorities before newer news ones, so sort by date yourself; translate fiscal quarters to calendar months (e.g. April–March FY2027-Q2 = Jul–Sep 2026). Drop priorities older than 18 months (editable default) and say how many.
4. Group the kept priorities into up to 5 themes (e.g. AI upskilling; leadership succession; launch or growth hiring; workforce transitions and redeployment; retention). Status, checked in this order: "Shared" if 2 or more companies have it; "Fading" if its newest evidence is over 12 months old; "Single" otherwise.
5. For each Shared theme, give its workforce implication for us and one question it raises for our own plan.

OUTPUT
- Bottom line: 2 sentences: what our industry's biggest employers are prioritising for their people, and what that means for our HR plan.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Themes across peers": Theme | Companies (newest source date) | Status | What it means for us. Up to 5 rows, Shared first.
- "By company": Company | Priorities kept | Newest source | Main HR work areas. 3 rows.
- "Questions for our leaders": 3 questions that test our plan against these themes.
- Gaps: priorities are Draup's reading of earnings calls and news, not internal HR strategies; a company that says little in public may simply be quiet; check your own engagement, attrition and skills data before acting.
- Detail: every kept priority on one line with company, date and source; dropped and skipped items.

RULES
- Summarise in your own words; never quote descriptions at length and never name individual executives.
- Leave out the technology use cases, tools and vendors attached to each priority: they are generic links, not evidence of what the company does.
- Show the month or quarter on every row; a theme rests on dated evidence or is not shown.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "priority, news, Oct 2026"; "priority, earnings call, 2026-Q3"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- In industry lists, flag defunct or implausible entries.
- Company financial and priority labels follow the company's fiscal calendar.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
HR priorities of the 3 biggest in-house employers in [Industry] (or [Peers]): up to 4 each, dated, grouped into Shared, Single or Fading themes, with what each means for us and 3 questions for our leaders.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add the next 2 biggest in-house employers and update the themes.
```

```text
For the top Shared theme, which roles and skills are those companies posting most for?
```

```text
Run "Industry priorities and workforce impact" to see whether hiring backs these themes.
```

```text
Turn the themes table into a one-slide peer benchmark for our HR leadership team.
```

## Tips for better results

- Peers' earnings-call priorities usually signal where budget is going; news-based ones often signal restructuring.
- Name peers you actually compete with for talent; the biggest employers are not always your closest rivals.
- Re-run quarterly: priorities refresh with each earnings season.

## Related prompts

- [Industry priorities and workforce impact](../../prompts/14-industry-outlook/priorities.md): What companies in an industry are focused on, filtered to HR and the functions you choose, turned into workforce implications (roles, skills, capacity) and checked against whether the industry's hiring by department actually backs them.
- [Industry talent outlook for the board](../../prompts/14-industry-outlook/board-outlook.md): A board-ready industry talent outlook on one page: where the industry sits in the hiring league, its pulse against the whole market, who is growing and shrinking (and why), what peers prioritise for people, three headline messages, the risks to your plan and a slide version.
- [What a company's strategy means for talent](../../prompts/09-workforce-planning/strategy-talent-impact.md): One company's stated priorities (yours, a client's or a rival's) turned into workforce implications: the functions and workloads each priority needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
- [What's on a company's HR agenda](../../prompts/13-company-workforce/hr-agenda.md): A company's HR priorities from earnings calls and news, tagged by theme and dated, checked against its hiring, and compared with the HR priorities typical of its industry.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
