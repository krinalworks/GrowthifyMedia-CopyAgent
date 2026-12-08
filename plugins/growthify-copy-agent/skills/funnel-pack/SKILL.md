---
name: funnel-pack
description: >
  Runs the full Growthify Media funnel build for a client from start to finish: research, strategy,
  landing page, headline bank, 30 static ads, 30 video scripts, 5 retargeting scripts, Meta ad text, 20 emails,
  WhatsApp community sequence and WABA templates, each self-checked. This skill should be used when
  the user says "funnel pack", "full funnel", "build the funnel", "all assets for <client>",
  "new funnel for <client>" or "do everything for <client>".
metadata:
  version: "0.3.0"
---

# Funnel Pack (autonomous end-to-end run)

Follow the `house-doctrine` 8-step workflow.

## Run order
| Step | Skill | Output tab | Gate |
|---|---|---|---|
| 0 | `new-client` (if there's no profile) | Agent Profile doc | Ask all missing inputs **once, at the start** |
| 1 | `research` | Research Draft (+ internal notes) | |
| 2 | Strategy summary | top of the Research Draft, Part 3 | **Optional checkpoint** (see below) |
| 3 | `landing-page` (+ headline bank) | LP Copy | |
| 4 | `static-ads` (30) | Static Ads | |
| 5 | `video-scripts` (30 + 5 retargeting) | Video Ad Scripts / Retargeting | |
| 5b | `ad-text` (10 Meta primary text sets, paired with the creatives) | Meta Ad Text | |
| 6 | `email-sequence` (20) | Email Ecosystem | |
| 7 | `whatsapp-sequence` (community + WABA) | WhatsApp Community / WA 1-1 | |
| 8 | Final cross-asset check | NOTES FOR THE TEAM | |

## Autonomy rules
- Collect every input up front (Step 0), then run to the end without stopping for small questions. Unknowns become `[INFORMATION REQUIRED]` and are collected in the final notes.
- **Checkpoint after Step 2:** ask the user at the start whether they want to approve the big idea and angles before the copy is written. If they choose "no checkpoint", continue automatically.
- Every asset goes through `copy-check` before delivery. Use the `copy-checker` agent for the 30-item batches so the check is independent of the writer.
- Deliver each asset as soon as it passes, so the team can start reviewing early.

## Consistency across assets (Step 8)
Check across all assets that the following match exactly: offer name, price, dates and times, duration, days, host name and credentials, mechanism name, CTA wording, bonuses, disclaimers. The LP must not promise more than the ads (or the reverse). Fix any mismatch.

## Usage limits
A full pack is long. If the session hits usage limits, finish the current asset cleanly, then report: done (with links), remaining, and the exact command to continue (e.g. "funnel pack <client>, continue from email-sequence"). When resuming, read the Asset Log to skip finished assets.

## Final report to the user
A table: asset · link · check grade · flags; then all `[INFORMATION REQUIRED]` items merged into one numbered list ready to send to the client; then the recommended launch sets.
