---
name: landing-page
description: >
  Writes Growthify Media landing page copy for webinar, masterclass, workshop, VSL or lead-gen funnels,
  including the headline test bank. This skill should be used when the user asks for "landing page copy",
  "LP copy", "registration page", "sales page", "monthly LP", "new LP version", "rewrite the LP",
  or "headline options" for a Growthify client.
metadata:
  version: "0.4.1"
---

# Landing Page Copy

Follow the `rulebook` 8-step workflow. Load the client's Agent Profile and the latest Research Draft. Read `../rulebook/references/examples/lp-raajshekar-v2.md` and `lp-jyoti.md` for structure and voice.

## Inputs to confirm (ask once, only if missing)
Funnel type · offer (name, price, format, days, duration, time, platform) · version purpose (new funnel / monthly refresh / angle test) · which angle or persona to lead with (default: the strongest from the Research Draft).

For a **monthly LP**, read the Asset Log and Lessons first. The new version must test a clearly different big idea or angle from the previous LP, not a reworded copy of it. State the hypothesis in the team notes.

## Choose the format first (there is no fixed house order)
Pick the format that fits the funnel and the audience's awareness level, and name it in the team notes with a one-line reason:
| Format | Best for |
|---|---|
| **Brunson webinar registration page** (short: headline, 3 "secrets" bullets, host, CTA) | Warm/retargeted traffic, low-price or free webinars, mobile-heavy cold traffic that should register fast |
| **Long-form webinar LP** (the order below: Hook → problem → mechanism → offer → proof → FAQ) | Cold, problem- or solution-aware traffic, paid ₹49–₹999 masterclasses, sceptical niches (finance, medical) |
| **Hormozi value-equation page** (dream outcome → likelihood → time → effort → stack) | Offers where the main doubt is "will it work for me / how hard is it" |
| **VSL page** (headline + video + bullets + CTA) | VSL funnels |
| **Call-booking page** (who it's for, what happens on the call, qualification) | Appointment funnels |
| **Challenge page** (day-by-day outcomes, community, live element) | 3 to 5 day challenges |

## Long-form section order (webinar / masterclass)
1. **Hero**: preheading (format · days · duration) · H1 · subheading · supporting line · trust strip · CTA · under-CTA line
2. **The question / the moment**: open with a specific, recognisable moment or question
3. **The real problem**: reframe the problem (the belief to break)
4. **The mechanism**: the named method, ideally two halves or a few clear steps
5. **What you'll learn**: 3 to 5 cards, each one plain idea
6. **Day-by-day / session breakdown**
7. **Bonus**: only if confirmed
8. **What's included** (offer stack, Hormozi: raise dream outcome and likelihood, cut time and effort)
9. **Who it's for / not for**
10. **Proof**: `[CLIENT INPUT]` slots plus a compliance note; learning-outcome testimonials only for finance/medical
11. **Meet your host**: Epiphany-Bridge story from the profile (section 5), plus a credential row (claims table only)
12. **About the price**: say plainly why it's low, and that there's an offer at the end (if true)
13. **FAQ**: 8 to 13 real objections (Research Draft list 8 + the profile's hesitations), with honest answers; unknown policies become `[INFORMATION REQUIRED]`
14. **Final CTA**
15. **Disclaimer**: niche disclaimer plus the Meta non-affiliation line
16. **Headline test bank**: 5 headlines, each with its angle and a one-line prediction, plus a recommended first A/B test

For a **VSL page**, use: hook headline → VSL embed note → 3 bullets → CTA → who it's for → proof → host → FAQ → CTA. For a **call-booking page**, add a qualification section and a "what happens on the call" section.

## Writing rules
- Max 90 words per section body. The whole LP should feel short. If a section doesn't move the reader to register, cut it.
- Disclaimers per compliance-general.md §5 (all clients) plus the niche module.
- The H1 names the reader's situation or the result in plain words. No hype, no puns that need decoding.
- Every section opens with its point. Cut warm-up sentences.
- Mark design notes `[DESIGN]`, gold/red highlight words explicitly, client inputs `[CLIENT INPUT]`, compliance notes `[COMPLIANCE]`.
- Mobile first: short paragraphs (1 to 3 lines).
- Finance clients: no personal-loss "you" statements (compliance-finance.md §8, §20), only "study" verbs, plus the risk warning and the registration line per mode.
- The LP must not promise more than the ads do, and vice versa (compliance-finance.md §9 applies to every niche).

## Output format
```
# LANDING PAGE COPY | VERSION <n>
## <Offer> | <Price>
### Growthify Media | <date> | Draft
-----
# SECTION 1 | HERO
Preheading …
H1 …
…
```
Then run `copy-check`, fix the issues, and deliver per the delivery protocol with NOTES FOR THE TEAM (hypothesis, missing info, compliance).
