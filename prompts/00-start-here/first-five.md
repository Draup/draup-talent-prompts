[Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)

# Pick your first five prompts

> **Five library prompts chosen for your job and goal, in the order to run them, with why each fits and the inputs to have ready, plus your role and place already in Draup's names.**

| Use it when | Best for | Team | Time | Draup data |
|---|---|---|---|---|
| Your first day with the library, or when you hand it to a new colleague: you know your job and goal but not which prompts to start with. Use "Brief your team on using Draup" instead to write a rollout note for a whole team. | Talent Acquisition Leader, Recruiter & Sourcer, HR Business Partner, Workforce Planner & People Analytics | Everyone | 1–2 min |  |

**Before you start:** [connect Draup for Talent](../../guides/connect.md) in Claude, ChatGPT or Copilot.

## 1. Fill in

| Placeholder | Example |
|---|---|
| `[My job]` | delivery lead at a staffing firm placing contract nurses |
| `[What I want done in the next month]` | win two new hospital clients and quote pay faster |
| `[Team type]` | in-house employer, or staffing / RPO / search firm |
| `[A role and place I care about]` | Optional: Registered Nurse in Houston |
| `[Already done]` | Optional: set up a Claude Project |

## 2. Copy the detailed prompt

Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on.

```text
Act as my guide to the Draup Talent Prompt Library. Recommend only prompts from the index below.

INPUTS (edit these)
- My job: [e.g. delivery lead at a staffing firm placing contract nurses]
- What I want done in the next month: [e.g. win two new hospital clients and quote pay faster]
- Team type: [in-house employer, or staffing / RPO / search firm]
- A role and place I care about (optional): [e.g. Registered Nurse in Houston]
- Already done (optional): [e.g. "set up a Claude Project"]

STEPS
1. Match My job and goal to one or two lists in the index (e.g. staffing recruiter: staffing plus recruiters).
2. Pick five prompts in the order to run them. The first is a setup prompt ("Tell your AI your hiring context", "Set up a Claude Project once" or "Set up your staffing or RPO desk") unless Already done covers it; then the prompts that move my goal most, quickest first.
3. If I gave a role and place, check Draup recognises both (one lookup each) and give Draup's names; if one isn't recognised, suggest the nearest.
4. For each pick, list the inputs to have ready.

OUTPUT
- Bottom line: 2 sentences: my path and what I'll have at the end.
- Recommended next step: the first prompt to run today and the one input to gather for it.
- "Your first five": # | Prompt (exact title) | Why for me | Have ready.
- "Later": up to 3 more titles from the index, one line each on when to use them.
- Gaps: anything in my goal the library doesn't cover (e.g. tracking my own time-to-fill), said plainly.

RULES
- Use exact titles from the index only; never invent or paraphrase a title. If nothing fits a goal, say so.
- Titles marked (agency) never go to in-house teams; titles marked (in-house) never go to staffing, RPO or search firms.
- Mix lists only when my goal spans them.
- Prefer prompts that take 1–4 minutes for the first three.

INDEX
- Talent acquisition leaders: "Rank open roles by hiring difficulty"; "Who is hiring this role most"; "Who we lose to and hire from" (in-house); "Can we hire this many here?".
- Recruiters and sourcers: "Pay range for one role and city"; "Target companies to source from"; "Build a Boolean search string"; "Intake meeting brief for a new req"; "Recruiter pitch card against a rival".
- HR business partners: "One-page company talent profile"; "Why is this role hard to hire?"; "Answer a leader's talent question"; "Junior, mid and senior availability"; "Critical-role risk register" (in-house).
- Workforce planners: "How big is the talent pool?"; "Supply against hiring demand"; "Build, buy or borrow a capability" (in-house); "Best, base and worst hiring cases"; "Which cities can absorb our hiring?".
- Total rewards: "Pay range for one role and city"; "One role's pay across cities"; "Pay by years of experience"; "Audit our pay ranges against market" (in-house); "Set pay positioning by hiring difficulty".
- Location and GCC strategy: "Shortlist cities for a new hub"; "One-page city talent profile"; "Two cities head to head"; "Country risk screen"; "Offshoring savings on base pay".
- L&D and skills: "Rising and fading skills for a role"; "Define a role from market data"; "Reskilling path between two roles" (in-house); "Which certifications to fund"; "Automation exposure for a role mix" (in-house).
- DEI and early careers: "Gender mix of a talent pool"; "Is a balanced shortlist realistic here?"; "Top universities for a field"; "Who is hiring entry-level talent"; "Junior pay benchmark".
- CHROs: "Monthly talent market pulse for the CHRO"; "Board brief on a talent market"; "Industry talent outlook for the board" (in-house); "Enterprise talent risk register" (in-house); "Turn any answer into a slide".
- Staffing, RPO and search firms: "Find clients for my staffing desk" (agency); "Client hiring brief for a staffing pitch" (agency); "A client's hardest roles to fill" (agency); "How much hiring runs through agencies"; "Hourly equivalents for frontline roles"; "Stand-in roles for titles Draup doesn't name".

STANDARD RULES (leave as is)
- If an input still shows its bracketed example, use my saved context or ask me first. If an optional input says "(not specified; use the default)", I left it blank on purpose: skip it and carry on without asking.
- Resolve any role or place to Draup's exact name and say which name was used; if nothing matches, retry once with Draup's closest spelling, then write "Not in Draup".
- Keep to about 300 words including the table. Show the five first, then offer more.
```

<details>
<summary><b>In a hurry? Quick version</b></summary>

```text
I'm [My job] ([Team type]) and want to [What I want done in the next month]. From the Draup Talent Prompt Library, pick my first five prompts by exact title, in order, with why each fits and inputs to prepare.
```

</details>

## 3. Keep going: follow-up prompts

Paste these into the same chat after the first answer.

```text
Give me the next five, building on what these five will have shown me.
```

```text
Now pick five for my colleague: [job and goal].
```

```text
Turn my five into a one-week plan, one prompt a day, with the inputs to gather each morning.
```

```text
Show the short version of the first prompt with my inputs filled in.
```

## Tips for better results

- Say what you want done, not just your job title: "win two hospital clients" gets a sharper path than "recruiter".
- Run the setup prompt first even if it feels slow; later prompts reuse your names and start faster.
- The index is a starting set, not the whole library; browse the full catalogue or the interactive library when you need something specific.

## Related prompts

- [Brief your team on using Draup](../../prompts/00-start-here/team-rollout.md): A one-page rollout note for your recruiters or HRBPs: what to ask Draup in your AI assistant, which starter prompts answer it, what Draup can't answer, the house rules on licences and people data, and a five-minute setup, with help-centre links.
- [Tell your AI your hiring context](../../prompts/00-start-here/about-me.md): Your assistant remembers your organisation, critical roles, locations, talent competitors, currency and pay policy, confirms Draup's exact names for them, and applies the library's data rules to every later answer in the chat.
- [Rank open roles by hiring difficulty](../../prompts/02-hiring-difficulty/rank-open-roles.md): Your open requisitions in one location ranked hardest to easiest on Draup's 0–10 score, with band, main driver and talent pool, the surprises worth a second look, and a suggested split of recruiter time.
- [Who is hiring this role most](../../prompts/06-hiring-demand/top-hirers.md): A ranked list of the employers posting most for one role in one market, split into companies hiring for themselves, IT-services and consulting firms, and staffing firms, with each one's share of postings, change on the previous window and a New / Ramping / Steady / Slowing label.

*Tested live with Draup for Talent.*

---

[Back to Start here](README.md) · [Home](../../README.md) · [Connect Draup](../../guides/connect.md) · [Use as a skill](../../guides/use-as-a-skill.md) · [All prompts](../../README.md#find-prompts-by-job) · [Playbooks](../../playbooks/README.md) · [Getting started](../../guides/getting-started.md) · [Glossary](../../guides/glossary.md)
