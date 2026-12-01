[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Our hiring plan against rivals' hiring

> **For up to 2 lines of your hiring plan, how your planned hires compare with the employers posting most for the same role and city, how fast up to 3 named rivals' postings are changing, and where you would be the most visible hirer in the market.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A hiring plan is close to final and leaders ask "will we stand out or get lost, and is anyone scaling faster than us?". Use "Who is hiring this role most" for a sourcing view of competing employers without your plan, and "Which rivals are growing in our city" for rivals' overall workforce growth from talent flow. | Workforce Planner & People Analytics, Talent Acquisition Leader, CHRO & HR Leadership | In-house HR & TA | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Hiring plan]` | Warehouse Associate \| Columbus, Ohio \| 300; Data Engineer \| Dallas \| 30 |
| `[Rivals]` | fourthcoffee.com, northwindtraders.com, litwaregoods.com |
| `[Context]` | Optional: we are Contoso Retail; the Columbus hires are for a new distribution centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive workforce analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Hiring plan: [up to 2 lines in the first pass, Role | Location | Planned hires in the next 12 months, e.g. "Warehouse Associate | Columbus, Ohio | 300; Data Engineer | Dallas | 30"]
- Rivals: [up to 3 websites, e.g. fourthcoffee.com, northwindtraders.com, litwaregoods.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we are Contoso Retail; the Columbus hires are for a new distribution centre"]

STEPS
1. Resolve every role and location. Find each rival by website; if the name returned is another organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: 2 lines.
2. Windows: window 2 = the 12 most recent complete months, window 1 = the 12 before.
3. Per line, the top 15 employers posting for the role in the location in window 2, no job boards. Merge duplicates, flag likely staffing and IT-services or consulting firms by name (some carry no industry tag); the largest in-house poster is the market leader.
4. Per line, the rivals' postings in one lookup per window, so rivals outside the top 15 still appear. A rival with no row has no matching postings: write 0 and say so.
5. Calculate per line: our plan as a multiple of the leader's window-2 postings, where our plan would rank if counted as postings, and each rival's change = (window 2 − window 1) ÷ window 1. Change is "thin" when the larger window has fewer than 30 postings; window 1 of 0 with window 2 at 30+ = "new".
6. Flag each line (editable defaults; check in this order, first match wins):
   - Most visible: our plan equals or exceeds the leader's postings.
   - Crowded: 3 or more in-house employers each posted at least as many as our plan.
   - Room to hire: everything else.
   Separately, Rival move per line: the fastest named rival whose postings rose 25% or more (not thin) or are "new"; else "none".

OUTPUT
- Bottom line: 2 sentences: where our plan stands out or gets lost; the fastest-moving rival.
- Recommended next step: one action (who, what, by when) and the number that justifies it.
- "Plan vs market": Line | Our plan (next 12 months) vs market leader (postings, window 2) | Our rank if counted as postings | Flag | Rival move.
- "Rivals": Rival | Line | Postings, window 1 | Postings, window 2 | Change.
- Gaps: rivals' actual hires and attrition, their pay and offer terms, your employer-brand pull; offer to check who we lose people to.
- Detail: the cleaned top-15 list per line with type (in-house, staffing, IT services).

RULES
- Postings are job ads, not hires: one ad can fill many frontline openings and several ads can chase one specialist. Read comparisons as visibility and pressure, never as market share of hires.
- Staffing and IT-services firms never count as the market leader or towards Crowded; list them separately.
- If a rival's postings look thin for its size, or drop to 0 in window 2 after a non-zero window 1, say they may now sit under a subsidiary, unit or brand name and offer one retry.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, city and company to Draup's exact name first and say which was used. A missing row in any answer means an unrecognised name or no data there, never zero: say which, retry once with Draup's closest spelling or nearest role, else write "Not in Draup"; never silently drop an item.
- Put the window and the unit on every number (e.g. "postings, Nov 2025–Oct 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings: state both windows. Leave out job boards and aggregators, flag staffing firms, merge duplicate company names before ranking, and separate IT-services and consulting employers from in-house employers. Growth = window 2 vs window 1. Company postings carry no pay.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare my [Hiring plan] (role | location | hires) with the top employers posting for each role and city, show how [Rivals]' postings changed over two 12-month windows, and flag where we'd be the most visible hirer.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the line flagged Most visible, what base pay and benefits should we lead with so our volume doesn't push pay up across the market?
```

```text
Run "Can we hire this many here?" for the line where a rival is scaling fastest.
```

```text
Show each rival's postings for [Role] by month over the last 24 months, so we can see when they hire most.
```

```text
Turn the comparison into a short note for the CHRO on where our plan will be most visible to candidates and rivals.
```

## Tips for better results

- Being the most visible hirer is not always bad: it can build a local employer brand fast, but it also invites rivals to recruit from your new team.
- Rival names often post under subsidiaries or brand names; if a big rival shows few postings, check its other units.
- Use the same rival list as your talent-competitor list so every planning prompt compares like with like.

## Related prompts

- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- [When to time our hiring waves](../../prompts/09-workforce-planning/hiring-wave-timing.md): A quarter-by-quarter phasing of your hiring plan for one role in one location, based on 24 months of job postings (busy and quiet quarters that repeat in both years) and when up to 3 named peers post most.
- [Which rivals are growing in our city](../../prompts/05-talent-competitors/city-race.md): For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
