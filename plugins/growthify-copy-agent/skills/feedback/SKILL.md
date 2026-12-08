---
name: feedback
description: >
  Records feedback, edits, rejections and ad winners for a Growthify Media client so future drafts
  improve. This skill should be used when the user says "feedback", "client said…", "the team changed…",
  "learn from this edit", "mark winners", "this ad won", "this didn't work", "approved", or pastes
  before/after versions of copy.
metadata:
  version: "0.1.0"
---

# Feedback → Lessons & Winners

Load the client's Agent Profile.

## Inputs (any of these)
- The user's description of feedback ("client hates the word 'trader'", "too long").
- Before/after text: the agent draft vs. the final approved version.
- A link to the asset tab. If comments are included, read the doc with comments to pick up client remarks.
- Ad results: which ads/hooks won or lost, ideally with a metric (CPL, cost per attendee, CTR).

## Process
1. **Find the pattern, not the instance.** Compare the draft with the final. Name what changed in general terms: shorter hooks, less jargon, a word banned, a different CTA, a tone shift, a claim removed.
2. **Write lessons as rules**, each one line, specific and testable:
   - Good: "Never call her audience 'patients' in ads; use 'people who message you after hours'."
   - Bad: "Make copy better."
3. **Decide the scope.**
   - Client-specific → the profile's §8 Lessons (newest first).
   - Agency-wide (the same lesson for 2+ clients, or the user says "always") → tell the user it should be added to the house doctrine, and show the exact line to add.
4. **Winners/losers** → the profile's §9 Winners, with tags (persona · awareness · angle · format) and the metric. Mark losers too ("LOSER:") so angles that don't work aren't repeated.
5. **Update the status** in the §10 Asset Log (Approved / Live).
6. **Confirm** to the user, in a few lines, what was learned and where it was saved.

## Rules
- Never delete old lessons. If a new lesson contradicts an old one, mark the old one "(superseded <date>)".
- Keep the client's exact words when they give feedback on language.
- Don't record numbers you weren't given.
