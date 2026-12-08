---
name: copy-check
description: >
  Growthify Media's quality and compliance checker for any copy draft: truth, compliance (Meta, finance,
  medical), simplicity, AI tells, formatting, creative diversity and consistency, with Green/Yellow/Red
  grading and rewritten fixes. This skill should be used after drafting any Growthify asset, or when the
  user says "check this copy", "review this", "is this compliant", "QC", "grade this", "will Meta reject
  this", "does this sound AI" or "proofread".
metadata:
  version: "0.5.0"
---

# Copy Check

Load `rulebook` (rules.md, ai-tells.md, compliance-general.md, plus compliance-finance.md or compliance-medical.md for those niches) and the client's Agent Profile. Check against the written rules, not taste. Be strict: the team would rather fix a flagged line than have an ad account restricted or a draft rejected.

## Step 0: Automated pass (if code execution is available)
Save the draft to a file and run:
`python3 <rulebook>/scripts/lint_copy.py draft.md [--finance | --medical]`
Treat its output as leads, not verdicts. Confirm each finding in context (e.g. "best" in team notes is fine). Then do the manual checks below. The linter misses meaning, so never skip them.

## The 8 checks

**1. Truth (RED if broken)**
- Every credential, number, result, testimonial, bonus, date, time and price matches the profile. Nothing inflated.
- No invented scarcity, deadlines, replays, live Q&A or guarantees.
- Gaps marked `[INFORMATION REQUIRED]`, not guessed.
- No other client's facts.

**2. Compliance (RED if broken)**
- General (every client): no personal attributes ("you" + problem or condition), no income or opportunity claims, no guarantees, no before/after, no fake urgency, the ad matches the LP. See compliance-general.md §8.
- Finance: compliance-finance.md self-check (§36), banned lists (§18 to §20, §42), emojis (§27), disclosures per mode, the exact risk warning. Plus the rules.md §3.1 Meta lessons. **Automatic RED:** any second-person line about the reader's own losses, mistakes, stress or money ("you lost", "your exits", "booked two points" addressed to the reader), and any implied outcome or certainty ("know where price will stop", "clarity on exits makes every decision simpler"). Rewrite in general, study-based terms.
- Medical/health: compliance-medical.md self-check §6.

**3. Over-information (the reviewer's #1 complaint, YELLOW)**
- More than one main idea in an ad or email.
- Over the length budget (rules.md §1).
- More than 3 supporting points for a claim; framework explained instead of used; warm-up sentences; repeated points.
- Team notes over 10 bullets.

**4. Simplicity (YELLOW)**
- Sentences over 25 words (ads) or 30 (elsewhere); rare, abstract or jargon words; any line that needs a second read.
- Reading level estimate; target Grade 5 to 7.
- "Say it to a friend" test on every headline and hook.

**5. AI tells (the reviewer's #3 complaint, YELLOW; RED if 3 or more in one asset)**
- Any em dash, en dash, spaced hyphen or double hyphen used as punctuation.
- Any word or phrase on the ai-tells.md list.
- Rhythm tells: triplets, repeated "not X, it's Y" (max 1), stacked rhetorical questions, same-length paragraphs, generic lines that fit any niche.

**6. Formatting (the reviewer's #2 complaint, YELLOW)**
- Follows formatting-and-delivery.md §1: one H1, a header block, H2 per item, bold only on field labels, paragraphs of 1 to 3 lines, no leftover Markdown in the final doc, team notes at the end.
- Matches the asset's format (fields, counts, CTA line, placeholders, subject A/B/C, send windows, template fields).
- **Landing page first fold:** score the H1 with the headlines.md scorecard. RED if it scores below 7 of 8, is a vague rhetorical question, or the subheading repeats it. Show the score.
- **Landing page testimonials:** RED if the page has no testimonials section with at least 2 video and 1 text placeholder (or real, permitted testimonials).
- **Landing page:** RED if the total word count is over the format's budget (free webinar: 450 words), or if a free webinar page contains a story section or any paragraph longer than 2 lines.
- **Static ads:** every CTA follows its own headline. RED if the same CTA wording appears on more than 2 ads, or generic CTAs (Register Now, Reserve Your Seat, Join Now, Book Now) appear more than 3 times in a batch.
- **Video scripts:** every cold script has a coach introduction and a credibility line, and the credibility form varies across the batch (video-scripts skill).

**7. Diversity (ad batches, YELLOW)**
- At least 3 personas, 3 awareness levels and 8 angles per 30; no angle more than 4 times.
- No two hooks share the same idea. For weekly batches, also compare with the last 4 weeks in the Asset Log.

**8. Consistency (RED if facts differ)**
- Offer name, price, dates, duration, host name, mechanism name and CTA are identical across the asset (and across the whole pack in a funnel pack).

## Output (keep it short)
Report **only items with problems**. Don't list passes.
```
COPY CHECK | <asset> | <client> | <date>
Grade: GREEN | YELLOW | RED
RED: <n> | YELLOW: <n> | Reading level ≈ <grade> | Diversity: <p>/<a>/<angles>

| Item | Problem | Rule | Fix (rewritten line) |
```
- Always give the rewritten line.
- For finance assets, append the Compliance Self-Check block (compliance-finance.md §45).
- When called from a writing skill: apply the fixes, re-check the changed items, and repeat until there's no RED. Never deliver RED. The internal reviewer doesn't need the check table unless they ask; mention the grade in the team notes.
