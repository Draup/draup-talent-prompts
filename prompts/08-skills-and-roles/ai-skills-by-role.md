[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# AI skills to add to each role

> **For two named roles, how much of each role's job postings now mention AI (this year vs last) and which AI tools and skills appear often enough to add to its role profile and learning path.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are updating role profiles, competency frameworks or learning paths for specific roles and need to know which AI skills to add. Use "AI skills in non-tech job postings" to compare AI mentions across whole functions, and "Rising and fading skills for a role" for every skill shift in one role, not only AI. | L&D & Skills, HR Business Partner, Talent Acquisition Leader | Everyone | 2–4 min | Roles & skills, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Roles]` | Marketing Manager, Financial Analyst |
| `[Location]` | United States of America |
| `[AI terms]` | Optional: Generative AI, ChatGPT, Copilot, Prompt Engineering |
| `[Context]` | Optional: "updating Contoso Retail's role profiles and learning paths for 2027" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Roles: [2 per pass, e.g. Marketing Manager, Financial Analyst]
- Location: [country or city, e.g. United States of America]
- AI terms (optional): [default: Generative AI, GenAI, Artificial Intelligence, Machine Learning, LLM, Large Language Model, Copilot, ChatGPT, Prompt Engineering, Agentic AI]
- Context (optional): [e.g. "updating Contoso Retail's role profiles and learning paths for 2027"]

STEPS
1. Resolve the roles and location to Draup's exact names; say which were used.
2. Windows: Recent = the last 12 full months; Previous = the 12 before. Print both.
3. For each role and window, count all postings and postings mentioning any AI term (the total across all industries, job boards left out, identical filters). AI share = AI-term postings ÷ all postings. Change = Recent minus Previous share (points) and the ratio Recent ÷ Previous.
4. For each role, Recent window only, pull the top 25 skills in its AI-term postings. Keep AI skills and AI tools (e.g. ChatGPT, Generative AI, Prompt Engineering); drop the role's ordinary skills. Flag a tool a term may have pulled in wrongly (e.g. a coding assistant matched by "Copilot" in a non-coding role) and keep it out of the verdicts. Skill share = its postings ÷ the role's Recent total postings.
5. Role verdict, first match wins (editable defaults):
   a. Too thin: under 500 postings in either window; rerun once at country or global level and label it.
   b. Mainstream: AI share 10%+.
   c. Emerging: AI share 3–9.9%.
   d. Early: under 3%.
6. Skill verdict per role, first match wins (editable defaults): Flagged (step 4); Add to profile = skill share 1%+; Watch = 0.3–0.99%; Not yet = under 0.3%.
7. Sanity-check the terms: if one term clearly pulls in unrelated postings, say which and suggest dropping it.

OUTPUT
- Bottom line: 2 sentences: how far AI has reached each role's postings and the one AI skill to add to profiles first.
- Recommended next step: one action (who does what, by when, e.g. "the L&D lead adds a generative-AI tools unit to the marketing path next quarter") and the share behind it.
- "AI in each role's postings": Role | AI share, recent | AI share, previous | Change (points) | Verdict.
- "AI skills to add": Skill | Role | Postings, recent | Skill share | Verdict. Up to 10 rows, Add to profile first.
- Gaps: a term match means the posting mentions AI, not that the job requires it; company boilerplate can mention AI; Draup doesn't measure AI use on the job; check with role owners which tools you license.
- Detail: both windows' counts per role, every AI item considered, flagged items.

RULES
- One posting counts once even if it names several terms: never add term counts together.
- Compare shares, never raw counts, across roles and windows: total postings move with the market.
- A skill outside the top 25 is "not in top 25", never zero.
- If IT-services, consulting and staffing employers hold over half a role's AI-term postings but under a third of its postings (editable default), show both AI shares, base the verdict on the one without them and say why: their postings often carry AI wording from company descriptions.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Take a role's skills from job postings (counted), never from the role description's skill list.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators. Growth = this 12 months vs the previous 12, from two explicit windows.
- Keep to about 500 words including tables, at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles] in [Location], show the share of job postings mentioning AI, last 12 months vs the previous 12, and which AI tools and skills appear often enough to add to each role's profile.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for [Third role] and [Fourth role].
```

```text
Draft the AI section of the [Role] profile from the Add-to-profile skills, with the share behind each line.
```

```text
Which companies in [Location] post most for [Role] with AI terms? In-house employers first, staffing firms flagged.
```

```text
Write a short note for role owners on the AI skills to add this year. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Keep the AI terms specific: bare "AI" or "ML" often match unrelated words.
- Tool names (a chat assistant, a copilot) usually show up before broad skills; a profile can name the skill and list tools as examples.
- Run the check once a year with the same terms so the shares stay comparable.

## Related prompts

- [AI skills in non-tech job postings](../../prompts/08-skills-and-roles/ai-in-non-tech.md): How fast AI is appearing in job postings outside tech: the share of postings mentioning AI terms by business function, this year vs last, plus the titles and skills behind it in the function you choose.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [AI skills asked for in my roles](../../prompts/06-hiring-demand/ai-skills-roles.md): For up to 3 roles in one market: the share of postings that ask for AI, machine-learning or large-language-model skills this year vs last, a Mainstreaming / Growing / Flat / Fading label per role, and the employers leading AI-flavoured hiring for those roles.
- [Fast-growing tech and the skills it needs](../../prompts/14-industry-outlook/tech-skills.md): The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
