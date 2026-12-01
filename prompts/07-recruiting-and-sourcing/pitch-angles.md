[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Candidate pitch versus target employers

> **Three pitch lines per target employer, built from where its employees rate it weakest and where your company scores better or has a real strength, plus a check of your pay range against the local market band.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You know which companies you recruit from and need a reason for their people to listen. Use "Recruit from one target company" instead for a full read on a single company (pool size, tenure, where its people go). | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 4–6 min | Employer brand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[My company]` | northwindhealth.com |
| `[Target employers]` | northwindservices.com, contososervices.com |
| `[Role]` | Data Engineer |
| `[City]` | Hyderabad |
| `[My pay range]` | Optional: INR 2,200,000–2,800,000 annual base |
| `[My strengths]` | Optional: hybrid 2 days, owns the data platform end to end |
| `[Context]` | Optional: we can't match consulting bonuses |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruitment marketing partner. Use Draup for Talent for every fact.

INPUTS (edit these)
- My company: [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Target employers: [2–3 websites you recruit from, e.g. northwindservices.com, contososervices.com]
- Role: [the job you are filling, e.g. Data Engineer]
- City: [metro area, e.g. Hyderabad]
- My pay range (optional): [annual base, local currency, e.g. INR 2,200,000–2,800,000]
- My strengths (optional): [what's true about the job, e.g. "hybrid 2 days, owns the data platform end to end"]
- Context (optional): [anything else, e.g. "we can't match consulting bonuses"]

STEPS
1. Resolve each company by website, plus Role and City; say which names were used. If a website returns a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If my company isn't in Draup, continue with My strengths only and say so.
2. Employer brand: for my company and each target, pull Draup's employer-brand scores for [City]. Under about 300 city reviews or missing sub-scores? Use company-level scores and say so. Keep only the index, review count, pillar scores and sub-scores with weights.
3. For each target, find its 3 weakest sub-scores among those with weight over half the average (editable default). Put my score next to each.
4. Edge = my score 0.5+ higher; tie = within 0.3 either way (no meaningful difference); anything else = no edge (editable defaults).
5. Pay: the market annual base for [Role] in [City]. Try employer-level pay once. Place My pay range against the market band.
6. Pitch lines: for each target, 3 lines leading with something I genuinely offer where it scores weakest (an edge from step 4 or one of My strengths), phrased as what we offer, never as criticism. With neither, write "no evidenced edge"; never invent one.

OUTPUT
- Bottom line: 2 sentences: the strongest overall angle and the target where it lands best.
- Recommended next step: one action (e.g. "use the flexibility line in this week's outreach") and the score gap behind it.
- "Where each target is weakest": Target | Index (reviews) | 3 weakest (score) | My score on those | Edge?
- "Pitch lines": per target, an opener plus 3 lines, each tagged with its score gap or strength.
- "Pay check": market band, where my range sits, employer figures with salary counts.
- Gaps: scores are company or city level, not team level; check your offer-decline reasons and exit interviews.
- Detail: pillar scores for every company; low-weight sub-scores left out.

RULES
- Don't name the target company inside a line meant for candidates.
- If my pay range sits below the market median, don't lead with pay.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "employer-brand score, 0–10, with review count"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or with missing sub-scores, call it directional. Use scores only; never quote or paraphrase individual reviews or the job titles in them.
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Employer-level pay: show how many salaries each figure rests on; leave out anything under 3 salaries (anecdotal) and call under 30 indicative only.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [My company] with [Target employers] on Draup employer-brand scores in [City]: each target's 3 weakest areas, where we're ahead, 3 pitch lines per target, and a pay check for [Role].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the pitch lines for [Target] into a 90-word InMail. Check your Draup licence before publishing Draup data externally.
```

```text
Add one more target employer: [website].
```

```text
Show the 5 pillar scores for all companies side by side.
```

```text
Which of these targets holds the most [Role] people in [City]?
```

## Tips for better results

- Pitch your strength, not their weakness: candidates often respond better, and it keeps copy safe to send.
- City-level scores can differ from company scores; use the city when it has enough reviews.
- If your company isn't in Draup, fill in My strengths: the prompt still maps them to each target's weak spots.
- At banks, retailers and other employers with large frontline workforces, city scores mostly reflect frontline staff: read them as company culture, not team culture.

## Related prompts

- [Recruit from one target company](../../prompts/07-recruiting-and-sourcing/company-deep-dive.md): A sourcing read on one company: how many people in your role it has in your city, how long they've stayed, where its people leave to, its employer-brand weak spots and any recent cuts, ending in a Go, Maybe or Skip call; or, in profile-only mode, where those people sit, their inferred gender mix and where they came from.
- [How movable is this talent pool](../../prompts/07-recruiting-and-sourcing/approachability.md): How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.
- [Recruiter pitch card against a rival](../../prompts/10-employer-brand/pitch-card.md): A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.
- [Recommend an offer range for a req](../../prompts/03-pay-benchmarks/offer-range.md): Floor, target and stretch base pay for one req or up to 5 at once, built from Draup's pay benchmark, the experience-band median and hiring difficulty, with a flag per req showing which offer needs approval first, and the risk at each point plus manager talking points when there is one req.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
