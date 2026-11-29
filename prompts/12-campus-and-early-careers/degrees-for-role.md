[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)

# Which degrees feed a role

> **The degree majors that produce graduates for a role's job family in a country or metro, ranked by completions and sorted into core and adjacent majors, so you know which departments and degrees to target.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| You are writing campus job adverts, choosing departments to partner with, or widening a graduate role beyond the obvious degree. Use "Top universities for a field" instead when you already know the degree and need the universities. | DEI & Early Careers, Talent Acquisition Leader, L&D & Skills | Everyone | 1–2 min | Universities & graduates, Roles & skills |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot, and run [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[Role]` | Data Analyst |
| `[Place]` | Philippines |
| `[Context (optional)]` | our graduate scheme only accepts computer science today |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude or ChatGPT with Draup for Talent switched on.

```text
Act as my early-careers talent analyst. Use Draup for Talent for every fact.

INPUTS (edit these)
- Role: [the job you hire graduates into, e.g. Data Analyst]
- Place: [a country or metro area, e.g. Philippines; states and provinces are not supported]
- Context (optional): [e.g. "we only accept computer science today"]

STEPS
1. Resolve Role and Place to Draup's exact names; say which were used. From Draup's role record, note its job family, occupation and the 5 peer roles closest to its work. Pull Draup's ordered skill list for the role (top 15).
2. Pull the degree majors with the most graduates linked to that job family in the place (completions, latest year). Add up the list to get the family-linked total.
3. Pull the place's top 10 fields of study overall, for context.
4. Sort every major into a group, with a few words on why:
   - Core: named for the work (e.g. statistics, data science for an analyst role; computer science for software and data roles).
   - Adjacent: commonly feeds the role after some training (e.g. business administration, engineering).
   - Unlikely: no clear link (e.g. ecology for an analyst role); Detail only.
5. If Context names the degrees we accept today, mark which listed majors we accept, name the 3 largest Core or Adjacent majors we don't, and say if an accepted degree is missing from the list (give its broad field from step 3).

OUTPUT
- Bottom line: 2 sentences: which majors supply most graduates for this role here, and how much bigger the pool gets if we accept the majors we don't yet (adjacent majors if no Context).
- Recommended next step: one action (who, what, by when) and the number behind it.
- "Majors that feed [Role]": Major | Graduates, latest year | Share of Core + Adjacent | Group (Core / Adjacent) | Accepted today (if Context given). Top 10, Core and Adjacent only.
- "Widen the net": the 3 adjacent majors with the most graduates, one line each on the skills gap to close (from the step 1 skill list).
- "Place context": the place's top 5 fields, one line.
- Gaps: no trend, gender split or graduate outcomes by major; check which majors your current graduate hires hold.
- Detail: the full major list including Unlikely majors, and the 5 peer roles.

RULES
- Shares are of Core plus Adjacent graduates, not the whole list or the place; say how many Unlikely graduates were left out.
- Count Core and Adjacent separately and say how many graduates each group holds; call the role "degree-flexible" if Adjacent graduates outnumber Core (editable default).
- Major names follow US degree categories; flag any major whose count looks implausible (e.g. an arts or language major topping a technical list) as a possible mapping error rather than a fact; this is most common outside the US.
- If the job family returns no majors for a metro area, retry once at country level; if still empty, use the closest field of study and say so.

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first.
- Resolve every role, skill, city and company to Draup's exact name before pulling data, and say which name was used. If nothing matches, retry once with Draup's closest spelling and say which worked; never silently drop an item.
- Put the window and the unit on every number. If Draup has no data, write "Not in Draup"; never fill gaps from memory or outside sources.
- If a step comes back empty or odd, say so and try one fallback; never return a blank template.
- Check that every role and place I asked about came back in each answer. A missing row means Draup didn't recognise the name or has no data there, not zero: say which ones, retry once with Draup's closest spelling or nearest role, and if it is still missing write "Not in Draup".
- University data is graduate completions using US field-of-study names, usually without a year (latest 2023/24 where shown); non-US field mapping can be off.
- Take a role's skills from job postings (counted) or Draup's skill list for the role (ordered); never from the role description's skill list.
- Phone-first: at most 2 tables up front (5 columns, 10 rows max). Keep to about 400 words including tables. Show the top results first, then offer to continue.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
Which degree majors in [Place] feed [Role]? Rank majors by completions, split them into core and adjacent, and suggest 3 adjacent majors to widen our graduate intake.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Now show the top universities for the two biggest adjacent majors in the same place.
```

```text
Which skills appear most in entry-level postings for this role, so we know what adjacent-major graduates must learn?
```

```text
Run the same view for a peer role from the list.
```

```text
Rewrite our graduate advert's eligibility line to include the adjacent majors. Check your Draup licence before publishing Draup data externally.
```

## Tips for better results

- Adjacent majors are often where the volume is: business and engineering graduates frequently outnumber the degrees named for a role.
- Outside the US, read major names as approximate; a local degree may be filed under a broader US category.
- Pair this with your own graduate-hire data: if most of your best performers came from an adjacent major, say so in your adverts.

## Related prompts

- [Top universities for a field](../../prompts/12-campus-and-early-careers/top-universities.md): A ranked list of the universities in a country or metro area that produce the most graduates in your field, with STEM output, research index and the campuses worth a second look.
- [Cities producing the most graduates](../../prompts/12-campus-and-early-careers/graduate-cities.md): The areas in one country that produce the most graduates in your field, set against entry-level job postings and junior base pay, with the top universities in the leading areas, so you can pick less contested graduate hubs for campus drives or a campus-led site.
- [Degree mix of the talent pool](../../prompts/07-recruiting-and-sourcing/degree-mix.md): The share of people in a role and place whose highest degree is a bachelor's, master's or doctorate, for the whole pool and for the experience band you are hiring, plus the schools they come from, so you can tell whether a degree requirement is realistic.
- [Adjacent roles with more women](../../prompts/11-diverse-talent/adjacent-roles.md): Women's share (inferred) in the roles closest to yours in one place, with pool sizes and a verdict on each, so you can open career-changer, internal-mobility or bridge-programme routes that widen a slate.

<details>
<summary>Under the hood: Draup tools this prompt typically uses</summary>

`search_talent_entities_v3`, `extract_entities`, `role_description_v3`, `get_core_skill_filter_options_v3`, `get_academia_visualize_top_majors`, `get_academia_visualize_top_fields_of_study`

Status: **tested live**. Prompt id: `campus-degrees-for-role`.

</details>

---

[Back to Campus and early careers](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Glossary](../../guides/glossary.md)
