[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Peer centre ramp and attrition benchmarks

> **For up to 3 peers with a centre in your candidate cities: how fast each actually grew there, its stage, its local attrition and hiring rates, and whether your planned ramp and attrition assumption sit within peer precedent.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Finance asks "how fast can we really get to full size, and what attrition do we budget for?" for a new or growing centre. Use "Which rivals are growing in our city" to rank who is building up and losing people in one city, "Industry peers with centres in a city" to find which peers are there first, and "One-city centre business case" to cost the centre once the ramp and attrition assumptions are set. | Location Strategy & GCC, Workforce Planner & People Analytics, CHRO & HR Leadership | In-house HR & TA | 4–6 min | Talent flow, Company workforce, Location ecosystem, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Cities]` | Hyderabad, Pune |
| `[Peers]` | woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com |
| `[Our plan]` | Optional: 500 people in 18 months |
| `[Context]` | Optional: finance wants an attrition assumption for the business case |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my capability-centre benchmarking analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Cities: [1–2 candidate or chosen cities, e.g. Hyderabad, Pune]
- Peers: [up to 3 company websites with a centre there, e.g. woodgroveinsurance.com, contosoinsurance.com, litwareinsurance.com]
- Our plan (optional): [headcount and months to reach it, e.g. "500 people in 18 months"]
- Context (optional): [e.g. "finance needs an attrition assumption"]

STEPS (first pass: up to 6 peer-city pairs, about 10 lookups; then offer more)
1. Resolve each city to Draup's metro name. Find each peer by website; if the match is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me.
2. Per peer and city, one monthly series, 24 months ending about 3 months ago, filtered to the city: hires, exits and people Draup tracks there at month end. Under 50 tracked throughout: "no tracked centre here".
3. If the last 1–2 months each show hires or exits under a third of the previous 6 months' average, treat them as incomplete: leave them out and say so. "Latest 12 months" = the 12 complete months before them.
4. Stage, first match wins (editable defaults): Small (under 100 tracked at the end: counts only); Launch ramp (up 50%+ over the series); Scaling (up 15% to under 50%); Steady (−5% to under +15%); Shrinking (below −5%).
5. Ramp: best rolling 12-month net add (hires minus exits) and best single month. A month with hires over 3 times the others' average may be an acquisition or transfer: check the peer's news (365 days at most). Unless news shows organic hiring, remove the excess over the average from the ramp, stage and plan check, label it "likely transfer or acquisition" ("not checked in news" if older than 365 days), and show the raw figure in Detail.
6. Rates, latest 12 months: attrition = exits ÷ average tracked people (start, end) × 100; hiring on the same base. Under 30 exits or hires: counts only.
7. Our plan (if given): monthly net adds needed = headcount ÷ months, against the fastest peer's best 12-month net add ÷ 12: Within peer precedent (at or below); Faster than any peer (up to 1.5 times); No precedent here (above). Attrition assumption = median rate of Steady and Scaling peers (if none, the highest rate available, labelled); yearly backfill hires = headcount × that rate.

OUTPUT
- Bottom line: 2 sentences: how fast peers here grew, what attrition to plan on, and what that means for our ramp and budget.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Peer benchmarks": Peer (city) | Tracked people, start → end | Stage | Best 12-month net add (best month) | Attrition, latest 12 months.
- "Our plan against peers" (if given): Measure | Our plan | Peer benchmark | Verdict. Rows: monthly net adds; attrition assumption; yearly backfill hires.
- Gaps: tracked people sit below real headcount, so real ramps were likely faster; Draup can't see regretted exits, vendor staff or notice periods. Check your HRIS and peers.
- Detail: each pair's monthly table, months dropped and the window.

RULES
- Launch-ramp peers show low attrition because most staff are new: never use their rate alone as the run-rate; say so if they are all you have.
- Rates within 10% of each other (relative, e.g. 5.0% vs 5.4%) are a tie: "no meaningful difference" (editable default).
- "Faster than any peer" is a caution, not a stop.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every city and company to Draup's exact name and say which was used; check each came back (a missing row means not recognised or no data, not zero): retry once with the closest spelling, then write "Not in Draup". Never silently drop an item.
- Put the window and the unit on every number (e.g. "tracked people, Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables; top results first, then end with one line saying exactly what I get if I reply "continue".
- Talent flow counts job moves, not people: print the window.
- Never compare people Draup tracks with reported headcount.
- Label every location figure city or country.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Peers] in [Cities], show how fast each centre grew over 24 months, its stage, local attrition over the latest 12 months, and whether [Our plan] is within peer precedent.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add two more peers in [City] and rerun the benchmark with the same window.
```

```text
Use the attrition assumption to update the yearly backfill hires in "One-city centre business case" for [City].
```

```text
Split our 18-month ramp into quarterly hiring targets that stay within the fastest peer's pace.
```

```text
Which employers do the Steady peers' local leavers move to? Use "Where local centre staff move to".
```

```text
Turn the benchmark into one steering-committee slide. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pick peers that opened in the last 2–3 years as well as mature ones: the young centres show you the ramp, the mature ones show you the run-rate attrition.
- Tracked figures are a floor; peers' real ramps were usually faster, so use the comparison to test the shape of your plan rather than its exact number.
- Attrition in a centre's first year often looks low because almost everyone is new; budget for it to rise as the first cohort reaches 18–24 months.
- Rerun it each quarter once your own centre opens and add yourself as a peer to see your ramp against theirs.

## Related prompts

- [One-city centre business case](../../prompts/04-location-strategy/centre-business-case.md): A forwardable one-page business case for a planned centre in one chosen city: annual base-pay bill by role (median, with 10th–90th percentile bounds and USD), a staffing verdict per role, the bottleneck, peers already in the city and the country's risk basics.
- [Where local centre staff move to](../../prompts/04-location-strategy/leaver-magnets.md): For up to 3 peer centres in one city, the employers their local leavers moved to over the latest tracked year, combined into a ranked list of local talent magnets (who draws from several peers, and who is a net taker), with transfers and one-off bulk moves set aside.
- [Which rivals are growing in our city](../../prompts/05-talent-competitors/city-race.md): For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.
- [Turn a headcount target into hires](../../prompts/09-workforce-planning/headcount-to-hires.md): From today's and target headcount per role, the hires you actually need (growth plus backfill for attrition), a first Green/Amber/Red check of each line against its talent pool and hiring difficulty, the base-pay cost at market median, and plan lines ready to paste into a stress test.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
