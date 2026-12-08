---
name: whatsapp-sequence
description: >
  Writes Growthify Media WhatsApp copy: the community/group sequence (text, polls, image and video posts)
  and 1-1 WhatsApp Business API (WABA) template messages for confirmation and reminders. This skill
  should be used when the user asks for "WhatsApp sequence", "WhatsApp messages", "community
  messages", "group messages", "WABA templates", "WhatsApp reminders" or "follow-up on WhatsApp".
metadata:
  version: "0.3.0"
---

# WhatsApp Sequences

Follow the `house-doctrine` 8-step workflow. Load the Agent Profile and the Research Draft. Read `../house-doctrine/references/examples/whatsapp.md`.

## A. Community sequence (~17 messages, from joining to live)
Per message:
```
MESSAGE 01: <Name>
Suggested Send Window: <e.g. immediately on joining, D-6>
Format: Text | Poll | Image | Video
Objective: <one line>
COPY TO WHATSAPP            (text)
POLL + FOLLOW-UP COPY       (poll: question, 3 to 5 options, then a "why I'm asking" follow-up)
TEXT ABOVE IMAGE / IMAGE COPY / TEXT BELOW IMAGE
TEXT ABOVE VIDEO / EXACT VIDEO SCRIPT / TEXT BELOW VIDEO
```
Default arc: welcome → experience poll → pre-session idea → pain poll → founder story → myth-bust image → short coach video → key idea → what to keep ready → day-before → webinar-day block (morning · 1 hr · 15 min · we're live · latecomer recovery).
- Polls collect real data. Say in the team notes how to reuse poll results as voice-of-customer for the next ad round.
- Short lines, conversational, signed by the coach. Emojis rare (2 to 3 per sequence).
- Each attendance push uses a different true reason.

**Team notes (required):** missing info (Q&A, recording), a shortened schedule for late joiners (3 to 4 days out / 1 to 2 days out / webinar day), how to reuse the poll data, an emoji count, a "nothing invented" statement.

## B. 1-1 WABA templates (confirmation + reminders)
```
Message <n>: <Name>
Template name: snake_case_name
Category: Utility
Language: en / en_IN (or hi)
Image (header): <description> | On-image copy: <short>
Body: Hi {{1}}, … {{2}} … {{3}}
Footer: <short>
Button: URL → <label> → {{LINK}}
```
- Keep the wording **transactional** so Meta approves it as Utility: confirm, remind, give the link. No promotional language, offers or pain hooks in Utility templates.
- Default set: confirmation · group join · 4 days · 3 days · 1 day · night before · today · 1 hr · 15 min.

## C. Post-webinar / follow-up (on request)
For attendees and no-shows after the live session. Default: 6 to 8 messages over 3 to 5 days.
- Attendees: thank you + one key takeaway → offer recap (only confirmed details) → top objection answered → a short student or founder story (claims table only) → honest deadline (only if real) → last call.
- No-shows: "we missed you" (no shaming) → replay **only if a replay exists**, otherwise the next batch date → one key idea from the session → offer recap.
- Every message stands alone and gives a new reason. Promotional messages go to the community or a marketing template, never a Utility template.

Finance: risk-warning line where space allows, or "Market risk applies. Details on website." (per mode).

Run `copy-check`, fix the issues, deliver.
