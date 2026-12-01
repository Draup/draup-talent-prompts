[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# A company's acquisitions and talent impact

> **Every acquisition a company made in the last 1-3 years with size and intent, and for the largest deals Draup can track, hires and exits before and after the deal, where the acquired team's leavers went and a talent-impact label for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A peer or client keeps buying companies whose people you hire, before a talent-competitor review, or to see whether an acquirer keeps or loses acquired teams. Use "Talent risk after a rival's acquisition" for a deep before-and-after on one deal, "Deals that move talent in my market" for deals across an industry, "People due diligence for a deal" before a deal closes, and "Is a deal's integration under way?" for one deal closed in the last 12 months. | HR Business Partner, CHRO & HR Leadership, Talent Acquisition Leader | Everyone | 4–6 min | Business context, Company workforce, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | relebio.com |
| `[Period]` | 3 years |
| `[Why I'm looking]` | a peer keeps buying firms we recruit from |
| `[Context]` | Optional: we hire RNA scientists |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my M&A talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website of the acquirer, e.g. relebio.com]
- Period: [1 year or 3 years; default 3 years]
- Why I'm looking: [e.g. "a peer keeps buying firms we recruit from"]
- Context (optional): [e.g. "we hire RNA scientists"]

STEPS (first pass: profile up to 3 deals, about 12 lookups; then offer the next 3)
1. Find the company by website; if the profile names a parent, switch to it and say so; if it isn't the company I meant, retry by name, show both and ask me.
2. Its acquisitions in my period: date, company, intent, location, size (USD) and whether it has its own Draup profile. Write "not stated" for any missing field; never shift values between columns.
3. Pick up to 3 deals with a Draup profile, dated 6+ months before the flow window ends: largest disclosed size first, then newest. Mark newer deals "too recent", the rest "not profiled".
4. For each picked deal: note whether the acquired company's profile now names the acquirer as parent (if another, say the field disagrees and go by where its people moved). Pull its monthly talent flow from 6 months before the deal month to about 3 months ago (hires, exits, people tracked) and compare the 6 months before the deal month with the latest 6. Under 50 tracked: take the next eligible deal (at most 2 swaps).
5. For each: where its leavers went (latest flow window, top 15 by exits), split into the acquirer and its units (match by name), spin-outs or one-way bulk moves, and outside employers (keep the top 5).
6. Talent-impact label per deal (first match wins; editable defaults):
   - "Not trackable": no Draup profile, or under 50 people tracked before the deal.
   - "Integrated": tracked people fell and most leavers went to the acquirer.
   - "Restructured": a spin-out or one-way bulk move took the largest share of leavers.
   - "Talent leaking": exits per month after the deal at least double the before rate, and outside employers took most leavers.
   - "Hiring frozen": hires per month after the deal under half the before rate.
   - "Stable": everything else.
   Under 20 exits since the deal: add "tentative".

OUTPUT
- Bottom line: 2 sentences: how much the company bought, which deal moved the most talent, and what it means for me.
- Recommended next step: one action with an owner and a date, and the number behind it.
- "Deals": Date | Company | Size (USD) | Intent | Talent impact. Up to 10, newest first.
- "Before and after": per profiled deal: hires and exits a month, before → after; people tracked before → latest; top 3 outside destinations.
- Gaps: small or undisclosed deals may be missing; the deal month may be the announcement; Draup can't show retention terms.
- Detail: monthly flow and destinations per profiled deal.

RULES
- Total disclosed value covers sized deals only; say how many have none.
- If exits jump months after the deal month, closing may be later: split there.
- Moves to the acquirer are integration, not attrition.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data, and say which name was used. Check each came back: a missing row means an unrecognised name or no data, not zero; retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, and runs to about 3 months ago: print the window and never report months after it. No percentages on fewer than 30 moves.
- A flow of hundreds one way and almost none back is usually a transfer, spin-out or layoff wave: flag it and keep it out of the outside-employer list.
- Label headcount as reported or people Draup tracks; never compare across them.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
List [Company]'s acquisitions in the last [Period] with size and intent; for the 3 largest Draup tracks, compare hires and exits before and after the deal, show where leavers went, label each deal's talent impact, one action for [Why I'm looking].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Profile the next 3 deals on the list the same way.
```

```text
For the deal labelled "Talent leaking", which metros are its leavers in? Top 5 by exits.
```

```text
Run "Talent risk after a rival's acquisition" for the deal with the most exits since closing.
```

```text
Write a 150-word note for our sourcing team on which acquired teams are worth approaching. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Small acquired companies often have too few profiles to read; the deal list is still useful as a map of what capabilities the acquirer is adding.
- Exits that spike well after the announcement often mark the real closing or integration date.
- A spin-out that takes a block of the acquired team usually reads as a bulk move, not as a rival recruiting them.

## Related prompts

- [People due diligence for a deal](../../prompts/13-company-workforce/deal-diligence.md): An integration-risk scorecard for an acquirer and a target: momentum, capability overlap, location overlap, culture gap, HR systems and the employers already recruiting the target's people, rated Low, Medium or High with the evidence.
- [Is a deal's integration under way?](../../prompts/13-company-workforce/deal-integration.md): For a deal closed in the last 12 months: whether the target's job ads are winding down, how many of its people have moved to the acquirer, talent-acquisition leader moves (counts only), integration news and an integration stage.
- [Talent risk after a rival's acquisition](../../prompts/05-talent-competitors/acquisition-talent.md): For an acquisition a rival completed in the last 3 years: whether the acquired company's people are leaving faster than before (integration transfers excluded), where they go, and whether there is a recruiting window for you.
- [Deals that move talent in my market](../../prompts/15-talent-signals/deals-that-move-talent.md): Recent acquisitions, mergers and take-privates in your industry or watch-list ranked by talent impact, with the acquired company's size and hiring trend, the deal type and the likely recruiting window or retention risk for you.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
