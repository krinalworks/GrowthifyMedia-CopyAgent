---
name: research
description: >
  Runs Growthify Media's market and audience research for a client and writes the client-facing
  "Research Draft". This skill should be used when the user says "research <client>", "do the research",
  "research draft", "audience research", "find pains and desires", "competitor ads", "what are people
  searching", or before a funnel pack when no Research Draft exists.
metadata:
  version: "0.4.0"
---

# Research → Research Draft

Load `rulebook` and the client's Agent Profile first. The onboarding form is the starting point, not the truth. Research checks it and fills its gaps.

## Step 1: Gather (aim for real language, not summaries)
Work through these sources. Record findings in a scratch file as you go: exact phrases, plus where they came from.

1. **Reddit**: web search `site:reddit.com <niche problem phrases>` in English and Hindi/Hinglish terms (e.g. r/IndianStockMarket, r/developersIndia, r/IndianMedicalStudents, r/india). Read the top threads. Capture exact complaints, failed attempts, slang and objections.
2. **Quora**: `site:quora.com <problem as a question>`. Capture the questions people ask, worded as they word them.
3. **Google**: what people search. Use autocomplete-style queries ("how to … ", "why … ", "<niche> course worth it", "<niche> vs …"), "People also ask" and related searches. If a browser tool is available, open google.com and read autocomplete and People-also-ask directly.
4. **Search demand check** (the team's manual method, done systematically): run 15 to 25 seed searches covering problem words, solution words, "how to / why / best / course / vs" and Hindi/Hinglish variants. Note what Google *suggests* (people search this) and what it *doesn't* (little demand, or people use other words). Search Console is not used; clients don't give access.
5. **Meta Ad Library**: if a browser tool is available, open facebook.com/ads/library (country: India, all ads) and search each competitor from the profile plus 2 to 3 niche keywords. For each relevant advertiser note: hooks, angles, offer and price, format, and how long each ad has been running. **Ads running 30+ days are likely winners.** If no browser is available, ask the user once to paste 5 to 10 competitor ad screenshots or Ad Library links, and continue with the rest of the research meanwhile. If nothing comes, say so in the internal notes. Never invent competitor ads.
6. **YouTube**: search niche videos and read top comments for language and objections.
7. **Onboarding form answers**: ideal client, problems, wants and fears, already tried, phrases they repeat, hesitations, misconceptions, key ideas (profile sections 3 and 5).

Stop gathering when new sources stop adding new pains, desires or phrases.

## Step 2: Write the Research Draft
Follow this exact structure (from Growthify's research template). Every list has a **maximum of 10 items, most important first**. Each item is one bold label plus one plain sentence, specific to THIS audience ("fears the clinic earns nothing the week they fall sick", not "fear of failure").

```
RESEARCH DRAFT: <Client> | <Offer>
[TARGET AUDIENCE]: …
[MY SERVICE]: … (what the client does, for whom, named method)

PART 1: THE LISTS
1. Pains (what hurts right now)
2. Fears (what they're afraid of)
3. Frustrations (what they're angry about)
4. Desires (what they want most)
5. Benefits (what this offer gives them, in their words, not features)
6. What people search the most (real queries/questions, worded exactly as people type them)
7. Alternative solutions they already try (free YouTube, tips channels, other courses, apps, doing nothing…) and why each falls short
8. Objections (why they hesitate to buy)

PART 2: THE AUDIENCE PICTURE
9. Trends in their life/work
10. Who they secretly admire
11. Current state (detailed) → Current state summary (5 points)
12. Desired state (detailed) → Desired state summary (5 points)
13. Seeing / Hearing / Feeling / Thinking / Doing (5 lines each)

PART 3: STRATEGY BRIDGE
14. The common path they take, and why it fails
15. The better way: the client's method in simple steps
16. Personas (2 to 4): who · the moment we catch them in · what they say vs. what they feel · deepest pain (so-what chain) · awareness level · what the ad must do
17. Competitor ad review: angles everyone uses · gaps nobody uses · price points seen
18. Recommended big idea, mechanism name (if the client has none, suggest 2 to 3 options) and the 10 strongest angles (each tagged with persona + awareness level)
```

## Step 3: Internal notes (a separate tab, never client-facing)
Write `Research: Internal Notes` with:
- contradictions between research and the onboarding form
- client claims that couldn't be verified
- compliance risks spotted (e.g. the audience talks in profit language; copy must not mirror it)
- sources consulted (short list of URLs)
- open questions

## Step 4: Check and deliver
- **Keep it lean** (the reviewer rejects over-information): target 4 to 7 pages. Lists of 10 max, one sentence per item. Cut repeated points across lists.
- Format per formatting-and-delivery.md: H1 title, H2 per part, H3 per list, bold label + one plain sentence per item.
- Apply the Simplicity rule. A client should understand it in one read.
- **No links in the client-facing draft.** Exception: a statistic intended for copy carries a one-line source.
- Search queries and quotes must be real (found in Step 1). Never fabricate them. If a list is thin, say "limited data" rather than pad it.
- Finance/medical: the Research Draft is shared with the client, so it must not contain non-compliant suggestions (no "promise returns" angles).
- Deliver to the `Research Draft` tab per the rulebook delivery protocol. Update the profile: link the draft, add personas to section 3, and mark any claims `disputed` if research contradicts them.
- Reply to the user with: the doc link, the 3 biggest insights in one line each, and the top contradictions or open questions.
