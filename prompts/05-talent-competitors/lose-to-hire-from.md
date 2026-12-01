[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Who we lose to and hire from

> **Your top 10 talent destinations and top 10 talent sources by job moves over the latest tracked year, with your own subsidiaries and acquisitions taken out, the net balance against each company and a coverage check.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| For a quarterly retention review, or before an attrition conversation with a business leader. Use "Build our talent-competitor list" instead when you want a tiered watch-list to reuse in other prompts, "Head-to-head with one rival" when one company already worries you, "Talent flow for one function" to compare one function's rates with the whole company, "Which career stage we lose to rivals" to see whether you lose juniors or senior people to them, and "Is it rivals or the whole market?" for an industry-level verdict. | Talent Acquisition Leader, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 2–4 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | contosoretail.com |
| `[Location]` | Optional: India |
| `[Job families]` | Optional: Software Developers |
| `[Experience band]` | Optional: 5–10 years |
| `[Context]` | Optional: exit interviews keep naming big tech |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-intelligence analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [our website, e.g. contosoretail.com — skip if you ran the start-here prompt]
- Location (optional): [country or metro, e.g. India; default: all locations]
- Job families (optional): [1–3, e.g. Software Developers; default: all]
- Experience band (optional): [total years, e.g. 5–10; default: all]
- Context (optional): [e.g. "exit interviews keep naming big tech"]

STEPS
1. Find the company by website; if a brand or subsidiary also matches, pick the parent (ask me if unsure) and use Draup's exact name from then on.
2. Match job families to those Draup tracks at this company and a location to Draup's place name.
3. Pull the company profile (reported headcount) and the month-by-month talent flow for the default window (the 12 months ending about 3 months ago), with my filters. Sum hires and exits. Coverage = people Draup tracks in the last month ÷ reported headcount, both unfiltered; above 100%, say "about full"; under 30%, offer to add our largest flagged subsidiaries.
4. Pull our top 15 destinations by exits and top 15 sources by hires, same window and filters.
5. Clean both lists before ranking: move rows flagged as our own parent or subsidiaries, any company I confirm we acquired, and unflagged rows with our own brand or a former name, into "Internal moves" (a big one-way inflow can also be a rival cutting jobs: ask, never assume); drop "Self Employed", freelance and unnamed rows; label universities "campus hiring", outside the ranking; merge one corporate group's entries and say so; flag a recently spun-off former unit.
6. Show hires, exits and net per company kept, and the top 10 destinations' share of our exits.

OUTPUT
- Bottom line: 2 sentences: who we lose the most people to, whether we are net losers against them, and what that means for retention.
- Recommended next step: one action with an owner and a date and the single number that justifies it.
- "We lose people to": Company | Exits to them | Hires from them | Net. Top 10 by exits.
- "We hire from": Company | Hires from them | Exits to them | Net. Top 10 by hires.
- "Internal moves": one line: rows removed, with counts.
- Gaps: Draup can't see reasons or pay; check exit reasons and offer declines. Profiles may under-represent frontline and hourly staff: read the flow mainly as your professional workforce.
- Detail: window, filters, total hires and exits, people tracked, reported headcount, coverage %, top-10 share of exits.

RULES
- A company counts as a talent competitor only with 30 or more combined moves in the window (editable default); if none qualifies, still show both top 10s as counts and say the flow is spread thinly.
- Call a loss "material" when exits to a company are 30 or more and at least twice our hires from it (editable default).
- If my filters leave under 100 exits, say the picture is thin and offer to widen them.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, job family and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to [month]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent before naming talent competitors. Coverage = people Draup tracks ÷ reported headcount, both unfiltered and labelled ("about full" above 100%); warn under 30%. Place filters and metro rows keep only moves with a recorded location: say what share of all exits they hold. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
From Draup talent flow for [Company] (found by website; if a brand or subsidiary also matches, use the parent and tell me which you used), filtered to [Location] and [Job families]: top 10 companies we lose people to and top 10 we hire from, with hires, exits and net per company. Print the 12-month window; counts are job moves, not people. Put our own parent and subsidiaries on a separate "Internal moves" line. Add coverage (people Draup tracks ÷ reported headcount). If the filters leave under 100 exits, say the list is too thin to rank and offer to widen the filters or run our largest subsidiary. End with one retention action.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now run "Head-to-head with one rival" for the company we lose the most people to.
```

```text
Repeat this for Software Developers only, in India, and tell me which destinations change.
```

```text
Which of the top 5 destinations are growing fastest overall? Show their hires, exits and net for the same window.
```

```text
Turn the bottom line and the top 5 destinations into five bullets for our CHRO. Check your Draup licence before publishing Draup data externally.
```

```text
Run "Which career stage we lose to rivals" for our top 5 destinations to see which experience band they take.
```

## Tips for better results

- Run it once without filters, then by job family: the companies you lose engineers to are often different from the ones you lose sales staff to.
- After an acquisition, moves between you and the acquired company can dwarf real external flows; that is why they are listed separately as internal moves.
- If coverage is low, as it often is for frontline and hourly workforces, read the lists as a view of your professional and corporate staff.
- In engineering-heavy companies one kind of role can sit in several Draup job families (for example hardware, electronics and systems engineering); pick 1–3 together for a fuller picture.

## Related prompts

- [Build our talent-competitor list](../../prompts/05-talent-competitors/competitor-list.md): A tiered list of the 10–15 companies you actually trade people with (feeders, destinations and two-way rivals) from real job moves, compared with the business competitors Draup lists, in a copy-ready line to reuse in other prompts.
- [Head-to-head with one rival](../../prompts/05-talent-competitors/head-to-head.md): Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- [Brand problem or pay problem?](../../prompts/10-employer-brand/pay-or-brand.md): For one role and the rival you lose people to in one metro, a clear call on whether the gap looks like pay (Draup base pay by employer against the market) or brand (themes where the rival's employees rate it higher), so you know whether to fund a pay review or a brand campaign.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
