[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Hardest roles to hire in my industry

> **Your industry's most-posted roles in one country, each with Draup's 0–10 hiring-difficulty score and its drivers, talent pool size and projected growth, ranked into a Critical / High / Manageable scarcity list ready for a risk register.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Building the talent section of a risk register, preparing a board or ExCo view of scarce skills, or sense-checking which industry roles to plan early for. Use "A client's hardest roles to fill" for one company's postings, and "Rank open roles by hiring difficulty" when you already have your own list of roles. | CHRO & HR Leadership, Workforce Planner & People Analytics, Talent Acquisition Leader | Everyone | 4–6 min | Hiring demand, Hiring difficulty, Talent supply |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Industry]` | Life Sciences |
| `[Country]` | Germany |
| `[Roles to add]` | Optional: Biostatistician |
| `[Context]` | Optional: we are Fabrikam Manufacturing, building a medical-equipment line |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my talent-risk analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Industry: [a top-level industry, e.g. Life Sciences]
- Country: [one full country name, e.g. Germany]
- Roles to add (optional): [up to 2 specialist roles to score as well, e.g. Biostatistician]
- Context (optional): [e.g. "we are Fabrikam Manufacturing, building a medical-equipment line"]

STEPS
1. Resolve [Industry] and [Country] to Draup's exact names and say which were used. Use a top-level industry from Draup's postings-by-industry list (e.g. Life Sciences); a sub-industry such as Biotechnology returns empty lists, so use its parent and say so.
2. Pull the top 30 job titles in [Industry]'s postings in [Country] for the latest 12 months (job portals excluded). Merge variants; drop titles with no role meaning (e.g. "production employee", trainee schemes) and flag roles from another industry's services. Keep the 5 most-posted roles (editable default) plus any Roles to add.
3. Map each role to Draup's role name (e.g. "senior clinical research associate" to Clinical Research Associate). Common titles may not be Draup roles (e.g. relationship manager to Banking Relationship Manager): use the nearest and say so; if none is close, use the next title.
4. Pull Draup's hiring-difficulty score for all kept roles in [Country] in one lookup and convert it to the 0–10 scale with its band. Name the 2 strongest drivers for each.
5. Pull talent size for the same roles in [Country]: size, 95% range and growth/yr (projected).
6. Risk level, checked in this order, first match wins: "Unknown" if no difficulty score (listed last, never ranked first); "Critical" if Very High (7+); "High" if High (5–6.9); "Manageable" otherwise. Within a level sort by score; scores within 0.3 are a tie: say "no meaningful difference" and show what differs (pool, growth).

OUTPUT
- Bottom line: 2 sentences: which of our industry's most-posted roles are hardest to hire in [Country], and what it means for our plan.
- Recommended next step: one concrete action (who does what, by when) and the single data point that justifies it.
- "Scarcity list": Role | Industry postings (last 12 months) | Difficulty (0–10, band) | Talent pool (95% range; growth/yr, projected) | Risk. Up to 7 rows, Critical first; mark added roles.
- "Why the top 2 are hard": one line each with the drivers.
- Gaps: difficulty and pool cover the role across all industries in [Country], not only [Industry]; postings are demand, not hires; the top 5 roles cover only part of the industry's hiring; check your own time-to-fill and offer data.
- Detail: merged titles with counts; dropped and flagged titles.

RULES
- Postings are counts within [Industry] in [Country]; never divide them by the talent pool.
- One country per run; repeat for another country rather than mixing them.
- If no role is High or Critical, say the industry's risk is volume, not scarcity.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every industry, role and country to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "talent pool, current estimate"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Job postings cover about the last 12 months unless I give dates.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+. Explain it with its drivers (supply relative to demand, competition from other employers, demand growth, talent pool growth, adjacent-skill supply). Check one location at a time. A driver score of 2.4 (0.24 as returned) is Draup's floor value: write "at floor" and never name it as a top driver or as a difference between places.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Top 5 most-posted roles (plus [Roles to add]) in [Industry] in [Country] (last 12 months, variants merged), each with Draup's 0–10 hiring difficulty and drivers, talent pool with growth/yr (projected), ranked Critical / High / Manageable.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Pull the next 5 roles and add them to the scarcity list.
```

```text
For the Critical role, run "Find easier cities for a hard role" in [Country].
```

```text
Repeat the list for [Second country] and show which roles are hard in both.
```

```text
Write three risk-register entries (risk, cause, mitigation) for the Critical and High roles.
```

## Tips for better results

- Industry-specific roles are often hardest because few other industries train them; generic roles usually have deeper pools.
- Pair a Critical rating with your own time-to-fill before you escalate it; the score is relative, not a forecast of vacancy days.
- Re-run each half-year: difficulty moves as demand shifts between industries.

## Related prompts

- [How an industry's hiring mix is shifting](../../prompts/14-industry-outlook/hiring-mix.md): An industry's job postings by department and by type of work, this year against last, showing which parts of the workforce are gaining share, the roles growing fastest and, if you give your own mix, where yours differs from the industry's.
- [Industry talent outlook for the board](../../prompts/14-industry-outlook/board-outlook.md): A board-ready industry talent outlook on one page: where the industry sits in the hiring league, its pulse against the whole market, who is growing and shrinking (and why), what peers prioritise for people, three headline messages, the risks to your plan and a slide version.
- [Find easier cities for a hard role](../../prompts/02-hiring-difficulty/easier-places.md): The largest metros for a role in one country, ranked by Draup's 0–10 hiring-difficulty score with talent pool and median base pay, and a shortlist of up to 3 cities where the role is easier than where you hire today.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.

*Tested live with Draup for Talent.*

---

[Back to Industry talent outlook](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
