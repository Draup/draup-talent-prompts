[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Are peers shifting work mix faster?

> **For you and up to two peers, how the balance between a growing group of job families (e.g. software and embedded engineering) and a legacy group (e.g. mechanical and manufacturing engineering) moved over 24 months, with spin-offs and acquisitions taken out, a label per company and your gap to the peer median.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Leadership asks whether competitors are moving from old work to new work faster than you (hardware to software, branch to digital, field to remote service), or before setting a mix target in a strategic workforce plan. Use "How fast are peers growing this function?" to benchmark one job family's growth, "How a company's job mix is shifting" for every family at one company, and "Map our shift to future roles" to plan your own reskill-or-hire moves. | HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership, L&D & Skills | In-house HR & TA | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Companies]` | fabrikam.com, litwareindustrial.com, contosomotors.com |
| `[Growing group]` | software and embedded engineering |
| `[Legacy group]` | mechanical design, automobile and manufacturing engineering |
| `[Country]` | Optional: United States of America |
| `[Context]` | Optional: "our plan moves 15% of engineering to software by 2028" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Companies: [our website first, then up to 2 peers, e.g. fabrikam.com, litwareindustrial.com, contosomotors.com — skip ours if you ran the start-here prompt]
- Growing group: [the work you expect to grow, in plain words, e.g. software and embedded engineering]
- Legacy group: [the work you expect to shrink, e.g. mechanical design, automobile and manufacturing engineering]
- Country (optional): [e.g. United States of America; default: worldwide]
- Context (optional): [e.g. "our plan moves 15% of engineering to software by 2028"]

STEPS (first pass: 3 companies, about 12 lookups; then offer a fourth)
1. Find each company by website; if the match is another organisation, a subsidiary or a loose name match, retry by name, show both and ask me. Use the parent. If ours isn't in Draup, compare the peers only.
2. Map each group to 1–4 of Draup's exact job-family names: list the job families Draup tracks at the first peer and search Draup's job-family names for the words in each group. Use the same names for every company and say which you used; a family in both groups is not allowed.
3. For each company, pull the monthly count of people Draup tracks in the growing group over the 24 months ending about 3 months ago (one lookup), then the same for the legacy group (one lookup), with my country if given.
4. Structural breaks: if either series moves 10% or more in a single month, treat it as a likely spin-off, divestiture or acquisition. Pull that company's top 5 destinations or sources by moves over the window to name it, and measure that company from the month after the break, saying so.
5. Per company: growing-group change and legacy-group change (start, end, %); growing share = growing ÷ (growing + legacy), at start and end; shift = end share minus start share, in percentage points.
6. Label each company (editable defaults; first match wins):
   - "Small base": under 200 people tracked in the two groups at the start; show counts, no label.
   - "Shifting fast": shift +3 points or more.
   - "Shifting": +1 to under +3 points.
   - "Steady": above −1 and below +1 point.
   - "Shifting back": −1 point or less.
7. Compare our shift with the peers' median and say how many peers it rests on.

OUTPUT
- Bottom line: 2 sentences: whether peers are moving their work mix faster than we are and what that means for our reskill and hiring plan.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Mix shift": Company | Growing group (start → end) | Legacy group (start → end) | Growing share (start → end) | Shift (points, label). Ours first.
- "What it tells us": three lines: the fastest mover and how (growing the new work or shrinking the old), our gap to the peer median, any break that changes the picture.
- Gaps: people Draup tracks per job family, not headcount or org-chart functions; no internal transfers, contractors or open roles. Check our HR data for the same groups.
- Detail: family names used, window, quarterly points per series (start, every third month, end), breaks found and how they were handled.

RULES
- Families group profile titles, not our org chart: name them first in Detail.
- Never set a country-filtered count against global headcount.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company, job family and place to Draup's exact name and say which was used. A missing row means an unrecognised name or no data, not zero: say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "people tracked, Sep 2024 to Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves and tracked profiles, not headcount: print the window. Don't report months after the window end; recent months are still filling in. No percentages on fewer than 30 people.
- Keep to about 450 words including tables, with at most 2 tables up front. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Companies] (ours first, then up to 2 peers): people Draup tracks in [Growing group] vs [Legacy group] over 24 months, growing share start→end, spin-offs removed, label per company, our gap to the peer median.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Add a fourth company and rerun the table.
```

```text
Run the same comparison for our main country only.
```

```text
For the fastest-moving peer, run "How a company's job mix is shifting" to see which families drove it.
```

```text
Turn this into one slide for the strategy review.
```

```text
Run "Map our shift to future roles" for the families where we lag the peers.
```

## Tips for better results

- Pick families that clearly belong to one side; a mixed family such as systems engineering often blurs the result, so leave it out or test it separately.
- Supplier and manufacturer groups often spin off or buy units; check the break line before drawing a conclusion.
- Shares are of tracked profiles; they are best for direction and comparison, less for absolute headcount.

## Related prompts

- [How fast are peers growing this function?](../../prompts/09-workforce-planning/peer-function-growth.md): A benchmark of how fast up to 4 companies (yours included) grew one job family over the latest 12 months of job moves Draup has complete: hires, exits, net change and growth rate, next to each company's overall growth and the function's share of the workforce, so you can tell whether your build-out is ahead of or behind peers.
- [How a company's job mix is shifting](../../prompts/13-company-workforce/job-mix.md): Which job families at a company gained or lost share of its workforce over 24 months, measured against the company's own growth, with a check against what its postings say now, so you can see (for example) operations shrinking while technology and data grow.
- [Map our shift to future roles](../../prompts/09-workforce-planning/role-transition-map.md): A reskill-or-hire call for every pairing of today's roles with the future roles you need in one location: shared skills, pay gap and the future role's talent pool and hiring difficulty, plus how many to reskill and how many to hire for each future role.
- [Benchmark peers' hiring for a skill set](../../prompts/08-skills-and-roles/peer-skill-benchmark.md): For 2–3 peer companies, the share of their job postings asking for a skill set you choose (e.g. data and AI skills), this year against last, so you can see who is building that capability fastest and how far ahead or behind your own build is.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
