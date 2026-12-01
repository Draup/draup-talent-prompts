[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# AI skills asked for in my roles

> **For up to 3 roles in one market: the share of postings that ask for AI, machine-learning or large-language-model skills this year vs last, a Mainstreaming / Growing / Flat / Fading label per role, and the employers leading AI-flavoured hiring for those roles.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Deciding whether to add AI skills to job ads, intake briefs or upskilling plans for roles you already hire (engineering, data, analytics and beyond). Use "AI hiring in my industry or company" for AI hiring across an industry or one company, "AI skills in non-tech job postings" for AI terms by department, and "Skills employers ask for in postings" for the full skill list of one role. | Talent Acquisition Leader, Workforce Planner & People Analytics, L&D & Skills | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Data Engineer, Software Development Engineer, DevOps Engineer |
| `[Market]` | Toronto |
| `[AI terms]` | Optional: Generative AI, GenAI, LLM, Large Language Model, Machine Learning, Artificial Intelligence, Agentic |
| `[Context]` | Optional: we are rewriting our engineering job ads for 2027 |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-market analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [up to 3, e.g. Data Engineer, Software Development Engineer, DevOps Engineer]
- Market: [one city, metro or country, e.g. Toronto]
- AI terms (optional): [default: Artificial Intelligence, Generative AI, GenAI, Agentic AI, Machine Learning, Large Language Model, LLM, Natural Language Processing, Computer Vision, MLOps, Prompt Engineering]
- Context (optional): [e.g. "rewriting our engineering job ads for 2027"]

STEPS
1. Resolve each role and [Market] to Draup's exact names (a metro such as "Toronto Area, Canada", or a full country name), using the nearest role where a title isn't a Draup role. Say which names you used. First pass: 3 roles (8–10 lookups).
2. Per role, all postings: monthly postings for the 24 most recent complete months, re-sorted by date; sum the last 12 and the 12 before.
3. Per role, AI postings: the same monthly series limited to postings mentioning any AI term (one lookup covers both windows). AI share = AI postings ÷ all postings, per window; report the change in percentage points and AI postings' own growth %.
4. Employers, all roles together: the top 15 for AI-term postings, latest 12 months, job portals excluded. Drop job boards still listed, merge name variants, tag in-house, IT services or consulting, or staffing; keep 8.
5. Label per role, first match wins (editable defaults): No base = under 30 AI postings in the previous 12 months; Mainstreaming = share up 5+ points; Growing = up 1–4.9 points; Flat = between −1 and +1 point; Fading = down more than 1 point.
6. Sense check: the terms also match company boilerplate ("we use machine learning to…"). If a role whose title isn't AI-related shows an AI share above 50%, or one employer is far above its neighbours, call the share possibly inflated.

OUTPUT
- Bottom line: 2 sentences: how far AI skills have reached my roles and which role is moving fastest, and what that means for our job ads or upskilling.
- Recommended next step: one action (who, by when) and the figure behind it.
- "AI share by role": Role | All postings (last 12 months) | AI share, last 12 vs prior 12 (change in points) | AI postings growth | Label. Sorted by AI share.
- "Who leads AI-flavoured hiring": Employer | AI postings (last 12 months, my roles) | Type. Top 8.
- Gaps: a term match shows a posting mentions AI, not that it requires it; no AI pay premium or employee skills here. Check your own job ads and skills data.
- Detail: monthly AI and all-posting counts per role.

RULES
- Never add bare "AI" or "ML" as terms: they match unrelated text.
- Thin role = under 300 postings in the latest 12 months (editable default): label directional, never ranked first.
- Show AI share to one decimal; never round under 1% to zero.
- Staffing and IT-services firms often post for clients: never name one as the end employer.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings mentioning an AI term, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] (up to 3) in [Market]: share of postings asking for AI, machine-learning or LLM skills, last 12 months vs prior 12, a label per role, and the top employers for AI-flavoured postings in those roles.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the same AI share for postings asking 0–2 years versus 5+ years: is AI a senior-only ask?
```

```text
For the role with the highest AI share, list the AI-related skills that appear most often in its postings.
```

```text
Add a 4th role and update the table.
```

```text
Draft three lines for our job ad on the AI skills to ask for, using only these figures. Check your Draup licence before publishing Draup data externally.
```

```text
Run the same roles in a second market and tell me whether the AI shift is local or general.
```

## Tips for better results

- Use specific terms (Generative AI, LLM, Machine Learning); short terms such as AI also match words like "maintain".
- IT-services firms often lead AI-flavoured postings in engineering roles; the in-house employers lower down are usually the better benchmark for your own job ads.
- A rising share with falling total postings means AI is becoming a filter, not a growth driver: worth raising with hiring managers.
- Re-run every six months with the same terms, so the change in points stays comparable.

## Related prompts

- [AI hiring in my industry or company](../../prompts/06-hiring-demand/ai-hiring.md): How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.
- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [AI skills in non-tech job postings](../../prompts/08-skills-and-roles/ai-in-non-tech.md): How fast AI is appearing in job postings outside tech: the share of postings mentioning AI terms by business function, this year vs last, plus the titles and skills behind it in the function you choose.
- [AI skills to add to each role](../../prompts/08-skills-and-roles/ai-skills-by-role.md): For two named roles, how much of each role's job postings now mention AI (this year vs last) and which AI tools and skills appear often enough to add to its role profile and learning path.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
