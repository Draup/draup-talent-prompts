#!/usr/bin/env python3
"""Build every human-facing file in this repo from data/*.json.

    python3 scripts/build.py            # validate + generate markdown, CSV, site, print HTML
    python3 scripts/build.py --check    # validate only (used in CI)
"""
import csv
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
META = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))
PROMPTS = json.loads((DATA / "prompts.json").read_text(encoding="utf-8"))
PLAYBOOKS = json.loads((DATA / "playbooks.json").read_text(encoding="utf-8")) if (DATA / "playbooks.json").exists() else []

CATS = {c["id"]: c for c in META["categories"]}
ROLES = META["roles"]
LAYERS = META["data"]
BY_ID = {p["id"]: p for p in PROMPTS}


def _deid(text, own):
    def sub(m):
        pid = m.group(0).strip("`")
        if pid in BY_ID and pid != own:
            return "\u201c" + BY_ID[pid]["title"] + "\u201d"
        return m.group(0)
    return re.sub(r"`?\b(?:" + "|".join(sorted({p["category"] for p in PROMPTS}, key=len, reverse=True)) + r")-[a-z0-9-]+\b`?", sub, text)


for _p in PROMPTS:
    for _k in ("when", "outcome"):
        _p[_k] = _deid(_p[_k], _p["id"])
    _p["tips"] = [_deid(t, _p["id"]) for t in _p.get("tips", [])]
    _p["followups"] = [_deid(t, _p["id"]) for t in _p.get("followups", [])]
REQUIRED = ["id", "category", "title", "outcome", "when", "roles", "data", "time", "inputs", "quick", "prompt", "followups", "tips", "tools", "status"]
TECH_WORDS = re.compile(r"\b(v3|payload|api|json|mcp__|response_data|get_[a-z_]+)\b", re.I)


def fail(msgs):
    print("\n".join("ERROR: " + m for m in msgs))
    sys.exit(1)


def validate():
    errs, ids = [], set()
    for p in PROMPTS:
        pid = p.get("id", "<missing id>")
        for k in REQUIRED:
            if k not in p or p[k] in ("", None):
                errs.append(f"{pid}: missing {k}")
        if pid in ids:
            errs.append(f"{pid}: duplicate id")
        ids.add(pid)
        if p.get("category") not in CATS:
            errs.append(f"{pid}: unknown category {p.get('category')}")
        elif not pid.startswith(p["category"] + "-"):
            errs.append(f"{pid}: id must start with '{p['category']}-'")
        for r in p.get("roles", []):
            if r not in ROLES:
                errs.append(f"{pid}: unknown role {r}")
        for d in p.get("data", []):
            if d not in LAYERS:
                errs.append(f"{pid}: unknown data layer {d}")
        for field in ("title", "outcome", "when", "quick", "prompt", "followups", "tips"):
            v = p.get(field, "")
            m = TECH_WORDS.search(" ".join(v) if isinstance(v, list) else v)
            if m:
                errs.append(f"{pid}: technical word '{m.group(0)}' in {field}")
        if "```" in p.get("prompt", "") + p.get("quick", ""):
            errs.append(f"{pid}: prompt contains a code fence")
        for h in ("INPUTS", "STEPS", "OUTPUT", "RULES"):
            if p.get("category") != "setup" and h not in p.get("prompt", ""):
                errs.append(f"{pid}: prompt missing {h} section")
        if p.get("status") not in ("tested", "schema-only"):
            errs.append(f"{pid}: status must be tested or schema-only")
        if p.get("team", "both") not in META.get("teams", {"both": 1}):
            errs.append(f"{pid}: unknown team {p.get('team')}")
    for p in PROMPTS:
        for r in p.get("related", []):
            if r not in BY_ID:
                errs.append(f"{p['id']}: related id '{r}' not found")
    for code, ids in META.get("role_start", {}).items():
        for i in ids:
            if i not in BY_ID:
                errs.append(f"role_start {code}: '{i}' not found")
    for i in META.get("featured", []):
        if i not in BY_ID:
            errs.append(f"featured: '{i}' not found")
    for code, i in META.get("role_setup", {}).items():
        if i not in BY_ID:
            errs.append(f"role_setup {code}: '{i}' not found")
    for pb in PLAYBOOKS:
        if pb.get("setup") and pb["setup"] not in BY_ID:
            errs.append(f"playbook {pb.get('id')}: setup '{pb['setup']}' not found")
        for s in pb.get("steps", []):
            if s.get("prompt_id") not in BY_ID:
                errs.append(f"playbook {pb.get('id')}: prompt_id '{s.get('prompt_id')}' not found")
    if errs:
        fail(errs)
    print(f"OK: {len(PROMPTS)} prompts, {len(PLAYBOOKS)} playbooks valid")


# ---------- helpers ----------
def slug(p):
    return p["id"][len(p["category"]) + 1:]


def ppath(p):
    return f"prompts/{CATS[p['category']]['folder']}/{slug(p)}.md"


def link(p, frm=""):
    rel = "../" * frm.count("/")
    return f"[{p['title']}]({rel}{ppath(p)})"


def roles_txt(p):
    return ", ".join(ROLES[r]["name"] for r in p["roles"])


def layers_txt(p):
    return ", ".join(LAYERS[d]["name"] for d in p["data"])


def write(rel, text):
    f = ROOT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text.rstrip() + "\n", encoding="utf-8")


def esc_cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def in_cat(cid):
    return [p for p in PROMPTS if p["category"] == cid]


def featured():
    ids = META.get("featured") or []
    out = [BY_ID[i] for i in ids if i in BY_ID]
    if not out:
        out = [in_cat(c["id"])[0] for c in META["categories"] if in_cat(c["id"]) and c["id"] != "setup"]
    return out


START = next((p for p in PROMPTS if p["id"] == "setup-about-me"), None)
AGENCY_START = BY_ID.get("setup-agency-desk") or START
BY_TITLE = {p["title"]: p for p in PROMPTS}


def for_role(p, code):
    return code in p["roles"] and (code == "AGENCY" or p.get("team", "both") != "agency")


def role_start_prompt(code):
    return BY_ID.get(META.get("role_setup", {}).get(code), START)


def link_titles(text, frm):
    def sub(m):
        p = BY_TITLE.get(m.group(1))
        return link(p, frm) if p else m.group(0)
    return re.sub(r'"([^"]+)"', sub, text)
TALENT_NOTE = "> **Preview.** This prompt uses the separate **Draup for Talent** connector (pay, talent supply, hiring difficulty). It follows the documented data and was not live-tested for this release, so check results carefully."


# ---------- prompt pages ----------
ROLE_PRIMARY = {"TA": ["difficulty", "demand", "rivals", "sourcing", "signals"], "REC": ["sourcing", "pay", "difficulty", "demand"],
                "HRBP": ["company", "rivals", "planning", "skills"], "WFP": ["planning", "supply", "difficulty", "industry"],
                "TR": ["pay", "brand", "location"], "LOC": ["location", "supply", "pay", "signals"],
                "LND": ["skills", "demand", "planning"], "DEI": ["diversity", "campus", "supply"],
                "CHRO": ["exec", "industry", "rivals", "planning", "brand"], "AGENCY": ["vendors", "difficulty", "demand", "company", "pay"]}

LK = META.get("links", {})


def nav(rel):
    up = "../" * rel.count("/")
    items = [("Home", f"{up}README.md"), ("Connect Draup", f"{up}guides/connect.md"), ("Use as a skill", f"{up}guides/use-as-a-skill.md"),
             ("All prompts", f"{up}README.md#find-prompts-by-job"), ("Playbooks", f"{up}playbooks/README.md"),
             ("Getting started", f"{up}guides/getting-started.md"), ("Glossary", f"{up}guides/glossary.md")]
    return " · ".join(f"[{t}]({u})" for t, u in items)


def prompt_page(p):
    rel = ppath(p)
    up = "../" * rel.count("/")
    lines = [nav(rel), "", f"# {p['title']}", "", f"> **{p['outcome']}**", ""]
    lines += [f"| Use it when | Best for | Team | Time | Draup data |", "|---|---|---|---|---|",
              f"| {esc_cell(p['when'])} | {roles_txt(p)} | {META.get('teams', {}).get(p.get('team', 'both'), 'Everyone')} | {p['time']} | {layers_txt(p)} |", ""]
    if p["status"] == "schema-only":
        lines += [TALENT_NOTE, ""]
    if p["category"] != "setup" and START:
        if p.get("team") == "agency" and AGENCY_START:
            lines += [f"**Before you start:** [connect Draup for Talent]({up}guides/connect.md) in Claude, ChatGPT or Copilot, and run [{AGENCY_START['title']}]({up}{ppath(AGENCY_START)}) once in the chat so your desks, the roles you place, your clients and your markets fill in automatically.", ""]
        else:
            lines += [f"**Before you start:** [connect Draup for Talent]({up}guides/connect.md) in Claude, ChatGPT or Copilot, and run [{START['title']}]({up}{ppath(START)}) once in the chat so your roles, locations, talent competitors and pay policy fill in automatically.", ""]
    elif p["category"] == "setup":
        lines += [f"**Before you start:** [connect Draup for Talent]({up}guides/connect.md) in Claude, ChatGPT or Copilot.", ""]
    if p["inputs"]:
        lines += ["## 1. Fill in", "", "| Placeholder | Example |", "|---|---|"]
        for i in p["inputs"]:
            nm = i["name"]
            opt = nm.endswith(" (optional)")
            if opt:
                nm = nm[: -len(" (optional)")]
            lines.append(f"| `[{esc_cell(nm)}]` | {'Optional: ' if opt else ''}{esc_cell(i['example'])} |")
        lines += [""]
    if p["id"] == "setup-claude-project":
        how = "Copy this into your Claude Project's instructions (or a ChatGPT Project's instructions) and fill in the `[bracketed]` parts once."
    else:
        how = "Copy it with the button in the box's top-right corner, replace the `[bracketed]` parts, and paste into Claude, ChatGPT or Microsoft Copilot with Draup for Talent switched on."
    lines += ["## 2. Copy the detailed prompt", "", how, "", "```text", p["prompt"], "```", ""]
    lines += ["<details>", "<summary><b>In a hurry? Quick version</b></summary>", "", "```text", p["quick"], "```", "", "</details>", ""]
    if p["followups"]:
        lines += ["## 3. Keep going: follow-up prompts", "", "Paste these into the same chat after the first answer.", ""]
        for f in p["followups"]:
            lines += ["```text", f, "```", ""]
    if p["tips"]:
        lines += ["## Tips for better results", ""] + [f"- {t}" for t in p["tips"]] + [""]
    rel_links = [BY_ID[r] for r in p.get("related", []) if r in BY_ID]
    if rel_links:
        lines += ["## Related prompts", ""] + [f"- {link(r, rel)}: {r['outcome']}" for r in rel_links] + [""]
    lines += [f"*{'Tested live with Draup for Talent.' if p['status'] == 'tested' else 'Documented, not yet live-tested.'}*", "",
              "---", "", f"[Back to {CATS[p['category']]['name']}](README.md) · {nav(rel)}"]
    write(rel, "\n".join(lines))


def category_page(c):
    ps = in_cat(c["id"])
    rel = f"prompts/{c['folder']}/README.md"
    lines = [nav(rel), "", f"# {c['name']}", "", c["desc"], "", f"{len(ps)} prompts. Open one for its detailed prompt, quick version and follow-ups.", "",
             "| Prompt | What you get | Best for | Time |", "|---|---|---|---|"]
    for p in ps:
        tag = " *(Preview: Talent connector)*" if p["status"] == "schema-only" else ""
        if p.get("team") == "agency":
            tag += " *(Staffing & RPO)*"
        lines.append(f"| [**{p['title']}**]({slug(p)}.md){tag} | {esc_cell(p['outcome'])} | {roles_txt(p)} | {p['time']} |")
    lines += ["", "---", "", nav(rel)]
    write(rel, "\n".join(lines))


def role_page(code, r):
    ps = [p for p in PROMPTS if for_role(p, code)]
    rel = f"roles/{r['slug']}.md"
    lines = [nav(rel), "", f"# Prompts for {r['name']}", "", r["desc"], "", f"{len(ps)} prompts, grouped by job.", ""]
    if code in ("TA", "REC"):
        lines += ["Work at a staffing or RPO firm? See [Prompts for Staffing & RPO Firms](staffing-rpo-firms.md).", ""]
    s0 = role_start_prompt(code)
    if s0:
        lines += [f"**First:** [connect Draup for Talent](../guides/connect.md), then run {link(s0, rel)} once per chat so every answer is tailored to your hiring context.", ""]
    starters = [BY_ID[i] for i in META.get("role_start", {}).get(code, []) if i in BY_ID]
    if starters:
        lines += ["## Start with these 5", "", "| # | Prompt | What you get | Time |", "|---|---|---|---|"]
        lines += [f"| {n} | {link(p, rel)} | {esc_cell(p['outcome'])} | {p['time']} |" for n, p in enumerate(starters, 1)] + [""]
    if META.get("trust_notes"):
        lines += ["> **Before you trust a number**"] + [f"> - {t}" for t in META["trust_notes"]] + [""]
    lines += ["## Everything for your role, by job", ""]
    for c in META["categories"]:
        cps = [p for p in ps if p["category"] == c["id"] and p["category"] != "setup"]
        if not cps:
            continue
        lines += [f"### {c['name']}", "", "| Prompt | What you get | Time |", "|---|---|---|"]
        lines += [f"| {link(p, rel)}{' *(Preview: Talent connector)*' if p['status'] == 'schema-only' else ''} | {esc_cell(p['outcome'])} | {p['time']} |" for p in cps] + [""]
    pbs = [pb for pb in PLAYBOOKS if code in (pb.get("for") or pb.get("who") or []) and (code == "AGENCY" or pb.get("team") != "agency")]
    if pbs:
        lines += ["## Playbooks for you", ""] + [f"- [**{pb['title']}**](../playbooks/{pb['id']}.md): {pb['goal']}" for pb in pbs] + [""]
    if (ROOT / "pdf" / "roles" / f"{r['slug']}.pdf").exists():
        lines += [f"Prefer paper? [Download the {r['name']} cheat sheet (PDF)](../pdf/roles/{r['slug']}.pdf).", ""]
    lines += ["---", "", nav(rel)]
    write(rel, "\n".join(lines))


def playbook_pages():
    if not PLAYBOOKS:
        return
    idx = [nav("playbooks/README.md"), "", "# Playbooks", "", "Playbooks chain several prompts into a complete talent workflow. Run the steps in one chat so each answer builds on the last.", "",
           "| Playbook | Goal | For | Time |", "|---|---|---|---|"]
    for pb in PLAYBOOKS:
        idx.append(f"| [**{pb['title']}**]({pb['id']}.md) | {esc_cell(pb['goal'])} | {', '.join(ROLES[r]['name'] for r in (pb.get('for') or pb.get('who') or []) if r in ROLES)} | {pb.get('time','')} |")
        rel = f"playbooks/{pb['id']}.md"
        lines = [nav(rel), "", f"# {pb['title']}", "", f"> **Goal:** {pb['goal']}", "",
                 f"**For:** {', '.join(ROLES[r]['name'] for r in (pb.get('for') or pb.get('who') or []) if r in ROLES)} · **Time:** {pb.get('time','')} · **Steps:** {len(pb['steps'])}", ""]
        s0 = BY_ID.get(pb.get("setup"), START)
        if s0:
            lines += [f"**Step 0.** [Connect Draup for Talent](../guides/connect.md) and run {link(s0, rel)} so your assistant knows your hiring context. Then run the steps below in the same chat. If the work spans days or weeks, keep it in one Claude Project, or paste the answers you carry forward into the new chat.", ""]
        for n, s in enumerate(pb["steps"], 1):
            p = BY_ID[s["prompt_id"]]
            lines += [f"## Step {n}. {p['title']}", "", link_titles(s.get("why", ""), rel), "", *([f"**Look for:** {s['what_to_look_for']}", ""] if s.get('what_to_look_for') else []),
                      f"Open the full prompt: {link(p, rel)}", "", "Quick version:", "", "```text", p["quick"], "```", ""]
        lines += ["## What you finish with", "", (pb.get("finish") or pb.get("outcome", "")), "", "---", "", nav(rel)]
        write(rel, "\n".join(lines))
    idx += ["", "---", "", nav("playbooks/README.md")]
    write("playbooks/README.md", "\n".join(idx))


# ---------- landing page ----------
def badge(label, msg, color, url=None, logo=None):
    q = lambda s: s.replace("-", "--").replace("_", "__").replace(" ", "%20").replace("&", "%26")
    img = f"https://img.shields.io/badge/{q(label)}-{q(msg)}-{color}" + (f"?logo={logo}" if logo else "")
    tag = f'<img src="{img}" alt="{label}: {msg}">'
    return f'<a href="{url}">{tag}</a>' if url else tag


def banner():
    tpl = (ROOT / "templates" / "banner.svg").read_text(encoding="utf-8")
    (ROOT / "assets" / "banner.svg").write_text(tpl.replace("{{N}}", str(len(PROMPTS))).replace("{{PB}}", str(len(PLAYBOOKS))), encoding="utf-8")


def readme():
    banner()
    n = len(PROMPTS)
    tested = sum(p["status"] == "tested" for p in PROMPTS)
    L = ['<p align="center"><img src="assets/banner.svg" alt="Draup Talent Prompt Library: ask Draup the questions behind every hiring decision" width="100%"></p>', ""]
    L += ['<p align="center">' + " ".join([
        badge("Claude", "Draup for Talent connector", "D97757", LK.get("claude"), "claude"),
        badge("ChatGPT", "Draup for Talent plugin", "10A37F", LK.get("chatgpt"), "openai"),
        badge("Microsoft 365 Copilot & Teams", "Draup for Talent agent", "4B53BC", LK.get("teams")),
        badge("prompts", str(n), "0b7476"), badge("playbooks", str(len(PLAYBOOKS)), "0b7476"),
        badge("license", "CC BY 4.0", "555", "LICENSE")]) + "</p>", ""]
    L += [f'<p align="center"><b>{META["tagline"]}</b></p>', "", f'<p align="center"><a href="{META["pages"]}"><b>Open the interactive library &rarr;</b></a></p>', ""]
    L += ['<p align="center">' + " · ".join([
        f'<a href="{LK.get("claude")}"><b>Add to Claude</b></a>', f'<a href="{LK.get("chatgpt")}"><b>Add to ChatGPT</b></a>', f'<a href="{LK.get("teams")}"><b>Add to Teams &amp; Copilot</b></a>', '<a href="guides/use-as-a-skill.md">Use as a skill</a>',
        '<a href="guides/connect.md#option-4-any-mcp-client-custom-connector">Other MCP clients</a>',
        f'<a href="{META["pages"]}">Interactive library</a>', '<a href="#download-the-guides">PDF guides</a>']) + "</p>", ""]
    L += ["## Start in 3 steps", "",
          "**1. Connect Draup to your AI.** About two minutes. You need a Draup account with Draup for Talent access.", "",
          "| You use | Do this |", "|---|---|",
          f"| **Claude** | [Add Draup for Talent from Claude's directory]({LK.get('claude')}), click **Connect** and sign in with your Draup account. |",
          f"| **ChatGPT** | [Add the Draup for Talent plugin]({LK.get('chatgpt')}) and sign in with your Draup account. |",
          f"| **Microsoft 365 Copilot or Teams** | [Get the Draup for Talent agent]({LK.get('teams')}) from the Microsoft Marketplace (your admin may need to approve it). |",
          "| **Claude Code, Cursor, VS Code or your own agent** | Add Draup as a custom MCP connector: [step-by-step setup](guides/connect.md#option-4-any-mcp-client-custom-connector). |", "",
          "> **Want your AI to pick the prompt for you?** Add the whole library as a skill. [See below](#use-the-whole-library-as-a-skill).", ""]
    if START:
        L += [f"**2. Tell your assistant about you, once.** Paste [{START['title']}]({ppath(START)}) at the top of a new chat with your organisation, critical roles, locations, talent competitors and pay policy. In Claude you can save it in a Project so it's always on: [Set up a Claude Project once](prompts/00-start-here/claude-project.md).", ""]
    L += [f"**3. Pick a task and fill in the boxes.** In the [interactive library]({META['pages']}), choose a task, type your details into the form and press **Copy prompt**; it remembers your details for next time. Then paste into your AI. Prefer GitHub? Open any prompt below and replace the `[brackets]`. No prompt fits? Use [Ask Draup anything](prompts/00-start-here/ask-anything.md).", "",
          "Full walkthrough with tips and troubleshooting: [Getting started](guides/getting-started.md).", "",
          "> Every answer opens with a two-line **bottom line** and closes with a **recommended next step** (what to do, who does it, by when) and the **gaps** to check in your own HR data.", ""]
    L += ["<details>", "<summary><b>How it works</b></summary>", "", "```mermaid", "flowchart LR",
          '    A["1. You paste a prompt<br/>and fill in the role, place or company"] --> B["2. Claude, ChatGPT or Copilot<br/>plans the research"]',
          '    B --> C["3. Draup for Talent<br/>returns live Draup data"]',
          '    C --> D["4. You get a decision-ready answer:<br/>bottom line, tables,<br/>next step, gaps"]', "```", "", "</details>", ""]
    L += ["## What you can do with it", "",
          "| Job | What you get |", "|---|---|",
          "| **Size any talent market** | How many people do a role in a city, how fast the pool is growing, how experienced it is and where else it sits. |",
          "| **Know how hard a role will be to fill** | Draup's hiring-difficulty score with its drivers, easier alternatives and a brief for the hiring manager. |",
          "| **Benchmark pay with confidence** | Base-pay ranges by city and experience, with the salaries behind each figure and geo differentials. |",
          "| **Choose where to hire or build a centre** | City shortlists, city profiles, country risk and where your competitors are building. |",
          "| **Beat talent competitors** | Who you lose people to and hire from, rival hiring surges, and employer-brand head-to-heads. |",
          "| **Plan the workforce** | Build-buy-borrow calls, hiring-plan feasibility, skills to build, and board-ready briefs. |", ""]
    L += ["## Start here: pick your role", "", "Each role page opens with the 5 prompts we recommend for that role, in order.", "",
          "| Your role | Start with | Then try |", "|---|---|---|"]
    for code, r in ROLES.items():
        st = [BY_ID[i] for i in META.get("role_start", {}).get(code, []) if i in BY_ID]
        first = link(st[0]) if st else ""
        then = ", ".join(link(x) for x in st[1:3])
        L.append(f"| [**{r['name']}**](roles/{r['slug']}.md) | {first} | {then} |")
    L += ["", "<details>", "<summary><b>12 great prompts to start with</b></summary>", "", "| Prompt | What you get | Time |", "|---|---|---|"]
    L += [f"| {link(p)} | {esc_cell(p['outcome'])} | {p['time']} |" for p in featured()] + ["", "</details>", ""]
    L += ["## Find prompts by job", "", "| Job | What it covers | Prompts |", "|---|---|---|"]
    L += [f"| [**{c['name']}**](prompts/{c['folder']}/README.md) | {c['desc']} | {len(in_cat(c['id']))} |" for c in META["categories"] if in_cat(c["id"])] + [""]
    if PLAYBOOKS:
        L += ["## Playbooks: complete workflows", "", "Each playbook chains prompts into one end-to-end job. Run the steps in one chat.", "",
              "| Playbook | Goal | Time |", "|---|---|---|"]
        L += [f"| [**{pb['title']}**](playbooks/{pb['id']}.md) | {esc_cell(pb['goal'])} | {pb.get('time','')} |" for pb in PLAYBOOKS] + [""]
    L += ["## Use the whole library as a skill", "",
          "Give your AI all the prompts at once. Then ask in plain words (\"how hard is it to hire data engineers in Pune?\") and it picks the right prompt, fills it in and follows it.", "",
          "| You use | Do this |", "|---|---|",
          "| **Claude** | Download the [skill zip](dist/draup-talent-prompts-skill.zip), then in Claude go to *Customize → Skills → + → Create skill → Upload a skill*. |",
          "| **Claude Code** | `/plugin marketplace add Draup/draup-talent-prompts` then `/plugin install draup-talent@draup-talent-prompts` (also connects Draup). |",
          "| **ChatGPT** | Create a Project or custom GPT, upload [the one-file library](dist/draup-talent-prompts-all.md), and paste the [ready-made instructions](guides/use-as-a-skill.md#chatgpt-project-or-custom-gpt). |",
          f"| **Any AI that can browse** | Paste: *\"Use the Draup Talent Prompt Library at {LK.get('llms')} for my request.\"* |", "",
          "Step-by-step for each option, plus Claude Projects and Microsoft Copilot: [Use the library as a skill](guides/use-as-a-skill.md).", ""]
    L += ["## Download the guides", "", "Printable PDFs for sharing and offline reading:", "",
          "| Guide | What's inside |", "|---|---|",
          "| [**Quick-start guide**](pdf/draup-talent-prompts-quick-start.pdf) | How to connect, the start-here prompt, the 12 most useful quick prompts, and tips. |",
          "| [**Full prompt catalogue**](pdf/draup-talent-prompts-catalogue.pdf) | Every prompt in full, with inputs, follow-ups and tips. |",
          "| [**Playbooks**](pdf/draup-talent-prompts-playbooks.pdf) | Step-by-step workflows for common talent jobs. |",
          "| [**Brief for your IT team**](pdf/draup-for-talent-connector-it-brief.pdf) | One page to share when IT blocks external connectors: what the connector can reach, the reviews it has passed and the controls admins keep. |",
          "| **Role cheat sheets** | Each role's top 5 with ready-to-paste quick prompts, then a table of more prompts for that role: " + " · ".join(f"[{r['name']}](pdf/roles/{r['slug']}.pdf)" for r in ROLES.values()) + " |",
          "| [**Skill for Claude (zip)**](dist/draup-talent-prompts-skill.zip) · [**One-file library**](dist/draup-talent-prompts-all.md) | Use the whole library as a skill in Claude, ChatGPT or any AI. |", ""]
    L += ["## How every prompt is built", "",
          "Each prompt is written to get a decision-ready answer, not a data dump:", "",
          "| Part | What it does |", "|---|---|",
          "| **Inputs** | The few things you fill in, each with an example. |",
          "| **Steps** | Exactly which Draup data to pull, in what order, and how to narrow it. |",
          "| **Output** | The tables and sections you get back, with columns, top N and units spelled out. |",
          "| **Rules** | Guardrails that keep answers honest: every number is dated, and missing data says \"Not in Draup\" instead of a guess. |", "",
          f"{tested} of {n} prompts were tested end to end on live Draup data at least five times, by testers working as recruiters, HR business partners, workforce planners, total-rewards and location-strategy leads, CHROs and staffing firms, and refined after every round.", ""]
    L += ["## The data behind the prompts", "", "<details>", "<summary>What Draup data the prompts use</summary>", "", "| Draup data | What's in it |", "|---|---|"]
    L += [f"| **{v['name']}** | {v['desc']} |" for v in LAYERS.values()] + ["", "</details>", "",
          "How to read each data type: [Data guide](guides/data-guide.md) · Terms explained: [Glossary](guides/glossary.md) · Connection details: [Draup's connection guide](" + LK.get("mcp_docs", "") + ")", ""]
    L += ["## Good to know", "",
          "- **Your access applies.** Draup for Talent is read-only and shows what your Draup subscription covers.",
          "- **Before you trust a number:**"] + [f"  - {t}" for t in META.get("trust_notes", [])] + [
          "- **Keep people data private.** The prompts use aggregate market data only. Don't paste confidential employee or candidate data into prompts unless your company's AI policy allows it.",
          "- **Tested in Claude.** The prompts were tested in Claude and written in plain language so they work with ChatGPT and Microsoft Copilot too.", ""]
    L += ["## Help and contributing", "",
          f"- **Connection or access questions:** see [Connect Draup to your AI](guides/connect.md#troubleshooting) or email {LK.get('support', '')}.",
          "- **A prompt that could be better, or a new idea:** open an issue, or see [CONTRIBUTING.md](CONTRIBUTING.md) to submit a change.", ""]
    L += ["## License", "", "Prompts and guides: [Creative Commons Attribution 4.0](LICENSE). Code: [MIT](LICENSE-CODE). \"Draup\" is a trademark of Draup, Inc.; \"Claude\" is a trademark of Anthropic, \"ChatGPT\" of OpenAI, and \"Microsoft 365\", \"Copilot\" and \"Teams\" of Microsoft. These licenses grant no trademark rights.", "",
          "Free to use, share and adapt, including at work, as long as you credit *\"Draup Talent Prompt Library by Draup, Inc.\"* and link back here. Data returned by Draup for Talent stays governed by your Draup agreement. Details: [NOTICE](NOTICE).", "",
          f"*Version {META['version']} · updated {META['updated']}*"]
    write("README.md", "\n".join(L))


def data_guide():
    L = ["# Data guide", "", "What each kind of Draup data contains, and how to read it so your answers are accurate.", ""]
    for k, v in LAYERS.items():
        ps = [p for p in PROMPTS if k in p["data"]]
        order = [c["id"] for c in META["categories"]]
        feat = META.get("featured", [])
        ex = sorted(ps, key=lambda p: (p["category"] == "setup", p["id"] not in feat, order.index(p["category"])))[:4]
        L += [f"## {v['name']}", "", v["desc"], "", f"Used by {len(ps)} prompts, for example: " + ", ".join(link(p, 'guides/x') for p in ex) + ".", ""]
    L += [(ROOT / "templates" / "data-guide-reading.md").read_text(encoding="utf-8") if (ROOT / "templates" / "data-guide-reading.md").exists() else ""]
    L += ["", "[Back to the library](../README.md)"]
    write("guides/data-guide.md", "\n".join(L))


def export_csv():
    f = ROOT / "data" / "prompts.csv"
    with f.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "category", "title", "outcome", "when", "roles", "data", "time", "quick_prompt", "detailed_prompt", "followups", "tips", "status"])
        for p in PROMPTS:
            w.writerow([p["id"], CATS[p["category"]]["name"], p["title"], p["outcome"], p["when"], roles_txt(p), layers_txt(p), p["time"], p["quick"], p["prompt"], " || ".join(p["followups"]), " || ".join(p["tips"]), p["status"]])


def site():
    tpl = (ROOT / "templates" / "site.html").read_text(encoding="utf-8")
    for key, fname in (("SVG_DRAUP", "draup-logo.svg"), ("SVG_CLAUDE", "claude.svg"), ("SVG_OPENAI", "openai.svg"), ("SVG_GITHUB", "github.svg"), ("SVG_TEAMS", "teams.svg"), ("SVG_COPILOT", "copilot.svg")):
        f = ROOT / "assets" / fname
        if not f.exists():
            tpl = tpl.replace("{{" + key + "}}", "")
            continue
        svg = f.read_text(encoding="utf-8")
        svg = re.sub(r"<title>.*?</title>", "", svg)
        if key != "SVG_DRAUP":
            svg = svg.replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1).replace('role="img" ', "")
        tpl = tpl.replace("{{" + key + "}}", svg)
    tpl = tpl.replace('<span class="ico"></span>', "")
    ex = json.loads((DATA / "examples.json").read_text(encoding="utf-8")) if (DATA / "examples.json").exists() else {}
    core = set(META.get("featured", [])) | {i for v in META.get("role_start", {}).values() for i in v} | {t["id"] for t in META.get("tasks", [])}
    out = []
    for p in PROMPTS:
        q = {k: v for k, v in p.items() if k != "tools"}
        prim = [r for r in p["roles"] if p["category"] in ROLE_PRIMARY.get(r, []) or p["id"] in META.get("role_start", {}).get(r, [])]
        if p.get("team") == "agency":
            prim = ["AGENCY"]
        q["primary"] = prim or p["roles"][:1]
        q["core"] = p["id"] in core
        if p["id"] in ex:
            q["example"] = ex[p["id"]]
        out.append(q)
    payload = {"meta": META, "prompts": out, "playbooks": PLAYBOOKS}
    js = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    write("docs/index.html", tpl.replace("/*__DATA__*/null", js))
    write("docs/.nojekyll", "")


# ---------- print HTML for PDFs ----------
PRINT_CSS = (ROOT / "templates" / "print.css").read_text(encoding="utf-8") if (ROOT / "templates" / "print.css").exists() else ""


def h(s):
    return html.escape(s)


def pre(s):
    t = h(s)
    t = re.sub(r"\[([^\]\n]+)\]", r'<mark>[\1]</mark>', t)
    return f"<pre>{t}</pre>"


SHEET_CAP = 8
def online(p):
    return f"{META['pages']}#p-{p['id']}"


def print_doc(title, body, sub=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{h(title)}</title><style>{PRINT_CSS}</style></head><body>
<header class="cover"><div class="eyebrow">Draup Talent Prompt Library</div><h1>{h(title)}</h1><p>{h(sub)}</p><p class="ver">Version {META['version']} · {META['updated']} · <a href="{META['pages']}">{h(META['pages'])}</a></p></header>
{body}</body></html>"""


def print_prompt(p, full=True):
    b = [f"<article class='prompt' id='p-{p['id']}'><h3>{h(p['title'])}</h3><p class='outcome'>{h(p['outcome'])}</p>",
         f"<p class='meta'><b>Use it when:</b> {h(p['when'])} <b>Best for:</b> {h(roles_txt(p))} <b>Time:</b> <span class='nowrap'>{h(p['time'])}</span> <b>Online:</b> <a href='{online(p)}'>open and copy</a></p>"]
    if p["status"] == "schema-only":
        b.append("<p class='note'>Preview: needs the Draup for Talent connector. Documented, not live-tested.</p>")
    if full:
        b.append("<h4>Detailed prompt</h4>" + pre(p["prompt"]))
        b.append("<h4>Quick version</h4>" + pre(p["quick"]))
        if p["followups"]:
            b.append("<h4>Follow-ups</h4><ul>" + "".join(f"<li>{h(f)}</li>" for f in p["followups"]) + "</ul>")
        if p["tips"]:
            b.append("<h4>Tips</h4><ul>" + "".join(f"<li>{h(t)}</li>" for t in p["tips"]) + "</ul>")
    else:
        b.append(pre(p["quick"]))
    b.append("</article>")
    return "".join(b)


SETUP_BOX = """<div class='box accent'><h3>Set up once (5 minutes)</h3><ol class='tight'>
<li><b>Connect Draup:</b> Claude: <a href='{claude}'>claude.ai/directory/draup-for-talent</a> · ChatGPT: <a href='{chatgpt}'>the Draup for Talent plugin</a> · Microsoft 365 Copilot &amp; Teams: get the Draup for Talent agent from <a href='{teams}'>Microsoft Marketplace</a>.</li>
<li><b>Tell your AI about your hiring context:</b> paste {start} (page 3 of the Quick-start guide, or the interactive library) once per chat, or save it in a Claude or ChatGPT Project.</li>
<li><b>Run a prompt:</b> copy the detailed version from <a href='{pages}'>the interactive library</a> (link on each prompt below), fill the [brackets], send.</li></ol></div>"""


def print_html():
    out = ROOT / "build" / "print"
    out.mkdir(parents=True, exist_ok=True)
    used = [c for c in META["categories"] if in_cat(c["id"])]
    # catalogue
    toc = "<section class='toc'><h2>Contents</h2><ol>" + "".join(
        f"<li><a href='#cat-{c['id']}'>{h(c['name'])}</a> <span>({len(in_cat(c['id']))})</span></li>" for c in used) + "</ol>"
    toc += f"<p class='desc'>Each prompt links to its page in the <a href='{META['pages']}'>interactive library</a>, where you can copy it in one click.</p></section>"
    body = [toc]
    for c in used:
        ps = in_cat(c["id"])
        label = " (Preview: not live-tested)" if all(p["status"] == "schema-only" for p in ps) else ""
        body.append(f"<section class='cat' id='cat-{c['id']}'><h2>{h(c['name'])}{label}</h2><p class='desc'>{h(c['desc'])}</p>"
                    + "<ul class='mini'>" + "".join(f"<li><a href='#p-{p['id']}'>{h(p['title'])}</a></li>" for p in ps) + "</ul>"
                    + "".join(print_prompt(p) for p in ps) + "</section>")
    (out / "catalogue.html").write_text(encoding="utf-8", data=print_doc("Full prompt catalogue", "".join(body), f"{len(PROMPTS)} detailed prompts for Claude, ChatGPT and Microsoft 365 Copilot with Draup for Talent."))
    # playbooks
    if PLAYBOOKS:
        idx = "<section class='toc'><h2>Playbooks in this guide</h2><table><tr><th>Playbook</th><th>For</th><th>Time</th></tr>" + "".join(
            f"<tr><td><a href='#pb-{pb['id']}'>{h(pb['title'])}</a></td><td>{h(', '.join(ROLES[r]['name'] for r in (pb.get('for') or pb.get('who') or []) if r in ROLES))}</td><td class='nowrap'>{h(pb.get('time',''))}</td></tr>" for pb in PLAYBOOKS) + "</table>"
        idx += "<p class='desc'>Run the steps in one chat so each answer builds on the last. Quick versions are printed here; open each step's detailed version online for the full output.</p></section>"
        pb_body = [idx]
        for pb in PLAYBOOKS:
            steps = "".join(
                f"<li><b>{h(BY_ID[s['prompt_id']]['title'])}</b> · <a href='{online(BY_ID[s['prompt_id']])}'>detailed version</a><br>{h(s.get('why',''))}{('<br><i>Look for:</i> ' + h(s['what_to_look_for'])) if s.get('what_to_look_for') else ''}{pre(BY_ID[s['prompt_id']]['quick'])}</li>"
                for s in pb["steps"])
            pb_body.append(f"<section class='pb' id='pb-{pb['id']}'><div class='pb-head'><h2>{h(pb['title'])}</h2><p class='desc'>{h(pb['goal'])}</p><p class='meta'><b>For:</b> {h(', '.join(ROLES[r]['name'] for r in (pb.get('for') or pb.get('who') or []) if r in ROLES))} <span class='nowrap'><b>Time:</b> {h(pb.get('time',''))}</span></p></div><ol class='steps'>{steps}</ol><p><b>You finish with:</b> {h(pb.get('finish') or pb.get('outcome',''))}</p></section>")
        (out / "playbooks.html").write_text(encoding="utf-8", data=print_doc("Playbooks", "".join(pb_body), "Step-by-step talent workflows that chain several prompts."))
    # role sheets: compact
    (out / "roles").mkdir(exist_ok=True)
    for code, r in ROLES.items():
        ps = [p for p in PROMPTS if for_role(p, code) and p["category"] != "setup"]
        starters = [BY_ID[i] for i in META.get("role_start", {}).get(code, []) if i in BY_ID]
        sid = {p["id"] for p in starters}
        s0 = role_start_prompt(code)
        start_txt = f"the “{h(s0['title'])}” prompt" if s0 else "the start-here prompt"
        parts = [SETUP_BOX.format(pages=META["pages"], claude=LK.get("claude", ""), chatgpt=LK.get("chatgpt", ""), teams=LK.get("teams", ""), start=start_txt), "<section><h2>Start with these 5</h2>"]
        parts += [f"<div class='q big'><h3>{n}. {h(p['title'])} <span class='t'>{h(p['time'])}</span> · <a href='{online(p)}'>open online</a></h3><p class='outcome'>{h(p['outcome'])}</p>{pre(p['quick'])}</div>" for n, p in enumerate(starters, 1)]
        parts.append("</section>")
        prim = ROLE_PRIMARY.get(code, [])
        order = [CATS[cid] for cid in prim if cid in CATS and in_cat(cid)]
        rest = len([p for p in ps if p["category"] not in prim and p["id"] not in sid])
        rest += sum(max(0, len([p for p in ps if p["category"] == c["id"] and p["id"] not in sid]) - SHEET_CAP) for c in order)
        parts.append("<section class='grp'><h2>More prompts for your role</h2><p class='desc'>Open any prompt online to copy its detailed version.</p>")
        for c in order:
            cps = [p for p in ps if p["category"] == c["id"] and p["id"] not in sid][:SHEET_CAP]
            if not cps:
                continue
            rows = "".join(f"<tr><td><a href='{online(p)}'>{h(p['title'])}</a>{' <span class=\"tag\">Preview</span>' if p['status'] == 'schema-only' else ''}</td><td>{h(p['outcome'])}</td><td class='nowrap'>{h(p['time'])}</td></tr>" for p in cps)
            parts.append(f"<div class='grp-block'><h3 class='grp-h'>{h(c['name'])}</h3><table class='compact'>{rows}</table></div>")
        if rest:
            parts.append(f"<p class='desc'>Plus {rest} more prompts tagged for your role: see the <a href='{META['pages']}#role-{r['slug']}'>interactive library filtered to your role</a> or the full catalogue PDF.</p>")
        parts.append("</section>")
        if META.get("trust_notes"):
            parts.append("<div class='box'><h3>Before you trust a number</h3><ul>" + "".join(f"<li>{h(t)}</li>" for t in META["trust_notes"]) + "</ul></div>")
        (out / "roles" / f"{r['slug']}.html").write_text(encoding="utf-8", data=print_doc(f"Cheat sheet: {r['name']}", "".join(parts), r["desc"]))
    # quick start
    qs = (ROOT / "templates" / "quick-start.html").read_text(encoding="utf-8") if (ROOT / "templates" / "quick-start.html").exists() else ""
    if qs:
        top = "".join(f"<div class='q'><h3>{h(p['title'])} <span class='t'>{h(p['time'])}</span></h3><p class='outcome'>{h(p['outcome'])}</p>{pre(p['quick'])}<p class='lnk'><a href='{online(p)}'>Detailed version online</a></p></div>" for p in featured()[:12])
        rows = "".join(f"<tr><td><b>{h(r['name'])}</b></td><td>" + " · ".join(f"<a href='{online(BY_ID[i])}'>{h(BY_ID[i]['title'])}</a>" for i in META.get('role_start', {}).get(code, [])[:3] if i in BY_ID) + "</td></tr>" for code, r in ROLES.items())
        role_tbl = f"<table><tr><th>Your role</th><th>Start with</th></tr>{rows}</table>"
        trust = "<ul>" + "".join(f"<li>{h(t)}</li>" for t in META.get("trust_notes", [])) + "</ul>"
        qs = (qs.replace("{{START_PROMPT}}", pre(START["prompt"]) if START else "").replace("{{TOP_PROMPTS}}", top)
                .replace("{{ROLE_START}}", role_tbl).replace("{{TRUST}}", trust).replace("{{PAGES}}", META["pages"])
                .replace("{{SKILL_ZIP}}", LK.get("skill_zip", "")).replace("{{TEAMS}}", LK.get("teams", ""))
                .replace("{{CLAUDE}}", LK.get("claude", "")).replace("{{CHATGPT}}", LK.get("chatgpt", "")).replace("{{ALL_MD}}", LK.get("all_md", ""))
                .replace("{{MCP_URL}}", LK.get("mcp_url", "")))
        (out / "quick-start.html").write_text(encoding="utf-8", data=print_doc("Quick-start guide", qs, "Useful answers from Draup in Claude, ChatGPT or Microsoft 365 Copilot, in five minutes."))


def clean():
    import shutil
    for d in ("prompts", "roles", "playbooks"):
        shutil.rmtree(ROOT / d, ignore_errors=True)


def main():
    validate()
    if "--check" in sys.argv:
        return
    clean()
    for p in PROMPTS:
        prompt_page(p)
    for c in META["categories"]:
        if in_cat(c["id"]):
            category_page(c)
    for code, r in ROLES.items():
        role_page(code, r)
    playbook_pages()
    readme()
    data_guide()
    export_csv()
    if (ROOT / "templates" / "site.html").exists():
        site()
    print_html()
    sys.path.insert(0, str(ROOT / "scripts"))
    import skill
    skill.build(ROOT, META, PROMPTS, PLAYBOOKS, CATS, BY_ID)
    print("Built README, prompt pages, roles, playbooks, CSV, site and print HTML.")


if __name__ == "__main__":
    main()
