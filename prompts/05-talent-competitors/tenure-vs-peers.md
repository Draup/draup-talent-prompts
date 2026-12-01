[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How long our people stay vs peers

> **A side-by-side of how long people in your key job titles have been with you, with up to three peers and with the market (median years, share under 2 years, share 5+ years), with a growth check so fast hiring or a hiring freeze isn't mistaken for attrition or loyalty.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| At annual talent review, when a leader asks whether your engineers leave sooner than peers', or before a retention budget decision. Use "Hiring and attrition rates vs rivals" for hires and exits per year from job moves, "Rank our teams by attrition pressure" to compare your own teams, and "Retention brief for a team's manager" for one team's stay conversations. | HR Business Partner, Workforce Planner & People Analytics, CHRO & HR Leadership | In-house HR & TA | 2–4 min | Talent pool profiles, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Peers]` | litwareindustrial.com, northwindindustrial.com, alpineindustrial.com |
| `[Job titles]` | embedded software engineer, validation engineer |
| `[Leave out]` | Optional: intern, manager, director |
| `[Place]` | Optional: United States of America |
| `[Context]` | Optional: our HR median tenure is 3.5 years |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my people-analytics partner for retention. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Peers: [up to 3 websites, e.g. litwareindustrial.com, northwindindustrial.com, alpineindustrial.com — skip if you saved talent competitors]
- Job titles: [1–3 title phrases as people write them on profiles, e.g. "embedded software engineer", "validation engineer"]
- Leave out (optional): [title words to exclude, e.g. intern, manager, director]
- Place (optional): [one country or metro, e.g. United States of America; default: worldwide]
- Context (optional): [e.g. "our HR median tenure is 3.5 years"]

STEPS
1. Find each company by website. If the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. If a peer turns out to be part of our own company (for example after a merger), leave it out and say so. Resolve the place to Draup's name. Say once that titles match by their words as written on profiles ("software engineer" also matches "senior embedded software engineer"); Leave out removes titles with those words.
2. For each company, pull Draup's count of current profiles by years at their current employer for my titles (and place). Pull the same once for the market: my titles and place, no company filter.
3. For each company and the market: profiles; median years at the employer; share under 2 years (0 and 1 complete years); share 5 years or more (20 = 20+).
4. Gaps against the market, in percentage points: under-2 share and 5+ share. Then the same gaps between us and each peer.
5. Growth check: a high under-2 share can mean fast hiring, a low one little hiring. For each company 10+ points above or below the market on under-2 share (editable default; at most 3; skip any company under 100 profiles), pull its tracked workforce in the place over the latest 12 tracked months: Growing (up 5%+), Shrinking (down 5%+) or Flat (editable defaults). Say this covers the whole company in the place, not just my titles.
6. Verdict per company, first match wins: "Too thin" (under 100 profiles, editable default); "Short stays" (under-2 share 10+ points above market and not Growing); "Growing fast" (10+ above and Growing); "Low intake" (10+ points below market and not Growing: few recent joiners, so do not call it strong retention); "Long stays" (5+ share 10+ points above market); else "In line". A company with no growth figure gets "unchecked" added to its verdict. If two or more peers are "Too thin", say so and offer to rerun every company and the market without the place filter or with a broader title (never mix filtered and unfiltered rows).

OUTPUT
- Bottom line: 2 sentences: how long people in these titles stay with us compared with peers and the market, and what it means for our retention plan.
- Recommended next step: one action (who does what, by when) and the single figure behind it.
- "Tenure side by side": Company | Profiles | Median years at employer | Under 2 years % | 5+ years % | Verdict. Us first, then peers by under-2 share, highest first; market row last.
- "What it means": 3 bullets, fact → implication.
- Gaps: profiles, not HR records; recent moves update late, so the newest year is undercounted; no voluntary/involuntary split; a large acquisition in the last 2 years can inflate a company's under-2 share and its growth (acquired staff often show a new start date); check your HR tenure and exit data.
- Detail: each company's shares for 0–1, 2–4, 5–9, 10–19 and 20+ years; the title words and exclusions used; growth-check figures and window.

RULES
- Medians are whole years: never rank on the median alone; differences under 5 points in a share are "no meaningful difference" (editable default).
- Compare companies only on the same titles, exclusions and place; never set a filtered company against an unfiltered market.
- Profile counts are not talent size or headcount: never divide by either.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check every company and place came back in each answer: a missing row means an unrecognised name or no data, not zero; say which, retry once with Draup's closest spelling, else write "Not in Draup".
- Put the window and unit on every number; no data = "Not in Draup", never memory or outside sources. Empty or odd step: say so, try one fallback.
- People data is aggregate only: counts by employer, title, location or experience; never individuals' names, profiles or contact details; never infer protected traits.
- Tracked workforce covers the 12 months ending about 3 months ago: print the window.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Job titles] in [Place], compare how long people have been at [Our company] vs [Peers] and the market: median years, share under 2 years, share 5+ years, with a growth check, and a verdict per company.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rerun this for our second-largest country and show where our tenure gap is widest.
```

```text
For the peer with the shortest stays, run "Where a rival's leavers go" to see who is recruiting their people.
```

```text
Add the hiring and attrition rates for the same companies from "Hiring and attrition rates vs rivals" and say whether they tell the same story.
```

```text
Repeat this for only senior titles (add "senior" to the titles) and say whether the gap is in early-career or experienced people.
```

```text
Turn this into one slide for the division head's talent review.
```

## Tips for better results

- Enter titles the way people write them on profiles; one broad phrase ("software engineer") often works better than many narrow ones.
- Set a place when your division sits mainly in one country: worldwide figures for a multinational are often dominated by its largest offshore centres.
- Read a very low share of recent joiners together with your hiring plan: it often means a slowdown in hiring rather than unusually loyal staff.
- Run it once a year before talent review and keep the table, since Draup shows only the current picture.

## Related prompts

- [Hiring and attrition rates vs rivals](../../prompts/05-talent-competitors/rates-vs-rivals.md): A side-by-side of hiring rate, attrition rate and net workforce growth for you and up to 3 rivals over the same tracked year, corrected for internal and acquisition moves, with coverage flags and the stand-out months.
- [Rank our teams by attrition pressure](../../prompts/05-talent-competitors/team-attrition-pressure.md): Your 3–5 teams ranked by external pull: each team's exits and attrition rate against your local or company-wide baseline, the company taking the biggest share of its leavers, whether the market for its main role is heating up, and a High / Elevated / Normal pressure call.
- [How movable is this talent pool](../../prompts/07-recruiting-and-sourcing/approachability.md): How long people in your role and city have been with their employer and in their title, which target employers have the most short-tenure people, and what that means for outreach volume and message.
- [Critical-role risk register](../../prompts/09-workforce-planning/critical-role-risk.md): A scored risk register for up to 6 critical roles in one location: hiring difficulty, pool depth, supply growth, pay and which employers post for them, combined with your own bench and attrition (if you paste them) into Red/Amber/Green with one mitigation per role.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
