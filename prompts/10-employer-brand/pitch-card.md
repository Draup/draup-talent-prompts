[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Recruiter pitch card against a rival

> **A one-screen card a recruiter can use with candidates at (or holding an offer from) one named rival: up to three honest reasons to choose you, topics to handle with care, answers to likely objections, and how many people move between the two.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A recruiter is approaching candidates at a specific competitor, or a finalist is weighing your offer against theirs. Use "Employer brand vs three rivals" instead for a strategic comparison across several competitors. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Employer brand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com · agency: your client's website |
| `[Rival]` | fourthcoffeehealth.org |
| `[Role]` | Registered Nurse |
| `[Place]` | Optional: Dallas-Fort Worth |
| `[Context]` | Optional: the rival pays sign-on bonuses |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting coach. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com; agency: the client employer — skip if you ran the start-here prompt]
- Rival: [one website, e.g. fourthcoffeehealth.org]
- Role: [e.g. Registered Nurse]
- Place (optional): [city, metro area or country, e.g. Dallas-Fort Worth]
- Context (optional): [e.g. "the rival pays sign-on bonuses"]

STEPS
1. Resolve both companies by website (confirm each is the parent company I meant; if not, retry by name, show both, ask me) and the place to Draup's exact names; say which were used.
2. Pull brand scores for both (index, reviews, pillars, 18 themes' scores and weights), for the Place if set; if either has under 300 reviews there, use company-level for both and say so.
3. Sort Solid themes, first match wins: Shared weakness (both under 6.0), Our edge (we lead by 0.3+), Their edge (they lead by 0.3+), else Tie.
4. Pull talent moves with the rival (Place's country if given): joined us from it, left us for it. Keep only the rival's own row.
5. Write the card: up to 3 pitch points from Our edge, ordered by our weight (under 3: add high-scoring ties as "we match them"; an edge on a theme below our index is "better than there", never a headline); for each Their edge, an honest reframe (what we offer instead, or a question to ask); for each Shared weakness, an acknowledgement, not a sell.

OUTPUT
- Bottom line: 2 sentences: the strongest reason a rival's candidate should talk to us, and the topic to handle carefully.
- Recommended next step: the recruiter's next-call move (one question, one point) and the score behind it.
- "Pitch card": Point | What to say (one candidate-friendly sentence, no scores) | Evidence (theme, ours vs theirs). Up to 3 rows.
- "Handle with care": Their edge or Shared weakness | Honest response. Up to 4 rows.
- "Likely objections": 3 likely objections (pay, flexibility, growth), each answered in one sentence from the scores, or "check with the hiring manager" if the data can't support it.
- "Movement between us": joined us from them, left us for them, net, window printed.
- Gaps: what Draup lacks (the rival's offer, employer pay for this role, team culture; scores and moves cover all roles); check internally our offer range, sign-on policy and the manager's selling points.
- Detail: both companies' theme scores and weights.

RULES
- The card is for the recruiter: never tell a candidate a score or say "employees rate us higher". Sell what we offer; never criticise the rival.
- Solid = weight 30+ for either company and at least 0.5% of its total theme weight. All cut-offs are editable defaults.
- Staffing or search firms: present it as the client's case; the client approves every claim first.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"; "moves out, 12 months to [month]"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. No percentages on fewer than 30 moves.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Build a recruiter pitch card for [Role] candidates at [Rival]: our 3 strongest honest reasons from Draup brand scores, topics to handle with care, answers to likely objections, and moves between [Our company] and [Rival].
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn the pitch card into a first message under 90 words to a [Role] at [Rival]. Check your Draup licence before publishing Draup data externally.
```

```text
Which other employers do people from [Rival] most often move to?
```

```text
What's the market base pay for [Role] in [Place], so I can handle the pay objection?
```

```text
Build the same card against [second rival].
```

## Tips for better results

- Lead with your edge on a theme employees talk about a lot: a small lead on a big topic lands better than a big lead on a niche one.
- When the rival is ahead on something candidates care about, acknowledging it often builds more trust than avoiding it.
- Agencies: share the card with your client first; the client should confirm each point reflects the team the candidate would join.
- Set the Place when both companies are large there: the local view can show gaps the company-wide scores hide.

## Related prompts

- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Does brand explain losing people to rivals?](../../prompts/10-employer-brand/attrition-rival.md): Whether employer brand plausibly explains the people you lose to your top destination employers: the moves in and out, the themes where each destination outscores you, and the retention fix those themes point to.
- [Graduate pitch against rival employers](../../prompts/12-campus-and-early-careers/graduate-pitch.md): The employer-brand scores of the three biggest entry-level hirers for your role in a city, where each is weakest on what graduates care about, and three campus pitch lines that play to those gaps.
- [Which rivals are cutting, and who gains](../../prompts/05-talent-competitors/cutting-who-gains.md): One ranked list of up to 3 rivals by recruiting opportunity: job-cut or restructuring news from the last 90 days, where each rival's leavers have been going, your share and rank, and who is beating you to that talent.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
