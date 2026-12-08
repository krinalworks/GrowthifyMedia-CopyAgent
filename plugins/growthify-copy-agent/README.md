# Growthify Copy Agent

Growthify Media's AI copywriting department, running inside Claude.

## What you can ask it
| Say this | What happens |
|---|---|
| "New client: <name>, onboarding form <link>, master doc <link>" | Builds the client's **Agent Profile** (memory) and lists open questions for the client |
| "Research <client>" | Researches Reddit, Quora, Google, Meta Ad Library and YouTube, then writes the **Research Draft** tab |
| "Funnel pack for <client>" | Research → LP → 30 static ads → 30 video + 5 retargeting scripts → 20 emails → WhatsApp, all self-checked |
| "Weekly ads for <client>" | 10 static + 5 video scripts building on winners, with new concepts for Andromeda |
| "Monthly LP for <client>" / "Landing page for <client>" | A new LP version that tests a new angle, plus a headline bank |
| "Emails / WhatsApp / video scripts / static ads for <client>" | Just that asset |
| "Check this copy" | Grades it Green / Yellow / Red for truth, compliance, simplicity and AI tells, with fixes |
| "Feedback for <client>: …" / "These ads won: …" | Saves lessons and winners so the next drafts improve |

## Setup (once per person)
1. Install the plugin in the Claude desktop app (Cowork): from this GitHub marketplace, or upload the `.plugin` file.
2. Connect **Google Drive** and **Google Docs** under Settings → Connectors (use your @growthifymedia.com account).
3. Optional, for Meta Ad Library and Google research: enable Claude in Chrome / browser use.

## How it works
- **House rules:** `skills/house-doctrine/references/doctrine.md`. Edit this file to change how the agent writes. Priority: Truth → Compliance → Simplicity → Frameworks.
- **Finance compliance:** `skills/house-doctrine/references/compliance-finance.md` (the SEBI/Meta handover).
- **Approved examples:** `skills/house-doctrine/references/examples/`. Add your best approved copy here; it's the biggest quality lever.
- **Client memory:** one Google Doc per client, `<Client> | Agent Profile` (claims, language, compliance mode, lessons, winners, asset log).
- **Delivery:** into the client's master Copy Assets doc (an empty tab named for the asset), or a new Google Doc if editing isn't possible.
- The agent **never publishes or sends anything**. Humans review and approve.

## Updating
Change the files, bump `version` in `.claude-plugin/plugin.json`, push to GitHub. Teammates update the plugin in Claude.
