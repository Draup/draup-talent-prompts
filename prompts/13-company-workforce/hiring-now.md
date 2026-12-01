[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What a company is hiring for now

> **The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A company's job ads are suddenly everywhere, before targeting its people, or to understand a client's or rival's open roles. Use "Spot a hiring freeze or spike" to judge whether its hiring is speeding up or stopping, and "Decode a company's job ads" to read the ads for one role in depth. | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner | Everyone | 2–4 min | Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | fabrikamgoods.com |
| `[Country]` | Optional: India |
| `[Function]` | Optional: IT |
| `[Context]` | Optional: they opened a tech hub near our office |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikamgoods.com]
- Country (optional): [e.g. India; default: all countries]
- Function (optional): [e.g. IT, Sales & Marketing, Supply Chain; default: all]
- Context (optional): [e.g. "they opened a tech hub near our office"]

STEPS
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me. Use Draup's exact name from then on.
2. Pull job postings and metro areas for the last 12 months, globally and, if I gave one, in my country; apply my country to every later step.
3. Pull postings by business function (top 8) and by work area (top 8), each with monthly counts. Compare the last 3 complete months with the monthly average, leaving the partial first and last months out.
4. Pull the top 25 job titles, narrowed to my function if given. Clean them: merge seniority and grade variants (senior, lead, I, II, 1, 2) and store- or shift-level variants into one role; drop junk titles (department lists, locations, "job description summary"). Label each role "frontline or hourly" or "professional".
5. Give each role a pattern from its monthly counts: "burst" if more than half its postings fall in one month (bulk or seasonal requisitions), "rising" if the last 3 complete months run 20% or more above its monthly average, otherwise "steady" (editable defaults).
6. Pull the company's sites for my function (none given: the top function from step 3 that Draup's site list covers, since the all-functions list repeats metros and misses big ones): one row per metro, ranked by postings in the last 12 months, with the site tag (HQ, capability centre, new site) and Draup-tracked site workforce.
7. Pull the top 12 skills in the company's postings, narrowed to my function if given.

OUTPUT
- Bottom line: 2 sentences: what they are hiring for right now and where, and what it means for my recruiting (competition for the same people, or a window while they slow down).
- Recommended next step: one action with an owner and a date, and the number behind it.
- "What they're hiring for": Role | Type | Postings (12 months) | Last 3 months vs average | Pattern. Top 10, professional roles first unless I asked for frontline roles.
- "Where": Metro | Postings (12 months) | Site tag | Tracked site workforce. Top 8.
- "Skills they ask for": one line, top 10 skills with posting counts.
- Gaps: postings show intent, not hires; unposted roles are invisible; one opening can be posted many times.
- Detail: function and work-area tables; country totals; the exact windows.

RULES
- A role needs at least 20 postings in 12 months to get a pattern label (editable default); smaller roles go in Detail.
- If more than half of the top titles are frontline or hourly, say so in the Bottom line and pull the top 15 titles in the largest professional function to show separately.
- Site workforce is Draup-tracked and often undercounts the HQ; use it to label sites, never as headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, function and place to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, last 3 complete months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates; the first and last months are partial. Merge duplicate titles before ranking. Company job postings carry no pay.
- Site figures are Draup-tracked site workforce, not official headcount.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
What is [Company] hiring for now (optional [Country], [Function])? Top 10 merged roles with 12-month and last-3-month postings and a pattern (burst, rising, steady), top 8 hiring metros with site tags, top skills, one recruiting action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the top 10 roles for [Country] only and tell me which ones differ from the global list.
```

```text
For the top professional role, run "Decode a company's job ads" so I can see how they describe it.
```

```text
Which of these roles are also being hired by [Rival company], and who posts more?
```

```text
Draft a 120-word outreach message to people in the top role at [Company], using the skills their ads stress. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Retailers, hospitals and logistics firms post frontline roles in seasonal waves; the burst label stops one busy month from looking like a trend.
- Add a function to cut through frontline volume: corporate and technology roles are often a small share of a large employer's postings.
- Titles come back as Draup's cleaned lowercase versions; merging grades (I, II, senior) usually reveals that a few core roles drive most of the demand.

## Related prompts

- [Spot a hiring freeze or spike](../../prompts/13-company-workforce/freeze-or-spike.md): A verdict on whether a company is freezing, spiking, recovering or cutting while it hires, backed by monthly postings, year-on-year change, the functions moving, hires and exits against a year ago, and dated layoff news.
- [Decode a company's job ads](../../prompts/13-company-workforce/job-ads.md): How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.
- [What top employers' job ads ask for](../../prompts/06-hiring-demand/read-jds.md): A side-by-side read of recent real job descriptions from 2–3 top employers for one role: years asked, must-haves, tools, scope and selling points, set against the skills the whole market asks for.
- [Is a rival targeting our team?](../../prompts/05-talent-competitors/targeting-our-team.md): An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
