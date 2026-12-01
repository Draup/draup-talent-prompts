[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Check our exit data against Draup

> **A side-by-side of where your HR system says leavers went and where Draup sees them go, with the matches and gaps per company and a short guide to which source to quote for which question.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before you quote Draup's talent-flow numbers to leadership for the first time, or when exit interviews and Draup seem to disagree. Use "Who we lose to and hire from" for the Draup view on its own, "Is it rivals or the whole market?" to read what the destinations mean, and "Ask how Draup calculates a number" for how a figure is built. | HR Business Partner, CHRO & HR Leadership, Workforce Planner & People Analytics | In-house HR & TA | 2–4 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com |
| `[Our leaver destinations]` | Microsoft 22; Contoso Services 15; Relecloud 12; a startup 14; unknown 60 |
| `[Our leavers in that period]` | 480 |
| `[Period of our data]` | Sep 2025 – Aug 2026 |
| `[Scope]` | Optional: India |
| `[Context]` | Optional: voluntary leavers only |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Our leaver destinations: [paste company counts from our HR system, no names or codes, e.g. "Microsoft 22; Contoso Services 15; Relecloud 12; a startup 14; unknown 60"]
- Our leavers in that period: [total, e.g. 480]
- Period of our data: [e.g. Sep 2025 – Aug 2026]
- Scope (optional): [one country or 1–2 job families, matching our data, e.g. India; default: whole company]
- Context (optional): [e.g. "voluntary leavers only"]

STEPS
1. Find our company by website; if the match is a subsidiary, another organisation or a loose name match, retry by name, show both and ask me. Resolve any scope.
2. Window: use our period if it ends no later than Draup's latest tracked month (about 3 months ago); otherwise use Draup's latest tracked 12 months and say the periods differ.
3. With my scope: Draup's exits and attrition rate for the window. Reported headcount; coverage = (unfiltered exits ÷ unfiltered rate × 100) ÷ reported headcount.
4. Draup's top 15 destinations by exits, same window and scope. Drop our parent, subsidiaries, rows with our brand or a former name, "Self Employed" and unnamed rows.
5. Companies on our list missing from step 4 (up to 8): one lookup naming them all; read only rows whose name matches; merge one group's units (say so). Still missing: "Not seen by Draup", not zero.
6. Per company: our count and share (÷ our leavers), Draup's exits and share (÷ Draup's exits). Read, first match wins (editable defaults): "Too small" if both counts are under 10; "Match" if the shares differ by 3 points or less; "Draup sees more" or "HR sees more" otherwise.
7. Overall, first match wins: "Same story" if 3+ of each side's top 5 companies overlap; "Partly the same" at 2; else "Different pictures".

OUTPUT
- Bottom line: 2 sentences: whether Draup and our HR data tell the same story about where leavers go, and whether Draup is safe to quote to leadership.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Side by side": Company | Our leavers (share) | Draup exits (share) | Read. Top 10 by the larger share.
- "Only in Draup" and "Only in our data": one line each, companies with counts.
- "Which source to use": 3 bullets, each tied to a number above: totals and rates; who takes our people; reasons and regretted leavers.
- Gaps: Draup sees public-profile job moves with a lag, so frontline staff and leavers who don't update profiles can be missing.
- Detail: windows, scope, totals, coverage, our "unknown" share, names merged.

RULES
- Compare shares, not counts. Draup counts job moves, ours counts people: say so beside the totals.
- Work only from the company counts I pasted; never ask for or repeat individual leaver records.
- A staffing or IT-services firm on our list can be the route to an end client that Draup shows instead: flag it, don't call it a mismatch.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, place and job family to Draup's exact name and say which was used. If nothing matches, retry once with Draup's closest spelling; never silently drop an item.
- Check every company I listed came back: a missing row means an unrecognised name or no recorded moves, not zero; say which, retry once, else write "Not seen by Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people: print the window. Coverage = people Draup tracks ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare our HR system's leaver destinations for [Our company] ([Our leaver destinations], [Period of our data]) with Draup's top destinations: matches and gaps per company, coverage, and which source to quote for which question.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the three biggest mismatches, split Draup's exits to each company by experience bands of 0–4, 5–10 and 11+ years so I can see which group our data misses.
```

```text
Repeat the comparison for India only, using our India leaver list.
```

```text
Run "Who we lose to and hire from" with the same scope, now that we know where Draup matches our data.
```

```text
Write a short note for our CHRO on when to quote Draup and when to quote our own exit data. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Strip names and employee codes before pasting; company counts are all this needs.
- Group your HR system's free-text destinations first (for example two spellings of one employer) so the comparison isn't split.
- Exit records often say "a startup", "unknown" or a staffing firm; Draup often shows the end employer, which is why the two lists can disagree about the same people.
- Run it once a year, or before a board pack quotes where leavers go.

## Related prompts

- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Is it rivals or the whole market?](../../prompts/05-talent-competitors/rival-or-market.md): A verdict on whether your leavers go mainly to same-industry rivals, to one other industry, or thinly across the whole market, with the industry mix of your main destinations, the shift on the year before, and the retention response that fits.
- [Ask how Draup calculates a number](../../prompts/00-start-here/how-draup-measures.md): A plain-English, shareable explanation of how Draup builds a metric such as hiring difficulty, talent size, supply growth, base pay or the employer-brand score, how far to trust it, a slide footnote and the help-centre link.
- [Find all our company's Draup profiles](../../prompts/00-start-here/our-profiles.md): Every Draup profile that belongs to your company (parent, operating brands, subsidiaries and former names), the people Draup tracks in each, the coverage it gives (against your own HR headcount when Draup has none), one-way flows to keep out of rival rankings, and which profile to use in every talent-competitor prompt.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
