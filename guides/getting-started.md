# Getting started

This takes about five minutes. You need Claude, ChatGPT or Microsoft 365 Copilot, and a Draup account with Draup for Talent access.

## 1. Connect Draup to your AI

| You use | Do this |
|---|---|
| **Claude** | [Add Draup for Talent from Claude's directory](https://claude.ai/directory/draup-for-talent), click **Connect** and sign in with your Draup account. |
| **ChatGPT** | [Add the Draup for Talent plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ad0b72ec66c8191a18824950ffe0a60) and sign in with your Draup account. |
| **Microsoft 365 Copilot or Teams** | [Get the Draup for Talent agent](https://marketplace.microsoft.com/en-us/product/wa200012890) from the Microsoft Marketplace (your admin may need to approve it). |
| **Another MCP client** | Add Draup as a custom connector: see [Connect Draup to your AI](connect.md#option-4-any-mcp-client-custom-connector). |

**IT blocking external connectors?** Share the one-page [brief for IT and security teams](for-it-teams.md).

**Tip:** to let your AI pick the right prompt for you, add the whole library as a skill. See [Use the library as a skill](use-as-a-skill.md).

## 2. Tell your assistant your hiring context, once

Open [Tell your AI your hiring context](../prompts/00-start-here/about-me.md). Fill in your organisation, the roles you hire most, your locations, your talent competitors, your currency and pay policy (for example "we pay at the 60th percentile"), and whether you are an in-house team or a staffing or RPO firm. Paste it as the first message of a chat. Your assistant matches your roles and cities to Draup's exact names and uses them for every later prompt in that chat.

**Make it permanent.** In Claude, create a Project (for example "Talent research"), open its instructions and paste the [Set up a Claude Project once](../prompts/00-start-here/claude-project.md) prompt. Every chat in that Project then starts with your context and the library's data rules. In ChatGPT, do the same with a ChatGPT Project's instructions.

## 3. Run your first prompt

Good first choices:

- **How big is the talent pool?** (Talent supply): how many people do a role in a city, and how fast the pool is growing.
- **Pay range for one role and city** (Pay benchmarks): a defensible base-pay range with the salaries behind it.
- **Compare hiring difficulty across cities** (Hiring difficulty): where a role is easiest to fill, and why.

Each prompt page has:

| Part | What it's for |
|---|---|
| **Fill in** | The placeholders, with examples |
| **Detailed prompt** | The full version. Use it for anything you'll share or act on |
| **Quick version** | A short version for fast lookups |
| **Follow-ups** | Paste into the same chat to go deeper |
| **Tips** | How to get better results and read the data |

On GitHub, hover over a prompt box and click the copy icon in its top-right corner. On the [interactive library](https://draup.github.io/draup-talent-prompts/), use the copy buttons.

## 4. Get better answers

- **Name things precisely.** Draup matches its own names for roles, cities and companies. If a name doesn't match, it quietly drops out of the answer, so the prompts check that everything came back and retry with Draup's spelling.
- **Use company websites** (`cohoindustrial.com`) rather than names, so the right company is found first time.
- **Read pay with its confidence.** Pay is annual base pay in local currency; check the salaries behind each figure. Under 30 salaries is indicative only.
- **Growth is a forecast.** Talent-supply growth is projected (yearly average over the next 3 years), not past growth.
- **Stay in one chat** for a whole workflow so your assistant reuses what it found.
- **Keep people data private.** The library uses aggregate market data only. Don't paste employee or candidate data unless your company's AI policy allows it.

## Troubleshooting

| What you see | What to do |
|---|---|
| The assistant answers without using Draup | Check Draup for Talent is switched on in the chat's tools menu, then say "use Draup for Talent for this". |
| "Authentication failed" or a 401 error | Disconnect and reconnect the connector in your settings, then sign in again. |
| A role or city is missing from the answer | Draup didn't recognise the name or has no data there. Ask for Draup's closest role, or use the country. |
| Wrong company | Give the website, or say "use the parent company, not [subsidiary]". |
| Answer cut short | Ask for fewer items (top 10, 4 roles, 5 cities) or split the request. |

[Back to the library](../README.md)
