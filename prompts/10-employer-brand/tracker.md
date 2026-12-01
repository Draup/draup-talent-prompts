[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Quarterly brand tracker snapshot

> **One dated, paste-ready table of the employer-brand score, review count, five pillars and top "Fix first" theme for you and up to five peers, with the change since the snapshot you last saved.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You report employer brand every quarter or half-year and need the same compact table each time, because Draup shows current scores without history. Use "Our employer-brand scorecard" instead for a full read of one company, and "Employer brand vs three rivals" to analyse where you win and lose theme by theme. | CHRO & HR Leadership, Talent Acquisition Leader, HR Business Partner | Everyone | 2–4 min | Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com · agency: your client's website |
| `[Peers]` | cohoindustrial.com, fabrikammotors.com, adventure-works.com (up to 5; the first pass runs 3) |
| `[Last snapshot]` | Optional: paste the table this prompt gave you last quarter |
| `[Context]` | Optional: for the Q1 people report |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my employer-brand reporting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Peers: [up to 5 websites, e.g. cohoindustrial.com, fabrikammotors.com, adventure-works.com; the first pass runs 3 — skip if you ran the start-here prompt]
- Last snapshot (optional): [paste the tracker table this prompt gave you last time]
- Context (optional): [e.g. "for the Q1 people report"]

STEPS
1. Resolve each company by website and check each is the parent company I meant (different organisation, subsidiary or loose name match: retry by name, show both, ask me); say which names were used. If the pasted snapshot uses a different name for a company, say so before comparing.
2. Pull company-level brand scores for us and the first 3 peers, one company per request: index, reviews, the five pillars (Basic, Safety, Social, Self-Esteem, Self-Actualization) and the 18 themes' scores and weights. Offer to run the remaining peers next.
3. Fix-first theme per company: among its Solid themes scoring 0.3+ below its own index with weight at or above its median Solid weight, the one with the most weight; none qualifies: write "none".
4. If I pasted a last snapshot, compare each company with it. Change label, first match wins: "Not comparable" = company missing from the snapshot, or its review count fell by 10%+ (the data was rebuilt); "Up" = index +0.3 or more; "Down" = index −0.3 or more; else "No meaningful change" (show the raw difference). Apply the same 0.3 test to each pillar.
5. Rank companies by index. Companies within 0.3 points of each other are tied; say so rather than ranking them.

OUTPUT
- Bottom line: 2 sentences: where we rank, the biggest change since the last snapshot (or "first snapshot"), and what it means for next quarter's employer-brand plan.
- Recommended next step: who acts on what by when, and the figure behind it.
- "Brand tracker, [today's date]": Company | Index (0–10) | Reviews | Fix-first theme (score) | Change. Us first, then by index. A plain table, ready to paste into a tracker.
- What changed: up to 3 lines on pillar moves of 0.3+ since the last snapshot, or "none".
- Gaps: what Draup lacks (history, reasons behind changes, scores by role or level); check internally engagement-survey trends and hiring outcomes over the same period.
- Detail: "Pillars, [today's date]": Company and its five pillar scores, ready to paste; each company's Solid-theme count and median Solid weight.

RULES
- Use only scores pulled today and figures I pasted; never estimate a past score.
- Company-level scores only, for every company, every time; a city or country view never goes into the tracker.
- Solid = weight 30+ and at least 0.5% of that company's total theme weight; the 0.3 change band and the 10% review-drop test are editable defaults.
- Say "improved" or "declined" only for an Up or Down label; smaller moves are "no meaningful change".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current" and date the snapshot today. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 400 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a dated brand tracker for [Our company] and [Peers]: Draup index, reviews, five pillars and each company's Fix-first theme in one paste-ready table, with the change since [Last snapshot] if I paste it.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the remaining peers and add them to the tracker table.
```

```text
Run "Our employer-brand scorecard" for the company whose index moved most.
```

```text
Turn the tracker into a one-slide summary for our CHRO's quarterly people review. Check your Draup licence before publishing Draup data externally.
```

```text
Which peers have our strongest theme as their Fix-first theme? Suggest how recruiters could use that.
```

## Tips for better results

- Save each snapshot where your team can find it; the Change column only works if you paste the last one back in.
- Keep the same peers from quarter to quarter: swapping peers changes your rank without anything changing in the market.
- Employer-brand scores move slowly on large review bases, so "no meaningful change" is a common and honest answer for a quarter.
- A sharp fall in a company's review count often follows a merger or a renamed company; restart that company's series rather than compare.

## Related prompts

- [Our employer-brand scorecard](../../prompts/10-employer-brand/scorecard.md): A one-screen scorecard of how employees rate your company in Draup: the 0–10 brand index and the reviews behind it, the five pillars, your strongest and weakest themes, and which weak spots employees talk about most.
- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
