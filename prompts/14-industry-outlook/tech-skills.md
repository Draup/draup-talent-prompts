[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Fast-growing tech and the skills it needs

> **The technologies an industry is adopting fastest, grouped into capability themes with the skills and roles they imply, how often the industry's job postings already name them this year versus last, and a hire, build or watch call for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Planning L&D investment, refreshing job architecture, or checking whether your skills strategy keeps pace with your industry. Use "Rising and fading skills for a role" when you start from one role, and "AI hiring in my industry or company" when the question is only about AI. | L&D & Skills, Workforce Planner & People Analytics, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Industry ecosystem, Hiring demand, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Technology focus]` | Optional: data and AI platforms |
| `[Country for postings]` | Optional: United Kingdom |
| `[Context]` | Optional: our claims teams move to a new cloud data platform next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my skills strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance]
- Technology focus (optional): [e.g. data and AI platforms; default: all workforce-relevant technology]
- Country for postings (optional): [full country name, e.g. United Kingdom; default: global]
- Context (optional): [e.g. "our claims teams move to a new cloud data platform next year"]

STEPS
1. Resolve [Industry] and the country to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull Draup's list of the fastest-growing technology products in [Industry] (ranked by companies newly adopting each). Clean it: drop generic rows, website plumbing (fonts, web libraries, browser add-ons), labels that are not products, and duplicate names. Keep the 8 products most relevant to workforce skills (narrowed to [Technology focus] if given).
3. Group the 8 into up to 5 capability themes (e.g. AI assistants; cloud data platform; automation). Name the skills and roles each implies; check up to 6 skill names against Draup's skill list and say which matched (no match = "product skill").
4. For the 3 products that best represent the themes (editable default), pull job postings that name the product, by industry, for the 12 most recent full months and the 12 before (job portals excluded; country if given). Read [Industry]'s postings and change, and note the 2 industries posting most for it.
5. Call each theme, checked in this order (editable defaults; rank industries without the suppliers): Build if [Industry]'s postings naming its product grew under 10% or [Industry] ranks below 15th for it (upskill your own staff first); Hire if they at least doubled and [Industry] ranks in the top 5 (competition is rising); Watch otherwise, including products with no earlier postings (mark "new").

OUTPUT
- Bottom line: 2 sentences: which technologies are reshaping skills here and whether to hire or build for them.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Technologies to plan for": Theme | Products | Skills and roles implied | Industry postings naming it (last 12 months, change) | Call. Up to 5 rows; unchecked themes say "not checked".
- "Where the experienced people are": one line per checked product: the 2 industries posting most for it, with counts.
- Gaps: the adoption list counts companies adopting, not users; postings name tools less often than teams use them; pair this with your own skills inventory.
- Detail: the cleaned product list with adoption counts; dropped items.

RULES
- Adoption counts rank products against each other only; never present them as user numbers or market share.
- Never infer a skills gap from adoption alone; postings show competition for people.
- Mark IT Services, Professional Services and Product Engineering Services as suppliers: their staff are often deployed to clients.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, country, skill and product to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every industry, skill and product I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings naming the product, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates. Leave out job boards and aggregators, flag staffing firms, and merge duplicate company names before ranking. Separate IT-services and consulting employers from companies hiring for themselves. Growth = this 12 months vs the previous 12, from two explicit windows.
- Technology and tool lists are raw text: merge spelling variants and drop junk before ranking the top 10.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Fastest-growing technologies in [Industry], cleaned and grouped into themes, with the skills and roles they imply, industry postings naming each (last 12 months vs prior 12) and a hire, build or watch call.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the theme marked Hire, run "Which roles need this skill" for its main skill.
```

```text
Turn the Build themes into a 6-month learning plan outline for our claims and underwriting teams.
```

```text
Check two more products from the cleaned list: [Product 1] and [Product 2].
```

```text
Which of our industry's biggest employers post most for the Hire theme's product?
```

## Tips for better results

- Tools spreading through an industry often reach job postings later; a Build call today is usually cheaper than a Hire call later.
- If the list is dominated by office and AI-assistant tools, add a Technology focus to surface the specialist platforms.
- The industries posting most for a product are good places to recruit experienced users from.

## Related prompts

- [Industry priorities and workforce impact](../../prompts/14-industry-outlook/priorities.md): What companies in an industry are focused on, filtered to HR and the functions you choose, turned into workforce implications (roles, skills, capacity) and checked against whether the industry's hiring by department actually backs them.
- [How an industry's hiring mix is shifting](../../prompts/14-industry-outlook/hiring-mix.md): An industry's job postings by department and by type of work, this year against last, showing which parts of the workforce are gaining share, the roles growing fastest and, if you give your own mix, where yours differs from the industry's.
- [Rising and fading skills for a role](../../prompts/08-skills-and-roles/rising-fading.md): A ranked list of the skills gaining and losing ground in job postings for one role, last 12 months vs the 12 before, corrected for changes in posting volume, with the foundation skills that aren't moving.
- [AI hiring in my industry or company](../../prompts/06-hiring-demand/ai-hiring.md): How much of an industry's or a company's hiring asks for AI skills: AI-mentioning postings, their share of all postings, growth on last year, the departments and job titles behind them, and the top employers.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
