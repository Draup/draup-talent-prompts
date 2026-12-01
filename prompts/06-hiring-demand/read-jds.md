[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# What top employers' job ads ask for

> **A side-by-side read of recent real job descriptions from 2–3 top employers for one role: years asked, must-haves, tools, scope and selling points, set against the skills the whole market asks for.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before an intake meeting or when writing your own job ad, to see how other employers pitch and scope the role. Use "Skills employers ask for in postings" for counted, market-wide skills, "Who is hiring this role most" to choose which employers to read, and "Decode a company's job ads" to go deep on one company. | Recruiter & Sourcer, Talent Acquisition Leader, HR Business Partner | Everyone | 4–6 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Product Manager |
| `[Market]` | Bengaluru |
| `[Employers]` | Optional: fabrikamgoods.com, contosocredit.com |
| `[Context]` | Optional: our product managers own B2B payments products |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Product Manager]
- Market: [one city, metro or country, e.g. Bengaluru]
- Employers (optional): [up to 3 websites, e.g. fabrikamgoods.com, contosocredit.com; default: Draup's top 3 employers hiring for themselves]
- Context (optional): [e.g. "our product managers own B2B payments products"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro such as "Bengaluru Area, India", or a full country name). Say which names you used.
2. If I named no employers: pull the top 15 employers for [Role] in [Market] (last 12 months, job portals excluded, leaving out employers whose main industry is IT Services, Professional Services or Product Engineering Services). Merge legal-entity variants of one company, drop untagged staffing or consulting firms, and pick the top 3.
3. Find each employer by website in Draup and confirm it is the parent company, not a subsidiary or brand. Reject similar-sounding companies Draup suggests; if the name returned is a different organisation, retry once by name and ask me.
4. For each employer separately, pull its single newest job description for [Role] in [Market] (one pull per employer: a combined pull returns only the newest employer's ads). Note the posting date, the title and how many postings that employer has for the role in the window. If an employer has none in [Market], try the country once, then say so.
5. Pull the top 15 skills in postings for [Role] in [Market] for comparison.
6. Read each description and extract: title and level; years required; must-have skills; nice-to-haves; tools named; scope (what they own, team, stakeholders); selling points (mission, growth, flexibility); and anything unusual (very long wish-lists, seniority that doesn't match the years asked). Skip company boilerplate and any benefits text that looks written for another country.

OUTPUT
- Bottom line: 2 sentences: how top employers scope and sell this role and what that means for my job ad or intake.
- Recommended next step: one concrete action (who does what, by when) and the detail behind it.
- "Side by side": Item | Employer 1 | Employer 2 | Employer 3. Rows: title and date; years asked; must-haves (top 4); tools; scope; selling points.
- "Common, unusual and missing": what all of them ask for; what only one asks for; top market skills none of them mention.
- "Ideas for my ad": 3 short paraphrased ideas (never copied text).
- Gaps: one description per employer is a sample, not its whole pattern; descriptions carry no pay; check your own ad's conversion data. Check your Draup licence before publishing Draup data externally.
- Detail: for each description: employer, title, posting date, location, and that employer's postings for the role (last 12 months).

RULES
- Quote at most a short phrase (under 10 words) from any description; paraphrase everything else.
- Leave out any personal names, emails or phone numbers that appear in a description.
- Descriptions carry no salary: never infer pay from them.
- One description per employer (editable default: up to 2 if I ask for more depth).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Read the newest [Role] job description in [Market] from each of 2–3 top employers ([Employers] or Draup's top in-house hirers): years asked, must-haves, tools, scope and selling points, compared with the market's top skills.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft our own job ad for this role using the common asks as requirements and the best selling points, in our own words. Check your Draup licence before publishing Draup data externally.
```

```text
Read one more description from each employer and tell me whether the first one was typical.
```

```text
Which of these employers' asks are rare in the wider market and could shrink their pool?
```

```text
Turn the side-by-side into intake-meeting questions for my hiring manager.
```

## Tips for better results

- Pick employers you actually compete with for candidates; the default top in-house hirers are a good start if you're unsure.
- Selling points are often the most useful part: candidates compare your ad with exactly these.
- Treat each description as one example; employers often run several versions of the same role.

## Related prompts

- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.
- [Decode a company's job ads](../../prompts/13-company-workforce/job-ads.md): How one company writes one role: posting volume, titles and levels, team names, minimum experience, tool stack and the skills it stresses more or less than its industry, with three pitch angles drawn from its real ads.
- [What a company is hiring for now](../../prompts/13-company-workforce/hiring-now.md): The roles a company is hiring for right now, cleaned and merged, with 12-month and last-3-month postings, a burst-or-steady pattern per role, the metros and sites behind them and the skills its ads ask for.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
