[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Can a vendor staff this role?

> **A comparison of up to 3 vendors on one role: how many of their tracked people hold that title and where, whether they are hiring for it now, and how big the local talent pool is, so you can test a vendor's staffing claims before signing.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Vendors propose to staff a team (e.g. 25 data engineers in Chennai) and you want evidence of real bench depth. Use "Vet a staffing, RPO or IT vendor" for a full due-diligence scorecard, and "Contract or full-time for this role?" when you have not yet decided to use a vendor at all. | Workforce Planner & People Analytics, Talent Acquisition Leader, Location Strategy & GCC | In-house HR & TA | 4–6 min | Talent pool profiles, Hiring demand, Talent supply, Vendors & contingent |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Vendors]` | relecloudservices.com, alpineservices.com, adatumservices.com |
| `[Role]` | Data Engineer |
| `[Delivery locations]` | Chennai, Pune |
| `[Headcount needed]` | 25 |
| `[Context]` | Optional: start within 8 weeks |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my vendor-capacity analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Vendors: [up to 3 websites, e.g. relecloudservices.com, alpineservices.com, adatumservices.com]
- Role: [one role, e.g. Data Engineer]
- Delivery locations: [1–2 cities, e.g. Chennai, Pune]
- Headcount needed: [e.g. 25]
- Context (optional): [e.g. "start within 8 weeks"]

STEPS
1. Find each vendor by website and use Draup's exact company name (a rebranded firm may sit under its new legal name); a wrong or loose name match: retry once by name, show both and ask me. Resolve the role (say if only a suggested near match) and each city to Draup's names; say which you used.
2. Bench: for each vendor, count Draup-tracked people whose current title contains the role name, by location: top 8 locations plus the count in my delivery locations. If a vendor returns nothing, retry once with the commonest alternative title and say so.
3. Hiring now: pull postings for the role from all vendors in one lookup (last 12 months), then again limited to my delivery locations. Merge a vendor's name variants into it.
4. Market context: for each delivery location, pull Draup's talent size for the role.
5. Optional: if they already supply us, check each one's active engagements with my company (engagement counts, not headcount).

OUTPUT
- Bottom line: 2 sentences: which vendor shows the deepest bench in my locations and the main risk to my timeline.
- Recommended next step: one action (who, what, by when) and the data point behind it.
- "Bench comparison": Vendor | Tracked people with the title (all locations) | In my locations | Postings for the role (12 months) | In my locations. One row per vendor.
- "Bench rating": one line per vendor: rating, reason, what to ask them.
- "Local market": Location | Talent size (95% range) | Growth/yr (projected).
- Gaps: Draup sees tracked profiles, not payroll, bench availability or rates; ask for bench reports.
- Detail: each vendor's top 8 locations for the title.

RULES (editable defaults)
- Tracked people are a floor, not a headcount: compare vendors with each other; never divide them by headcount or talent size. They match titles containing the role name, while postings use Draup's wider role grouping: never read the two columns as a gap.
- Bench rating, first match wins: no tracked people after the title retry = "Unknown" (never ranked first); Thin = tracked people in my locations below my need (ask, but expect ramp-up hiring); Deep = 3+ times my need; Adequate = the rest. Flag any delivery city where a vendor has fewer tracked people than my need.
- Postings in my locations above my need suggest the vendor would staff me partly by hiring: a timeline risk, not a negative.
- If a location's talent size is under 20 times my need, flag the market itself as tight.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Check that every company, role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- Put the window and the unit on every number (e.g. "tracked people, current"; "postings, last 12 months"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- People data is aggregate only: counts by employer, title or location. Never output individuals' names, profiles or contact details. Keep the top 10–15 rows and merge spelling variants; never divide a count from one list by a count from another. Never infer ethnicity, nationality, age or other protected traits.
- Talent size is Draup's modelled estimate: show the 95% range and projected supply growth (yearly average over the next 3 years).
- Job postings cover about the last 12 months unless I give dates; merge duplicate company names before counting.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Keep to about 450 words including tables. Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Compare [Vendors] on [Role] for [Headcount needed] people in [Delivery locations]: Draup-tracked people holding the title by city, their postings for the role in 12 months, and the local talent pool; rate each vendor's bench.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Repeat the check for a second role we need from the same vendors: [Role].
```

```text
Which other employers in Chennai post most for this role, so we know who the vendors compete with for people?
```

```text
Run "Vet a staffing, RPO or IT vendor" on the vendor with the deepest bench.
```

```text
Draft three questions for each vendor's bench review based on these findings.
```

## Tips for better results

- Use the role title the vendor's people actually carry; for IT-services firms a broader title ("data engineer") usually captures more of the bench than a niche one.
- Compare vendors on the same role and city in one run: the tracked-people counts are only meaningful side by side.
- A vendor posting heavily for the role in your city can be good news (capacity is growing) or a sign it will recruit after you sign; ask which.

## Related prompts

- [Vet a staffing, RPO or IT vendor](../../prompts/16-contingent-and-vendors/due-diligence.md): A one-page due-diligence scorecard on one vendor: scale and key clients, clients in your industry, delivery hubs and workloads, its own workforce stability and employer brand, conflicts with your competitors and recent risk news, each rated Green, Amber or Red.
- [Which vendors a company uses](../../prompts/16-contingent-and-vendors/company-map.md): A ranked map of one company's outside vendors: who they are, what work each handles, where they deliver from, how deep each relationship is, and how concentrated the vendor base is.
- [Contract or full-time for this role?](../../prompts/09-workforce-planning/contract-or-fulltime.md): A recommended contract/permanent split for a fixed headcount, based on how the market posts the role (contract vs permanent), which firms supply contractors, the vendors you already use for that work, and permanent base pay as the comparison point.
- [Can each place staff our team pyramid?](../../prompts/01-talent-supply/team-pyramid.md): For a planned team shape (roles × junior, mid and senior targets) in 2–3 places, the share of each level's local pool your targets would take, a Can staff / Staff with changes / Can't staff call per place, and the band or place swap that fixes each stretched cell.

*Tested live with Draup for Talent.*

---

[Back to Contingent workforce and vendors](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
