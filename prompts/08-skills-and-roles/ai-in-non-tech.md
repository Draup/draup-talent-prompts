[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# AI skills in non-tech job postings

> **How fast AI is appearing in job postings outside tech: the share of postings mentioning AI terms by business function, this year vs last, plus the titles and skills behind it in the function you choose.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are building an AI-literacy programme, updating competency frameworks for non-technical roles, or briefing leaders on how AI expectations are reaching their teams. Use "AI skills to add to each role" for AI skills in two named roles, "Rising and fading skills for a role" for the full skill shift in one role, and "Automation exposure for a role mix" for which roles are most exposed. | L&D & Skills, HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Location]` | United Kingdom |
| `[Function to drill into]` | Human Resources |
| `[Industry or company]` | Optional: Banking & Financial Services |
| `[AI terms]` | Optional: Generative AI, GenAI, Artificial Intelligence, Machine Learning, LLM, Copilot, ChatGPT |
| `[Context]` | Optional: "designing an AI-literacy programme for Northwind Health's corporate functions" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Location: [country or city, e.g. United Kingdom]
- Function to drill into: [e.g. Human Resources; default: the non-tech function with the biggest rise]
- Industry or company (optional): [e.g. Banking & Financial Services, or a company website]
- AI terms (optional): [default: Generative AI, GenAI, Artificial Intelligence, Machine Learning, LLM, Large Language Model, Copilot, ChatGPT, Prompt Engineering, Agentic AI]
- Context (optional): [e.g. "designing an AI-literacy programme for Northwind Health's corporate functions"]

STEPS
1. Resolve the location (and the industry or company, if given) to Draup's exact names; say which were used. For a company, check the name returned is the company I meant; if not, retry once by name and ask me.
2. Set two explicit windows: Recent = the last 12 complete months; Previous = the 12 months before. Print both.
3. For each window, pull postings by business function twice, with identical filters: once with the AI terms as keywords and once with no keywords (top 20 functions each, job boards left out, plus the industry or company filter if I gave one).
4. AI share = AI-term postings ÷ all postings in that function and window. Change = Recent share minus Previous share (percentage points), plus the ratio Recent ÷ Previous.
5. Separate tech functions (IT, ER&D) from the rest, then rank non-tech functions by Recent share and by change.
6. For the chosen function, pull the top 10 job titles and top 12 skills in AI-term postings (Recent window). Flag recruitment-agency titles and AI products listed as skills.
7. Sanity-check the terms: if one term clearly pulls in unrelated postings, say which and suggest dropping it.

OUTPUT
- Bottom line: 2 sentences: how widespread AI mentions now are outside tech and which function is moving fastest.
- Recommended next step: one action (who does what, by when, e.g. "L&D adds an AI-tools module to the HR advisor curriculum next quarter") and the data point behind it.
- "AI in postings by function": Function | AI share, recent | AI share, previous | Change (points) | AI-term postings, recent. Non-tech functions, top 10 by recent share; IT and ER&D in one footnote line.
- "Inside [Function]": top titles and top skills in AI-term postings, two short lists with counts.
- Gaps: a keyword match means the posting mentions an AI term, not that the job requires AI skills; agency ads and company boilerplate can mention AI; Draup doesn't measure AI use on the job.
- Detail: the full function table for both windows, with and without the AI terms.

RULES
- Don't report a share for a function with fewer than 500 postings in either window (editable default).
- One posting counts once even if it names several terms: never add term counts together.
- A function missing from one window's top 20 is "not in top 20" for that window, never zero.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take skills from job postings (counted), never from a role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators and flag staffing firms. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
In [Location], show the share of job postings mentioning AI terms by business function, last 12 months vs the previous 12, then the top titles and skills in AI-mentioning [Function to drill into] postings. Keep IT and R&D out of the headline.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same view for [Industry] only and compare it with the whole market.
```

```text
Which companies post the most AI-mentioning [Function] roles? Show the top 10, in-house employers first.
```

```text
Turn the top skills in AI-mentioning [Function] postings into a 4-module AI-literacy outline.
```

```text
Show the monthly trend of AI-mentioning postings in [Function] for the last 24 months.
```

## Tips for better results

- Keep the term list short and specific; broad words can pull in unrelated postings.
- Recruitment-agency titles often lead HR results: drill into in-house titles before drawing conclusions for your HR team.
- Compare shares, not raw counts: total postings can fall while the AI share keeps rising.

## Related prompts

- [AI skills to add to each role](../../prompts/08-skills-and-roles/ai-skills-by-role.md): For two named roles, how much of each role's job postings now mention AI (this year vs last) and which AI tools and skills appear often enough to add to its role profile and learning path.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [Fast-growing tech and the skills it needs](../../prompts/14-industry-outlook/tech-skills.md): The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.
- [AI hiring in my industry or company](../../prompts/06-hiring-demand/ai-hiring.md): How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
