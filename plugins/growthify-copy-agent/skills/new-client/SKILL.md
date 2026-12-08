---
name: new-client
description: >
  Onboards a new Growthify Media client into the copy agent by turning their onboarding form and
  inputs into a structured Agent Profile. This skill should be used when the user says "new client",
  "onboard client", "set up <client>", "create client profile", "add a client", shares an onboarding
  form or master sheet link, or when any other Growthify skill finds no Agent Profile for the client.
metadata:
  version: "0.4.2"
---

# New Client → Agent Profile

Load the `rulebook` skill first (rules.md, compliance routing in §3, formatting-and-delivery.md).

## Goal
Produce one Google Doc, `<Client Name> | Agent Profile`, following `references/client-profile-template.md` exactly. Every other skill reads it. It is the client's memory.

## Step 1: Read first, then ask only for gaps
Every client gets two documents. Read both before asking anything:
- **Onboarding Form** (`references/onboarding-form.md`, v3, 28 questions): offer, audience, story, proof, industry rules, numbers.
- **Master Sheet** (Google Sheet, 8 tabs): contacts and online links (tab 2), files such as the webinar outline, PPT and testimonials (tab 3), workshop dates (tab 5). Read it with Drive `read_file_content`. Never copy anything from tab 4 (Tools & Logins) into any doc, profile or reply.

Then ask the user once, in a single message, only for what is still missing or blank:
1. The Onboarding Form link, Master Sheet link and Copy Assets master doc link, if not given.
2. Anything from the sales or onboarding call that isn't in either document.
3. Any ★ question left blank, especially Q5 recording / Q&A / bonuses, Q6 refund policy, Q22 industry rules, Q3 language.
Never ask the user a question the form already answers.

If the user doesn't know an answer, record it as `UNKNOWN`. Don't block on it; it becomes `[INFORMATION REQUIRED]` in copy.

## Step 2: Read the onboarding form
Read the whole form (Drive `read_file_content`; if that returns little, use `get_file_metadata` with maximum snippet verbosity). Map every answer into the template using the Q-numbers noted in each field. Older clients may have the 38-question v1 or 33-question v2 form: map those answers by meaning, not by number.

## Step 3: Classify every claim
List every credential, number, result, testimonial and story in the Claims & Proof table:
- Status `client-stated` by default. The form is filled in by the client and is not 100% reliable.
- `verified` only if confirmed by a public source (website, SEBI register, LinkedIn, YouTube) or by the Growthify team.
- `do-not-use` if it breaks compliance (profit figures, P&L, accuracy, superlatives such as "India's No.1").
For finance clients claiming SEBI registration: check the SEBI intermediaries register by web search if possible and note the result.

## Step 4: Set compliance mode and language
Choose exactly one compliance mode (see the template). The form is general for every niche, so decide from Q2 (what they help with) and Q22 (industry rules). Only finance and medical/health clients need special modules; every other niche is `General`. If it's unclear, ask. Never default a finance client to Mode 1.

## Step 5: Flag gaps and contradictions
Fill section 11 (Open questions for the client) with every `UNKNOWN`, vague answer ("not sure", blanks) or contradiction. Common ones: no recording/Q&A status, no refund policy, no testimonial permissions, a story without specifics.

## Step 6: Save and report
1. Create the profile doc (HTML → Google Doc via the Drive `create_file` tool, `contentMimeType: text/html`), in the client's folder if known. H1 title, H2 per section, tables as real tables. Because the agent creates this doc, it can always edit it later.
2. Set up the client's ONE Copy Assets doc (formatting-and-delivery.md section 3). If the team gave a master doc link, save that link (the first asset delivery will confirm the agent can add tabs to it; if not, it switches once to a new `<Client> | Copy Assets` doc). If no master doc was given, create `<Client> | Copy Assets` now (Step 4 there). Save the working doc's link in profile section 0. Every later asset becomes a tab in it.
3. Reply to the user with the profile link, the Copy Assets doc link, the compliance mode and language chosen, the open questions (numbered, ready to forward to the client), and a recommended next step (usually `research`).

## Rules
- Keep the client's own words for story, misconceptions and feelings. Don't polish them; copywriters need the raw language.
- Section 7 (Numbers) is context only. Copy never uses budget, revenue or CPA figures.
- Never invent a persona here. Personas come from `research`.
