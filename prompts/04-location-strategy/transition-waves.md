[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which roles to move offshore first

> **A wave plan for up to 6 roles you plan to move to a new centre: how much more (or less) often your industry already hires each role in the destination country than its overall norm, whether the city's pool can take your hires, the base-pay saving per head, and Wave 1, 2, 3 or Hold for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Once the centre's city is chosen (or nearly) and you must decide which onshore roles move first. Use "What peers run from their centres" to see what named peers run from that city, "Offshoring savings on base pay" for a fuller savings case across up to 3 destinations, and "Can this city staff our new centre?" for a month-by-month hiring-wave plan once the roles are agreed. | Location Strategy & GCC, Workforce Planner & People Analytics, HR Business Partner, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Hiring demand, Talent supply, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Insurance |
| `[Home country]` | United States of America |
| `[Destination city]` | Hyderabad |
| `[Roles and planned hires]` | Software Development Engineer 200, Data Analyst 80, Claims Associate 120, Actuarial Analyst 40 |
| `[Context]` | Optional: claims leads must stay onshore for licensing |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my centre-transition planner. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [e.g. Insurance — skip if you ran the start-here prompt]
- Home country: [full name, e.g. United States of America]
- Destination city: [e.g. Hyderabad]
- Roles and planned hires: [up to 6, e.g. Software Development Engineer 200, Data Analyst 80, Claims Associate 120, Actuarial Analyst 40]
- Context (optional): [e.g. "claims leads must stay onshore for licensing"]

STEPS (about 12 lookups)
1. Resolve the industry, countries, city and roles; nearest role for titles Draup doesn't name, said.
2. Baseline: job postings, last 12 months, from companies whose main industry is Industry, in the home and destination countries (one lookup). Baseline offshore share = destination ÷ (home + destination).
3. Per role, the same postings in both countries (one lookup per role). Offshore index = role offshore share ÷ baseline share.
4. Destination city pool for all roles (one lookup): size, 95% range, growth/yr (projected). Share of pool = hires ÷ pool.
5. Pay, one lookup each for all roles: home-country and destination-city median base pay with 10th–90th percentiles, confidence and salaries. Saving per head = home median − destination median, in USD at Draup's rate, and as % of home.
6. Evidence, first match wins (editable defaults): Too few postings (home + destination under 40: unknown); Proven offshore (index 1.5+); At industry norm (0.75 to under 1.5); Rarely offshored (under 0.75).
7. Wave, first match wins (editable defaults): Hold (no pool row, pool under 50, or hires over 5% of pool: another city or a partner); Wave 1 (Proven offshore, hires at or under 2% of pool); Wave 2 (Proven offshore at 2–5%, or At industry norm); Wave 3, pilot first (Rarely offshored or Too few postings). Within a wave, higher saving first.

OUTPUT
- Bottom line: 2 sentences: which roles move first and which hold, and the yearly base-pay saving of Wave 1 (hires × saving).
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Wave plan": Role | Offshore index (evidence) | Hires as % of city pool | Saving per head, USD (%) | Wave. Wave 1 first.
- "What sits behind it": 3 bullets: the baseline share, the role furthest above it, the role furthest below it and the likely reason.
- Gaps: postings show in-house hiring, not work sent to vendors, so work offshored through partners looks "rarely offshored"; Draup can't see licensing, regulatory or client-contact limits. Check with operations, compliance and partners.
- Detail: postings per role and country, pools with ranges, local pay with ranges and salaries.

RULES
- Judge roles on the index, never raw destination postings: online posting habits differ by country. These counts can sit well below other Draup posting totals; never compare them with other posting figures.
- Unknown evidence or indicative pay can't be Wave 1. Mark indicative savings "indicative" and never order a wave by them; a negative saving is "no saving".
- Saving is base pay only, before set-up, transition or vendor costs; not a forecast.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and country to Draup's exact name and say which was used; check each came back (a missing row means not recognised or no data, not zero): retry once with the closest spelling or nearest role, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Pay is annual base pay in local currency: show currency, USD at Draup's rate, the 10th–90th percentile range and confidence. Base pay only: not bonus, equity or total compensation.
- Show salaries behind each pay figure; under 30, Low confidence, or a 10th percentile equal to the median is indicative only.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months. Label every location figure city or country.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Roles and planned hires] moving from [Home country] to [Destination city], compare how often [Industry] already hires each role offshore against its norm, check the city pool and pay saving, and assign Wave 1, 2, 3 or Hold.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the Wave 1 roles, build a quarterly hiring plan with "Can this city staff our new centre?".
```

```text
For the roles on Hold, test a second city or a partner with "Who could build our centre for us?".
```

```text
Show which companies in our industry post the Wave 1 roles most in the destination country.
```

```text
Rerun with Kraków as the destination city so I can compare the wave plans.
```

```text
Turn the wave plan into one slide for the steering committee. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- The index compares each role with your industry's own offshore norm, so it still works where online posting habits differ between countries.
- Claims and policy-servicing work is often offshored through outsourcing partners, so it can look rarer here than it is; check vendor use before ruling it out.
- A role your industry rarely hires offshore can still move, but a small pilot team usually de-risks it before a full wave.
- Agree the wave order with operations and compliance before sharing savings figures: licensing and client-contact rules often decide the last roles to move.

## Related prompts

- [What peers run from their centres](../../prompts/04-location-strategy/peer-centre-scope.md): For up to 3 peers with a centre in one city: the people Draup tracks there, what functions and work types they hire for there, a scope label per peer and which of your planned functions are already proven locally.
- [Can this city staff our new centre?](../../prompts/04-location-strategy/centre-staffing.md): A role-by-role staffing check for a planned centre in one city: planned hires against the local talent pool and competing postings, hiring difficulty, a Staffable / Stretch / Place elsewhere verdict per role, the bottleneck role, a hiring-wave plan and fallback metros.
- [Offshoring savings on base pay](../../prompts/03-pay-benchmarks/offshoring-savings.md): A base-pay savings case for moving or building a team of up to 5 roles in up to 3 destinations: per-head and team saving in USD, talent depth at each destination, data confidence and country inflation, plus what the case leaves out.
- [Is a company moving work offshore?](../../prompts/13-company-workforce/offshore-shift.md): Whether a company's hiring is shifting from its home country to offshore countries: each country's share of hires and postings across two windows, changes in people tracked, dated centre-opening and job-cut news, and a verdict with what it means for you.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
