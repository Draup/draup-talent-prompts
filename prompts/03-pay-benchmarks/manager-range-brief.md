[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Explain new pay ranges to managers

> **A manager-ready sheet for up to 6 roles in one country: how each midpoint moved, where the new range sits against Draup's market median, how hard the role is to hire, how the change compares with the latest inflation figure, a message type and talking point per role, and short answers to three questions managers ask.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| After ranges are approved and before managers talk to their teams, so they can explain the changes consistently. Use "Pay brief for the remuneration committee" for the committee version, "Audit our pay ranges against market" to decide the ranges in the first place, and "Retention brief for a team's manager" when one team is under attrition pressure. | Total Rewards & Compensation, HR Business Partner | In-house HR & TA | 2–4 min | Pay & rewards, Hiring difficulty, Location ecosystem |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Country]` | Spain |
| `[Range changes]` | Store Manager \| EUR 24,000 \| EUR 25,200; Category Manager \| EUR 39,000 \| EUR 39,500 |
| `[Increase budget]` | Optional: 3.5% average merit |
| `[Audience]` | store and area managers |
| `[Context]` | Optional: Contoso Retail; letters go out in March |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my reward communications partner preparing managers for new pay ranges. Use Draup for Talent for every fact.

INPUTS (edit these)
- Country: [one country, in full, e.g. Spain]
- Range changes: [up to 6 rows: role | old midpoint | new midpoint, annual base, e.g. "Store Manager | EUR 24,000 | EUR 25,200"]
- Increase budget (optional): [e.g. "3.5% average merit"]
- Audience: [e.g. "store and area managers"; default: line managers]
- Context (optional): [e.g. "Contoso Retail; letters go out in March"]

STEPS
1. Resolve the country and every role to Draup's exact names and say which were used; a non-Draup title gets the nearest role, said so.
2. One pay lookup for all roles at country level: median, 10th and 90th percentiles, confidence, reported salaries and refresh date.
3. One hiring-difficulty lookup for all roles in the country (0–10 score with its band).
4. One location lookup: the country's latest inflation (consumer prices, % year on year), its month, and the figure about four months earlier.
5. Per role: midpoint change = new ÷ old − 1; position = new midpoint ÷ Draup median × 100; gap to inflation = midpoint change minus latest inflation, in points. Inflation direction: rising, falling or flat (within 0.3 points) against the earlier figure. Increase budget given: say if each midpoint change is above or below it.
6. Message type per role, first match wins:
   - "Check before sharing": no Draup figure, Low confidence, a 10th equal to the 90th, under 30 salaries or no salary count, or a midpoint that went down.
   - "Catch-up": new position under 95% (editable default).
   - "Above market": new position over 110% (editable default).
   - "Hard to hire": hiring difficulty High or Very High and position 95–110% (no difficulty score = "Unknown", never Hard to hire).
   - "In line": the rest.
7. Draft a 2-sentence plain-language talking point per role from its message type, and answers to three manager questions: "Why did my range move less than prices?", "Why does this role move more than that one?", "What can I tell someone who says a rival pays more?". If no role moved less than prices, replace the first with "Does my pay go up by the same amount as the range?".

OUTPUT
- Bottom line: 2 sentences: what the new ranges mean against market and prices, and the one role managers will get questions about.
- Recommended next step: one action, owner and date, and the figure behind it.
- "What changed and why" table: Role | Midpoint change (%) | New position vs market (%) | Hiring difficulty | Message type. Up to 6 rows, Check before sharing last.
- Talking points: one per role.
- Manager Q&A: the three answers, 60 words each at most, using only the figures above.
- Gaps: no merit-budget, minimum-wage or collective-agreement data in Draup; inflation is a country figure.
- Detail: Draup medians with 10th–90th, salaries, confidence, refresh date, inflation months and direction.

RULES
- Talking points never quote Draup's median or percentiles to employees, and never promise an increase; positions are shown to managers only.
- Never call a range change "inflation-proof" or say pay "kept up" unless the change is at or above the latest inflation figure.
- Hiring difficulty within 0.3 points between roles is no meaningful difference: don't use it to explain why one role moved more.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Put the unit and Draup's refresh month on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check every role came back; a missing row means unrecognised or no data, not zero: retry once with the nearest role, else write "Not in Draup".
- Pay is annual base pay in local currency, with the USD equivalent at Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+.
- Label every location figure city or country. Inflation is a country figure.
- Keep to about 500 words including tables.
- End with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Country], explain new pay ranges for [Range changes] to [Audience]: midpoint change, position against Draup's market median, hiring difficulty, change against inflation, talking points and a manager Q&A. Base pay only.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite the talking points for store managers with fewer numbers and a friendlier tone.
```

```text
Run the same sheet for [Next country] with these roles.
```

```text
For the Catch-up roles, draft a two-line note managers can use when someone asks when their pay will reach market.
```

```text
Turn the Q&A into a one-page FAQ for the HR intranet. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Brief HR business partners first; they field most follow-up questions from managers.
- Where your structure has a statutory or collective-agreement floor, check frontline medians against it before sharing: Draup's frontline figures can mix part-time or youth pay.
- Keep market positions with managers; employees usually respond better to the range and the reason than to a market percentage.
- Run it country by country: inflation and market position rarely tell the same story across countries.

## Related prompts

- [Pay brief for the remuneration committee](../../prompts/17-executive-briefings/remco-pay-brief.md): A committee-ready brief on base pay for up to 5 critical roles in 1–2 locations: where your pay or range midpoints sit against Draup's market median and 10th–90th percentile, which hard-to-hire roles lag, the annual cost to close those gaps and the decision to ask for.
- [Audit our pay ranges against market](../../prompts/03-pay-benchmarks/range-audit.md): For up to 10 existing pay ranges, each midpoint as a percentage of Draup's market median (or the median for the level's years), lag, match or lead flags, range edges outside the market's 10th–90th, and the cost to bring lagging midpoints to market.
- [Structure increase by country](../../prompts/03-pay-benchmarks/structure-increase.md): An indicative salary-structure increase for each of 2–4 countries, built from Draup's latest country inflation figure and where your midpoints sit against Draup's market medians, with the method shown so reward can adjust it.
- [Retention brief for a team's manager](../../prompts/05-talent-competitors/team-retention-brief.md): A one-page brief a people manager can use before stay conversations: how hard the market is pulling at the team's main role in its city, who could recruit the team, where its pay sits, where our people have gone, the brand themes we win or lose on, a High, Elevated or Normal pressure call and five talking points.

*Tested live with Draup for Talent.*

---

[Back to Pay benchmarks](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
