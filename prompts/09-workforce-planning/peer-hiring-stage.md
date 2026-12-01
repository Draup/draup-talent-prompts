[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Career stages peers hire into a function

> **For one function, the share of each peer's hires over the latest tracked year that were early career, mid career or senior, against the share of their current workforce in each stage, with net change by stage, graduate-intake months and a build-or-buy verdict per company.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You set the early-careers versus experienced-hire split of a multi-year plan and leadership asks what peers do. Use "Experience mix of a role at peers" to see how a peer's population is shaped today, "Hire junior and train, or experienced?" for the market cost of a mix in one location, and "Which career stage we lose to rivals" for exits to rivals by stage. | Workforce Planner & People Analytics, CHRO & HR Leadership, HR Business Partner, L&D & Skills | In-house HR & TA | 4–6 min | Talent flow, Company workforce |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | woodgrovebank.com — skip if you ran the start-here prompt |
| `[Peers]` | contosobank.com, woodgrovebank.com |
| `[Function]` | technology: software engineering, tech management and systems |
| `[Career-stage bands]` | Optional: early = 0–4 years, senior = 15+ years |
| `[Our hiring mix]` | Optional: 18% of last year's tech hires were early career |
| `[Context]` | Optional: setting the early-careers share of our tech plan |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my workforce-planning analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. woodgrovebank.com — skip if you ran the start-here prompt]
- Peers: [2 websites, e.g. contosobank.com, woodgrovebank.com — skip if you saved talent competitors]
- Function: [in plain words, e.g. "technology: software engineering, tech management and systems"]
- Career-stage bands (optional): [default early = 0–4 years of experience, senior = 15+ years]
- Our hiring mix (optional): [e.g. "18% of last year's tech hires were early career"]
- Context (optional): [e.g. "setting the early-careers share of our tech plan"]

STEPS
1. Find each company by website; if the name returned is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. First pass: us plus 2 peers (about 19 short lookups; say so before starting). Note reported headcount, and pull each company's tracked people in the last month of the window with no family or experience filter: that is the coverage numerator.
2. Job families: list the 15 job families Draup tracks most at our company and pick those that make up the function; say which. Never pick families by name search: it returns Draup's general list, which may hold nobody here. Use the same set for every company; if a peer shows no tracked people in it, show that peer's top 15 and ask me.
3. Per company, three month-by-month talent-flow lookups for the family set over the default window (12 months ending about 3 months ago): all experience, early band only, senior band only. Mid = all minus early minus senior.
4. Per company and band: hires, exits and net, and tracked workforce in the last month. Early share of hires = early hires ÷ all hires; early share of workforce = early workforce ÷ all workforce; same for senior. Build ratio = early share of hires ÷ early share of workforce.
5. A month with early-band hires over twice the company's median month is probably a graduate or intern intake: name it; keep it in totals. A month with all-band exits over twice the median month may be a restructuring or layoff: name it and say it drives that company's net change. A month with all-band exits over twice the median month may be a restructuring or layoff: name it and say it drives that company's net change.
6. Verdict per company against the set (editable defaults; first match wins): "Thin" = under 100 function hires in the window (counts only); "Partly checked" = any band missing or under 30 hires; "Building early careers" = early share of hires at least 5 points and a fifth above the average of the non-Thin companies shown; "Buying experience" = senior share of hires passing the same test; "Lighter on early careers" = early share of hires at least 5 points and a fifth below that average; "In line with peers" = the rest. Hires nearly always skew younger than the existing workforce, so a build ratio above 1 is normal: show it, never base a verdict on it alone.

OUTPUT
- Bottom line: 2 sentences: how peers split this function's hiring by career stage and what it means for our build-versus-buy mix.
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Hiring by career stage": Company | Function hires, 12 months | Early % of hires (% of workforce) | Senior % of hires (% of workforce) | Verdict vs peers.
- "Net change by stage": Company | Early net | Mid net | Senior net | Intake month(s).
- Gaps: experience is total years today, not at hire, so some hires sit one band higher; internal moves and contractors aren't shown; exits are recorded later than hires, so recent net growth is overstated; compare with our HR-system mix.
- Detail: hires, exits and workforce by band per company; families used; coverage; window.

RULES
- Coverage = people Draup tracks at the whole company ÷ reported headcount; under 30%, call that company "directional". Never divide the function's tracked people by company headcount.
- Under 30 moves in a band: counts only, no percentages.
- Keep families and bands identical across companies and quarters; flag any change.
- Never compare build ratios across different functions.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every company came back in each answer: a missing row means an unrecognised name or no data, not zero. Say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "hires (job moves), Sep 2025–Aug 2026"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent flow counts job moves, not people, over the 12 months ending about 3 months ago: print the window. Show coverage and warn if it is under 30%.
- Company headcount comes in two forms (reported vs people Draup tracks): label each figure and use the pair only for coverage.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For [Function] at [Our company] and [Peers]: share of hires in the latest tracked year that were early career (0–4 yrs) and senior (15+) versus their share of the workforce, net change by stage, intake months and a build-or-buy verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the split for our cyber security job families with the same peers.
```

```text
Narrow the comparison to one country where we and the peers all have large teams.
```

```text
Show the month-by-month early-career hires for each peer so we can time our own graduate intake.
```

```text
Turn the result into one slide for the workforce planning committee with our proposed early-careers share.
```

## Tips for better results

- Pick the job families from your own company's list first and reuse the exact set every quarter; changing families changes every number.
- Peers with large graduate programmes often show one or two intake months: plan your own offers to land before theirs.
- A high build ratio usually means a peer is renewing its pyramid; check its senior net change before copying it.

## Related prompts

- [Experience mix of a role at peers](../../prompts/09-workforce-planning/peer-experience-mix.md): For one role, how peers' people split by years of experience and by time at their current employer, set against the whole market in your country, with a shape verdict per company you can use to design your own pyramid.
- [Hire junior and train, or experienced?](../../prompts/09-workforce-planning/junior-or-experienced.md): An experience-mix recommendation for one role in one location: how the talent pool splits by years of experience, the pool size and modelled base pay for junior, mid and senior bands, what experience job postings ask for, and the annual base cost of the mix.
- [Which career stage we lose to rivals](../../prompts/05-talent-competitors/career-stage-losses.md): Your exits to your top 5 talent destinations split by experience band in one view, with each rival's pressure band, its net balance per band and the career stage where rivals take the biggest share of your leavers.
- [Track a rival's graduate hiring](../../prompts/12-campus-and-early-careers/rival-graduate-hiring.md): Whether one competitor is hiring more or fewer juniors than a year ago, measured against its overall hiring, plus the entry-level titles, skills and cities behind the change.

*Tested live with Draup for Talent.*

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
