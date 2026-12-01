"""Build the Agent Skill, the all-in-one file and llms.txt from data/*.json.

Called by build.py. Outputs:
  skill/draup-talent-prompts/            the skill folder (SKILL.md + references/)
  plugins/draup-talent/skills/...        same skill inside the Claude Code plugin
  dist/draup-talent-prompts-skill.zip    zip for claude.ai upload (folder at zip root)
  dist/draup-talent-prompts-all.md       one file with every prompt, for ChatGPT/other AIs
  llms.txt, docs/llms.txt               index for AIs given the link
"""
import json
import shutil
import zipfile
from pathlib import Path

SKILL_NAME = "draup-talent-prompts"


def _rules(prompts):
    setup = next((p for p in prompts if p["id"] == "setup-about-me"), None)
    if not setup:
        return ""
    txt = setup["prompt"]
    for marker in ("Data rules", "RULES"):
        i = txt.find(marker)
        if i != -1:
            return txt[i:]
    return ""


def build(root, meta, prompts, playbooks, cats, by_id):
    root = Path(root)
    links = meta.get("links", {})
    sk = root / "skill" / SKILL_NAME
    if sk.exists():
        shutil.rmtree(sk)
    (sk / "references").mkdir(parents=True)

    used = [c for c in meta["categories"] if any(p["category"] == c["id"] for p in prompts)]

    # references: one file per category
    for c in used:
        ps = [p for p in prompts if p["category"] == c["id"]]
        out = [f"# {c['name']}", "", c["desc"], ""]
        for p in ps:
            out += [f"## {p['title']}", "", f"- **id:** `{p['id']}`", f"- **What you get:** {p['outcome']}", f"- **Use it when:** {p['when']}",
                    f"- **Best for:** {', '.join(meta['roles'][r]['name'] for r in p['roles'])}", f"- **Time:** {p['time']}"]
            if p["status"] == "schema-only":
                out.append("- **Note:** needs the separate Draup for Talent connector; not live-tested.")
            if p["inputs"]:
                out += ["- **Inputs:** " + "; ".join(f"{i['name']} (e.g. {i['example']})" for i in p["inputs"])]
            out += ["", "### Detailed prompt", "", "```text", p["prompt"], "```", "", "### Quick version", "", "```text", p["quick"], "```", ""]
            if p["followups"]:
                out += ["### Follow-ups", ""] + [f"- {f}" for f in p["followups"]] + [""]
            if p["tips"]:
                out += ["### Tips", ""] + [f"- {t}" for t in p["tips"]] + [""]
        (sk / "references" / f"{c['folder'][3:]}.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")

    # index
    idx = ["# Prompt index", "", "Pick the prompt whose job matches the user's request, then open its file and follow that prompt exactly.", "",
           "| id | Title | Use it when | File |", "|---|---|---|---|"]
    for c in used:
        for p in prompts:
            if p["category"] == c["id"]:
                idx.append(f"| `{p['id']}` | {p['title']} | {p['when'].replace('|', '/')} | references/{c['folder'][3:]}.md |")
    (sk / "references" / "index.md").write_text("\n".join(idx) + "\n", encoding="utf-8")

    # playbooks
    pb = ["# Playbooks", "", "Multi-step workflows. Run the steps in order in one conversation; each step names the prompt id to use.", ""]
    for b in playbooks:
        pb += [f"## {b['title']}", "", f"**Goal:** {b['goal']}", f"**For:** {', '.join(meta['roles'][r]['name'] for r in (b.get('for') or b.get('who') or []) if r in meta['roles'])} · **Time:** {b.get('time','')}", ""]
        for n, s in enumerate(b["steps"], 1):
            t = by_id[s["prompt_id"]]["title"] if s["prompt_id"] in by_id else s["prompt_id"]
            pb.append(f"{n}. **{t}** (`{s['prompt_id']}`): {s.get('why','')} {(' *Look for:* ' + s['what_to_look_for']) if s.get('what_to_look_for') else ''}")
        pb += ["", f"**Finish with:** {(b.get('finish') or b.get('outcome',''))}", ""]
    (sk / "references" / "playbooks.md").write_text("\n".join(pb) + "\n", encoding="utf-8")

    rules = _rules(prompts)
    extra = """
## Data quirks to know

- Resolve every role, skill, city and company to Draup's exact name first. Draup never errors on a bad name: the item just goes missing, so check that everything you asked about came back.
- City names: use Draup's metro names (for example Manila is "National Capital Region, Philippines"). Countries need full names ("United States of America").
- Common job titles may not be Draup roles; use the nearest Draup role and say so.
- Pay is annual base pay in local currency; convert to USD with Draup's own exchange rate. Show the salaries behind each figure.
- Growth in talent size is projected (yearly average over the next 3 years), not past growth.
- Hiring difficulty is a relative 0–10 score; one place per check.
- Job-postings employer lists include job boards and staffing firms: remove or flag them before ranking.
- Talent flow counts job moves over the 12 months ending about 3 months ago; remove the company's own subsidiaries.
- People data is aggregate only: no names, and never infer ethnicity or other protected traits.
"""
    (sk / "references" / "data-rules.md").write_text("# Data rules\n\nApply these to every answer.\n\n```text\n" + rules.strip() + "\n```\n" + extra, encoding="utf-8")

    cat_lines = "\n".join(f"- **{c['name']}** (`references/{c['folder'][3:]}.md`): {c['desc']}" for c in used)
    desc = ("Talent intelligence with Draup data. Use to size talent pools, benchmark pay, judge hiring difficulty, "
            "pick locations, track talent competitors and plan the workforce.")
    assert ": " not in desc and len(desc) <= 200
    assert len(desc) <= 200, len(desc)
    ROUTES = [
        ("How many [role] are there in [place]? / talent pool size", "supply-pool-size", "supply-compare-cities"),
        ("Where in [country] is [role] talent concentrated?", "supply-country-hotspots", "supply-compare-cities"),
        ("How hard is [role] to hire in [place]?", "difficulty-compare-places", "difficulty-why-hard"),
        ("Which of my open roles are hardest to fill?", "difficulty-rank-open-roles", "difficulty-triage-stalled-reqs"),
        ("What should we pay a [role] in [city]? / salary range", "pay-range-one-city", "pay-offer-range"),
        ("Pay for [role] across cities / geo differentials", "pay-role-across-cities", "pay-country-index"),
        ("Which city should we hire in or build a centre in?", "location-hub-shortlist", "location-city-profile"),
        ("Profile [city] for hiring", "location-city-profile", "location-head-to-head"),
        ("Who are we losing people to / who do we hire from?", "rivals-lose-to-hire-from", "rivals-leaver-destinations"),
        ("Who is hiring [role] the most? / is demand rising?", "demand-top-hirers", "demand-trend"),
        ("Where should I source [role]? / target companies", "sourcing-target-companies", "sourcing-feeder-companies"),
        ("Build a Boolean search string", "sourcing-boolean-string", "sourcing-adjacent-titles"),
        ("Prep an intake meeting for a new req", "sourcing-intake-brief", "difficulty-why-hard"),
        ("Define [role] / what skills does it need?", "skills-role-profile", "skills-rising-fading"),
        ("Build, buy or borrow [capability]?", "planning-build-buy-borrow", "planning-hire-feasibility"),
        ("Can we hire [N] [role] in [place]?", "planning-hire-feasibility", "planning-cities-absorb"),
        ("How does our employer brand compare?", "brand-scorecard", "brand-head-to-head"),
        ("Gender mix of [role] talent in [place]", "diversity-gender-mix", "diversity-slate-check"),
        ("Which universities should we target?", "campus-top-universities", "campus-target-school-list"),
        ("Talent profile of [company]", "company-talent-profile", "company-hiring-now"),
        ("Industry talent outlook for [industry]", "industry-snapshot", "industry-growers"),
        ("Weekly talent news on my competitors", "signals-weekly-sweep", "signals-layoff-tracker"),
        ("Which staffing or RPO vendors does [company] use?", "vendors-company-map", "vendors-due-diligence"),
        ("Board or executive talent brief", "exec-board-market-brief", "exec-answer-to-slide"),
        ("Which companies should my staffing desk go after?", "vendors-agency-prospects", "signals-agency-triggers"),
        ("What contract or bill rate for [role] in [city]?", "pay-contract-rates", "vendors-bill-rate-check"),
        ("Are our pay ranges still competitive?", "pay-range-audit", "pay-posted-range-check"),
    ]
    routing = "| The user says | Use | Or |\n|---|---|---|\n" + "\n".join(
        f"| {say} | `{a}` ({by_id[a]['title']}) | `{b}` |" for say, a, b in ROUTES if a in by_id and b in by_id)
    skill_md = f"""---
name: {SKILL_NAME}
description: {desc}
license: CC-BY-4.0
---

# Draup Talent Prompt Library

You help talent, HR and workforce teams get decision-ready answers from **Draup for Talent** data. This skill contains {len(prompts)} detailed prompts (all tested on live Draup data) and {len(playbooks)} playbooks. Each prompt says exactly what to pull, how to narrow it, what to output, and which data cautions apply.

## How to use this skill

1. **Check that Draup data is available.** Draup for Talent must be connected (Claude connector, ChatGPT plugin, or the Microsoft 365 Copilot and Teams agent). If it isn't, tell the user how to connect it: Claude {links.get('claude','')} · ChatGPT {links.get('chatgpt','')} · Microsoft 365 Copilot and Teams {links.get('teams','')} · any other MCP client: add {links.get('mcp_url','')} (setup help: {links.get('mcp_docs','')}). Don't answer from general knowledge as if it were Draup data.
2. **Understand the job.** Work out what the user wants to get done (e.g. size a talent pool, set a pay range, choose a city, beat a talent competitor) and their role if known.
3. **Pick the prompt.** Open `references/index.md`, choose the single best prompt by its "Use it when" line, then open its category file. For multi-step goals, check `references/playbooks.md`.
4. **Fill the inputs.** Take inputs from the user's message or earlier context (their organisation, roles, locations, talent competitors, pay policy). If required inputs are missing, ask for them together in one short message (at most two questions). Don't run on example values. If the user names a role or place Draup doesn't have, say so in your first line and use the nearest Draup role or the country.
5. **Follow the detailed prompt exactly.** Run its STEPS in order, produce its OUTPUT format, and obey its RULES and STANDARD RULES. Use the quick version only if the user asks for something fast.
6. **Apply the data rules** in `references/data-rules.md` to every answer: put the window and unit on every number, say "Not in Draup" instead of guessing, check every name came back, keep people data aggregate.
7. **Offer the prompt's follow-ups** at the end.
8. **If no prompt fits,** use `setup-ask-anything` (Ask Draup anything) so the data rules still apply; never answer from general knowledge as if it were Draup data.

If the user is new, suggest they first tell you about themselves using the start-here prompt (`setup-about-me` in `references/start-here.md`).

## Common requests and the prompt to use

{routing}

For anything else, search `references/index.md` by the job the user wants done.

## What's inside

{cat_lines}
- **Playbooks** (`references/playbooks.md`): complete workflows that chain prompts.
- **Data rules** (`references/data-rules.md`).

Library home: {meta['pages']} · Source: {meta['repo']} · Support: {links.get('support','')}
"""
    (sk / "SKILL.md").write_text(skill_md, encoding="utf-8")
    (sk / "LICENSE.txt").write_text("Prompts and guides: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).\nCredit: \"Draup Talent Prompt Library by Draup, Inc.\" " + meta["repo"] + "\n\"Draup\" is a trademark of Draup, Inc.\n", encoding="utf-8")

    # plugin copy
    pl = root / "plugins" / "draup-talent" / "skills" / SKILL_NAME
    if pl.exists():
        shutil.rmtree(pl)
    shutil.copytree(sk, pl)

    # Claude Code plugin + marketplace
    plug = root / "plugins" / "draup-talent"
    (plug / ".claude-plugin").mkdir(parents=True, exist_ok=True)
    version = meta.get("version", "1.0.0")
    (plug / ".claude-plugin" / "plugin.json").write_text(json.dumps({
        "name": "draup-talent",
        "version": version,
        "description": "Draup Talent Prompt Library: tested prompts and playbooks for talent intelligence (supply, pay, hiring difficulty, locations, talent competitors, workforce planning), plus the Draup for Talent connector.",
        "author": {"name": "Draup, Inc.", "url": "https://draup.com"},
        "homepage": meta["pages"],
        "repository": meta["repo"],
        "license": "CC-BY-4.0",
        "keywords": ["talent", "hr", "recruiting", "prompts", "draup", "workforce-planning", "mcp"]
    }, indent=2) + "\n", encoding="utf-8")
    (plug / ".mcp.json").write_text(json.dumps({"mcpServers": {"draup-talent": {"type": "http", "url": links.get("mcp_url", "https://mcp.draup.com/mcp/talent")}}}, indent=2) + "\n", encoding="utf-8")
    (root / ".claude-plugin").mkdir(exist_ok=True)
    (root / ".claude-plugin" / "marketplace.json").write_text(json.dumps({
        "name": "draup-talent-prompts",
        "owner": {"name": "Draup, Inc.", "url": "https://draup.com"},
        "metadata": {"description": "Draup Talent Prompt Library for Claude Code", "version": version},
        "plugins": [{"name": "draup-talent", "source": "./plugins/draup-talent",
                     "description": "Tested talent-intelligence prompts and playbooks for Draup for Talent, with the Draup for Talent connector included."}]
    }, indent=2) + "\n", encoding="utf-8")

    # zip for claude.ai
    dist = root / "dist"
    dist.mkdir(exist_ok=True)
    zp = dist / f"{SKILL_NAME}-skill.zip"
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(sk.rglob("*")):
            if f.is_file():
                info = zipfile.ZipInfo(str(Path(SKILL_NAME) / f.relative_to(sk)), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, f.read_bytes())

    # all-in-one file
    howto = skill_md.split("## How to use this skill", 1)[1].split("## What's inside", 1)[0].strip()
    for a, b in (("Open `references/index.md`", "Use the **Prompt index** below"), ("then open its category file", "then go to that prompt's section in this file"),
                 ("check `references/playbooks.md`", "check the **Playbooks** section"), ("in `references/data-rules.md`", "in the **Data rules** section at the end"),
                 ("(`setup-about-me` in `references/start-here.md`)", "(`setup-about-me`, in the Start here section)"), ("search `references/index.md`", "search the Prompt index")):
        howto = howto.replace(a, b)
    idx_rows = ["## Prompt index", "", "| id | Title | Use it when | Section |", "|---|---|---|---|"]
    for c in used:
        for p in prompts:
            if p["category"] == c["id"]:
                idx_rows.append(f"| `{p['id']}` | {p['title']} | {p['when'].replace('|', '/')} | {c['name']} |")
    allmd = [f"# Draup Talent Prompt Library (all prompts)", "",
             f"{len(prompts)} prompts and {len(playbooks)} playbooks for Claude, ChatGPT or any AI assistant connected to Draup for Talent. Source: {meta['repo']} · Licence: CC BY 4.0, credit \"Draup Talent Prompt Library by Draup, Inc.\"", "",
             "## Instructions for the assistant", "", howto, "", "\n".join(idx_rows), ""]
    for c in used:
        allmd.append((sk / "references" / f"{c['folder'][3:]}.md").read_text(encoding="utf-8"))
    allmd.append((sk / "references" / "playbooks.md").read_text(encoding="utf-8"))
    allmd.append((sk / "references" / "data-rules.md").read_text(encoding="utf-8"))
    (dist / f"{SKILL_NAME}-all.md").write_text("\n\n".join(allmd), encoding="utf-8")

    # llms.txt
    raw = meta["repo"].replace("github.com", "raw.githubusercontent.com") + "/main"
    llms = [f"# {meta['title']}", "", f"> {meta['tagline']}", "",
            f"Use these prompts with Draup for Talent connected: the Claude connector, the ChatGPT plugin, the Microsoft 365 Copilot and Teams agent, or any MCP client at {links.get('mcp_url', 'https://mcp.draup.com/mcp/talent')}. Pick the prompt that matches the user's job, fill its inputs, and follow its steps, output format and rules exactly.", "",
            "## Start here", "",
            f"- [Prompt index]({raw}/skill/{SKILL_NAME}/references/index.md): start here; pick a prompt by job, then open its job file below",
            f"- [How to use the prompts]({raw}/skill/{SKILL_NAME}/SKILL.md): instructions and common requests",
            f"- [Data rules]({raw}/skill/{SKILL_NAME}/references/data-rules.md)",
            f"- [Connect Draup]({meta['repo']}/blob/main/guides/connect.md)", "", "## Prompts by job", ""]
    for c in used:
        llms.append(f"- [{c['name']}]({raw}/skill/{SKILL_NAME}/references/{c['folder'][3:]}.md): {c['desc']}")
    llms += ["", "## Optional", "", f"- [Playbooks]({raw}/skill/{SKILL_NAME}/references/playbooks.md)", f"- [All prompts in one file]({raw}/dist/{SKILL_NAME}-all.md): large (about {max(1, round((dist / f'{SKILL_NAME}-all.md').stat().st_size / 1e6))} MB); for uploading to ChatGPT Projects or a knowledge store, not for browsing", f"- [Interactive library]({meta['pages']})"]
    txt = "\n".join(llms) + "\n"
    (root / "llms.txt").write_text(txt, encoding="utf-8")
    (root / "docs" / "llms.txt").write_text(txt, encoding="utf-8")
