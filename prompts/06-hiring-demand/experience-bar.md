[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# How much experience postings ask for

> **The experience bar for one role in up to 3 markets: median years required, the share of postings open to 0–2 years, the 3–5 and 6+ year shares, how many postings state a requirement, and how your hiring manager's ask compares.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Calibrating a hiring manager's 8+ years ask, deciding whether to open junior or graduate roles, or sizing an early-careers intake. Use "Skills employers ask for in postings" to see how skills differ by level, and "Job titles employers use for a role" for the seniority mix in titles; use "Junior vs senior demand for my roles" for junior and senior shares across several roles, year on year. | Talent Acquisition Leader, Recruiter & Sourcer, Workforce Planner & People Analytics, DEI & Early Careers | Everyone | 2–4 min | Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Financial Analyst |
| `[Markets]` | Philippines, United States of America |
| `[Hiring manager's ask]` | Optional: 5+ years |
| `[Context]` | Optional: we are considering a graduate intake for our Manila finance centre |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my recruiting-strategy analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [one role, e.g. Financial Analyst]
- Markets: [up to 3 cities, metros or countries, e.g. Philippines, United States of America]
- Hiring manager's ask (optional): [e.g. "5+ years"]
- Context (optional): [e.g. "we are considering a graduate intake for our Manila finance centre"]

STEPS
1. Resolve [Role] to Draup's exact role name and each market to Draup's exact location (a metro, or a full country name such as "Philippines" or "United States of America"). Say which names you used.
2. For each market, pull the distribution of minimum years of experience required in postings (latest 12 months). Use Draup's median. Compute the shares at 0, 0–2, 3–5, 6–9 and 10+ years. Ignore values of 20 years or more as parsing noise and say how many postings that removed.
3. For each market, pull the industry breakdown for the same role and add up every row, including the unassigned one, for total postings. Coverage = postings stating an experience requirement ÷ total postings.
4. If I gave an ask, compute the share of postings requiring at least that many years, and the share requiring less.
5. For the first market, pull the top 8 job titles among postings requiring 0–2 years, to show what entry-level postings are called.

OUTPUT
- Bottom line: 2 sentences: what the market typically asks for and what that means for my ask or for opening junior roles.
- Recommended next step: one concrete action (who does what, by when) and the data point behind it.
- "Experience bar": Market | Median years | Open to 0–2 yrs (of which 0 yrs) | 3–5 yrs | 6+ yrs. Latest 12 months; add a line under the table with each market's coverage.
- "Your ask vs the market": one line per market: "X% of postings ask for [ask] or more", with a verdict.
- "Entry-level titles": the top 5 titles from step 5, on one line.
- Gaps: years required is what employers write, not what hires have; Draup doesn't report education requirements from postings here; check your own hires' experience at offer.
- Detail: Years | Postings for each market, in year order, with the 6–9 and 10+ split.

RULES
- An ask is "above market" if fewer than 25% of postings require that much (editable default), "in line" at 25–60%, and "below market" above 60%; within 5 points of a cut-off, add "borderline".
- A market with fewer than 200 postings stating experience, or under 30% coverage (editable defaults), is thin: treat its shares as directional.
- Shares are of postings that state a minimum; say so under the table.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role, skill and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "share of postings stating a minimum, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- Job postings cover about the last 12 months unless I give dates.
- Don't report education requirements from postings.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 400 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Experience bar for [Role] in [Markets] (up to 3), last 12 months: median years required, shares at 0–2, 3–5, 6–9 and 10+ years, share of postings stating a requirement, and how [Hiring manager's ask] compares.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Show the skills that 0–2 year postings ask for, compared with 5+ year postings, using "Skills employers ask for in postings".
```

```text
Which employers post most roles open to 0–2 years in the first market?
```

```text
Draft a two-line note to the hiring manager explaining how our ask compares with the market.
```

```text
Repeat this for a closely related role so I can see whether a lower bar is common there.
```

## Tips for better results

- Bring the hiring manager's ask: "8+ years" often turns out to be above market, and a lower bar can widen the pool without changing the work.
- A median of 3 with a big 0–2 share means employers already recruit juniors for this role, so a graduate scheme has precedent.
- Coverage matters: if few postings state a minimum, the median describes only the employers who write one down.

## Related prompts

- [Skills employers ask for in postings](../../prompts/06-hiring-demand/top-skills.md): The skills that appear most in postings for one role in one market, tiered into must-haves, common asks and differentiators by share of postings, with a junior-versus-senior comparison and a check of your hiring manager's wish-list.
- [Job titles employers use for a role](../../prompts/06-hiring-demand/job-titles.md): The posted titles behind one role in one market, merged and grouped into core titles, seniority levels and specialisms, with each title's share of postings and the titles that probably belong to a different role.
- [Will lowering the experience bar help?](../../prompts/02-hiring-difficulty/experience-bar.md): How much the talent pool grows if you lower the minimum experience for a role (e.g. 8+ to 5+ years), what local postings typically ask, the modelled pay difference, and a lower, consider or keep verdict.
- [Skills by level for one role](../../prompts/08-skills-and-roles/by-level.md): For one role and place, what employers ask for at four experience levels (0–2, 3–5, 6–9 and 10+ years' minimum experience): the skills that grow or fade with seniority and the titles used at each level, so junior, mid, senior and staff descriptions differ for real.

*Tested live with Draup for Talent.*

---

[Back to Hiring demand](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
