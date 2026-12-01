[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What's on a company's HR agenda

> **A company's HR priorities from earnings calls and news, tagged by theme and dated, checked against its hiring, and compared with the HR priorities typical of its industry.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a people-strategy offsite, when a peer announces an HR programme, or to anticipate a client's HR needs. Use "A company's HR tech stack" for the systems behind the agenda, "What a company's strategy means for talent" for the whole business strategy, not just HR, and "How a company's job mix is shifting" to see which job families are actually growing or shrinking. | HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 2–4 min | Business context, Industry ecosystem, Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | contosoconsumer.com |
| `[Lens]` | Optional: retention |
| `[Why I'm looking]` | Optional: benchmark for our people strategy |
| `[Context]` | Optional: they compete with us for store managers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. contosoconsumer.com]
- Lens (optional): [e.g. retention, reskilling, talent acquisition, rewards; default: all]
- Why I'm looking (optional): [e.g. "benchmark for our people strategy"]
- Context (optional): [e.g. "they compete with us for store managers"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name. Note its primary industry.
2. Pull all its Human Resources priorities (up to 10): name, what it aims to achieve (one line), HR work areas, source (earnings call or news) and quarter or month. Earnings-call priorities come first in Draup's list even when older, so re-sort by date, dating a fiscal quarter by its last calendar month.
3. Pull Draup's priorities for the company's primary industry and keep only the Human Resources ones.
4. Evidence check, last 12 months: the company's postings by business function (top 6) and Human Resources postings by work area (top 6), each with monthly counts, plus the spread of minimum experience across its postings. Match each priority to the function or role group it names (e.g. AI hires → IT postings; entry-level programmes → the share of postings stating experience that ask for 0-1 years; HR operations → HR work areas), not to HR's own hiring by default.
5. Tag each company priority with one theme: retention and engagement; reskilling and internal mobility; talent acquisition and expansion; pay and rewards; leadership and succession; workforce reduction or realignment; HR operations and technology. With a lens, keep matching priorities first.
6. Give each priority one evidence label from step 4 (first match wins; editable defaults): "contradicted" (an expansion priority while related postings fell 25% or more, last 3 complete months vs the 3 before); "reduction not yet visible" (a cut or realignment priority while the affected function's postings hold or rise); "backed by hiring" (related postings exist and are flat or rising); otherwise "not visible in postings".
7. Compare with the industry list: themes shared, themes unique to the company, industry themes missing from its agenda.

OUTPUT
- Bottom line: 2 sentences: the 2-3 themes that dominate the agenda and what they mean for my reason for looking.
- Recommended next step: one action with an owner and a date (e.g. "Rewards lead reviews our store-manager incentive against theirs before the pay round"), tied to one dated priority.
- "HR agenda": Priority (short) | Theme | Source and date | Evidence. Up to 8: priorities matching my lens first, then newest first.
- "Versus the industry": three lines: shared, unique, missing.
- Gaps: priorities are Draup's summaries of earnings calls and news, not internal plans; check the original call or article before quoting; Draup has no budget or headcount behind each priority.
- Detail: industry HR priorities; function and HR work-area postings with monthly counts; the experience spread.

RULES
- A news-only priority older than 12 months is "may be stale" (editable default).
- Never show the technology use cases Draup attaches to priorities; they are generic.
- Label workforce reduction or realignment priorities plainly, and give any job numbers as reported.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and industry to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "earnings call, [fiscal quarter]"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Priority quarters follow the company's fiscal calendar; say when a quarter label runs ahead of the calendar year.
- Job postings cover about the last 12 months; the first and last months are partial. Company job postings carry no pay.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
What's on [Company]'s HR agenda (optional [Lens])? Up to 8 HR priorities with theme, source and date, whether hiring backs each one, and how the agenda compares with its industry's HR priorities; one action for [Why I'm looking].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same agenda for [Peer 1] and [Peer 2] and show which themes all three share.
```

```text
For the top priority, which roles and locations is [Company] hiring for that support it?
```

```text
Which HR systems does [Company] use for the areas in its top two priorities? Run "A company's HR tech stack" focused on them.
```

```text
Turn this into a one-page peer benchmark for our people-strategy offsite. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Earnings-call priorities carry more weight than single news stories: leaders said them to investors.
- "Not visible in postings" is common for retention, rewards and HR-operations priorities, because they rarely need new hires; it is not proof the work isn't happening.
- The industry comparison is most useful for spotting what peers talk about that this company doesn't.

## Related prompts

- [A company's HR tech stack](../../prompts/13-company-workforce/hr-tech-stack.md): The HR systems Draup detects at a company, cleaned and grouped by area (core HR, recruiting, learning, payroll, rewards, engagement, service delivery), with the likely main platform per area, recent additions, checks on named products and its recruiting vendors.
- [How a company's job mix is shifting](../../prompts/13-company-workforce/job-mix.md): Which job families at a company gained or lost share of its workforce over 24 months, measured against the company's own growth, with a check against what its postings say now, so you can see (for example) operations shrinking while technology and data grow.
- [What a company's strategy means for talent](../../prompts/09-workforce-planning/strategy-talent-impact.md): One company's stated priorities (yours, a client's or a rival's) turned into workforce implications: the functions and workloads each priority needs, whether job postings back it up, and which roles to grow, hold, retrain or watch.
- [Industry priorities and workforce impact](../../prompts/14-industry-outlook/priorities.md): What companies in an industry are focused on, filtered to HR and the functions you choose, turned into workforce implications (roles, skills, capacity) and checked against whether the industry's hiring by department actually backs them.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
