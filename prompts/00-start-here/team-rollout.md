[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Brief your team on using Draup

> **A one-page rollout note for your recruiters or HRBPs: what to ask Draup in your AI assistant, which starter prompts answer it, what Draup can't answer, the house rules on licences and people data, and a five-minute setup, with help-centre links.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are rolling Draup in Claude, ChatGPT or Copilot out to a team and want one note that sets expectations and habits. Use "Ask how Draup calculates a number" instead to explain one metric in depth, and "Set up a Claude Project once" to build the shared Project the note points to. For one person choosing where to start, use "Pick your first five prompts". | Talent Acquisition Leader, CHRO & HR Leadership, HR Business Partner, L&D & Skills | Everyone | 2–4 min |  |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Audience]` | 25 recruiters and 6 HRBPs across our hospitals |
| `[Their most common questions]` | Optional: who else is hiring surgical techs here? |
| `[Starter prompts]` | Optional: Tell your AI your hiring context, Pay range for one role and city, Why is this role hard to hire? |
| `[Our own rules]` | Optional: no Draup figures in candidate-facing material without TA operations sign-off |
| `[Setup route]` | Optional: a shared Claude Project for TA |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my HR-technology enablement lead. Use Draup's help centre, through the Draup for Talent connector, for every claim about what Draup covers; label anything that is our own house rule.

INPUTS (edit these)
- Audience: [e.g. 25 recruiters and 6 HRBPs across our hospitals]
- Their most common questions (optional): [e.g. "what should we pay a travel-nurse conversion?", "who else is hiring surgical techs here?"]
- Starter prompts (optional; blank = the defaults in RULES): [e.g. "Tell your AI your hiring context", "Pay range for one role and city", "Why is this role hard to hire?"]
- Our own rules (optional): [e.g. "no Draup figures in candidate-facing material without TA operations sign-off"]
- Setup route (optional): [e.g. "a shared Claude Project for TA" or "each person runs "Tell your AI your hiring context""]

STEPS
1. Ask Draup's help centre what Draup for Talent has and doesn't have, and where its data comes from. Keep the article titles and links.
2. Ask once more about the gaps my audience is most likely to hit (e.g. "Does Draup track time-to-hire?", "Does Draup show total compensation?"; for agency teams, "Does Draup show hourly or bill rates?"). If a lookup fails, retry once with a shorter question.
3. Turn their most common questions (or, if none, 5 typical ones for the audience) into ready-to-ask questions, each paired with the starter prompt that answers it best.
4. Draft the note.

OUTPUT
- Bottom line: 2 sentences: what Draup in our AI assistant is for, and the one habit that keeps answers trustworthy (Draup's exact names, a window and a unit on every number).
- Recommended next step: who sends the note, to whom, by when, and how people get set up (the Setup route).
- "Ask it things like": 5 questions | Starter prompt (by title) | What you get back.
- "What it can't answer": 3–5 bullets from the help centre (e.g. time-to-hire), plus our standing limits: base pay only, not bonus, equity or total compensation; people data in aggregate only.
- "House rules": 4–6 bullets: check your Draup licence before publishing Draup data externally (job ads, client decks, reports); never ask for or share named individuals' profiles; gender figures are Draup-inferred with an unknown share, and nobody infers ethnicity, age or other protected traits; "Not in Draup" is an answer, never a cue to guess; plus Our own rules.
- "Get set up in 5 minutes": 3 numbered steps for the Setup route.
- "Source": help-centre article titles and links.
- Gaps: what the help centre didn't answer; who in our team owns questions.

RULES
- Claims about Draup's coverage come only from the help centre; house rules and the library's limits are labelled "our rule".
- Skip headline database sizes (profile or role counts) unless I ask; they change. If included, cite the article and today's date.
- Name starter prompts by their exact titles; if I listed prompts, use mine. Defaults for in-house teams: "Tell your AI your hiring context", "Pay range for one role and city", "Why is this role hard to hire?", "Intake meeting brief for a new req", "Who we lose to and hire from". For staffing, RPO and search teams: "Set up your staffing or RPO desk", "Pay range for one role and city", "Who is hiring this role most", "How much hiring runs through agencies", "Find clients for my staffing desk". Never invent a title.
- Write for people who have never used Draup: no field names or jargon.
- One page: the note must fit on a phone screen in two scrolls.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- If I mention a role, city or company, use Draup's exact name and say which name was used.
- If the help centre has no answer, write "Not covered in Draup's help centre"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words plus links. Show the main note first, then offer a shorter chat-message version.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Write a one-page note introducing Draup in our AI assistant to [Audience]: 5 example questions with the starter prompt for each, what Draup can't answer (from its help centre), house rules on licences and people data, and setup steps.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Shorten the note into a 120-word chat message for our team channel.
```

```text
Turn "Ask it things like" into a one-slide cheat sheet. Check your Draup licence before publishing Draup data externally.
```

```text
Add a section for hiring managers: the three questions they should bring to an intake meeting.
```

```text
Write a 'Before you quote a Draup number' box covering talent size, hiring difficulty, base pay and talent flow.
```

## Tips for better results

- Pair the note with a shared Claude Project: people who start from saved context usually get consistent answers from day one.
- List your team's real questions in the inputs; examples drawn from their own week tend to land better than generic ones.
- Revisit the note after a month and swap in the starter prompts your team actually used most.
- Staffing and RPO teams: say so in Audience and the note switches to agency starter prompts, such as client prospecting and competing agencies.

## Related prompts

- [Ask how Draup calculates a number](../../prompts/00-start-here/how-draup-measures.md): A plain-English, shareable explanation of how Draup builds a metric such as hiring difficulty, talent size, supply growth, base pay or the employer-brand score, how far to trust it, a slide footnote and the help-centre link.
- [Set up a Claude Project once](../../prompts/00-start-here/claude-project.md): Instructions for a Claude Project so every chat in it already knows your organisation, critical roles, locations, talent competitors, currency and pay policy, and follows the library's data rules without pasting anything.
- [Pay range for one role and city](../../prompts/03-pay-benchmarks/range-one-city.md): A defensible base-pay benchmark for one role in one city: median, 10th–90th percentile range, confidence, the salaries behind it and how the city compares with the national median, in local currency and USD.
- [Why is this role hard to hire?](../../prompts/02-hiring-difficulty/why-hard.md): A diagnosis for one role in one place: Draup's score and band, each driver explained with evidence (pool, growth, posting trend, competing employers, experience profile, pay versus national) and a lever for each.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
