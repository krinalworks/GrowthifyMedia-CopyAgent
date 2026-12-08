---
name: new-client
description: >
  Onboards a new Growthify Media client into the copy agent by turning their onboarding form and
  inputs into a structured Agent Profile. This skill should be used when the user says "new client",
  "onboard client", "set up <client>", "create client profile", "add a client", shares an onboarding
  form link, or when any other Growthify skill finds no Agent Profile for the client.
metadata:
  version: "0.3.0"
---

# New Client → Agent Profile

Load the `house-doctrine` skill first (doctrine.md, compliance routing in §3, formatting-and-delivery.md).

## Goal
Produce one Google Doc, `<Client Name> | Agent Profile`, following `references/client-profile-template.md` exactly. Every other skill reads it. It is the client's memory.

## Step 1: Collect all inputs in one go
Ask the user once, in a single message, for whatever is missing from this list:
1. Onboarding form link (Google Doc / docx in Drive).
2. Link to the client's Copy Assets master doc.
3. Funnel type, Level 0 offer details (date pattern, time, platform, days, duration per day, price).
4. Recording/replay? Live Q&A? Refund policy? Bonuses? What's pitched on the final day?
5. Language (English / Hindi / Hinglish).
6. For finance clients: SEBI-registered (with Reg. No.) or not?
7. 3 to 5 competitors or creators the audience follows.
8. Anything from the onboarding call that isn't in the form.

If the user doesn't know an answer, record it as `UNKNOWN`. Don't block on it; it becomes `[INFORMATION REQUIRED]` in copy.

## Step 2: Read the onboarding form
Read the whole form (Drive `read_file_content`; if that returns little, use `get_file_metadata` with maximum snippet verbosity). Map every answer into the template using the Q-numbers noted in each field.

## Step 3: Classify every claim
List every credential, number, result, testimonial and story in the Claims & Proof table:
- Status `client-stated` by default. The form is filled in by the client and is not 100% reliable.
- `verified` only if confirmed by a public source (website, SEBI register, LinkedIn, YouTube) or by the Growthify team.
- `do-not-use` if it breaks compliance (profit figures, P&L, accuracy, superlatives such as "India's No.1").
For finance clients claiming SEBI registration: check the SEBI intermediaries register by web search if possible and note the result.

## Step 4: Set compliance mode and language
Choose exactly one compliance mode (see the template). Only finance and medical/health clients need special modules; every other niche is `General`. If it's unclear, ask. Never default a finance client to Mode 1.

## Step 5: Flag gaps and contradictions
Fill section 11 (Open questions for the client) with every `UNKNOWN`, vague answer ("not sure", blanks) or contradiction. Common ones: no recording/Q&A status, no refund policy, no testimonial permissions, a story without specifics.

## Step 6: Save and report
1. Create the profile doc with **Method B** in formatting-and-delivery.md (HTML → Google Doc via the Drive `create_file` tool, `contentMimeType: text/html`), in the same folder as the master doc if known. H1 title, H2 per section, tables as real tables. Because the agent creates this doc, it can always edit it later.
2. Reply to the user with the profile link, the compliance mode and language chosen, the open questions (numbered, ready to forward to the client), and a recommended next step (usually `research`).

## Rules
- Keep the client's own words for story, misconceptions and feelings. Don't polish them; copywriters need the raw language.
- Section 7 (Numbers) is context only. Copy never uses budget, revenue or CPA figures.
- Never invent a persona here. Personas come from `research`.
