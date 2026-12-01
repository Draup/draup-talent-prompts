[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Talent flow for one function

> **Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| One function has an attrition problem that the company-wide picture hides. Use "Who we lose to and hire from" for the whole company, "Build our talent-competitor list" for a tiered watch-list to reuse, "Head-to-head with one rival" when the function keeps losing to one company, and "Is it rivals or the whole market?" when the flow is spread thinly. | HR Business Partner, Talent Acquisition Leader, Workforce Planner & People Analytics | In-house HR & TA | 2–4 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | fabrikam.com |
| `[Function]` | engineering, or AI and data |
| `[Location]` | Optional: India |
| `[Context]` | Optional: engineering attrition doubled this year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR business partner's analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Function: [in plain words, e.g. engineering, or AI and data]
- Location (optional): [country or metro, e.g. India; default: all]
- Context (optional): [e.g. "engineering attrition doubled this year"]

STEPS
1. Find the company by website; pick the parent if a brand or subsidiary also matches; use Draup's exact name.
2. List the job families Draup tracks at this company (top 10), and search Draup's job-family names for the words in my function. Pick the 1–5 exact families that fit (e.g. AI and data → "Artificial Intelligence & Data Science"; an engineering division often spans software, embedded, systems, mechanical design and automobile engineering families). A family outside the top 10 still works if it is Draup's exact name. Say which you used; if it's ambiguous, ask me.
3. For the default window, pull hires and exits with their rates: first for those families, then for the whole company, both with my location filter. Pull the company profile (reported headcount); with no location filter, coverage = whole-company exits ÷ attrition rate × 100 ÷ reported headcount, else write "n/a, filtered".
4. Pull the companies the function loses people to (top 12 by exits) and hires from (top 12 by hires), same filters.
5. Clean both lists: move the company's own parent, subsidiaries and companies I confirm we acquired to "Internal moves" (a big one-way inflow can also be a rival cutting jobs: ask); drop "Self Employed", unnamed rows and universities; merge one group's entries.
6. Combine the two lists into one table ranked by total moves with the function. Work out the top 10 destinations' share of the function's exits.

OUTPUT
- Bottom line: 2 sentences: whether this function loses people faster than the company, to whom, and what that means for the function's hiring plan.
- Recommended next step: one action with an owner and a date (e.g. "Function HRBP and TA lead agree one retention lever for the function") and the number behind it.
- "Function vs company": Measure | Function | Whole company. Rows: hires, exits, hiring rate %, attrition rate %.
- "Who we trade this talent with": Company | Exits to them | Hires from them | Net. Top 10 by total moves.
- Gaps: what Draup can't see (team-level reasons, pay, transfers into other functions); check exit reasons and regretted leavers for this function.
- Detail: families used and the people tracked in them (exits ÷ attrition rate × 100); window; filters; top-10 share of exits; internal moves removed.

RULES
- Call the function's attrition "elevated" if its rate is at least 1.25× the company-wide rate (editable default).
- A company counts as a rival for this talent only with 30 or more moves (editable default); if none qualifies, head the table "too small to rank", say the flow is spread thinly and offer to rerun steps 3–4 over the 36 months to the same end month, labelled as such.
- Job families are Draup's grouping of profile titles, not our org chart: name the families used in the first line of Detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "attrition rate, % of tracked workforce, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = profiles tracked ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Draup talent flow for [Function] at [Company] ([Location] optional), latest tracked 12 months: function vs company-wide hiring and attrition rates, and the top 10 companies we trade this talent with (exits, hires, net).
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat this for a second function and put the two side by side.
```

```text
Split the function's flow into experience bands of 0–4, 5–10 and 11+ years.
```

```text
Run "Head-to-head with one rival" for the company this function loses the most people to.
```

```text
Summarise this as five bullets for the function's leadership team. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Name the function in plain words and let the prompt map it to Draup's job families; check the families it picked before you share the result.
- A long tail of small destinations usually means a market-wide pull (pay or remote work), not one rival targeting you.
- Run it per country when the function sits in several hubs: the rivals in each hub are often different.

## Related prompts

- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Build our talent-competitor list](../../prompts/05-talent-competitors/competitor-list.md): A tiered list of the 10–15 companies you actually trade people with (feeders, destinations and two-way rivals) from real job moves, compared with the business competitors Draup lists, in a copy-ready line to reuse in other prompts.
- [How fast are peers growing this function?](../../prompts/09-workforce-planning/peer-function-growth.md): A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.
- [Where a company's function team sits](../../prompts/13-company-workforce/function-footprint.md): How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
