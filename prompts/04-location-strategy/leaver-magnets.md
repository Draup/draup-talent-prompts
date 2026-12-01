[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Where local centre staff move to

> **For up to 3 peer centres in one city, the employers their local leavers moved to over the latest tracked year, combined into a ranked list of local talent magnets (who draws from several peers, and who is a net taker), with transfers and one-off bulk moves set aside.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Before opening or growing a centre in a city where peer centres already operate, to see which local employers will pull your people once you hire them. Use "Where a rival's leavers go" for one company's leavers in depth (any place), "Which rivals are growing in our city" to rank companies by local net gain, and "Who I'd compete with in a city" for who is posting jobs there now. | Location Strategy & GCC, CHRO & HR Leadership, HR Business Partner, Talent Acquisition Leader | Everyone | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[City]` | Hyderabad |
| `[Peer centres]` | woodgrovebank.com, tailspinbank.com, proseware-bank.com |
| `[Job family]` | Optional: Software Developers |
| `[Our company]` | Optional: northwindhealth.com |
| `[Context]` | Optional: we open a 300-person technology and claims centre here next year |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my location and retention analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- City: [one city, e.g. Hyderabad]
- Peer centres: [up to 3 company websites with a centre in the city, e.g. woodgrovebank.com, tailspinbank.com, proseware-bank.com]
- Job family (optional): [e.g. Software Developers; default: all]
- Our company (optional): [website, e.g. northwindhealth.com — skip if you ran the start-here prompt]
- Context (optional): [e.g. "we open a 300-person centre here next year"]

STEPS
1. Resolve the city to Draup's metro name. Find each peer by website; a different organisation, subsidiary or loose name match: retry once by name, show both, ask me. Check a job family against those Draup tracks.
2. Per peer, filtered to the city (and job family): exits and exit rate, default window (one lookup each).
3. Per peer, same filters: top 15 destinations by exits, with moves back (one lookup each).
4. Clean each list: drop the peer's parent, subsidiaries and same-brand units, "Self Employed" and unnamed rows; merge one group's entries. A destination taking 15+ of a peer's leavers with no moves back, or over 10% of its exits with under a tenth as many back, is a likely transfer, divestiture or outsourcing move: "set aside", out of the ranking (editable defaults; ask me if unsure).
5. Combine: per destination, add exits and moves back across peers; net taken = exits − moves back. Count the peers it draws from. A peer on my list can appear as a destination: keep it, marked "peer".
6. Type each destination by name: peer or in-house centre, IT services or consulting, large tech, staffing, other.
7. With our company, read only our row in each list (exact Draup name) and give our combined rank.

OUTPUT
- Bottom line: 2 sentences: who the local talent magnets are and what that means for retention and pay at our centre.
- Recommended next step: one action (who, by when) and the number behind it.
- "Local talent magnets": Destination | Leavers from my peers (moves, window) | Peers it draws from (of N) | Net taken | Type. Top 10, sorted by leavers.
- "Peer exits": Peer | Exits from the city (moves, window) | Exit rate | Largest destination (moves). Up to 3 rows.
- Gaps: a move counts because it started at the peer's site in the city; the next job may be elsewhere or remote. No reasons, pay or roles: check exit interviews.
- Detail: window, filters, set-aside and removed rows, cleaned lists, our row.

RULES
- Magnet, first match wins (editable defaults): "Strong magnet" if it draws from 2+ peers and takes 30+ leavers in total with a positive net taken; "Magnet" if it draws from 2+ peers; "Single-peer draw" otherwise. Never call a set-aside row a magnet.
- City figures cover only moves with a recorded location: compare peers with each other, never with company-wide totals or headcount.
- A peer with under 30 city exits: counts only, no exit rate.
- Never divide a destination count by another peer's total.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number (e.g. "exits, job moves, 12 months to Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
- Check that every role, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling, nearest role or wider area holding the city, then write "Not in Draup".
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Drop the company's own subsidiaries and parent. No percentages on fewer than 30 moves.
- People data is aggregate only: counts by employer. Never output individuals' names, profiles or contact details. Never infer ethnicity, nationality, age or other protected traits.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Peer centres] in [City], where did their local leavers go over the latest tracked year? Combine into a top-10 list of local talent magnets, showing how many peers each draws from and its net moves, with transfers set aside.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top 3 magnets, run "Hiring and attrition rates vs rivals" against [Our company].
```

```text
Repeat for the Software Developers job family only and show which magnets change.
```

```text
Which skills do the top 2 magnets ask for in their [Role] postings in [City]? Use the last 12 months.
```

```text
Draft a retention brief for our centre leadership on the top 3 local magnets. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Pick peers that run centres like the one you plan (same industry or same kind of work); a mixed list blurs the magnets.
- A magnet that also sends people back to your peers is two-way churn, often a pay-band neighbour rather than a threat.
- Large tech firms and global banks often top these lists; it is usually worth benchmarking your pay against them before launch.
- Re-run each year after opening: your own centre then appears on the peers' lists.

## Related prompts

- [Who I'd compete with in a city](../../prompts/04-location-strategy/local-competition.md): The employers you'd compete with for talent in one city: the biggest local employers (optionally in your industry), the companies posting most for your roles, and the overlap that marks your direct rivals, with whether their local sites are hiring hard.
- [Industry peers with centres in a city](../../prompts/04-location-strategy/industry-centres.md): How many companies in your industry run a capability centre in a city, the 10 largest, how many people Draup tracks for each locally, which are growing or flagged for expansion or layoffs, and the big local employers without a tagged centre.
- [Where a rival's leavers go](../../prompts/05-talent-competitors/leaver-destinations.md): The companies a rival's people moved to over the latest tracked year, how many came to you and your rank, who is out-recruiting you for them, and any layoff news that widens the pool.
- [Which rivals are growing in our city](../../prompts/05-talent-competitors/city-race.md): For one metro, a ranking of up to 5 companies (rivals plus you) by net talent gain over the latest tracked year, with local hires, exits, growth and attrition rates, so you know who is building up and who is losing people you could hire.

*Tested live with Draup for Talent.*

---

[Back to Location and GCC strategy](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
