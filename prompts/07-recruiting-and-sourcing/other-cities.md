[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Other cities to source from

> **A ranked list of other cities in the country where people in your role live, with Draup profile counts and local base pay against your home city, so you can open remote or relocation searches where the pool is deep and pay expectations fit.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your home city is fished out, or the role can be remote or relocated. Use "Target companies to source from" instead for employers inside one city. | Recruiter & Sourcer, Talent Acquisition Leader | Everyone | 2–4 min | Talent pool profiles, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Scientist |
| `[Country]` | Spain |
| `[Home city]` | Madrid |
| `[Region]` | Optional: Catalonia |
| `[Work model]` | Optional: remote within the country |
| `[Context]` | Optional: we pay home-city rates wherever people live |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my sourcing researcher. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you are filling, e.g. Data Scientist]
- Country: [e.g. Spain]
- Home city: [where the team sits, e.g. Madrid]
- Region (optional): [state or province, e.g. Catalonia; advised for large countries]
- Work model (optional): [remote, hybrid with relocation, or occasional travel; default: remote within the country]
- Context (optional): [anything else, e.g. "we pay home-city rates wherever people live"]

STEPS
1. Resolve Role, Country, Home city and Region to Draup's exact names; say which were used.
2. Where the people are: count the people who hold [Role] in each metro of [Region], or of [Country] if no Region (Draup's talent-pool profiles). The list can run to dozens of metros: keep the top 10 and note the home city's rank and count.
3. Pay: annual base median and 10th–90th percentile for [Role] in the top 8 metros, [Home city] if outside them, and [Country] as a whole, in one pass (local currency, USD at Draup's rate, confidence). A metro missing from the answer has no Draup pay data: say so.
4. For each metro, the pay gap against the home city's median (%).
5. Read each metro in this order, first match wins (editable defaults): Thin = under 5% of the home city's count or under 50 profiles; Pay unknown = no Draup pay, or a placeholder (several metros share one median, or a 10th percentile equals its 90th): label it "indicative", keep the row, leave it out of the pay gap and never rank it first; Open now = median at or below the home city (within 3% counts as level; editable default); Deep but pricey = median above home. If a smaller metro's median sits above the main hub's on Medium or Low confidence, label it "indicative".
6. Order the Open now metros: by size for hybrid with relocation; by size, then pay gap, for remote.

OUTPUT
- Bottom line: 2 sentences: the best 2–3 cities to open and what pay to expect there.
- Recommended next step: one action (e.g. "open a remote search in City A and City B this week at the home-city band") and the single data point that justifies it.
- "Where else the talent is" (top 10): City | Matching profiles | Median base (local currency) | vs home city | Read.
- "Pay note": the country median and 10th–90th percentile, and whether your home band travels.
- Gaps: profile counts aren't the full talent pool; Draup doesn't show willingness to relocate or remote preferences; check licensing, local employment rules and your remote-work policy.
- Detail: metros 11–20; confidence per city.

RULES
- Profile counts are Draup profiles, not talent-size estimates: never add them to or compare them with talent size.
- Compare pay only within this one pay pull (same date and method).
- Never suggest paying below a city's 10th percentile.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "matching profiles, current"; "median annual base pay, EUR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Pay is annual base pay in local currency: show the currency, the USD equivalent using Draup's own exchange rate, the 10th–90th percentile range and Draup's confidence level. Base pay only: not bonus, equity or total compensation.
- People data is aggregate only: counts by employer, school, title, location or experience. Never output individuals' names, profiles or contact details. Never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Other cities in [Country] with [Role] talent: profile counts by metro, base pay vs [Home city], and which to open now for remote or relocation hiring.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add base pay for [City] and [City] and redo the ranking.
```

```text
Run "Target companies to source from" for the top Open now city.
```

```text
Show the same table for [Peer role].
```

```text
Write a short remote-role job-ad paragraph that names the top 3 cities. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pair this with your remote-work policy before opening searches: pay and employment rules vary by place.
- Smaller cities with Medium or Low pay confidence are worth checking against your own offers before you commit to a band.
- Run it for adjacent roles too: some cities are deep in one role and thin in its neighbours.
- For large countries, fill in Region: national metros often crowd out the in-state cities candidates will actually move between.

## Related prompts

- [Target companies to source from](../../prompts/07-recruiting-and-sourcing/target-companies.md): The 15 employers where people in your role and city work today, split into in-house employers and IT-services or consulting firms, each flagged if it is also advertising the same role, plus five companies to search first.
- [Intake meeting brief for a new req](../../prompts/07-recruiting-and-sourcing/intake-brief.md): A one-page intake brief, for you or ready to forward to the hiring manager: what the role is, how big the local pool is (and how much of it fits the experience ask), how hard it is to hire, the pay band against your budget, who you'll compete with, how each of the manager's asks compares with the market, and three trade-offs to agree.
- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.
- [Find easier cities for a hard role](../../prompts/02-hiring-difficulty/easier-places.md): The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today.

*Tested live with Draup for Talent.*

---

[Back to Recruiting and sourcing](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
