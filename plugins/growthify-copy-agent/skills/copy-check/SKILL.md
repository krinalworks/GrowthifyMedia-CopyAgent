---
name: copy-check
description: >
  Growthify Media's quality and compliance checker for any copy draft: truth, compliance (Meta, SEBI,
  medical), simplicity, AI tells, creative diversity and consistency, with Green/Yellow/Red grading and
  fixes. This skill should be used after drafting any Growthify asset, or when the user says "check this
  copy", "review this", "is this compliant", "QC", "grade this", "will Meta reject this" or "proofread".
metadata:
  version: "0.1.0"
---

# Copy Check

Load `house-doctrine`, the client's Agent Profile and (for finance) `../house-doctrine/references/compliance-finance.md`. Check against the written rules, not taste. Be strict: the team would rather fix a flagged line than have an ad account restricted.

## The 7 checks (run all, in order)

**1. Truth**
- Every credential, number, result, testimonial, bonus, date and price matches the profile's claims table / offer section. Nothing inflated.
- No invented scarcity, deadlines, replays, live Q&A or guarantees.
- Unknowns are marked `[INFORMATION REQUIRED]`, not guessed.
- No other client's facts leaked in (compare against the examples folder).

**2. Compliance**
- Meta: no personal attributes ("Are you broke / in debt / losing money / depressed…"); no guaranteed outcomes; no before/after promises; the non-affiliation disclaimer on LPs.
- Finance, **automatic RED**: any second-person line about the reader's own losses, mistakes, stress or money situation ("you lost", "you booked two points", "your exits", "you still lose"). Ads in this style caused live Meta issues. Fix: rewrite it in general third-person form ("Most traders…", "Many traders…").
- Finance: run the self-check questions in compliance-finance.md §36; scan for every phrase in §18, §19, §20 and §42; check the emoji rules (§27); disclosures and risk warning per mode; the exact warning text unaltered.
- Medical: no guaranteed patients, income or growth; the registered-practitioners line where relevant; founder results framed as hers.
- Testimonials: learning outcomes only for finance/medical.

**3. Simplicity**
- Flag sentences over 25 words (ads) / 30 words (LP, email), rare or abstract words, jargon left unexplained, and any line that needs a second read.
- Estimate the reading level; target Grade 5–7.
- "Say it to a friend" test on every headline and hook.

**4. AI tells and clichés**
Flag: unlock, unleash, game-changer, revolution, secret sauce, journey, transform, ninja, leverage, elevate, empower, delve, "in today's…", "it's not just X, it's Y" overuse (more than 1 per asset), triplet filler lists, em-dash chains, generic phrases that fit any niche.

**5. Diversity** (ad batches)
Count personas, awareness levels and angles against the minimums (3 / 3 / 8; no angle more than 4 times). Compare every pair of hooks: flag any two that share the same idea. For weekly batches, also compare against the last 4 weeks of hooks in the Asset Log.

**6. Format**
Matches the asset format in doctrine.md §6 (fields, counts, the CTA line, placeholders, subject A/B/C, send windows, template fields).

**7. Consistency**
Offer name, price, dates, duration, host name, mechanism name and CTA are identical across the asset (and across the pack when checking a funnel pack). Ad promise ≤ LP promise.

## Output
```
COPY CHECK: <asset> · <client> · <date>
Overall grade: GREEN | YELLOW | RED
| # | Item / line | Check | Grade | Problem | Fix (rewritten line) |
Summary: <counts by grade> · reading level ≈ <grade> · diversity: <personas>/<awareness>/<angles>
```
- **RED** = must fix (a truth or compliance breach). **YELLOW** = should fix (simplicity, AI tell, weak hook, borderline compliance). **GREEN** = pass.
- Always give the rewritten line, not just the problem.
- For finance assets, append the Compliance Self-Check block from compliance-finance.md §45.

When called from a writing skill: apply all the fixes, re-check the changed items, and repeat until there's no RED. Never deliver RED.
