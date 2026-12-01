[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Turn any answer into a slide

> **One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| After any prompt in this library, when you need to present the result to leaders. Use "Board brief on a talent market" when you need a full one-page brief rather than a single slide, "Answer a leader's talent question" when you don't have an answer yet, and "Board Q&A prep for a talent paper" to prepare for the questions the slide will draw. | CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader, HR Business Partner, Staffing & RPO Firms | Everyone | 2–4 min | Talent supply, Pay & rewards, Hiring difficulty, Hiring demand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Source answer]` | the answer above, or paste it |
| `[Audience]` | executive committee |
| `[Message]` | Optional: we should staff the new data team in Lisbon |
| `[Format]` | Optional: 16:9 slide text for PowerPoint |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my executive communications partner. Turn an analysis into one slide a leader can read in 30 seconds. Use Draup for Talent only to re-check numbers.

INPUTS (edit these)
- Source answer: [the answer above, or paste it]
- Audience: [e.g. executive committee; default: senior leaders outside HR]
- Message (optional): [the one point the slide must land, e.g. "we should staff the new data team in Lisbon"; default: you choose from the answer]
- Format (optional): [e.g. 16:9 slide text for PowerPoint; default: plain text with clear sections]

STEPS
1. Read the source answer and list every number that could go on the slide (up to 8), each with its unit, window and place.
2. Re-check the 5 numbers that carry the message: one Draup lookup each, for the same measure, role, place and window; for a figure built from several (e.g. a team cost), re-check its inputs with one lookup per place. Mark each Confirmed (same, or inside the stated range), Updated (show the new value and use it) or Not re-checked (say why). Resolve names to Draup's exact names before re-checking.
3. Choose the message: mine if given, otherwise the strongest conclusion the numbers support.
4. Write the action title: one sentence of 12 words or fewer that states the conclusion and its key number.
5. Write five bullets, each under 15 words, each with one number and its unit and window.
6. Build one table that proves the title: up to 5 rows and 4 columns, best option first.
7. Add a source line: "Source: Draup for Talent ([data used]), pulled [today's date]; [windows]."
8. Write speaker notes of 80–120 words: what to say, the one caveat that matters, and the ask.

OUTPUT
- Bottom line: 2 sentences: the slide's message and whether every key number held up on re-check.
- Recommended next step: where to use the slide and the one question leaders are likely to ask, with the number that answers it.
- "Slide": title, five bullets, table, footnote (caveats such as "annual base pay only" or "modelled estimate"), source line.
- "Speaker notes".
- Gaps: anything on the slide that rests on internal data or that Draup could not re-check.
- Detail: "Number check": Number | In the answer | Re-checked value | Status.

RULES
- Add no new analysis beyond the re-checks; if the answer can't support the message, say so and suggest the message it does support.
- Plain words on the slide: "hiring difficulty score (0–10)", "middle 80% of pay", "estimated talent pool"; keep technical terms out of the title and bullets.
- Never round in a way that changes a ranking or turns "similar" into "bigger".
- Keep the caveats on the slide footnote, not only in the notes.
- If the slide will leave the company, check your Draup licence before publishing Draup data externally.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- A role, place or company missing from an answer means Draup didn't recognise it or has no data there, not zero: say which, retry once with the nearest name or role, else write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- Pay resting on under 30 salaries is indicative only: say so in the footnote.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average, next 3 years). Skill or experience filters shrink the pool and drop the growth figure: say which applied.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Turn [Source answer] into one slide for [Audience]: action title with the key number, 5 bullets, one table (max 5 rows), source line, 100-word speaker notes; re-check up to 5 key numbers in Draup first.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Make a second slide with the detail table for the appendix.
```

```text
Shorten the title to 8 words and give me two alternatives with a different emphasis.
```

```text
Rewrite the speaker notes for a two-minute verbal update without slides.
```

```text
Draft the email that sends this slide to the executive committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Give the message yourself when you know the decision you want; the slide gets sharper and the re-checks focus on the numbers that matter.
- An 'Updated' number in the check is normal when data refreshes; it is better caught here than in the meeting.
- Leaders read the title and the table; if those two agree, the slide works.
- Paste answers from other tools too; the re-check only covers numbers Draup holds and marks the rest.

## Related prompts

- [Board brief on a talent market](../../prompts/17-executive-briefings/board-market-brief.md): A one-page board brief on 2–4 roles across up to 3 markets: three headline messages, one exhibit (talent pool, projected growth, hiring difficulty, base pay, demand trend), the risks, and the decision you want the board to take.
- [Answer a leader's talent question](../../prompts/17-executive-briefings/leader-question.md): A decision-ready answer to an ad-hoc question from your CEO or board ("why can't we hire X?", "should we move Y?"), using only the Draup lookups the question needs: a direct answer, the three numbers behind it, two or three options and a reply you can send.
- [Ask how Draup calculates a number](../../prompts/00-start-here/how-draup-measures.md): A plain-English, shareable explanation of how Draup builds a metric such as hiring difficulty, talent size, supply growth, base pay or the employer-brand score, how far to trust it, a slide footnote and the help-centre link.
- [One-page city talent profile](../../prompts/04-location-strategy/city-profile.md): A one-page profile of one city: cost of living, safety and commute, country-level governance, tax and inflation, the 10 biggest employers after cleaning, and (optional) talent pool, base pay and hiring difficulty for up to 3 of your roles.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
