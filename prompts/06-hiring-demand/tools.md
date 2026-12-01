[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Software and tools named in postings

> **The top 15 software products, platforms and AI assistants named in postings for one role in one market, merged across Draup's product and skill lists, grouped by type, with each one's share of postings.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Writing the tools section of a job ad, planning tool training, or briefing candidates on the stack employers expect. Use "Skills employers ask for in postings" for broader skills, and "AI hiring in my industry or company" for AI roles and teams. | Recruiter & Sourcer, Talent Acquisition Leader, L&D & Skills | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Market]` | Toronto |
| `[Tools to check]` | Optional: Tableau, Looker, dbt |
| `[Compare with last year]` | Optional: no |
| `[Context]` | Optional: our team runs on Power BI and Snowflake |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my tech-stack analyst for recruiting. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Data Analyst]
- Market: [one city, metro or country, e.g. Toronto]
- Tools to check (optional): [up to 5, e.g. Tableau, Looker, dbt]
- Compare with last year (optional): [yes or no; default no, because it adds a long lookup]
- Context (optional): [e.g. "our team runs on Power BI and Snowflake"]

STEPS
1. Resolve [Role] to Draup's exact role name and [Market] to Draup's exact location (a metro or a full country name). Say which names you used.
2. Pull the tools and products named in postings for [Role] in [Market] for the 12 most recent complete months. The list is long, often several hundred rows: read all of it. Drop vendor-level rows marked generic (e.g. "Microsoft (Generic Product)"), skills that aren't products, duplicate rows with identical counts (e.g. two rows for the same cloud platform) and junk.
3. Pull the top 30 skills in postings for the same filters and window. Some tools are filed mainly as skills: a BI tool or data platform can show a large count there and a tiny one in the product list. For each tool, use the higher of its two counts; never add them, because they describe the same postings.
4. Pull the industry breakdown for the same filters and window and add up every row, including the unassigned one, for total postings. Show each tool's share of that total.
5. Group the top 15 tools by type: BI and reporting; data platforms and cloud; programming languages; office and collaboration; AI assistants (chat or coding assistants); other.
6. For each tool I asked to check, give its share, or "not named in postings" if it is absent from both lists.
7. If Compare with last year is yes: repeat steps 2–4 for the previous 12 months and flag tools whose share at least doubled and that now appear in 50+ postings (editable default).

OUTPUT
- Bottom line: 2 sentences: the stack employers expect for this role and what that means for my job ad or training plan.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Top tools": Tool | Type | Share of postings | Postings (last 12 months). Top 10 up front, sorted by share; tools 11–15 under Detail.
- "Your tools vs the market": Tool | Share of postings | Verdict.
- "AI assistants named": one line with each assistant's postings, or "none named".
- Gaps: postings list tools, not proficiency levels; Draup doesn't show which tools are required vs preferred; check your own team's stack before copying the market.
- Detail: tools 11–15, the rest of the cleaned list, and the rows you dropped.

RULES
- Rank products, not vendors: a generic vendor row never makes the top 15.
- Verdicts (editable defaults): standard 40%+ of postings; common 15–39%; occasional 5–14%; niche under 5%.
- Under 300 postings in total (editable default): call shares directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Certification, tool and benefit lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Top 15 software tools named in [Role] postings in [Market], last 12 months: merge product and skill lists, drop vendor-level rows, show share of postings, group by type, and check [Tools to check].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Write the tools section of a job ad for this role, listing standard tools as required and common ones as a plus. Check your Draup licence before publishing Draup data externally.
```

```text
Compare this stack with the same role in a second city: which tools differ?
```

```text
Which of these tools appear more in senior postings than junior ones?
```

```text
Suggest a 90-day tool-training plan for a new hire coming from a different stack.
```

## Tips for better results

- Give the tools your own team uses in "Tools to check": a niche tool in your stack is a training need, not a hiring filter.
- AI assistants (chat and coding tools) are starting to appear in postings for non-engineering roles; a small share now can be an early signal.
- Vendor-level rows ("Microsoft", "Proseware") tell you little; the product rows are what candidates put on their CVs.

## Related prompts

- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [AI hiring in my industry or company](../../prompts/06-hiring-demand/ai-hiring.md): How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.
- [AI skills to add to each role](../../prompts/08-skills-and-roles/ai-skills-by-role.md): For two named roles, how much of each role's job postings now mention AI (this year vs last) and which AI tools and skills appear often enough to add to its role profile and learning path.
- [Credential stack for a role](../../prompts/07-recruiting-and-sourcing/credential-stack.md): The certifications employers ask for in postings next to the ones people in the role actually hold, merged and ranked, so you know which to filter on, which to make nice-to-have, and which shrink the pool.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
