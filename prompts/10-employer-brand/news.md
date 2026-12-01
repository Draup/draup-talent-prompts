[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# News that could hurt our employer brand

> **A 90-day read of layoffs, restructuring, centre openings, hiring plans and HR leadership news about you and up to two talent rivals, with the stories candidates are most likely to raise and an honest recruiter answer for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before a hiring push or campus season, or when recruiters say candidates keep asking about something in the news. Use "Recruiter pitch card against a rival" instead when you need a full talk track against one competitor, and "Our employer-brand scorecard" for how employees rate you overall. | Recruiter & Sourcer, Talent Acquisition Leader, CHRO & HR Leadership | Everyone | 2–4 min | News signals, Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com · agency: your client's website |
| `[Rivals]` | Optional: cohoindustrial.com, fabrikammotors.com |
| `[Window]` | Optional: last 90 days (up to 365) |
| `[Context]` | Optional: campus season starts in January |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my employer-brand risk monitor. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com; agency: the client employer — skip if you ran the start-here prompt]
- Rivals (optional): [up to 2 websites, e.g. cohoindustrial.com, fabrikammotors.com — skip if you ran the start-here prompt]
- Window (optional): [default 90 days; up to 365]
- Context (optional): [e.g. "campus season starts in January"]

STEPS
1. Resolve each company by website (confirm it is the parent company I meant; if not, retry by name, show both, ask me); say which names were used.
2. One request per company: Draup news in the window on layoffs, restructuring, centre openings, large hiring plans and HR or leadership changes, with the company named.
3. Clean each list (see the news rule; same-name companies count as mis-tagged) and bucket each story by content, not tag: Cuts and restructuring, Growth and hiring, Leadership and HR, Legal or reputation, Other.
4. Rate each of our stories, first match wins: High = cuts, restructuring, legal or immigration issues touching the roles or countries we hire in; Medium = any other cut, restructuring or legal item; Positive = hiring, new centres or learning investment; Low = the rest.
5. Pull our company-level brand scores once (index, reviews, theme scores and weights). For each High or Medium story, name the theme the worry maps to (cuts → Work Environment & Safety; pay freezes → Compensation; restructuring → Career Advancement) and our score.

OUTPUT
- Bottom line: 2 sentences: the story candidates will most likely raise, whether our brand data helps answer it, and what it means for hiring.
- Recommended next step: who briefs recruiters on what, by when, and the story behind it (headline, outlet, date).
- "Our news": Date | Headline (short) | Bucket | Impact | Theme (our score). Up to 8 rows, High first, then newest.
- "Rivals' news": Rival | Story (date) | Bucket | What it means for us (recruit from them, or expect questions). Up to 3 rows per rival.
- "Recruiter answers": one honest, factual sentence per High story, marked "check with comms first" if disputed or unfolding.
- Gaps: what Draup lacks (social-media sentiment, internal announcements, outlets it doesn't track); check internally comms' approved lines and the real scope of any cuts.
- Detail: every kept story with outlet and date; dropped stories and why.

RULES
- If sources give different job-cut numbers, show both; never add a number a story doesn't give.
- Never name individuals: describe leaders by role (e.g. "the new HR head").
- A rival's cuts are a recruiting opening only if they touch roles we hire; say which, or say "unclear".
- Brand scores are overall ratings, not reactions to a story: never link a score to a news item as cause.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "news, last 90 days"; "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- News: state the window (90 days by default, up to 365). The company must be the actor; drop duplicates, re-dated stories and mis-tagged items. Job-cut numbers are "as reported"; if sources conflict, say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 500 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Scan Draup news from the last 90 days for [Our company] and [Rivals]: layoffs, restructuring, centre openings, hiring and HR leadership moves. Flag what candidates will ask about and give recruiters an honest answer for each.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the recruiter answers into a one-page FAQ for our recruiting team.
```

```text
Which roles were affected by [Rival]'s cuts, and how many people in those roles does Draup show in [City]?
```

```text
Rerun this for the last 365 days so I can see the pattern over the year.
```

```text
Draft a short, factual careers-page note on our hiring plans that addresses the top story. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it monthly in busy hiring seasons: candidates often bring up stories recruiters haven't seen.
- Different outlets often report different job-cut numbers for the same event; brief recruiters on the range, not one figure.
- Agree recruiter answers with your comms team before use; a consistent line often matters more than the exact wording.

## Related prompts

- [Recruiter pitch card against a rival](../../prompts/10-employer-brand/pitch-card.md): A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.
- [Our employer-brand scorecard](../../prompts/10-employer-brand/scorecard.md): A one-screen scorecard of how employees rate your company in Draup: the 0–10 brand index and the reviews behind it, the five pillars, your strongest and weakest themes, and which weak spots employees talk about most.
- [Talent news on one company](../../prompts/15-talent-signals/company-news.md): A cleaned 90-day digest of one company's talent news (hiring plans, new sites, cuts, leadership changes, deals), set against its current hiring pace, with three talking points for a candidate conversation or a leadership update.
- [Turn a news item into actions](../../prompts/15-talent-signals/signal-to-action.md): For one headline you paste (a layoff, a rival's new centre, a leadership change or a deal): whether Draup confirms it, how much talent is at stake in your roles and where it sits, and a dated 30-day plan with owners.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
