# Use the whole library as a skill

Instead of copying prompts one by one, you can give your AI the entire library. Then just ask in plain words: "how hard is it to hire data engineers in Pune?" or "what should we pay a registered nurse in Toronto?". Your assistant picks the right prompt, fills it in and follows it.

You still need Draup for Talent connected for the live data. See [Connect Draup to your AI](connect.md).

| You use | Best option | Time |
|---|---|---|
| **Claude** (claude.ai, desktop) | [Upload the skill](#claude-upload-the-skill) | 2 min |
| **Claude Code** | [Install the plugin](#claude-code-install-the-plugin) (also connects Draup) | 1 min |
| **Claude Projects** | [Add the library to a Project](#claude-projects) | 3 min |
| **ChatGPT** | [Add the library to a Project or custom GPT](#chatgpt-project-or-custom-gpt) | 3 min |
| **Microsoft 365 Copilot or Teams** | [Use the Draup for Talent agent](#microsoft-365-copilot-and-teams) | 2 min |
| **Any other AI** (Gemini, Copilot Studio, your own agent) | [Give it the link or the file](#any-other-ai) | 2 min |

**Downloads:**
- [Skill for Claude (zip)](../dist/draup-talent-prompts-skill.zip)
- [Every prompt in one file](../dist/draup-talent-prompts-all.md), for ChatGPT, Gemini and other AIs

---

## Claude: upload the skill

1. Download [draup-talent-prompts-skill.zip](../dist/draup-talent-prompts-skill.zip). Don't unzip it.
2. In Claude, open **Customize → Skills**, click **+**, choose **Create skill → Upload a skill**, and select the zip.
3. Make sure the skill is switched on, and that **Draup for Talent** is connected under Connectors.
4. Try it: *"Use the Draup talent prompts: how big is the cyber security analyst talent pool in London, and is it growing?"*

> **Team and Enterprise plans.** On Enterprise, an owner may need to turn on **Skills** and **Code execution and file creation** under *Organization settings → Plugins & skills* first. Once uploaded, you can share the skill with colleagues or publish it to your organisation from the Skills page.

## Claude Code: install the plugin

The plugin installs the skill **and** adds the Draup for Talent connector. Run these inside Claude Code:

```text
/plugin marketplace add Draup/draup-talent-prompts
```

```text
/plugin install draup-talent@draup-talent-prompts
```

Then type `/mcp`, choose **draup-talent** and sign in with your Draup account.

**Prefer the terminal?** Run `claude plugin marketplace add Draup/draup-talent-prompts`, then `claude plugin install draup-talent@draup-talent-prompts`.

**Just the skill, no plugin?** Copy the [`skill/draup-talent-prompts`](../skill/draup-talent-prompts) folder into `~/.claude/skills/`.

## Claude Projects

1. Create a Project, for example "Draup talent research".
2. In the Project's knowledge, click **+ → GitHub**, paste `https://github.com/Draup/draup-talent-prompts` and choose the **`skill/draup-talent-prompts`** folder.
   - You may need to connect GitHub first, under *Customize → Connectors*.
   - Choosing that one folder keeps the Project small.
   - If you prefer, upload [the one-file version](../dist/draup-talent-prompts-all.md) instead.
3. Paste the [Claude Project instructions](../prompts/00-start-here/claude-project.md) into the Project's instructions and fill in the ABOUT ME part.
4. Make sure Draup for Talent is switched on in chats inside the Project.

## ChatGPT: Project or custom GPT

1. Make sure the [Draup for Talent plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ad0b72ec66c8191a18824950ffe0a60) is added to your ChatGPT.
2. Create a **Project** (or a custom GPT) and upload [draup-talent-prompts-all.md](../dist/draup-talent-prompts-all.md) as a file.
3. Paste this into the Project's (or GPT's) instructions:

```text
You are my talent-intelligence assistant. For any talent, hiring, pay, location or workforce request, find the best-matching prompt in the attached "Draup Talent Prompt Library" file (see its Prompt index), fill in its inputs from my message (ask me for anything missing), and follow that prompt's STEPS, OUTPUT and RULES exactly, using the Draup for Talent plugin for every fact. Put the window and unit on every number, check every role, city and company came back, write "Not in Draup" instead of guessing, keep people data aggregate, and end with the prompt's recommended next step.
```

4. Start a chat in the Project and turn on Draup for Talent from the tools menu.

> The prompts were tested in Claude. They use plain language and are designed to work in ChatGPT too.

## Microsoft 365 Copilot and Teams

Draup also offers **Draup for Talent** as an agent for Microsoft 365 Copilot, Teams and Outlook: [Microsoft Marketplace listing](https://marketplace.microsoft.com/en-us/product/wa200012890).

1. Ask your Microsoft 365 admin to approve the **Draup for Talent** app from the Microsoft Marketplace, or click **Get it now** on the listing if you have permission.
2. Open Microsoft 365 Copilot or Teams and select the **Draup for Talent** agent.
3. Paste any prompt from this library into the agent's chat, or simply ask in your own words.

> The Copilot and Teams agent is a separate Draup app. The prompts in this library were written and tested in Claude. In Copilot, start with the quick versions and use the detailed versions where you need the full output format.

## Any other AI

**Give it the link** (available once the interactive library is live). If your assistant can browse the web, paste this:

```text
Use the Draup Talent Prompt Library at https://draup.github.io/draup-talent-prompts/llms.txt. For my request, pick the matching prompt, fill in its inputs, and follow its steps, output format and rules exactly, using Draup for Talent data.
```

**Or give it the file.** Upload [draup-talent-prompts-all.md](../dist/draup-talent-prompts-all.md) as knowledge (a Gemini Gem, a Copilot Studio agent, or your own agent's retrieval store) and use the instructions from the ChatGPT section above.

**Building your own agent?** Connect it to Draup for Talent over MCP ([connection guide](connect.md#option-4-any-mcp-client-custom-connector)) and load the [`skill/draup-talent-prompts`](../skill/draup-talent-prompts) folder as its instructions.

---

## Which should I use: skill or single prompts?

- **Skill:** best for everyday use. Ask naturally and let your assistant pick the prompt.
- **Single prompts** (copied from the [library](https://draup.github.io/draup-talent-prompts/)): best when you want full control over the inputs, or you're sharing one prompt with a colleague.

Both use the same tested prompts.

Questions? See [Connect Draup to your AI](connect.md#troubleshooting) or email **support@draup.com**.

[Back to the library](../README.md)
