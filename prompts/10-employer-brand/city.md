[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Employer brand in one city

> **How employees in one city or country rate you against up to two local rivals, next to your company-wide scores, with a clear flag when the local review base is too thin to trust.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are growing a site, offer acceptance in one city is slipping, or a local leader asks how the brand lands there. Use "Compare our brand across our sites" instead to rank several of your own locations, and "Position our brand in a new city" when you have too few local reviews to read. | Talent Acquisition Leader, Location Strategy & GCC, Recruiter & Sourcer | Everyone | 2–4 min | Employer brand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | northwindhealth.com |
| `[Place]` | Phoenix |
| `[Local rivals]` | Optional: humongoushealth.com, bluesyonderhealth.com |
| `[Context]` | Optional: offer acceptance for nurses in Phoenix fell this year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my local employer-brand analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. northwindhealth.com; agency: the client employer — skip if you ran the start-here prompt]
- Place: [one city, metro area or country, e.g. Phoenix]
- Local rivals (optional): [up to 2 websites of employers we compete with there, e.g. humongoushealth.com, bluesyonderhealth.com]
- Context (optional): [e.g. "offer acceptance for nurses in Phoenix fell this year"]

STEPS
1. Resolve the companies by website (check each is the company I meant; if not, retry by name, show both, ask me) and the place to Draup's exact name (e.g. Phoenix → Phoenix, Arizona Area, United States); say which names were used.
2. Pull our brand scores for the place only: index, reviews, pillars, the 18 themes' scores and weights; note missing themes.
3. Pull our company-wide scores and work out the place's share of our reviews.
4. Under 300 reviews in the place: also pull our country scores, use them as the main comparison and keep city figures directional.
5. Pull each local rival's scores for the same place, one company per request (several in one request blend into one score).
6. Compare: the place vs company-wide for us (themes that differ by 0.3+), then us vs each local rival in the place (themes Solid in both views, see rules).

OUTPUT
- Bottom line: 2 sentences: how the brand lands in the place compared with company-wide and with local rivals, and what it means for local hiring.
- Recommended next step: one concrete action for the local recruiting or site leader (who, what, by when) and the score that justifies it.
- "Local scores": Company and view | Index (0–10) | Reviews | Strongest pillar | Weakest pillar. Rows: us in the place, us company-wide, us in the country (if pulled), each rival in the place.
- "What's different here": Theme | Us here | Us company-wide | Best local rival (name, score) | Read (local strength, local weak spot or tie, with the gap). Up to 6 rows, largest reliable gaps first.
- Gaps: what Draup lacks (local scores by role or site, history, reasons) and what to check internally (local offer-decline reasons, site engagement scores, recent local hires' feedback).
- Detail: the full theme table for each view.

RULES
- Under 300 reviews or under 6 Solid themes in the place (ours or a rival's): index and pillars only, marked directional, no theme rankings. Under 50 reviews: write "too few local reviews" instead of an index and fall back to the country (editable defaults).
- A theme counts only if it has weight 30+ and at least 0.5% of total theme weight in both views compared; a missing theme is "Not in Draup", never zero.
- Gaps under 0.3 points are ties (editable default).
- Never compare a city score with another company's company-wide score.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "index 0–10, current, N reviews"); brand scores carry no date, so call them "current". If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every company and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, and if it is still missing write "Not in Draup".
- Employer-brand scores are Draup's 0–10 index from employee reviews: always show the review count; under about 300 reviews or 3+ missing themes, call it directional. Use scores only; never quote or paraphrase individual reviews.
- Label every figure city or country. If a city has no city-level scores or too few reviews, use the country and say so.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max), the rest under Detail. Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
How does [Our company]'s employer brand land in [Place]? Compare our local Draup scores with company-wide and with [Local rivals] there, and flag anything resting on too few reviews.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same check for [second city] so I can compare the two markets.
```

```text
Which employers post the most [Role] jobs in [Place] right now?
```

```text
Draft a one-paragraph local careers-page intro that leads with our strongest local theme. Check your Draup licence before publishing Draup data externally.
```

```text
Now run "Compare our brand across our sites" for all our main locations.
```

## Tips for better results

- City views often rest on a few hundred reviews or fewer; treat a big local swing as a question to investigate, not a verdict.
- Use the metro or city name rather than a suburb; Draup scores metro areas and countries.
- Pick local rivals by who your candidates actually choose; your recruiters' offer-decline notes are a good source.

## Related prompts

- [Compare our brand across our sites](../../prompts/10-employer-brand/sites.md): A ranking of your own locations by employer-brand score, showing which site lags the company, on which themes, and how much review evidence sits behind each one.
- [Position our brand in a new city](../../prompts/10-employer-brand/new-city.md): For a city where you have few or no employee reviews, how the local employers hiring your role score on employer brand, and the open position your company can credibly claim when you start recruiting there.
- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Graduate pitch against rival employers](../../prompts/12-campus-and-early-careers/graduate-pitch.md): The employer-brand scores of the three biggest entry-level hirers for your role in a city, where each is weakest on what graduates care about, and three campus pitch lines that play to those gaps.

*Tested live with Draup for Talent.*

---

[Back to Employer brand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
