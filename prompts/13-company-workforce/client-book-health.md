[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Which of my clients are slowing?

> **A monthly health check of up to 6 clients you already serve: their postings for the roles you place against the prior quarter, a year ago and the whole market, dated news that explains the moves, and an At risk, Slowing, Steady or Growing call for each.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Monthly or before a revenue forecast, renewal round or account-planning day, across the clients you already recruit for. Use "Is a client bringing recruiting in-house?" to dig into one At-risk account, "Grow an existing client account" for the top Growing one, and "Hiring pace alerts for my watch-list" for all-function hiring at rivals or prospects. | Recruiter & Sourcer, Talent Acquisition Leader, Staffing & RPO Firms | Staffing & RPO firms | 4–6 min | Hiring demand, Company workforce, News signals |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Set up your staffing or RPO desk](../../prompts/00-start-here/agency-desk.md) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Clients]` | northwindhealth.com, contosoretail.com, fabrikam.com |
| `[Roles we place for them]` | Nursing desk: Registered Nurse, Licensed Practical Nurse; IT desk: java, data engineer, business analyst |
| `[Territory]` | Optional: United States of America |
| `[Share of our revenue]` | Optional: Northwind Health 30%, Contoso Retail 15% |
| `[Context]` | Optional: two renewals due next quarter |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my account-management analyst at a staffing and RPO firm. Use Draup for Talent for every fact.

INPUTS (edit these)
- Clients: [up to 6 websites, e.g. northwindhealth.com, contosoretail.com — skip if you ran the start-here prompt]
- Roles we place for them: [per desk, e.g. "Nursing desk: Registered Nurse, Licensed Practical Nurse"; "IT desk: java, data engineer, business analyst"]
- Territory (optional): [a country or metro, e.g. United States of America; default all]
- Share of our revenue (optional): [per client, e.g. "Northwind Health 30%"]
- Context (optional): [e.g. "two renewals next quarter"]

STEPS (first pass: 6 clients, 1 desk, about 12 lookups; then offer the next desk)
1. Find each client by website. If the name returned is a subsidiary, another organisation or a loose name match, retry once by name, show both and ask me. Merge regional brands and units of one group.
2. Per desk, use 2–4 title key words, not Draup role names (role names undercount at one employer); check the 10 most common matching titles at the client with the most postings for the desk (the first client if you can't tell yet) and drop words pulling in roles we don't place.
3. Per desk, three lookups covering all its clients (territory applied): matching postings for the last 3 complete months, the 3 before, and the same 3 months a year earlier. Print the windows.
4. Market baseline per desk: all matching postings in the territory, job boards excluded, latest and year-earlier windows (add every industry row, including the unassigned one). Market change = latest ÷ year-earlier − 1.
5. News, last 90 days: one search naming all clients (if empty, retry once without filters). The search returns at most 20 items and large clients can crowd out small ones: list any client with no item as "no qualifying news found", and if that client is At risk or Slowing, run one search for it alone. Keep workforce items with a client as actor: cuts, freezes, closures or sales of a business, in-house or automated work, new sites, mergers.
6. Per client: change vs prior 3 months, vs a year earlier, and the gap to the market change (points).
7. Verdict, first match wins (editable defaults):
   - Thin = under 30 postings in both the latest and year-earlier windows: counts only. If most clients are Thin, say so in the Bottom line and offer to rerun with 6-month windows (last 6 complete months vs the same 6 a year earlier).
   - At risk = down 30%+ on a year earlier and 20%+ on the prior 3 months, or a dated cut, freeze or in-house move touching our roles while year-on-year change trails the market.
   - Slowing = year-on-year change 15+ points below the market's.
   - Growing = 15+ points above the market's and not down 20%+ on the prior 3 months.
   - Steady = the rest.
   Missing window = "unknown", never Growing; a found client missing from a count has 0 matching postings.
8. If I gave revenue shares: revenue at risk = shares of At risk plus Slowing clients.

OUTPUT
- Bottom line: 2 sentences: the book against the market and the client to act on first.
- Recommended next step: one action, owner and date (e.g. "the account lead books a review with the At-risk client before renewal") and the number behind it. Name a function, never a person.
- "Book health": Client | Postings, last 3 months (vs prior 3) | vs same months last year | Gap to market (points) | Verdict. At risk first.
- "Why": one dated line per At risk or Slowing client.
- "Where to grow": Growing clients; suggest "Grow an existing client account" for the top one.
- Gaps: postings are not orders released to agencies; Draup can't see supplier lists, MSP programmes or your fill rates.
- Detail: windows, key words, market totals, news dropped.

RULES
- Never compare one desk's counts with another's.
- Postings show demand, not your share of it: never call a fall lost business without checking your own orders.
- Never name individuals from news items; describe the role instead (e.g. "head of the client's capability centre resigned").

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role and company to Draup's exact name and say which was used. A missing client row means an unrecognised name or no data, not zero: retry once with Draup's closest spelling, else write "Not in Draup"; never silently drop an item.
- Put the window and unit on every number. Never fill gaps from memory or outside sources.
- Leave out job boards and merge duplicate company names before counting.
- News: state the window (90 days here). The company must be the actor; drop duplicates, re-dated and mis-tagged items. Job-cut numbers are "as reported".
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
For my clients [Clients], compare postings for [Roles we place for them] in the last 3 months with the prior 3, a year ago and the market; add 90 days of news; call each At risk, Slowing, Steady or Growing.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Dig into the At-risk client: is it bringing recruiting in-house?
```

```text
For the top Growing client, which roles does it post that our desk doesn't yet fill?
```

```text
Show the At-risk client's monthly postings for our roles over 12 months so I can see when the drop started.
```

```text
Rerun the check with our second desk's roles for the same clients.
```

```text
Turn this into a half-page note for our leadership meeting. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Run it on the same day each month with the same key words so changes are comparable.
- A client falling with the market is a market story; one falling while the market holds is an account story worth a call.
- Seasonal clients (retail, flu season in hospitals) read best against the same months last year rather than the prior quarter.
- Keep desks separate: nursing and IT postings move on different cycles.

## Related prompts

- [Is a client bringing recruiting in-house?](../../prompts/13-company-workforce/recruiting-insourcing.md): A renewal-risk read for an RPO or staffing account: whether the client's own recruiting team is growing (recruiter postings, HR team movement, HR sites), what its HR priorities say about internal hiring, how many recruiting vendors it still uses, and a verdict with the evidence.
- [Grow an existing client account](../../prompts/13-company-workforce/grow-account.md): For a client you already recruit for: the role groups it posts most that your desk doesn't yet fill, ranked by volume, growth and hiring difficulty, the sites behind them, the recruiting vendors already there, your coverage share and an upsell pitch.
- [Hiring pace alerts for my watch-list](../../prompts/15-talent-signals/hiring-pace-alerts.md): For up to 6 companies: whether last month's job postings were unusually high or low against each company's own 12-month normal, the 3-month trend, which function is driving the change and any news that explains it.
- [Client market pack for a business review](../../prompts/17-executive-briefings/client-qbr-pack.md): A client-ready one-pager for a staffing or RPO account lead: the client's hiring momentum this quarter vs last quarter and a year ago, its postings for the roles you place, who it loses talent to, and pay and hiring difficulty for those roles in its main location, with three talking points and one proposal.

*Tested live with Draup for Talent.*

---

[Back to Company workforce](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
