[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Build our talent-competitor list

> **A tiered list of the 10–15 companies you actually trade people with (feeders, destinations and two-way rivals) from real job moves, compared with the business competitors Draup lists, in a copy-ready line to reuse in other prompts.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At setup or once a year, before running other talent-competitor prompts (run "Find all our company's Draup profiles" first if you are a group with several brands), or when leadership's competitor list reflects the product market rather than the talent market. Use "Who we lose to and hire from" for a quick retention view instead, and "Talent flow for one function" when one function matters more than the whole company. | Talent Acquisition Leader, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 4–6 min | Talent flow, Company workforce, Company directory |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | contosoretail.com |
| `[Rivals we already watch]` | Optional: litwaregoods.com, relecloud.com, vanarsdel.com |
| `[Job family]` | Optional: Software Developers |
| `[Location]` | Optional: United States of America |
| `[Context]` | Optional: leadership benchmarks us against grocery chains only |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-intelligence lead. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Rivals we already watch (optional): [up to 3 websites, e.g. litwaregoods.com, relecloud.com, vanarsdel.com]
- Job family (optional): [e.g. Software Developers; default: all]
- Location (optional): [e.g. United States of America; default: all]
- Context (optional): [e.g. "leadership benchmarks us against grocery chains only"]

STEPS
1. Find the company by website; pick the parent if a brand or subsidiary also matches; use Draup's exact name.
2. Pull the profile (reported headcount) and the month-by-month talent flow for the default window to get total hires and exits, people tracked in the last month, and coverage.
3. Pull the top 25 companies by total moves (hires plus exits) with my filters.
4. Clean the list: move our parent, subsidiaries and companies I confirm we acquired to "Internal moves"; drop "Self Employed", freelance and unnamed rows; treat unflagged rows with our own brand or a former name as internal (ask); label universities "campus hiring", outside the tiers; merge one corporate group's entries; label staffing and IT-services firms "services firm" (they often supply contractors).
5. Type each company: Feeder (hires at least 2× exits), Destination (exits at least 2× hires), Two-way (in between) (editable defaults). Tier 1: the top 5 by total moves with 30 or more; Tier 2: the next 10 with 30 or more; Watch: 15–29 moves (editable defaults).
6. Pull Draup's list of our top business competitors and mark each company "talent and business", "business only" or "talent only".
7. For each watched rival not in the top 25, look up its direct exchange with us by its exact Draup name (retry once with the plain name; read only that company's row).

OUTPUT
- Bottom line: 2 sentences: how many companies we really compete with for people, and how far that list differs from the business list.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Talent competitors": Tier | Company | Hires | Exits | Type. Up to 15 rows.
- "Business vs talent competitors": one line each for overlap, business only and talent only.
- "Copy-ready list": one line with the Tier 1 and Tier 2 names in Draup's exact spelling.
- Gaps: Draup sees job moves, not offers declined or candidates lost late; check your applicant tracking data.
- Detail: window; filters; totals; coverage; internal moves removed; the Watch tier; watched rivals' exchange counts.

RULES
- Business competitor lists can include unrelated names: keep those with an obvious market overlap; say how many you dropped.
- A watched rival with fewer than 15 moves is "not a talent competitor in this window", not "no data".
- If coverage is under 30%, say the list likely misses frontline roles or business units Draup keeps as separate profiles; offer to add our largest flagged subsidiary.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "hires, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 500 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build [Company]'s talent-competitor list from Draup job moves, latest tracked 12 months: top companies by total moves, tiered and typed (feeder, destination, two-way), compared with Draup's business competitors, plus a copy-ready list.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Save Tier 1 and Tier 2 as my talent competitors for the rest of this conversation.
```

```text
Now run "Hiring and attrition rates vs rivals" for our Tier 1 companies.
```

```text
Rebuild the list for Software Developers only and show which companies change tier.
```

```text
Write a short note to leadership explaining why our talent competitors differ from our business competitors. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Expect surprises: companies from other industries often feature, because people move by skill, not by sector.
- Build one list per major job family if your workforce is mixed; one company-wide list tends to be dominated by the largest population.
- Re-run after an acquisition or a big reorganisation, when the list tends to move.

## Related prompts

- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Talent flow for one function](../../prompts/05-talent-competitors/function-flow.md): Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- [Find all our company's Draup profiles](../../prompts/00-start-here/our-profiles.md): Every Draup profile that belongs to your company (parent, operating brands, subsidiaries and former names), the people Draup tracks in each, the coverage it gives (against your own HR headcount when Draup has none), one-way flows to keep out of rival rankings, and which profile to use in every talent-competitor prompt.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
