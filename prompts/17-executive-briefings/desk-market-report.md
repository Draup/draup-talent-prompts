[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Market update for clients and candidates

> **A short, publishable quarterly market update for one desk in one market: postings for its roles against last year and last quarter, the in-house employers hiring most, base-pay ranges and hiring difficulty, three takeaways for clients or candidates and a Heating, Mixed or Cooling call.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Once a quarter per desk, as a newsletter, social post, client email or a reason to call. Use "What changed this month for my role" for an internal monthly read on one role, "Client market pack for a business review" when the update is about one client's own hiring, and "Turn any answer into a slide" to make a slide from the result. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, Pay & rewards, Hiring difficulty, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Desk roles]` | Java Developer, Data Engineer, Business Analyst |
| `[Market]` | Toronto |
| `[Quarter]` | last 3 complete months |
| `[Audience]` | clients, candidates, or both |
| `[Context]` | Optional: we place mainly contract staff for banks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my market-research lead at a staffing firm, writing a market update for clients and candidates. Use Draup for Talent for every fact.

INPUTS (edit these)
- Desk roles: [2–3 roles one desk places, e.g. Java Developer, Data Engineer, Business Analyst]
- Market: [one metro or country, e.g. Toronto]
- Quarter: [default the last 3 complete months]
- Audience: [clients, candidates, or both (default)]
- Context (optional): [e.g. "we place mainly contract staff for banks"]

STEPS (about 13 lookups; first pass up to 3 roles, offer the 4th)
1. Resolve each role and the market to Draup's exact names; common titles may not be Draup roles: use the nearest role and say so.
2. Trend: monthly postings per role in the market (one lookup per role), last 15 complete months, in date order; add the roles together for the desk. The quarter vs the same quarter a year earlier and vs the quarter before, for each role and for the desk.
3. Who is hiring: top 30 posting companies for the desk roles in the quarter, job boards excluded, and the same for the quarter a year earlier. Clean as the posting rule below says, flagging untagged names that look like agencies. Keep up to 8 in-house employers (say so if fewer survive) and mark any new to the list or up or down 30%+ (editable default) only where both quarters have 10+ postings; otherwise write "small numbers". Drop trade bodies and community job boards as well as job portals.
4. Pay: one lookup for all desk roles: median base pay, 10th–90th percentile, confidence, salaries, refresh date.
5. Difficulty: one lookup for all desk roles: score, band and top driver.
6. News, last 90 days: one search for layoffs, openings and expansions in the market touching these roles; keep up to 3 dated items.
7. Verdict per role and for the desk, first match wins (editable defaults): Heating = up 10%+ on both a year earlier and the quarter before; Cooling = down 10%+ on both; Mixed = the rest; a missing window = "unknown"; under 50 postings in either compared quarter = "too thin to call" (editable default), never Heating or Cooling, and keep it out of the headline.

OUTPUT
- Bottom line: 2 sentences: is this market heating or cooling for the desk, and what it means for the chosen audience this quarter.
- Recommended next step: one action for our desk (who, what, by when) and the number behind it.
- Headline: one plain, factual line. No hype.
- Table "The market this quarter": Role | Postings (vs a year earlier) | Median base pay (local; 10th–90th) | Difficulty (band) | Verdict.
- "Who is hiring": up to 8 in-house employers with postings and change; one line each on the IT-services and staffing-firm shares.
- "What it means": 3 bullets for the audience (clients: pay to offer, heaviest competition; candidates: who is adding roles, pay ranges).
- Gaps: postings are ads, not hires; Draup has no time-to-fill or contract-rate data.
- Detail: the monthly series; raw employer lists; pay confidence and salaries; dated news.

RULES
- Written for outside readers: plain words and the line "Source: Draup for Talent, [refresh month]". Check your Draup licence before publishing Draup data externally.
- Name companies only as market facts, never as our clients; never name people.
- Leave pay with under 30 salaries, Low confidence or a 10th equal to the 90th out of the table; note it in Detail.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Never fill gaps from memory or outside sources; put the window and unit on every number.
- Job postings: leave out job boards and aggregators, flag staffing firms, merge duplicate company names, and separate IT-services and consulting employers from companies hiring for themselves.
- Pay is annual base pay in local currency: show the currency, USD at Draup's exchange rate, the 10th–90th range and confidence. Base pay only: not bonus, equity or total compensation.
- Hiring difficulty is Draup's relative 0–10 score (higher = harder; Draup returns it as 0–1, so multiply by 10 first): Low under 3, Moderate 3–4.9, High 5–6.9, Very High 7+; scores within 0.3 points are a tie.
- News: the company must be the actor; drop duplicates and mis-tagged items; job-cut numbers are "as reported".
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 500 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Write a quarterly market update for my [Desk roles] desk in [Market] for [Audience]: postings vs last year and last quarter, top in-house hirers, base pay, difficulty, 3 takeaways, Heating/Mixed/Cooling. Plain words, sourced.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Rewrite the update as a 150-word social post. Check your Draup licence before publishing Draup data externally.
```

```text
Make a candidate version that leads with who is adding roles and pay ranges.
```

```text
Run the same update for our finance desk (Accountant, Financial Analyst, Payroll Analyst) in Calgary.
```

```text
Which of the top in-house hirers are not yet our clients, and what would we pitch them?
```

## Tips for better results

- Publish on the same schedule with the same roles so readers can compare quarters.
- Lead with one honest number; a cooling-market story often builds as much client trust as a hot one.
- A large IT-services and staffing share often explains why clients feel the competition for contractors; say so plainly.
- Keep company names to market facts and never imply they are your clients.

## Related prompts

- [Client market pack for a business review](../../prompts/17-executive-briefings/client-qbr-pack.md): A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.
- [Turn any answer into a slide](../../prompts/17-executive-briefings/answer-to-slide.md): One presentation-ready slide from any earlier answer: an action title, five bullets, one table of up to 5 rows, a source line and speaker notes, with the key numbers re-checked against Draup before they go on the page.
- [What changed this month for my role](../../prompts/15-talent-signals/role-market-monthly.md): A monthly brief for one role in one market: postings last month vs the month before and a year earlier, which in-house employers stepped up or pulled back over the last 90 days, the staffing-firm share, and news that explains the moves.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

*Tested live with Draup for Talent.*

---

[Back to Executive briefings](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
