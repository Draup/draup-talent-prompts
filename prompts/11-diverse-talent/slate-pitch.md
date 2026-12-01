[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pitch a client on a diverse slate

> **For a staffing, RPO or search firm: the market evidence on whether a client's diverse-shortlist request is deliverable, the longlist it takes, and plain-language talking points that commit to process rather than outcomes, before you accept the brief.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A client asks your firm for a gender-balanced shortlist and you want to set honest expectations on effort, timeline and terms before signing the brief. In-house teams checking their own requisition should use "Is a balanced shortlist realistic here?" instead. | Recruiter & Sourcer, Talent Acquisition Leader, DEI & Early Careers, Staffing & RPO Firms | Staffing & RPO firms | 2–4 min | Talent pool profiles |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Client brief]` | Contoso Retail wants at least 2 women on a shortlist of 4 |
| `[Role and job titles]` | Finance Director: finance director, director of finance |
| `[Place]` | London |
| `[Experience band]` | 12–25 years |
| `[Context]` | Optional: the client's last two searches ran over time |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my search-firm market analyst. Use Draup for Talent for every fact; show the arithmetic.

INPUTS (edit these)
- Client brief: [e.g. "Contoso Retail wants at least 2 women on a shortlist of 4"]
- Role and job titles: [Draup role, then up to 3 profile titles, e.g. Finance Director: finance director, director of finance]
- Place: [city, metro area or country, e.g. London]
- Experience band: [total years, e.g. 12–25 years]
- Context (optional): [e.g. "Tailspin Talent Partners; client's last search overran" — skip if you ran the start-here prompt]

STEPS
1. Resolve Role and Place to Draup's exact names and say which were used.
2. Count Draup profiles holding the job titles in the place within the band by inferred gender (women, men, unknown). Set p = women among known = women ÷ (women + men). An empty count means a name wasn't recognised, not zero.
3. Repeat with no band (whole pool); cross-check with Draup's role gender split in the place.
4. From the brief take n (shortlist size) and k (women wanted). Work out expected women on a shortlist (n × p); the chance of at least k if it mirrors the pool (binomial); and the longlist needed: k ÷ p rounded up to expect k women, and the smallest longlist with an 80% chance of at least k (editable default).
5. Verdict, first match wins: "Deliverable" if the chance is 60% or more; "Deliverable with a bigger longlist" at 30–59%; "Needs a wider brief" under 30% (editable defaults). If not "Deliverable", test one lever: band widened 2 years each side, or the whole country (Draup's exact country name).

OUTPUT
- Bottom line: 2 sentences: whether to take the brief as written and on what conditions.
- Recommended next step: one concrete action (e.g. agree a longlist size before signing) and the number behind it.
- "Market evidence": Measure | Value. Rows: profiles in band; women among known % (band); whole-pool share; expected women on a shortlist; chance of meeting the brief; longlist needed (expected / 80% chance); lever result.
- "What to tell the client": 3 plain-language bullets: what the market supports, what we commit to (longlist size, inclusive outreach, structured assessment), and what would change the odds.
- Gaps: Draup doesn't see availability or interest; check our placement history and local law on shortlist commitments.
- Detail: counts, cross-check, formula.

RULES
- Commit to process, never to the gender of who is shortlisted or hired; word nothing as a quota.
- Under 50 women profiles in the band (editable default) is thin: the brief may need relocation, remote or adjacent titles.
- If the cross-check differs from the band share by over 5 points (editable default), say the verdict uses the band share.
- Check our Draup licence before sharing Draup data with a client; summarise, don't share tables.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling or nearest role and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "Draup profiles, current, 12–25 years"; "% chance"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role, title and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Gender breakdowns are shares of Draup profiles, not of the estimated talent pool; never mix profile counts with talent size. Experience filters shrink the pool: say which band was applied.
- People data is aggregate only: counts and shares. Never output individuals' names, profiles or contact details. Gender is inferred from profiles and has an unknown share; never infer ethnicity, nationality, age or other protected traits.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max); reference tables go under Detail. Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
A client wants [Client brief] for [Role and job titles] in [Place] at [Experience band]. From Draup's inferred gender counts, show if it's deliverable, the longlist needed, and client talking points that commit to process, not outcomes.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Draft the client email setting out the longlist we'll build, the check-in points and what we can and can't commit to. Check your Draup licence before publishing Draup data externally.
```

```text
Which employers in this place have the most women in this role? Use "Where women in a role work" to seed the longlist.
```

```text
Which cities in this country have more women in this role, in case the client accepts relocation or remote?
```

```text
Re-run with the band widened to [new band] and show how the verdict changes.
```

## Tips for better results

- Agree the longlist size and the check-in point in the brief itself; it turns a diversity request into a shared, measurable process.
- If the brief needs a wider band or geography, raising it before you sign usually lands better than explaining a thin shortlist later.
- Keep your own placement history by role and band; over time it calibrates Draup's market odds to your funnel.

## Related prompts

- [Is a balanced shortlist realistic here?](../../prompts/11-diverse-talent/slate-check.md): A feasibility check for a gender-balanced shortlist on one requisition: women's share of the qualified pool (inferred), the odds a typical slate meets your target, the longlist you would need, and which lever (experience band, titles, geography) helps most.
- [Where women in a role work](../../prompts/11-diverse-talent/women-employers.md): The 10–15 employers where the most women in a role work in one place (inferred, aggregate counts), with women's share of each employer's team against the market, to build a diverse target list and spot more balanced teams.
- [Client hiring brief for a staffing pitch](../../prompts/13-company-workforce/client-brief.md): An account brief on a target client for a staffing, project RPO or full RPO pitch: hiring volume and the roles that match what you place, momentum and hiring metros, the recruiting vendors already there and how fragmented they are, contingent workforce, a dated why-now and a fit rating; for RPO, seasonal peaks, talent-acquisition leader changes and the pitch angle.
- [Client and candidate map for one role](../../prompts/07-recruiting-and-sourcing/client-candidate-map.md): One page for a staffing or RPO firm: the employers posting most for a role in a city (client leads) next to the employers holding the most people (candidate sources), with overlaps, your own clients and staffing competitors flagged.

*Tested live with Draup for Talent.*

---

[Back to Diverse talent pipelines](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
