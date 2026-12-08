---
name: ad-text
description: >
  Writes Meta ad text (primary text, headline, description) and Google Ads copy (responsive search ad
  headlines and descriptions, sitelinks, callouts) for Growthify Media clients. This skill should be used
  when the user asks for "primary text", "ad captions", "Meta ad text", "Facebook ad copy", "ad copy to go
  with the creatives", "Google Ads copy", "search ads", "RSA headlines" or "Google ad headlines".
metadata:
  version: "0.3.0"
---

# Meta Ad Text and Google Ads Copy

Follow the `house-doctrine` 8-step workflow. Load the Agent Profile, the Research Draft and the latest static ads / video scripts (the text should pair with them).

## A. Meta ad text (default: 10 sets)
Each set pairs with a creative (static ad or video script number) or stands alone.
```
## SET 01 | pairs with: AD 04
Persona: B | Awareness: Solution-aware | Angle: Myth-bust
Primary Text:
<line 1: the hook; it must work alone, because only ~125 characters show before "See more">
<line 2 to 4: one idea, short lines>
<offer line: format | duration | price | date if fixed>
<CTA line>
Headline: <max 40 characters>
Description: <max 30 characters, optional>
CTA Button: Sign Up | Learn More | Book Now | Register
```
- 40 to 90 words of primary text. Line breaks between ideas. No hashtags. Emojis only if the client style uses them (never in finance).
- The first line never repeats the image headline word for word. It adds to it.
- Mix lengths: 3 short (under 40 words), 5 medium, 2 longer story-led (founder story or a relatable moment).
- Finance: the safe structure from compliance-finance.md §26 (general observation → educational promise → credibility → CTA → risk line) and the §3.1 lessons. Medical: compliance-medical.md.

## B. Google Ads (on request)
Search intent is higher, so lead with what they searched for. Use the Research Draft "What people search" list for keywords and phrasing.

**Responsive Search Ad, per ad group:**
- 15 headlines, **max 30 characters each** (count them). Mix: keyword-led (5), benefit or process (4), offer (price, live, duration) (3), credibility (2, from the claims table only), CTA (1).
- 4 descriptions, **max 90 characters each**.
- 2 paths, max 15 characters each (e.g. `/masterclass`, `/live-session`).
- Pin suggestions only if needed (e.g. the brand or offer headline in position 1).

**Assets:** 4 sitelinks (text max 25 characters, 2 description lines max 35 characters each), 4 to 6 callouts (max 25 characters), 1 structured snippet (e.g. Types: Live sessions, Q&A, Workbook; only if true).

**Keyword notes:** 10 to 20 suggested keywords grouped by intent, plus 10 negative keywords (e.g. "free download", "jobs", "pdf", "salary" unless relevant). Mark these as suggestions for the media buyer.

Google policies: no superlatives without proof, no excessive capitals or punctuation, no phone numbers in ad text, no unverifiable claims. Finance and health are restricted categories in Google too, so the same compliance modules apply.

## Output
H1 `META AD TEXT | <Client> | <date>` (or `GOOGLE ADS | …`), the header block, then sets or ad groups as H2, then NOTES FOR THE TEAM: which sets to launch first, which creatives they pair with, and a character-count confirmation for Google.

Run `copy-check` (character limits are part of the format check), then deliver.
