[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Our engagement survey against the market

> **Your engagement survey themes set beside Draup's employer-brand scores for you and 2–3 peers, each placed as a Confirmed gap, Hidden risk, Inside-only issue, Confirmed or Untold strength, or At parity, so the readout says where the outside view agrees with your staff and where it doesn't.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You present engagement-survey results to the executive committee or board and someone asks "how does this compare outside?". Use "Our employer-brand scorecard" for the brand view alone without survey data, and "Employer brand vs three rivals" for a full head-to-head on every theme. | CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader | In-house HR & TA | 2–4 min | Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | woodgrovebank.com |
| `[Peers]` | adatuminsurance.com, humongousinsurance.com, fabrikaminsurance.com |
| `[Survey results]` | Career growth 58% favourable (norm 66%); Pay fairness 52% (60%); Job security 61% (65%) |
| `[Scale]` | Optional: % favourable |
| `[Context]` | Optional: the board asks how we compare outside |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-insights lead preparing our engagement survey readout. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peers: [2–3 websites, e.g. adatuminsurance.com, humongousinsurance.com, fabrikaminsurance.com — skip if you ran the start-here prompt]
- Survey results: [up to 8 themes, each with our score and our benchmark, e.g. "Career growth 58% favourable (norm 66%); Pay fairness 52% (60%); Job security 61% (65%)"]
- Scale (optional): ["% favourable" (default) or "1–5 mean"]
- Context (optional): [e.g. "the board asks how we compare outside"]

STEPS
1. Find each company by website; if the name returned is a subsidiary, venture arm or loose name match, retry by name, show both and ask me. First pass: us and 2 peers; offer the third.
2. Per company, one lookup: brand index, review count, the 18 theme scores and weights. Thin = weight under 30 or under 0.5% of that company's total.
3. Map each survey theme to the closest Draup theme (e.g. career growth → Career Advancement; pay fairness → Compensation; managers → Leadership & Management; job security → Work Environment & Safety, approximate). Mark weak matches "approximate"; no sensible match = "No market equivalent", left out of the grid.
4. Inside view per theme: Above if our score beats our benchmark by 5% of the scale or more (5 points favourable, 0.2 on a 1–5 mean), Below if as far under, else In line (editable).
5. Outside view per mapped theme: our Draup score vs the average of usable peers (theme not Thin); 0.3+ above = Above, 0.3+ below = Below, else Tie.
6. Place each theme, first match wins:
   - Not judged: outside view Thin (for us or every peer) or missing, or no benchmark given.
   - Confirmed gap: inside Below and outside Below.
   - Hidden risk: inside In line or Above, outside Below.
   - Inside-only issue: inside Below, outside Tie or Above (likely fairness, communication or local, not market position).
   - Confirmed strength: inside Above and outside Above.
   - Untold strength: inside In line, outside Above.
   - At parity: everything else.

OUTPUT
- Bottom line: 2 sentences: where survey and market agree, where they disagree most, and what it means for the action plan.
- Recommended next step: one action (owner, what, by when) on the top Confirmed gap or Hidden risk, with its two numbers.
- "Survey vs market": Survey theme (our score vs benchmark) | Draup theme | Us vs peer average (0–10) | Placement. Confirmed gaps and Hidden risks first; up to 8 rows.
- "What it means": 3 bullets: placement → action (fix, explain, or tell candidates).
- Gaps: Draup scores cover all levels and countries, with no history or unit cut; check results by unit and exit-interview themes internally.
- Detail: each company's index, reviews, pillars, mapped theme scores and weights.

RULES
- Never set a survey score against a Draup score: compare the survey only with our benchmark, and Draup scores only with peers'.
- Use the peer average only with 2+ usable peers; with one, label it "one peer, directional".
- If our company has under 300 reviews, call every outside view directional; if under 50, stop after step 2 and say the outside view isn't reliable (editable defaults).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company to Draup's exact name before pulling data and say which name was used; if nothing matches, retry once with Draup's closest spelling; never silently drop one.
- Check every company came back in each answer. A missing one means Draup didn't recognise it or has no data, not zero: say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". No data = "Not in Draup"; never fill gaps from memory or outside sources; if a step comes back empty or odd, say so and try one fallback.
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Scores within 0.3 are a tie. Use scores only; never quote or paraphrase reviews.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map my engagement survey themes [Survey results] to Draup's employer-brand themes, compare our Draup scores with [Peers], and place each theme as a confirmed gap, hidden risk, inside-only issue, strength or parity.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top Hidden risk, run "Does brand explain losing people to rivals?" against the company we lose most people to.
```

```text
Show the same comparison for our largest country only, using Draup's scores for that country.
```

```text
Turn the placements into one board slide with the two actions we are committing to.
```

```text
Draft three recruiting messages from our Confirmed and Untold strengths. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Use the same benchmark you report internally (company norm or last year's score) so the inside view matches your existing readout.
- Hidden risks are often worth more attention than confirmed gaps: they can surface in candidates' decisions before they show in your survey.
- An Inside-only issue on pay usually points to fairness or communication rather than pay levels; check range position and pay communication before funding increases.
- Keep the theme mapping fixed from year to year so changes in placement mean something.

## Related prompts

- [Our employer-brand scorecard](../../prompts/10-employer-brand/scorecard.md): A one-screen scorecard of how employees rate your company in Draup: the 0–10 brand index and the reviews behind it, the five pillars, your strongest and weakest themes, and which weak spots employees talk about most.
- [Employer brand vs three rivals](../../prompts/10-employer-brand/head-to-head.md): A side-by-side of your employer-brand scores against up to three talent competitors (named by you, or the companies you swap the most people with), showing where you clearly win, where you clearly lose and which rival to position against.
- [Board workforce scorecard against peers](../../prompts/17-executive-briefings/peer-scorecard.md): A fixed-layout quarterly scorecard of you against 2–3 peers: tracked hiring rate, exit rate and workforce growth, job postings with their year-on-year change, and Draup's employer-brand score with its review count, ranked where ranking is fair, with three "so what" lines.
- [Board Q&A prep for a talent paper](../../prompts/17-executive-briefings/board-qa-prep.md): The 8 questions directors are most likely to ask about your talent paper, each with a one-line answer backed by a re-checked Draup number (window and unit) or a clear "internal data needed" marker, plus the 2 questions the paper should answer before it goes out.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
