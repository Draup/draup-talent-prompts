[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# New roles my rivals started posting

> **For up to 4 rivals: the role themes that appeared in the last 30 days' job postings but not in the 90 days before, or that suddenly doubled, with example titles and any news that explains them.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Monthly, or when you sense a rival is building something new, because new job titles often show up before any news story. Use "Hiring pace alerts for my watch-list" for overall posting volume against each rival's normal, and "Weekly talent sweep of my competitors" for announced events such as cuts, sites and deals. | Talent Acquisition Leader, Recruiter & Sourcer, CHRO & HR Leadership | Everyone | 2–4 min | Company workforce, Hiring demand, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Rivals]` | contosocloud.com, proseware.com, cohosoftware.com |
| `[Place]` | Optional: India |
| `[Function]` | Optional: ER&D |
| `[Windows]` | Optional: last 30 days vs the 90 days before |
| `[Context]` | Optional: we are building a cloud security team in Hyderabad |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitor-hiring analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Rivals: [up to 4 websites, e.g. contosocloud.com, proseware.com, cohosoftware.com — skip if you saved a watch-list with the start-here prompt]
- Place (optional): [one country or metro, e.g. India or Bengaluru; default all locations]
- Function (optional): [e.g. ER&D (engineering and research), Sales & Marketing, IT; default all]
- Windows (optional): [new = last 30 days, compared with the 90 days before; editable default]
- Context (optional): [e.g. "we are building a cloud security team in Hyderabad"]

STEPS
1. Find each rival by website, pick the parent and use Draup's exact name; if the name returned is not the company I meant, retry once by name. Resolve Place and Function to Draup's exact names. Say which names were used.
2. For each rival, pull the top 25 job titles in its postings over the last 30 days, narrowed to Place and Function if given.
3. Group near-identical titles into themes: keep the core role words and drop level codes, team names and product suffixes. Keep themes with at least 3 postings in the 30 days (2 for a metro); single postings never count.
4. For each rival, run one check of the previous 90 days with up to 10 theme phrases as the title filter (same Place and Function). Earlier titles containing those words come back. Label each theme, first match wins:
   - New: no earlier title contains the theme's words.
   - Stepped up: earlier titles exist, but the 30-day count is at least double the earlier monthly average (90-day count ÷ 3).
   - Otherwise routine: drop it.
   Themes past the first 10 are "not checked"; say so.
5. One news search over the last 90 days for the rivals with at least one New theme (centre setups, acquisitions, new units), to find a likely reason.
6. Read across rivals: any theme New or Stepped up at 2 or more rivals is a market move, not one company's plan.

OUTPUT
- Bottom line: 2 sentences: what our rivals started hiring for and what it means for our hiring plan.
- Recommended next step: one action with an owner and a date and the count that justifies it.
- "New roles by rival": Rival | Theme (New or Stepped up) | Postings (last 30 days vs previous 90) | Example title | Likely reason (news, or "no reason found in Draup news"). New first, up to 10 rows.
- "Across rivals": up to 3 bullets on shared themes, each fact → implication for us; write "No shared themes" if none.
- Gaps: postings are job ads, not hires; a title can be new because its wording changed; check recruiter intelligence.
- Detail: each rival's 30-day title list with counts and the routine themes.

RULES
- The theme and Stepped-up thresholds are editable defaults.
- If the same role appears earlier under different wording, it is not New; when unsure, label it "possibly new" and give both titles.
- Under 10 postings for a rival in the 30 days, show the titles only and write "too few to call" for that rival.
- Never turn posting counts into a headcount or team-size estimate.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company, place and function I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, 30 Oct–28 Nov 2026"; "postings, previous 90 days"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings carry no pay and are not headcount.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Rivals] (optional [Place], [Function]), find role themes in Draup job postings from the last 30 days that weren't posted in the 90 days before, or that doubled; give example titles, counts and any news explaining them.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the biggest New theme, run "Talent news on one company" on that rival to see what it is building.
```

```text
Show the same check for Bengaluru only and tell me which themes are local to that city.
```

```text
Which skills do the postings in the top New theme ask for, compared with our own job description for the closest role?
```

```text
Turn the across-rivals themes into three bullets for our monthly talent review. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it on the same rivals each month and keep last month's list; a theme that stays New-then-Stepped-up for two months is usually a real build-out.
- Add a Function when you only compete for one kind of talent; whole-company title lists are dominated by sales and engineering.
- Metro-level title counts are often thin; start with the country, then narrow to a city for the themes that matter.
- Titles at large companies carry team names and level codes; group them by role before deciding something is new.

## Related prompts

- [Hiring pace alerts for my watch-list](../../prompts/15-talent-signals/hiring-pace-alerts.md): For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it.
- [Weekly talent sweep of my competitors](../../prompts/15-talent-signals/weekly-sweep.md): A cleaned, deduplicated read of the last two weeks' layoffs, new sites and centres, senior leadership changes (counts, no names) and deals at your talent competitors, each with a 'so what' for your hiring; or, in phone-screen mode, one screen on up to 4 rivals with their top item, hiring pace and a watch level, plus the actions to take this week.
- [Which rivals are cutting, and who gains](../../prompts/05-talent-competitors/cutting-who-gains.md): One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.
- [Rival hiring for my roles](../../prompts/06-hiring-demand/rival-roles.md): For up to 3 named competitors and up to 3 of your roles in one market: each rival's postings per role this year vs last, a New / Ramping / Steady / Slowing / Not posting label per cell, a recent-quarter turn flag and where your company ranks among them.

*Tested live with Draup for Talent.*

---

[Back to Talent signals](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
