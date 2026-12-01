[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Employer brand vs three rivals

> **A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before an EVP refresh, a competitive-hiring push or a leadership review of why candidates choose others. Use "Recruiter pitch card against a rival" instead when a recruiter needs talking points against one named rival this week, and "Rivals whose people we can win" when you need a ranked sourcing target list. | Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner | Everyone | 4–6 min | Employer brand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com · agency: your client's website |
| `[Rivals]` | Optional: cohoindustrial.com, fabrikammotors.com, adventure-works.com (blank = Draup's talent flow picks them) |
| `[Country]` | Optional: Germany |
| `[Context]` | Optional: we keep losing offer-stage engineers |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Rivals (optional): [up to 3 websites, e.g. cohoindustrial.com, fabrikammotors.com, adventure-works.com; blank = talent flow picks them — skip if you ran the start-here prompt]
- Country (optional): [narrow the talent-flow pick to one country, e.g. Germany]
- Context (optional): [e.g. "we keep losing offer-stage engineers"]

STEPS
1. Resolve each company by website and confirm each is the parent company I meant (different organisation, subsidiary or loose name match: retry by name, show both, ask me); say which names were used.
2. If I gave no rivals, pull our talent flow by company (Country if given; 12 rows), ranked by total moves both ways; drop our own parent, subsidiaries, former units and bulk moves (see rules), merge duplicate names, and take the top 3.
3. Pull brand scores for us and each rival, one company per request: index, reviews, pillars, and the 18 themes' scores and weights.
4. For each theme, work out our score minus each rival's; a gap counts only if the theme is Solid on both sides, else "thin".
5. Label each theme: Clear win (we beat every rival by 0.3+), Clear loss (every rival beats us by 0.3+), Mixed, or Tie.
6. Rival to position against: most moves out from us (talent-flow rivals), otherwise the one beating us on the most Solid themes.

OUTPUT
- Bottom line: 2 sentences: our index rank, the theme that most separates us from rivals, and what it means for hiring.
- Recommended next step: one action (who, what, by when) and the gap that justifies it.
- "Head-to-head": Company | Index (0–10) | Reviews | Standout strength | Standout weakness (Solid theme furthest from the group average). Us first, then by index.
- "Where we win and lose": Theme | Us | Best rival (name, score) | Gap | Verdict (Mixed: who we beat). Up to 8 rows: Clear wins and losses, then Mixed by largest gap to any rival; no ties. If nothing is Clear, say so.
- Talent-flow rivals: moves in, out and net, window printed.
- Gaps: what Draup lacks (scores by role or level, history, decline reasons) and what to check internally (offer-decline reasons, exit interviews).
- Detail: pillars and all 18 themes (score, weight) per company.

RULES
- Gaps under 0.3 points are ties. Solid = weight 30+ and at least 0.5% of that company's total theme weight. Bulk move = 100+ moves one way, under 10% back (likely an acquisition, divestiture or outsourcing deal): set aside, say so. All editable defaults.
- Compare company-level scores only, never a city or country view.
- A rival under 300 reviews stays in; mark its comparisons directional.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Our company]'s Draup employer-brand scores with [Rivals] (or our top 3 talent-flow rivals): index, reviews, pillars, clear theme wins and losses, and which rival to position against.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Build a "Recruiter pitch card against a rival" for the rival we lose most people to.
```

```text
Turn our clear wins into three recruitment messages. Check your Draup licence before publishing Draup data externally.
```

```text
Run the same comparison for [City], using each company's scores there.
```

```text
Run "Quarterly brand tracker snapshot" for us and these rivals so I can track the change next quarter.
```

```text
Is our brand the reason we lose people to [Rival]? Check the talent moves and the theme gaps.
```

## Tips for better results

- Leave Rivals blank the first time: the companies you actually swap people with are often not the ones leadership names.
- Four companies means four large lookups; if your AI runs short of room, run two rivals at a time.
- A rival's lead on a theme employees talk about a lot usually matters more than a bigger lead on a thin one.
- Large peers in one industry (IT services, hospital systems) often sit within a few tenths of each other on the overall index; the theme gaps and a city view usually say more.

## Related prompts

- [Recruiter pitch card against a rival](../../prompts/10-employer-brand/pitch-card.md): A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.
- [Rivals whose people we can win](../../prompts/10-employer-brand/win-rivals.md): A short, ranked list of the companies you already hire from whose employees rate them lowest on the themes you are strongest on, with the theme to pitch and the hiring evidence for each, ready to hand to sourcers.
- [One-page company talent profile](../../prompts/13-company-workforce/talent-profile.md): A one-page talent profile of any employer: size and data coverage, what and where it is hiring, whether its workforce is growing, where it adds people, its HR agenda and employer-brand score, plus one action.
- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
