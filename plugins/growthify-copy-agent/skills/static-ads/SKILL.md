---
name: static-ads
description: >
  Writes Meta static image ad concepts (headline, supporting copy, offer line, CTA) for Growthify
  Media clients, built for Meta Andromeda creative diversity. This skill should be used when the user
  asks for "static ads", "image ad copy", "ad concepts", "30 ads", "ad headlines", "creative copy",
  or "Meta ad copy" for a Growthify client.
metadata:
  version: "0.5.0"
---

# Static Image Ad Concepts

Follow the `rulebook` 8-step workflow. Load the Agent Profile (including Lessons and Winners) and the Research Draft. Read `../rulebook/references/examples/static-ads-raajshekar.md` for format and testing notes.

## Default batch: 30 concepts (a full funnel) · weekly batch: see `weekly-ads`

## Build the diversity grid first (Andromeda)
Before writing a single headline, plan the batch as a table: # · persona · awareness level · angle · hook type · visual idea.
- At least 3 personas, at least 3 awareness levels and at least 8 different angles. No angle more than 4 times.
- Angle menu: pain · relatable moment · myth-bust · curiosity · mechanism · objection · identity · authority · price/offer · cost of inaction · before/after · question-led · direct offer · desire · comparison · counter-intuitive · founder story.
- No two concepts share the same hook *idea*, even if worded differently.
- Pull hooks from the Research Draft lists (pains, searches, alternatives, objections) and from client misconceptions and the audience's own phrases (profile sections 3 and 5).

## Per-ad format (copy = only the text inside the image)
```
AD 01: <short name>
Persona: <A/B/C> | Awareness: <level> | Angle: <type>, <specific angle> | CTA type: <type>
Headline: (max ~10 words; the scroll-stopper)
Supporting Copy: (1 to 2 short sentences)
Offer Line: (format | price | live), optional
CTA: (unique to this ad, 2 to 5 words, continues the headline; see CTA rules)
Visual note: (one line for the designer, compliant with the niche visual rules)
```
Batch header (bold-label lines): Brand | Expert | Offer | Audience | Mechanism | Compliance line.

## Writing rules
- Headline principles from `../rulebook/references/headlines.md` (specific, self-interest, open loop, audience words, statement by default) apply to image headlines too.
- Headlines readable in under 2 seconds on a phone: max 10 words, short common words. Supporting copy max 25 words.
- One idea per ad. If an ad needs two ideas, it is two ads.
- Finance: apply rules.md §3.1 (no second-person losses, no implied outcomes, no certainty words, study verbs only). The Raajshekar example contains ads in the banned style; use it for format only.
- Specific beats general ("Six patients today. Four asked for a discount.").
- Pain describes the situation, never the viewer's personal attributes (Meta). For finance, follow compliance-finance.md §8, §20, §22 (safe hook categories) and §42 (dangerous vocabulary).
- Use only claims from the profile's claims table.

## CTA rules (the text on the image)
The CTA is part of the ad's idea, not a fixed footer. Read the headline and supporting copy, then write the CTA as the natural next step of *that* ad.
- **Unique:** no CTA wording used more than twice in a batch. Generic CTAs ("Register Now", "Reserve Your Seat", "Join Now", "Book Now") may appear at most 3 times in a 30-ad batch, and only on direct-offer ads.
- **Synced:** a pain headline gets a solution CTA; a myth-bust gets a "see the real reason" CTA; a curiosity headline gets a CTA that promises the answer; a price/offer ad gets a direct action CTA.
- **Clickable:** 2 to 5 words, starts with a verb or "Yes/Show me", concrete, says what they get. Must fit on a button.
- **Mix the CTA types** across the batch and tag each ad's type: Action · Solution · Curiosity · Benefit · Low-risk (price) · Identity.
- Compliance still applies: no outcome promises in the CTA ("Start Earning Today" is banned for finance; "See The Method Live" is fine).

| Headline (example) | Weak CTA | Synced CTA | Type |
|---|---|---|---|
| Your patients ask the same 5 questions every day | Register Now | Get Your Free Time Back | Solution |
| More indicators. More confusion. | Reserve Your Seat | See The 3 That Matter | Curiosity |
| Why most diets stop working in week 3 | Join Now | Find Out What Changes | Curiosity |
| 2 hours. ₹99. Live on Zoom. | Book Now | Grab Your ₹99 Seat | Low-risk |
| For doctors who want weekends back | Register | Yes, I Want My Weekends | Identity |

The Meta **button** (Sign Up / Learn More / Book Now) is chosen in Ads Manager and is separate. Note the recommended button in the team notes, once for the batch.

## Testing notes (required at the end)
- **Launch set of 8**: the widest spread of hypotheses, with a one-line reason each.
- Expected behaviour: which should bring volume, which should bring quality, which is the show-up play.
- "Judge on cost per attendee, not cost per registration."
- "Nothing invented" statement: list the credentials and claims used and where each came from.
- Standing language and compliance rules for the account.

Run `copy-check` (use the `copy-checker` agent for 30-ad batches), fix the issues, then deliver.
