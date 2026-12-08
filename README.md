# Growthify Media: AI Copy Agent

Growthify Media's AI copywriting department, running inside Claude.
It researches, writes and checks funnel copy for our clients (landing pages, Meta ads, video scripts, emails, WhatsApp), following our house rules, our compliance rules and each client's history.

> **It drafts. Humans approve.** The agent never publishes, sends or schedules anything.

---

## What you can ask it

| Say this in Claude | What happens |
|---|---|
| **"New client: <name>, onboarding form <link>, master sheet <link>, master doc <link>"** | Asks for every missing input in one message, then builds the client's **Agent Profile** (its memory) and lists open questions for the client |
| **"Research <client>"** | Researches Reddit, Quora, Google, Meta Ad Library and YouTube, then writes the **Research Draft** tab (pains, fears, frustrations, desires, benefits, searches, alternatives, objections, personas, angles) |
| **"Funnel pack for <client>"** | Full funnel: research → landing page + headline bank → 30 static ads → 30 video + 5 retargeting scripts → 20 emails → WhatsApp community + 1-1 templates. Everything self-checked, with offer details matched across all assets |
| **"Weekly ads for <client>"** | 10 static ads + 5 video scripts: ~70% new versions of winners, ~30% new concepts. No hook repeated from the last 4 weeks |
| **"Monthly LP for <client>"** | A new landing page version testing a different angle, plus 5 headlines |
| **"Meta ad text for <client>"** / **"Google Ads for <client>"** | Primary text, headlines and descriptions paired with the creatives / RSA headlines (30 chars), descriptions (90 chars), sitelinks, callouts, keyword ideas |
| **"Emails / WhatsApp / video scripts / static ads for <client>"** | Just that asset (WhatsApp includes a post-webinar follow-up mode) |
| **"Check this copy"** (paste it) | Grades it Green / Yellow / Red for truth, compliance, simplicity, AI-sounding phrases and ad diversity, with a rewritten line for every problem |
| **"Feedback for <client>: …"** / **"These ads won: …"** | Saves lessons and winners so the next drafts improve |

---

## Client onboarding: two documents

Every client gets a copy of both templates in Drive:
- **TEMPLATE | Growthify Media Client Onboarding Form v3** (Google Doc, 28 questions, general for every niche): offer, audience, story, proof, industry rules, numbers.
- **TEMPLATE | Growthify Media Master Sheet v2** (Google Sheet, 8 tabs): contacts, links, files, tools and logins, workshop dates, scope, meetings, reports.

Nothing is asked in both. Give the agent both links with "New client". It never reads or copies the Tools & Logins tab. Text versions: `new-client/references/onboarding-form.md` and `master-sheet.md`. If you change a question, change it in both places.

## Setup (once per person)

1. **Get access to this repo.** Ask the owner to add you as a collaborator (it's private).
2. **Install the plugin in Claude** (desktop app / Cowork): add a plugin marketplace from GitHub → `krinalworks/GrowthifyMedia-CopyAgent` → install **growthify-copy-agent**.
   Claude Code (terminal) users:
   ```
   /plugin marketplace add krinalworks/GrowthifyMedia-CopyAgent
   /plugin install growthify-copy-agent@growthify-media
   ```
3. **Connect Google Drive and Google Docs** in Claude → Settings → Connectors, with your @growthifymedia.com account.
4. Optional: enable **Claude in Chrome** / browser use so the agent can read the Meta Ad Library and Google search suggestions.

---

## How every job runs (8 steps)

1. Load the client's Agent Profile (facts, language, compliance mode, lessons, winners)
2. Load the rules (rulebook, AI-tells list, compliance for the niche, Hinglish guide)
3. Load the Research Draft
4. Plan (personas, awareness levels, angles, format)
5. Draft within strict length limits
6. **Cut 20% and humanise**: no em dashes, no AI words, read aloud
7. **Check**: automatic linter + full copy check. No RED ever reaches the team
8. Deliver as a new, properly formatted tab in the client's one Copy Assets doc, log it, hand over for **internal review** → then client

Built around the internal reviewer's three rejection reasons: **too complex / over-informed**, **badly formatted**, **AI-sounding**.

## How it thinks

Every line follows this order of priority:

1. **Truth**: nothing invented. Facts come only from the client profile, the onboarding form or research. Gaps are marked `[INFORMATION REQUIRED]`.
2. **Compliance**: Meta policy, plus the niche rules (finance/SEBI, medical).
3. **Simplicity**: the simpler the copy, the better it converts.
4. **Frameworks**: Schwartz (awareness levels), Brunson (Hook-Story-Offer, Perfect Webinar), Hormozi (Value Equation, offers), Meta Andromeda (creative diversity).

## Where client memory lives

One Google Doc per client: **`<Client> | Agent Profile`**. It holds the offer facts, claims (verified vs. client-stated), language, compliance mode, personas, **lessons**, **winners** and an **asset log**. The agent reads it before every job and updates it after.

Finished copy goes into the client's one Copy Assets doc, as a new tab per asset. The agent never creates a separate doc per asset.

---

## Changing the rules (no coding needed)

| To change… | Edit this file |
|---|---|
| House rules, length limits, formats, frameworks | [`rules.md`](plugins/growthify-copy-agent/skills/rulebook/references/rules.md) |
| Banned AI words, dashes and patterns | [`ai-tells.md`](plugins/growthify-copy-agent/skills/rulebook/references/ai-tells.md) |
| Headlines and the first fold of landing pages | [`headlines.md`](plugins/growthify-copy-agent/skills/rulebook/references/headlines.md) |
| Compliance for every client | [`compliance-general.md`](plugins/growthify-copy-agent/skills/rulebook/references/compliance-general.md) |
| Medical / health compliance | [`compliance-medical.md`](plugins/growthify-copy-agent/skills/rulebook/references/compliance-medical.md) |
| Hindi / Hinglish style | [`hinglish-style.md`](plugins/growthify-copy-agent/skills/rulebook/references/hinglish-style.md) |
| Doc formatting and delivery | [`formatting-and-delivery.md`](plugins/growthify-copy-agent/skills/rulebook/references/formatting-and-delivery.md) |
| Finance / SEBI / Meta compliance | [`compliance-finance.md`](plugins/growthify-copy-agent/skills/rulebook/references/compliance-finance.md) |
| Approved example copy (the biggest quality lever) | [`examples/`](plugins/growthify-copy-agent/skills/rulebook/references/examples/) |
| The client profile template | [`client-profile-template.md`](plugins/growthify-copy-agent/skills/new-client/references/client-profile-template.md) |
| How a specific asset is written | `plugins/growthify-copy-agent/skills/<asset>/SKILL.md` |

After editing, bump `version` in [`plugin.json`](plugins/growthify-copy-agent/.claude-plugin/plugin.json) (e.g. 0.1.0 → 0.1.1). The team then updates the plugin in Claude.

---

## Repo structure

```
.claude-plugin/marketplace.json        ← lets Claude install from this repo
plugins/growthify-copy-agent/
  skills/
    rulebook/                    ← rulebook, compliance, AI-tells, examples, scripts (linter, Docs formatter)
    new-client/  research/  funnel-pack/
    landing-page/  static-ads/  video-scripts/  ad-text/
    email-sequence/  whatsapp-sequence/  weekly-ads/
    copy-check/  feedback/
  agents/copy-checker.md               ← independent reviewer for big batches
```

**Version:** 0.5.0 · Ready for pilot. Delivery to Google Docs (new tab + formatting, or new formatted doc) verified with live tests.
