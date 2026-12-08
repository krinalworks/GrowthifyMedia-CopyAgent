---
name: email-sequence
description: >
  Writes Growthify Media's webinar/masterclass email ecosystem (confirmation, reminders and nurture)
  and other email sequences. This skill should be used when the user asks for "emails", "email
  sequence", "email ecosystem", "reminder emails", "nurture emails", "follow-up emails",
  "post-webinar emails" or "remarketing emails" for a Growthify client.
metadata:
  version: "0.3.0"
---

# Email Ecosystem

Follow the `house-doctrine` 8-step workflow. Load the Agent Profile and the Research Draft. Read `../house-doctrine/references/examples/emails-raajshekar.md`.

## Standard webinar ecosystem: 20 emails
Header block: Coach · Offer · Language · Structure · Placeholders.
Placeholders: `{{FIRST_NAME}} {{WEBINAR_DATE}} {{WEBINAR_TIME}} {{TIMEZONE}} {{ZOOM_LINK}} {{WHATSAPP_COMMUNITY_LINK}} {{SUPPORT_EMAIL}}`

**Section 1: Confirmation**
1. Registration confirmation: details, what each day covers, one clear request (join WhatsApp)
2. WhatsApp community follow-up

**Section 2: Reminders**
3. 4 days to go · 4. 3 days to go · 5. 1 day to go · 6. goodnight (night before) · 7. today is the day · 8. 1 hour before · 9. 15 minutes before · 10. 15 minutes after start (recover latecomers, no shaming)

**Section 3: Nurture (10, evergreen)**
Each has an internal angle drawn from a *different* Research Draft item (pain, myth, alternative, objection, story, key idea). Use a Soap-Opera/Perfect-Webinar logic across the 10: set the stage → the problem → founder epiphany → break the method belief → break the self belief → break the outside-obstacle belief → hidden benefit → objection → what to bring to the session. At least 3 nurture emails end with a one-tap reply question (a number or a letter) to collect voice-of-customer data.

On request, add **post-webinar / remarketing**: replay (only if a replay exists), offer recap, objection emails, honest deadline (only if real), last call.

## Per-email format
```
## Email <n>: <Name>
Internal Angle: <for nurture>
Subject A: … Subject B: … Subject C: …
Body:
Hi {{FIRST_NAME}},
…
<Coach name>
```

## Writing rules
- One idea per email. 60 to 200 words for reminders, 120 to 300 for nurture.
- Subject lines: plain, curious, lowercase-friendly; no clickbait, no fake "Re:".
- Each attendance push gives a **different true reason**. Never write "don't miss this" twice.
- No invented replay, Q&A, bonuses or scarcity. Unknowns become `[INFORMATION REQUIRED]` in the team notes, not in the email.
- Written to one person, signed by the coach.
- Finance: the risk warning in the footer per mode; only "study" verbs.

Run `copy-check`, fix the issues, deliver.
