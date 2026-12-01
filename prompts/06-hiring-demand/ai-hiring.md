[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# AI hiring in my industry or company

> **How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Answering board or CHRO questions on AI talent, benchmarking a company's AI hiring against its industry, or planning AI upskilling. Use "Which industries hire for a skill" to see AI demand across all industries, "AI skills in non-tech job postings" for AI terms by department, and "Skills employers ask for in postings" for the skills in one AI role; use "AI skills asked for in my roles" for the AI share inside your own roles. | CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics, L&D & Skills | In-house HR & TA | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Market]` | United States of America |
| `[Company]` | Optional: a peer, e.g. fabrikaminsurance.com |
| `[AI terms]` | Optional: Generative AI, Machine Learning, LLM, Agentic AI |
| `[Context]` | Optional: the board asked how our AI hiring compares with peers such as The Hartford |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my AI-workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Market: [a country or metro, e.g. United States of America]
- Company (optional): [website of a peer or your own company, e.g. fabrikaminsurance.com as a peer]
- AI terms (optional): [default: Artificial Intelligence, Generative AI, GenAI, Agentic AI, AI Agent, Machine Learning, Large Language Model, LLM, Natural Language Processing, Computer Vision, MLOps, Prompt Engineering]
- Context (optional): [e.g. "the board wants our AI hiring vs peers"]

STEPS
1. Resolve [Industry], [Market] (a metro or full country name) and, by website, [Company] to Draup's exact names; say which you used. For the company, use the parent, reject similar-sounding companies Draup suggests, and if a different organisation comes back, retry once by name, show both and ask me.
2. AI postings: count postings mentioning any AI term at employers whose main industry is [Industry], in [Market], for the 12 most recent complete months and the 12 before, job portals excluded. Never add bare "AI" or "ML": they match unrelated text.
3. All postings: the same count without the AI terms, for both windows. AI share = AI postings ÷ all postings; report its change in percentage points.
4. Departments and roles (latest 12 months of AI postings): the departments and top 12 job titles. Group titles (data science, ML or AI engineering, data engineering, software engineering, product, other); flag an oddly specific title far above its neighbours as a possible repeated posting.
5. Employers: the top 15 for AI postings (latest 12 months); keep 8 after cleaning.
6. If I gave a company: its AI and all-posting counts (filtered by company, not industry; latest 12 months only), AI share vs the industry's, and top 3 AI departments.
7. Sense check: keywords match boilerplate too; if departments are mostly non-technical or titles unrelated, call the count likely inflated.

OUTPUT
- Bottom line: 2 sentences: how AI-intensive and fast-changing the industry's hiring is, where the company stands, and what it means for me.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "AI hiring at a glance": Measure | Industry | Company. Rows: AI postings (last 12 months); all postings; AI share; AI postings change vs prior 12 months; top AI department.
- "Who is hiring AI talent": Employer | AI postings (last 12 months) | Type. Top 8.
- "Roles behind it": title groups with postings, in 2–3 lines.
- Gaps: Draup doesn't show AI pay premiums, current employees' AI skills or hires; check your AI requisitions and skills data.
- Detail: the top 12 titles and the department table.

RULES
- Growth labels (editable defaults; first match wins): no base (under 30 prior-year AI postings); strong above +50%; growing above +10%; flat down to −10%; otherwise falling.
- Benchmark a company only with 100+ AI postings in 12 months (editable default); otherwise say so.
- Show AI share to one decimal; never round under 1% to zero.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, place and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "AI-mentioning postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Company job postings carry no pay; never infer AI salaries.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
AI hiring in [Industry] in [Market]: postings mentioning AI terms, their share of all postings, growth vs prior 12 months, departments, top titles and top employers; compare [Company] with the industry.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for two peer companies and rank all three by AI share of postings.
```

```text
Which skills do the AI postings in this industry ask for most? Use "Skills employers ask for in postings" for the top AI role.
```

```text
Turn this into a 5-bullet board update on our AI hiring versus the industry.
```

```text
Show the AI postings trend month by month for the last 24 months.
```

## Tips for better results

- Keep the AI terms specific; short terms like "AI" pick up unrelated text and inflate the count.
- AI share of postings is easier to compare across companies of different sizes than raw AI posting counts.
- If one oddly specific title tops the list, it is often one employer reposting the same role; check before quoting it to leaders.

## Related prompts

- [Which industries hire for a skill](../../prompts/06-hiring-demand/industries.md): Where demand for a skill comes from: postings by industry with each industry's share and change on last year, the departments asking for it, and the top employers in the industries that matter most.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [AI skills in non-tech job postings](../../prompts/08-skills-and-roles/ai-in-non-tech.md): How fast AI is appearing in job postings outside tech: the share of postings mentioning AI terms by business function, this year vs last, plus the titles and skills behind it in the function you choose.
- [Which industries are hiring more](../../prompts/14-industry-outlook/league-table.md): Every industry ranked by job postings in a country or worldwide, with its change on last year, its change against the whole market and its share of postings, so you can see where hiring demand, and competition for talent, is moving.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
