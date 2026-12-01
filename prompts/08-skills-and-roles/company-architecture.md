[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Map a company's roles and skills

> **A company's job architecture as its postings show it: hiring by function, the main roles in each function with their skills, tools and titles, and the skills it is ramping up or winding down.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are benchmarking your job architecture against a peer, preparing a skills-based org redesign, or tracking a competitor's capability build-out. Use "Compare our role with rivals' postings" to compare one role across several companies, and "Define a role from market data" for the market-wide view of a single role. | L&D & Skills, HR Business Partner, Workforce Planner & People Analytics | Everyone | 4–6 min | Roles & skills, Company workforce, Hiring demand |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Company]` | adatumgoods.com |
| `[Functions]` | Optional: Sales & Marketing, ER&D |
| `[Context]` | Optional: "we're redesigning Fabrikam Manufacturing's R&D job families" |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my organisation-design analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Company: [website, e.g. adatumgoods.com]
- Functions (optional): [up to 3, e.g. Sales & Marketing, ER&D (engineering and R&D); default: the company's top 3 by postings]
- Context (optional): [e.g. "we're redesigning Fabrikam Manufacturing's R&D job families"]

STEPS
1. Find the company by website and check the name returned is the company I meant; if it is a different organisation, a subsidiary or a loose name match, retry once by name, show both and ask me. Use Draup's exact name from then on.
2. Pull the company's job postings by business function (last 12 months, all functions) with the monthly trend. The first and last months are partial: leave them out when judging direction.
3. For each chosen function (up to 3), pull the company's roles in that function, ranked by posting volume: the top 8 roles with role family, top skills, tools, titles used and main work activities, plus the total number of distinct roles.
4. Pull the skills Draup labels "Trending Up" and "Declining" at this company, top 8 of each by postings, with their monthly trend.
5. Check each labelled skill's monthly trend: if more than half its postings fall in a single month, call it a "one-off batch", not a trend (editable default). Flag skills that don't fit the company's business; they can come from an acquired unit or mis-tagged postings.
6. Group the roles into job families and say which families look new or growing, using the trending skills as evidence.

OUTPUT
- Bottom line: 2 sentences: where the company is building capability and what that means for us, as a peer or as a talent competitor.
- Recommended next step: one action (who does what, by when, e.g. "R&D HRBP compares our process-engineer profile with theirs before the redesign workshop") and the data point behind it.
- "Where they hire": one line per function, top 6: postings (last 12 months), share of all function postings, and direction over the last 6 complete months (rising, flat, falling).
- "Roles that define [first function]": Role | Family | Top 3 skills | Top 2 tools. Up to 8 rows; other functions under Detail.
- "Ramping up and winding down": Skill | Draup label | Postings (last 12 months) | Pattern (steady or one-off batch). Up to 10 rows.
- Gaps: roles come ranked by posting volume with no count per role; postings show hiring, not current headcount; check your own role catalogue and grades before drawing conclusions.
- Detail: role tables for the other functions, titles and work activities per role, and flagged skills.

RULES
- Rank roles by order only; never invent a posting count per role.
- "Trending Up" and "Declining" are Draup's labels (given only when postings moved the same way in every recent quarter): report them as labels, not growth rates.
- Function shares use the sum across all functions returned; say if some postings carry no function.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used.
- Check that every role, skill, place and company I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which, retry once with the closest spelling or nearest role, then write "Not in Draup".
- Put the window and the unit on every number (e.g. "postings, last 12 months"; "median annual base pay, INR"). If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Company job postings show hiring activity, not headcount, and carry no pay: never present posting counts as team size or headcount.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list. Show the automation label as a label, never as a ranking number.
- Keep to about 600 words including tables, with at most 2 tables up front (5 columns, 10 rows). Show the top results first, then end with one line saying exactly what I get if I reply "continue".
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Map [Company]'s job architecture from its last 12 months of postings: postings by function, the top roles in up to 3 functions with skills, tools and titles, and skills Draup labels trending up or declining there.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Run the same map for [Second company] and show which job families one has and the other doesn't.
```

```text
Which of these roles also appear in our job architecture? Here is our role list: [paste].
```

```text
Show the titles and work activities for the 3 roles that look newest.
```

```text
Turn this into a one-slide summary for our org-design steering group. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Use the company website, not the name: it is the most reliable way to land on the parent company.
- Pick functions where you compete for talent; the default top 3 by postings is often dominated by sales or operations roles.
- Treat a "one-off batch" as a hiring event (a new site or a programme launch) worth checking in the news, not as a skills trend.

## Related prompts

- [Compare our role with rivals' postings](../../prompts/08-skills-and-roles/rival-role-compare.md): A side-by-side of the skills your role specification asks for against what 2–3 named rivals and the wider market ask for in their postings, with the skills to add, rethink or keep.
- [Define a role from market data](../../prompts/08-skills-and-roles/role-profile.md): A one-page role profile: Draup's definition, responsibilities, occupation code, automation label and nearby roles, plus the skills and job titles employers actually post for it in your market.
- [Where a company's function team sits](../../prompts/13-company-workforce/function-footprint.md): How one function (finance, HR, IT, R&D and others) is spread across a company's sites: tracked headcount, top sites with ranges and tags, concentration, operating model, growing and quiet sites, what it is hiring for and which vendors do the work.
- [How a company's job mix is shifting](../../prompts/13-company-workforce/job-mix.md): Which job families at a company gained or lost share of its workforce over 24 months, measured against the company's own growth, with a check against what its postings say now, so you can see (for example) operations shrinking while technology and data grow.

*Tested live with Draup for Talent.*

---

[Back to Skills and job architecture](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
