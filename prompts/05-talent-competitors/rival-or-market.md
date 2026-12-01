[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is it rivals or the whole market?

> **A verdict on whether your leavers go mainly to same-industry rivals, to one other industry, or thinly across the whole market, with the industry mix of your main destinations, the shift on the year before, and the retention response that fits.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Leaders ask whether attrition is a competitor problem or a market-wide pull, before you fund a rival-specific counter-offer or retention plan. Use "Who we lose to and hire from" for the company-by-company list, "Talent flow for one function" for one function's top destinations, and "Which career stage we lose to rivals" when the rivals are already known. | HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader | In-house HR & TA | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | northwindhealth.com |
| `[Job families]` | Optional: Business Intelligence & Analytics |
| `[Location]` | Optional: United States of America |
| `[Context]` | Optional: leaders think two rivals take our analysts |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my retention strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Job families (optional): [1–2, e.g. Business Intelligence & Analytics; default: all]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Context (optional): [e.g. "leaders think two rivals take our analysts"]

STEPS
1. Find our company by website (a group with several brands: use the profile "Find all our company's Draup profiles" recommends). Note our reported headcount and Draup's primary industry for us.
2. Pull our total exits for the default window and for the 12 months before it, with my filters.
3. Pull our top 25 destinations by exits for each window, same filters, and the number of companies our leavers went to.
4. Clean both lists: move our parent, subsidiaries and unflagged rows with our brand or a former name into "Internal moves"; drop "Self Employed" and unnamed rows; list universities as "study"; flag one-way flows of hundreds (almost no hires back) as possible transfers, outsourcing or divestitures and ask me; until I confirm, give the verdict both ways (a rival can simply be taking our people).
5. Look up Draup's primary industry for the top 6 external destinations in the latest window (editable default; reuse any already returned). Group them: same industry as ours, financial services, technology, consulting and IT services, healthcare providers, other.
6. For each window: the top 10 external destinations' share of all exits; the same-industry destinations' share; the biggest single destination's share.
7. Verdict, first match wins (editable defaults): "Too thin to call" if total exits are under 100; "Rival problem" if same-industry destinations take 10% or more of all exits, or one of them takes 5% or more; "Pull from [industry]" if the top 10 external destinations take 20% or more and one other industry holds most of that; else "Market-wide pull".

OUTPUT
- Bottom line: 2 sentences: the verdict, the share behind it, and whether a rival-specific or broad retention response fits.
- Recommended next step: one action with an owner and a date and the share that justifies it.
- "Where our leavers go": Group | Companies | Exits, latest 12 months | Share of all exits | Share, year before. Rows: each industry group, "other named destinations (not classified)", "long tail".
- "Biggest single destinations": Company | Industry | Exits | Hires back | Net. Top 6 external.
- Gaps: Draup can't see reasons or offers; check exit reasons by destination type.
- Detail: windows; filters; total exits each year; destination companies; internal moves; one-way flows flagged; coverage.

RULES
- Compare shares, not raw counts, between years: total exits often differ a lot.
- Never assign an industry from memory: use Draup's primary industry, or write "not classified" and offer to look it up.
- The "long tail" is every exit outside the top 25; say how many companies it spans.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Do [Company]'s leavers go to same-industry rivals or across the market? Draup talent flow, latest 12 tracked months vs the year before: industry mix of top destinations, shares of all exits, and a verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Classify the next 6 destinations by Draup's industry and update the shares.
```

```text
Repeat this for Business Intelligence & Analytics only and show how the verdict changes.
```

```text
For the biggest non-rival industry taking our people, list its top 5 companies and what we lose to each.
```

```text
Write a three-bullet note for our CHRO on whether to fund a rival-specific retention plan. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- A thin spread across hundreds of companies usually calls for broad levers (pay review, career paths, manager quality) rather than counter-offers aimed at one rival.
- Confirm big one-way flows before setting them aside: an outsourcing contract or divestiture can look like a rival taking your people, but so can a real rival push.
- Run it with and without a job-family filter; specialists often go to a narrower set of employers than the company as a whole.
- If coverage is low, the destinations still show direction, but treat the shares as indicative.

## Related prompts

- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Talent flow for one function](../../prompts/05-talent-competitors/function-flow.md): Who one function (for example engineering, or AI and data) leaves for and comes from, with that function's hiring and attrition rates against the company-wide rates.
- [Find all our company's Draup profiles](../../prompts/00-start-here/our-profiles.md): Every Draup profile that belongs to your company (parent, operating brands, subsidiaries and former names), the people Draup tracks in each, the coverage it gives (against your own HR headcount when Draup has none), one-way flows to keep out of rival rankings, and which profile to use in every talent-competitor prompt.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
