[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Is a rival targeting our team?

> **An early warning on one rival: its job postings for your key titles in your metros (last 3 months vs before, against yours), the job moves between you over the last two half-years, and an Act now / Watch / Low risk verdict.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| A rival's ads for your roles start appearing in your cities, or staff mention recruiter approaches, and you want to act before resignations show up. Use "Head-to-head with one rival" for the full 12-month exchange by band and metro, "What's behind a rival's hiring surge" for everything the rival is hiring, and "Who is hiring this role most" to rank every company posting your role in your city. | Talent Acquisition Leader, HR Business Partner, Recruiter & Sourcer | In-house HR & TA | 4–6 min | Hiring demand, Talent flow |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Our company]` | fabrikam.com |
| `[Rival]` | adatumindustrial.com |
| `[Our key titles]` | controls engineer, embedded software engineer |
| `[Our metros]` | Atlanta, Phoenix |
| `[Context]` | Optional: two firmware leads resigned last month |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my competitive recruiting analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Our company: [website, e.g. fabrikam.com — skip if you ran the start-here prompt]
- Rival: [website, e.g. adatumindustrial.com]
- Our key titles: [up to 3 job titles, e.g. controls engineer, embedded software engineer]
- Our metros: [up to 3 cities, e.g. Atlanta, Phoenix — skip if you ran the start-here prompt]
- Context (optional): [e.g. "two firmware leads resigned last month"]

STEPS
1. Find both companies by website; pick parents; use Draup's exact names (postings match only the exact name) and Draup's metro names.
2. Pull postings for my titles in my metros, both companies in one view: the last 3 months, then the 9 months before. Compare each company's last 3 months with its earlier quarterly average (the 9-month count ÷ 3).
3. Repeat step 2 without the metro filter: is the push local or company-wide?
4. Pull the top 10 titles in the rival's matching postings in my metros, last 3 months: which of our roles it is after. If it has none, confirm its name with one broader title word before calling it zero.
5. Pull our moves with the rival (exact name in quotes) for the latest 6 tracked months and the 6 before; read only the rival's row: exits to it, hires from it. If both periods show under 5 moves, check our coverage; under 30%, rerun on our largest flagged subsidiary.
6. Pull our metros narrowed to the rival, latest tracked 12 months: top 5 by exits.
7. Verdicts (editable defaults). Postings: "stepping up" if the rival's last 3 months are 20%+ above its earlier quarterly average, with 10+ postings; "easing" if 20%+ below; else "steady". Flow: "rising" if latest-6-month exits to the rival are at least 1.25× the earlier 6, and 10+; else "flat" or "falling". Overall: "Act now" if postings step up and flow rises, or postings step up in a metro where we lost 10+ people to the rival; "Watch" if one moves; else "Low risk".

OUTPUT
- Bottom line: 2 sentences: the overall verdict and what it means for our teams there.
- Recommended next step: one action with an owner and a date and the number behind it.
- "Their postings vs ours": Scope | Rival, last 3 months | Rival, earlier quarterly average | Us, last 3 months | Us, earlier quarterly average. Rows: my metros, all locations.
- "Our moves with this rival": Period | Exits to rival | Hires from rival | Net. Rows: earlier 6 months, latest 6 months.
- Gaps: postings show intent, not who is approached; moves lag about 3 months. Check resignations, reported approaches and offer declines naming this rival.
- Detail: the rival's top matching titles; metros where we lose people to it; exact windows.

RULES
- Matching postings contain my title words, so some are different roles: say which titles were counted and drop clearly different ones.
- Never call it targeting from postings alone: say "competing for the same titles" unless our exits to the rival are also rising.
- Show a change percentage only when the earlier quarterly average or 6-month count is 10 or more (editable default).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every company and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check every company, title and place came back: a missing row means an unrecognised name or no data, not zero; say which, retry once, else write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, Sep–Nov [year]"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Compare posting periods from explicit windows. Company job postings carry no pay.
- Talent flow counts job moves, not people, in windows ending about 3 months ago: print each window. Metro rows hold only located moves. No percentages on fewer than 30 moves.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Is [Rival] going after our [Our key titles] in [Our metros]? Compare its Draup postings for those titles, last 3 months vs before and vs ours, with our exits to it over the last two half-years; give a verdict.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run "Head-to-head with one rival" for this rival to see the full year by experience band and metro.
```

```text
Repeat the check for our second most-contested rival and put the two verdicts side by side.
```

```text
Compare the skills in the rival's matching postings with the skills in our open roles for the same titles.
```

```text
Draft a short alert for the hiring managers in the affected metro with two retention actions. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it monthly for your two or three most-contested rivals; the postings side moves months before resignations appear in job-move data.
- Use the titles your people actually hold, not internal job codes; short, common title words match more postings but also more unrelated roles.
- A rival hiring your titles in your city is often a growth plan rather than a raid; stay conversations and fair pay checks help either way.
- Enter 2–3 title variants per role (for example data analyst, reporting analyst, healthcare data analyst); one exact title often matches few postings in a single metro.

## Related prompts

- [Head-to-head with one rival](../../prompts/05-talent-competitors/head-to-head.md): Every job move between you and one rival over the latest tracked year (hires from them, exits to them, net), split by experience band, metro and up to 3 job families, with a verdict on where you win or lose the exchange.
- [What's behind a rival's hiring surge](../../prompts/05-talent-competitors/hiring-surge.md): Which months a rival's job postings spiked, which functions, work areas, titles and skills drove it, and whether it is real growth against the same months last year or a seasonal peak.
- [Rival hiring for my roles](../../prompts/06-hiring-demand/rival-roles.md): For up to 3 named competitors and up to 3 of your roles in one market: each rival's postings per role this year vs last, a New / Ramping / Steady / Slowing / Not posting label per cell, a recent-quarter turn flag and where your company ranks among them.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

*Tested live with Draup for Talent.*

---

[Back to Talent competitors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
