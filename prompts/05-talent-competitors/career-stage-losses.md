[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which career stage we lose to rivals

> **Your exits to your top 5 talent destinations split by experience band in one view, with each rival's pressure band, its net balance per band and the career stage where rivals take the biggest share of your leavers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You suspect your retention problem sits at one career stage (graduates, mid-career or senior people) but don't know which rivals drive it. Use "Head-to-head with one rival" to go deep on a single rival by band, metro and family, and "Who we lose to and hire from" if you don't yet know your top destinations. | HR Business Partner, Talent Acquisition Leader, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Rivals]` | Optional: cohoindustrial.com, adatumindustrial.com, adventure-works.com |
| `[Experience bands]` | Optional: 0–4, 5–10, 11+ years |
| `[Location]` | Optional: United States of America |
| `[Job families]` | Optional: Software Developers |
| `[Context]` | Optional: graduates leave after two years |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Rivals (optional): [up to 5 websites, e.g. cohoindustrial.com, adatumindustrial.com, adventure-works.com; default: our top 5 destinations by exits]
- Experience bands (optional): [up to 3, in total years, e.g. 0–4, 5–10, 11+]
- Location (optional): [country or metro, e.g. United States of America; default: all]
- Job families (optional): [1–3, e.g. Software Developers; default: all]
- Context (optional): [e.g. "graduates leave after two years"]

STEPS
1. Find our company and any rivals by website; pick parents; use Draup's exact names. Match job families and location to Draup's names.
2. Pull our profile (reported headcount) and unfiltered monthly talent flow for the default window: total exits, people tracked in the last month, coverage.
3. If I named no rivals, pull our top 15 destinations by exits with my filters. Clean: drop rows flagged as our parent or subsidiaries, unflagged rows with our own brand or former name, companies I confirm we acquired (ask, never assume), "Self Employed", unnamed rows and universities; merge one group's entries. Keep the top 5.
4. For each band, with my filters: pull our total exits for the band, then our flow narrowed to the 5 rivals by exact Draup names in quotes (one lookup), reading only their rows: exits to them, hires from them.
5. For each rival and band: exits, net and share of our band exits.
6. Name each rival's "pressure band", first match wins: "too small" under 10 exits; the band with half or more of the exits to it and a net loss there; "we win [band]" if that band shows a net gain; else "spread across stages" (editable defaults). Then name the band where the 5 rivals together take the biggest share.

OUTPUT
- Bottom line: 2 sentences: the career stage we lose most to these rivals, to whom, and what it means.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Exits to each rival by career stage": Rival | [band 1] | [band 2] | [band 3] | Pressure band. Exit counts, with net in brackets.
- "Where the pressure sits": Band | Our exits | Top-5 rivals' share | Biggest taker. One row per band.
- Gaps: Draup can't see pay, offers or reasons; check exit interviews in the pressure band.
- Detail: hires from each rival by band; window; filters; band totals; coverage; rows removed.

RULES
- Show a share only on a base of 30+ exits; call a cell under 10 exits "too small to read" and keep it out of the bottom line (editable defaults).
- Band rows can sum to less than the total (some profiles lack experience data): say so.
- Under 100 exits in total: say it is too thin to split and offer to drop the family filter (editable default).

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
Split [Our company]'s exits to our top 5 talent destinations (or [Rivals]) by experience band from Draup talent flow, latest tracked 12 months: exits and net per band, each rival's pressure band, and the stage we lose most.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Head-to-head with one rival" for the rival with the clearest pressure band.
```

```text
Repeat this for Software Developers only and show which pressure bands change.
```

```text
Add the companies we hire each band from, so we can see where we win back the same career stage.
```

```text
Turn the pressure-band findings into three bullets for our retention working group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Large technology firms often take early-career people while specialist rivals take experienced ones; the fix for each is different (development paths versus senior pay and scope).
- Run it once company-wide, then for your most critical job family: a rival can look harmless overall and still take most of your senior engineers.
- Pair the pressure band with your own tenure-at-exit data before changing pay or promotion rules.

## Related prompts

- [Head-to-head with one rival](../../prompts/05-talent-competitors/head-to-head.md): Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- [Who we lose to and hire from](../../prompts/05-talent-competitors/lose-to-hire-from.md): Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.
- [Women's share by career stage](../../prompts/11-diverse-talent/career-stage.md): Women's share of a role at each career stage (early, mid, senior) and in its leadership title in one place, showing where representation is lowest, where it changes most, and which stage to focus hiring, promotion and retention effort on.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
