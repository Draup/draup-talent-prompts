[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Who is hiring entry-level talent

> **How much of the market for a role is open to people with 0–2 years' experience, whether that entry-level share is growing or shrinking, and which employers post the most entry-level jobs.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are sizing graduate hiring competition, defending a graduate programme budget, or checking whether junior roles in your field are drying up. Use "Internship and graduate-scheme postings" instead when you care about internships and named graduate schemes rather than all entry-level jobs. Use "Track a rival's graduate hiring" for one named competitor. Use "Early-careers brief for leadership" for a one-page roll-up with pay and pipeline. | Talent Acquisition Leader, DEI & Early Careers, Workforce Planner & People Analytics | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | Manila |
| `[Entry-level band (optional)]` | 0–2 years required |
| `[Context (optional)]` | we plan 25 graduate analysts next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my talent-market analyst for early careers. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire juniors into, e.g. Data Analyst]
- Place: [a metro area or country, e.g. Manila]
- Entry-level band (optional): [years of experience a posting asks for; default 0–2 years (editable default)]
- Context (optional): [e.g. "we plan 25 graduate analysts next year"]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Total postings for the role in the place, last 12 complete months as an explicit date window: add up the industry breakdown, including postings with no industry.
3. Entry-level postings: the same total, limited to postings asking for the entry-level band.
4. Experience profile, same window: the distribution of years required, with its median. Note how many postings state no requirement (step 2 total minus the sum of this distribution).
5. Trend: repeat steps 2 and 3 for the 12 months before. Work out growth for both.
6. Top 15 employers of entry-level postings, leaving out job portals. Merge a company's local legal-entity or development-centre names into its brand where the name makes it plain, and say which. Label each: in-house employer; IT services or consulting; engineering services or EPC; outsourcing or BPO; staffing or recruitment firm; job board (drop job boards); "unclear" if Draup doesn't say.
7. Top 10 entry-level job titles and the top 5 industries for entry-level postings.

OUTPUT
- Bottom line: 2 sentences: how open this market is to juniors and whether that is changing, and what it means for our graduate plan.
- Recommended next step: one action (who does what, by when) and the number behind it.
- "Entry-level market": Measure | Value | Window and unit. Rows: total postings; entry-level postings; entry-level share of all postings; entry-level share of postings that state a requirement; median years required; entry-level growth; total growth.
- "Top entry-level hirers": Company | Entry-level postings, last 12 months | Type. Top 10 after dropping job boards; the rest in Detail.
- Gaps: no applicant volumes, time-to-fill or posted salaries here; check your own graduate offer-acceptance rate and time-to-hire.
- Detail: entry-level titles, entry-level industries, the full years-required distribution.

RULES
- Show both shares: of all postings and of postings that state a requirement. Many postings state none, so the first share understates entry-level openness.
- Call entry-level hiring "shrinking faster than the market" if entry-level growth is 5 or more points below total growth, "outpacing the market" if 5 or more points above, and "in line" otherwise (editable defaults).
- Report growth only when both windows have at least 100 postings (editable default); otherwise show counts only and write "growth not shown" instead of a label.
- Treat outsourcing, BPO and staffing employers as competitors for the same graduates but a different employer pitch; say how many of the top 10 they are.
- Ignore years-required values above 25; they are parsing noise.
- If Context gives a hiring plan, express it as a share of last year's entry-level postings, labelled as a rough market-share check.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "entry-level postings, Nov 2025–Oct 2026"; "share of postings, %"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 450 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Role] in [Place]: what share of postings in the last 12 months ask for 0–2 years, is entry-level hiring growing or shrinking vs the year before, and who are the top 10 entry-level hirers?
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Which skills do the entry-level postings ask for that experienced postings don't?
```

```text
Show junior base pay for this role in the same place.
```

```text
Run the same check for this role in two other cities and rank them by entry-level share.
```

```text
Turn this into three bullet points for our graduate programme budget case.
```

## Tips for better results

- If entry-level postings are falling faster than all postings, junior roles may be being redesigned or automated; it is often worth asking hiring managers what changed.
- Outsourcing and IT-services firms often dominate entry-level demand; a sharper employer pitch for graduates can matter more than a higher offer.
- Use explicit date windows when you repeat this check each quarter so the numbers stay comparable.

## Related prompts

- [Internship and graduate-scheme postings](../../prompts/12-campus-and-early-careers/intern-postings.md): How much of a role's hiring in a place is internships, which employers run the most internships and graduate schemes, and the intern titles they use, with job boards and training providers separated out.
- [Track a rival's graduate hiring](../../prompts/12-campus-and-early-careers/rival-graduate-hiring.md): Whether one competitor is hiring more or fewer juniors than a year ago, measured against its overall hiring, plus the entry-level titles, skills and cities behind the change.
- [Junior vs senior demand for my roles](../../prompts/06-hiring-demand/junior-senior.md): For up to 4 roles in one market: the share of postings open to 0–2 years and the share asking 5+ years, this year vs last, with junior postings' own growth and a signal per role, so you can see whether entry-level demand is shrinking before you set graduate intake.
- [How much experience postings ask for](../../prompts/06-hiring-demand/experience-bar.md): The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `talent_demand_visualize_verticals_v3`, `talent_demand_visualize_min_experience`, `talent_demand_top_companies_v3`, `talent_demand_visualize_job_title_v3`

Status: **tested live**. Prompt id: `campus-entry-level-demand`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
