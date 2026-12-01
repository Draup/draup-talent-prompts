[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Head-to-head with one rival

> **Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| One company keeps coming up in exit interviews or offer declines. Use "Who we lose to and hire from" first if you don't yet know which rival to pick, "Where a rival's leavers go" to see everyone who recruits from them, and "Which career stage we lose to rivals" to compare career stages across your top 5 rivals at once. | Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | contosoretail.com |
| `[Rival]` | litwaregoods.com |
| `[Experience bands]` | Optional: 0–4, 5–10, 11+ years |
| `[Job families]` | Optional: Software Developers, Business Intelligence & Analytics |
| `[Context]` | Optional: we keep losing offer finalists to them |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-competition analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Rival: [website, e.g. litwaregoods.com]
- Experience bands (optional): [default: 0–4, 5–10 and 11+ years of total experience]
- Job families (optional): [up to 3, e.g. Software Developers, Business Intelligence & Analytics]
- Context (optional): [e.g. "we keep losing offer finalists to them"]

STEPS
1. Find both companies by website; pick parents; use the rival's exact Draup name (e.g. "Northwind Traders Inc.") in quotes as the talent-flow filter. If nothing comes back, retry once with the plain name and say so.
2. For the default window (the 12 months ending about 3 months ago), pull our talent flow narrowed to the rival and read the rival's own row: hires from them, exits to them, net. Ignore other rows that come back (moves linked to the rival in other ways).
3. Pull our month-by-month talent flow for the same window (sum hires and exits; people tracked in the last month) and our profile (reported headcount) for coverage. Work out the rival's share of our hires and exits.
4. Repeat step 2 for each experience band.
5. Pull our metros narrowed to the rival: top 8 by total moves, with hires, exits and net.
6. If I named job families, check them against the families Draup tracks at our company and repeat step 2 for each (up to 3).

OUTPUT
- Bottom line: 2 sentences: are we winning or losing the exchange, at what level and where.
- Recommended next step: one action with an owner and a date (e.g. "Total rewards reviews mid-career offers in the metro where we lose most to this rival") and the number behind it.
- "The exchange": Slice | Hires from rival | Exits to rival | Net | Verdict. Rows: total, each experience band, each job family.
- "Where it happens": Metro | Hires | Exits | Net. Top 8.
- Gaps: Draup can't see offers, counter-offers or pay; check offer-decline reasons and exit interviews that name this rival.
- Detail: window; the rival's share of our hires and exits; band, family and metro notes.

RULES
- Verdict: "winning" when hires are at least 1.2× exits, "losing" when exits are at least 1.2× hires, otherwise "even" (editable default); any slice under 30 moves is "too small to call".
- Band, family and metro rows can add up to less than the total because some moves lack experience, family or metro data: say so rather than forcing totals to match. If my job families cover under half the moves, say so and suggest the families that hold the rest.
- Shares only when the base is 30 or more moves.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "exits to rival, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every company, place and job family came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = profiles tracked ÷ reported headcount, both unfiltered ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Head-to-head talent flow between [Our company] and [Rival] in Draup, latest tracked 12 months: hires, exits and net in total, by experience band, by metro and by [Job families], with a win/lose/even verdict per slice.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same head-to-head for our second-biggest destination.
```

```text
Show the head-to-head for India only.
```

```text
Run "Where a rival's leavers go" for this rival to see who else recruits from them.
```

```text
Draft talking points for a hiring manager on how to compete with this rival for mid-career candidates. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Does brand explain losing people to rivals?" for this rival to test whether employer brand is part of the reason.
```

## Tips for better results

- Use the rival's exact name as Draup spells it; a near-miss name can return nothing or catch other companies.
- The experience split often tells the real story: you may win graduates and lose mid-career people to the same company.
- Pair the metro table with your own offer-decline data for that city before changing pay.
- These counts come from your side; the same pair viewed from the rival's side can differ slightly, so don't mix the two views.

## Related prompts

- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
