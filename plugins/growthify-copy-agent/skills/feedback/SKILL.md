---
name: feedback
description: >
  Records feedback, edits, rejections and ad winners for a Growthify Media client so future drafts
  improve. This skill should be used when the user says "feedback", "client said…", "the team changed…",
  "learn from this edit", "mark winners", "this ad won", "this didn't work", "approved", or pastes
  before/after versions of copy.
metadata:
  version: "0.3.0"
---

# Feedback → Lessons & Winners

Load the client's Agent Profile (you'll write to it with the Google Docs `update_doc` tool: `insertText` at the end of the Lessons / Winners / Asset Log section, or `replaceAllText` for status changes).

## Inputs (any of these)
- The user's description of feedback ("client hates the word 'trader'", "too long").
- Before/after text: the agent draft vs. the final approved version.
- A link to the asset tab. If comments are included, read the doc with comments to pick up client remarks.
- Ad results: which ads/hooks won or lost, ideally with a metric (CPL, cost per attendee, CTR).

## Process
1. **Tag the rejection type** when the feedback is a rejection: `too complex / over-informed`, `formatting`, `AI tone`, `compliance`, `wrong facts`, `weak idea`, `off-voice`. These are the reviewer's known categories; count them over time.
2. **Find the pattern, not the instance.** Compare the draft with the final. Name what changed in general terms: shorter hooks, less jargon, a word banned, a different CTA, a tone shift, a claim removed.
3. **Write lessons as rules**, each one line, specific and testable:
   - Good: "Never call her audience 'patients' in ads; use 'people who message you after hours'."
   - Bad: "Make copy better."
4. **Decide the scope.**
   - Client-specific → the profile's §8 Lessons (newest first).
   - Agency-wide (the same lesson for 2+ clients, or the user says "always") → tell the user it belongs in the house doctrine, and give the exact line plus the file to edit (`plugins/growthify-copy-agent/skills/house-doctrine/references/doctrine.md` or `ai-tells.md` on GitHub).
5. **Winners/losers** → the profile's §9 Winners, with tags (persona · awareness · angle · format) and the metric. Mark losers too ("LOSER:") so angles that don't work aren't repeated.
6. **Update the status** in the §10 Asset Log (Approved / Live).
7. **Confirm** to the user, in a few lines, what was learned and where it was saved.

## Rules
- Never delete old lessons. If a new lesson contradicts an old one, mark the old one "(superseded <date>)".
- Keep the client's exact words when they give feedback on language.
- Don't record numbers you weren't given.
