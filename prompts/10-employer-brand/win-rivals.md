[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Rivals whose people we can win

> **A short, ranked list of the companies you already hire from whose employees rate them lowest on the themes you are strongest on, with the theme to pitch and the hiring evidence for each, ready to hand to sourcers.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are planning a sourcing push or campaign and need to decide which competitors' employees to approach first. Use "Recruiter pitch card against a rival" instead when you already know the one rival and need a talk track, and "Employer brand vs three rivals" for a strategic comparison with no sourcing angle. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Talent flow, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com · agency: your client's website |
| `[Country]` | Optional: Canada |
| `[Job family]` | Optional: Software Developers |
| `[Context]` | Optional: we need 60 backend engineers by June |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-sourcing strategist. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Country (optional): [one country, e.g. Canada]
- Job family (optional): [e.g. Software Developers; blank = all]
- Context (optional): [e.g. "we need 60 backend engineers by June"]

STEPS
1. Resolve Our company by website (confirm it is the parent company I meant; if not, retry by name, show both, ask me) and match Job family to our company's exact Draup job-family name; say which names were used.
2. Pull our talent flow by company (Country and Job family if given; 12 rows), sorted by moves into us. Drop our parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, keep the top 3 sources.
3. Pull our brand scores (index, reviews, pillars, the 18 themes' scores and weights): the Country view if it has 300+ reviews and we also operate elsewhere, else company-level; say which. Our strengths = Solid themes 0.3+ above our index.
4. Pull each source's brand scores at the same level as ours, one per request.
5. For each source, find its win themes: our strengths where we beat it by 0.3+, Solid on both sides. Rank by number of win themes, then total gap.
6. Verdict per source, first match wins: "Unknown" = under 300 reviews or a strength theme missing (never ranked first); "Target first" = 2+ win themes and 10%+ of all moves into us in the rows pulled; "Target" = at least 1 win theme; "Hard sell" = none.

OUTPUT
- Bottom line: 2 sentences: the source to target first, the theme likely to resonate there, and what it means for sourcing.
- Recommended next step: who sources where, by when, the lead theme, and the moves-in figure behind it.
- "Where to source": Source | Moves in / out | Win themes (ours vs theirs) | Verdict. Up to 3 rows, best first, window printed.
- Pitch lines: one candidate-friendly sentence per Target source on its top win theme; no scores, no criticism.
- Gaps: what Draup lacks (scores by role or level, why individuals move); check internally recent hires' sources and offer declines.
- Detail: our strengths; each source's 18 themes next to ours; flow rows removed and why.

RULES
- Solid = weight 30+ and at least 0.5% of that view's total theme weight. Gaps under 0.3 points are ties. Bulk move = 100+ moves one way, under 10% back (likely an acquisition or outsourcing deal): set aside, say so. All editable defaults.
- Compare like with like (all company-level or all the same country); never mix.
- Write "likely to resonate", never "will switch". A Hard-sell top source still sends us people for reasons scores miss (pay, schedule, location).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves in, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company, place and job family I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Of the companies [Our company] already hires from ([Country], [Job family]), which have employees rating them lowest where we are strongest? Rank the top 3 sources by Draup brand gaps, with the theme to pitch for each.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a "Recruiter pitch card against a rival" for the Target-first source.
```

```text
Write a 90-word outreach message for people at [Source] that leads with our top win theme. Check your Draup licence before publishing Draup data externally.
```

```text
Run the same ranking for the next 3 sources by moves into us.
```

```text
Which cities do most of our hires from [Source] come from? Split the moves by location.
```

## Tips for better results

- Run it with a job family when you can: the companies feeding one team often differ from the company-wide list.
- Review counts don't follow company size: a large source can rest on few reviews, so check the count before trusting a gap.
- A source you already hire many people from is a proven channel; a win theme there often lifts response rates more than opening a new one.
- Country narrows the talent flow; if nearly all your people are in that country, the company-wide brand view says the same with fewer lookups.

## Related prompts

- [Recruiter pitch card against a rival](../../prompts/10-employer-brand/pitch-card.md): A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.
- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Graduate pitch against rival employers](../../prompts/12-campus-and-early-careers/graduate-pitch.md): The employer-brand scores of the three biggest entry-level hirers for your role in a city, where each is weakest on what graduates care about, and three campus pitch lines that play to those gaps.
- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
