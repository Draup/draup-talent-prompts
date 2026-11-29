[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Surge claims staffing after a catastrophe

> **For a storm, wildfire or flood surge in one to three metros, the local talent pool for up to two roles, your surge as a share of it, which local employers are claims-services or staffing suppliers versus insurers competing for the same people, base pay in backup metros and a Local, Blend or Vendor-led source mix.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| In the first days after a catastrophe event, when claims or service volumes jump and you must decide how many extra people to find, from where and through whom. Use "Plan a seasonal frontline hiring peak" for a peak that repeats every year, "Agency or direct for this role?" for a standing sourcing choice, and "Can we hire this many here?" for a planned, non-urgent hiring target. | CHRO & HR Leadership, Talent Acquisition Leader, Workforce Planner & People Analytics, HR Business Partner | Everyone | 2–4 min | Talent supply, Hiring demand, Pay & rewards |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Event area]` | Tampa, Orlando and Jacksonville, Florida |
| `[Surge roles]` | Claims Adjuster, Customer Service Representative |
| `[Extra people needed]` | Claims Adjuster 150 within 3 weeks |
| `[Backup metros]` | Atlanta, Dallas–Fort Worth |
| `[Context (optional)]` | we have 400 adjusters in-house |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my workforce planner for a claims surge after a catastrophe. Use Draup for Talent for every fact.

INPUTS (edit these)
- Event area: [the metros hit, e.g. Tampa, Orlando and Jacksonville, Florida]
- Surge roles: [up to 2 job titles, e.g. Claims Adjuster, Customer Service Representative]
- Extra people needed: [per role and by when, e.g. "Claims Adjuster 150 within 3 weeks"]
- Backup metros: [up to 3 metros we could deploy from, e.g. Atlanta, Dallas–Fort Worth]
- Context (optional): [e.g. "we have 400 adjusters in-house"]

STEPS
1. Resolve every metro and role (nearest role if needed; say so). First pass: 2 roles, 3 event and 3 backup metros (about 12 lookups); offer the rest.
2. Pool: per role, Draup's talent estimate for every event and backup metro in one lookup. Sum the event metros into an event-area pool.
3. Local employers: top 15 by postings for each role across the event metros, last 12 months, job portals excluded. Type each: claims-services firm (independent adjusters, third-party administrators), staffing firm, insurer, or other. The first two are suppliers you could call; insurers compete for the same people. For a general role such as customer service, where the list fills with retail and food chains, pull a second list limited to insurance employers and use it for the table. For a general role such as customer service, where the list fills with retail and food chains, pull a second list limited to insurance employers and use it for the table.
4. Pay: base pay per role in the largest event metro and each backup metro.
5. Recent pressure: postings per role across the event metros, last 3 complete months vs the same months a year earlier; under 50 in either window = "too few to read". Posting data trails by a few weeks: say whether the latest month is before or after the event; a pre-event change says nothing about post-event demand. Posting data trails by a few weeks: say whether the latest month is before or after the event; a pre-event change says nothing about post-event demand.
6. Per role (editable defaults): surge share = extra people ÷ event-area pool. Source mix, in order, first match wins: "Vendor and redeployment led" if the pool is "Not in Draup" or the share is 5%+; "Blend: local plus vendors" if 2% to under 5%; otherwise "Local hiring can carry it". Pay gap: each backup metro's median vs the event metro's, in %; under 3% (editable default) is "no meaningful gap".

OUTPUT
- Bottom line: 2 sentences: local hiring, vendors or redeployment, what that means this month, and whether local postings were rising or falling going into the event.
- Recommended next step: one action (owner, what, by when, e.g. "claims VP calls two claims-services firms by Friday") and the number behind it.
- "Surge plan": Role | Extra needed | Event-area pool | Surge share | Source mix.
- "Who to call and who we compete with": Employer | Postings (12 months) | Type. Top 8, suppliers first.
- "Backup bench and pay": Metro | Pool | Median base pay | Gap vs event metro.
- Gaps: no licensing, catastrophe-team rosters, vendor rates or availability, or your in-house bench in Draup; postings are demand, not hires; pay excludes per diem.
- Detail: all pools, the full employer list with types, recent-pressure counts, names used.

RULES
- Surge shares are planning signals, not capacity limits: claims-services firms often deploy staff from elsewhere.
- Never add pools of different roles.
- A firm you cannot place stays "other", never "insurer"; law firms and public adjusters posting for the role are "other" (they act for claimants).

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role and place to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every role and metro came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Talent size is Draup's modelled estimate; here sizes only, with no range or growth.
- Job postings: leave out job boards and aggregators, flag staffing firms, merge duplicate company names before ranking. Postings carry no pay.
- Pay is annual base pay in local currency with USD at Draup's rate, 10th–90th percentile and confidence. Base pay only: not bonus, equity or total compensation. Identical medians across metros, or Low confidence, mark a placeholder: never rank on it.
- Label every location figure city or country.
- Keep to about 450 words including tables, with at most 2 tables up front (5 columns, 10 rows max). Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
After a catastrophe in [Event area], size the local pool for [Surge roles], our [Extra people needed] as a share of it, local suppliers vs competing insurers, backup-metro pay in [Backup metros], and a source-mix call.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
For the top two claims-services firms in this list, what other insurers do they already work with in our market?
```

```text
Compare the hiring difficulty of [Surge role] in the event metros and our backup metros.
```

```text
What shift, overtime and sign-on terms do job ads for [Surge role] in [Event area] mention most?
```

```text
Draft a one-page surge update for the executive committee with the plan, the source mix and the pay gaps.
```

## Tips for better results

- Pre-agree surge terms with two or three claims-services firms before the season; in the first week after an event, every insurer calls the same firms.
- Redeploying your own staff is often fastest for desk adjusting and customer service; field adjusting usually needs local licences, so check reciprocity before counting backup metros.
- Re-run it 30 days after the event to see whether local postings are still elevated before you release surge staff.

## Related prompts

- [Plan a seasonal frontline hiring peak](../../prompts/09-workforce-planning/seasonal-peak.md): For high-volume frontline roles (store, warehouse, contact centre), the months the market's hiring peaks in both of the last two years, how much temporary and part-time hiring the market uses, your peak as a share of the pool and of peak postings, base pay with an hourly estimate, and a month-by-month hiring calendar.
- [Agency or direct for this role?](../../prompts/16-contingent-and-vendors/agency-or-direct.md): A Direct, Agency or Retained call for up to 3 open reqs in one place, each backed by Draup's 0–10 difficulty score, talent pool, the share of postings placed by staffing firms and market base pay, with the fee cost at your own fee rate.
- [Can we hire this many here?](../../prompts/09-workforce-planning/hire-feasibility.md): A Green/Amber/Red verdict on hiring a set number of people for one role in one location within your timeframe: your plan as a share of the talent pool, of yearly supply growth and of market postings, the employers you'd compete with, and fallback locations if it's a stretch.
- [One role's pay across cities](../../prompts/03-pay-benchmarks/role-across-cities.md): A geo pay index for one role across up to 8 cities or countries: median base pay in local currency and USD, each place indexed to your base city, plus range and confidence, cheapest first.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`extract_entities`, `search_talent_entities_v3`, `talent_size_compare_locations`, `talent_demand_top_companies_v3`, `get_base_pay_by_role_locations`, `talent_demand_visualize_verticals_v3`

Status: **tested live**. Prompt id: `planning-catastrophe-surge`.

</details>

---

[Back to Workforce planning](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
