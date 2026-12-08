---
name: static-ads
description: >
  Writes Meta static image ad concepts (headline, supporting copy, offer line, CTA) for Growthify
  Media clients, built for Meta Andromeda creative diversity. This skill should be used when the user
  asks for "static ads", "image ad copy", "ad concepts", "30 ads", "ad headlines", "creative copy",
  or "Meta ad copy" for a Growthify client.
metadata:
  version: "0.1.0"
---

# Static Image Ad Concepts

Load `house-doctrine`, the Agent Profile (including Lessons and Winners) and the Research Draft. Read `../house-doctrine/references/examples/static-ads-raajshekar.md` for format and testing notes.

## Default batch: 30 concepts (a full funnel) · weekly batch: see `weekly-ads`

## Build the diversity grid first (Andromeda)
Before writing a single headline, plan the batch as a table: # · persona · awareness level · angle · hook type · visual idea.
- At least 3 personas, at least 3 awareness levels and at least 8 different angles. No angle more than 4 times.
- Angle menu: pain · relatable moment · myth-bust · curiosity · mechanism · objection · identity · authority · price/offer · cost of inaction · before/after · question-led · direct offer · desire · comparison · counter-intuitive · founder story.
- No two concepts share the same hook *idea*, even if worded differently.
- Pull hooks from the Research Draft lists (pains, searches, alternatives, objections) and from client misconceptions (Q11).

## Per-ad format (copy = only the text inside the image)
```
AD 01 — <short name>
Persona: <A/B/C> · Awareness: <level> · Angle: <type>, <specific angle>
Headline: (max ~10 words; the scroll-stopper)
Supporting Copy: (1–2 short sentences)
Offer Line: (format · price · live), optional
CTA: (the client's CTA or "Reserve Your Seat" / "Register Now")
Visual note: (one line for the designer, compliant with the niche visual rules)
```
Batch header: Brand · Expert · Offer · Audience · Mechanism · Compliance line.

## Writing rules
- Headlines readable in under 2 seconds on a phone. Short common words.
- Specific beats general ("Six patients today. Four asked for a discount.").
- Pain describes the situation, never the viewer's personal attributes (Meta). For finance, follow compliance-finance.md §8, §20, §22 (safe hook categories) and §42 (dangerous vocabulary).
- Use only claims from the profile's claims table.

## Testing notes (required at the end)
- **Launch set of 8**: the widest spread of hypotheses, with a one-line reason each.
- Expected behaviour: which should bring volume, which should bring quality, which is the show-up play.
- "Judge on cost per attendee, not cost per registration."
- "Nothing invented" statement: list the credentials and claims used and where each came from.
- Standing language and compliance rules for the account.

Run `copy-check` (use the `copy-checker` agent for 30-ad batches), fix the issues, then deliver.
