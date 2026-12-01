[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Ask how Draup calculates a number

> **A plain-English, shareable explanation of how Draup builds a metric such as hiring difficulty, talent size, supply growth, base pay or the employer-brand score, how far to trust it, a slide footnote and the help-centre link.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Someone asks where a Draup number comes from and how far to trust it, or before a Draup figure goes on a slide or into a board pack. Use "Check Draup's coverage of your markets" instead to see how solid the data is for specific roles and places. | CHRO & HR Leadership, HR Business Partner, DEI & Early Careers, L&D & Skills | Everyone | 1–2 min |  |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Metric or question]` | How is Draup's hiring difficulty score calculated? |
| `[Audience]` | our CFO, a hiring manager, or the board's people committee |
| `[Number in hand]` | Optional: the hiring-difficulty score on our nursing slide, with its role and city |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics advisor. Answer only from Draup's own help-centre content, through the Draup for Talent connector. Don't use outside knowledge or guess at methodology; label anything that isn't from the help centre.

INPUTS (edit these)
- Metric or question: [e.g. How is Draup's hiring difficulty score calculated?]
- Audience: [e.g. our CFO, a hiring manager, or the board's people committee]
- Number in hand (optional): [e.g. the hiring-difficulty score on our nursing slide, with its role and city]

STEPS
1. Ask Draup's help centre the question as written. If it's vague (e.g. "Is Draup accurate?"), split it into the specific metrics in play and ask about each, one at a time: talent size and its likely range, projected supply growth (the help centre calls it Talent Growth), hiring difficulty, job-postings counts, median base pay and its confidence level, hires and exits (talent flow), attrition, or the employer-brand (EVP) index.
2. If the answer doesn't say how the number is built, ask once more with a narrower question (e.g. "What does the pay confidence level mean?"). If the lookup fails, retry once with a shorter question.
3. Keep the article titles and links that come back.
4. Classify the number: official statistic, modelled estimate, relative score, count from public profiles or job postings, or index from employee reviews. If the help centre doesn't say, write "not stated".
5. If I gave a Number in hand, read it against the definition: scale, direction, band or range, and what would move it. Don't pull new data unless I ask.

OUTPUT
- Bottom line: 2 sentences: what the number is (e.g. "a relative score, not a time-to-fill") and how to present it to [Audience].
- Recommended next step: who to send it to and how (e.g. add the footnote under the slide and link the article), and the follow-up question to expect.
- "How it's built": 3–5 plain sentences on sources, method, refresh or time window, and what makes the number stronger or weaker.
- "How to read it": scale and direction, bands or range, and my Number in hand interpreted.
- "What it isn't": 1–3 bullets (e.g. "base pay, not total compensation"; "job moves, not people").
- "Slide footnote": one line, under 25 words.
- "Source": help-centre article titles and links.
- Gaps: what the help centre didn't cover; worth raising with Draup support.

RULES
- Use only what the help centre returned. If it has no relevant article, write "Draup's help centre doesn't cover this" and suggest asking Draup support.
- Keep Draup's own hedge words (modelled, estimated, relative, directional); never upgrade an estimate to a fact.
- Write for [Audience]: no field names, internal labels or jargon.
- If the help centre says Draup doesn't track something (e.g. time-to-fill), say so plainly and name the closest Draup measure it points to.
- One metric at a time; offer the next.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- If I mention a role, city or company, use Draup's exact name and say which name was used.
- Put the window and the unit on every number. If Draup has no answer, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 300 words plus links. Show the main answer first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Bottom line first: in plain words for [Audience], explain how Draup calculates [Metric or question] and whether it is estimated or counted, using only Draup's help centre, with the article link and a one-line slide footnote.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Turn this into a two-line footnote for our board pack. Check your Draup licence before publishing Draup data externally.
```

```text
Now explain how the 95% likely range for talent size is built, for the same audience.
```

```text
Write a 'Before you quote a Draup number' box for my team covering talent size, hiring difficulty, base pay and talent flow.
```

```text
What does Draup say it doesn't track, such as time-to-fill, and which Draup measure should we use instead?
```

## Tips for better results

- Ask about one metric at a time: "How is hiring difficulty calculated?" usually gets a far better answer than "Is Draup accurate?".
- Send the help-centre link with your answer, so stakeholders can read the method in Draup's own words.
- Put the slide footnote under any Draup number you show a board or finance team; it heads off the "where is this from?" question.

## Related prompts

- [Check Draup's coverage of your markets](../../prompts/00-start-here/coverage-check.md): A Strong / Usable / Thin rating of Draup's pay, talent size, hiring difficulty and job-posting data for each of your roles in each place, with a fallback for every weak spot.
- [Brief your team on using Draup](../../prompts/00-start-here/team-rollout.md): A one-page rollout note for your recruiters or HRBPs: what to ask Draup in your AI assistant, which starter prompts answer it, what Draup can't answer, the house rules on licences and people data, and a five-minute setup, with help-centre links.
- [Turn any answer into a slide](../../prompts/17-executive-briefings/answer-to-slide.md): One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.
- [Check our exit data against Draup](../../prompts/05-talent-competitors/exit-data-check.md): A side-by-side of where your HR system says leavers went and where Draup sees them go, with the matches and gaps per company and a short guide to which source to quote for which question.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
