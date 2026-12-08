---
name: video-scripts
description: >
  Writes spoken video ad scripts, VSL scripts and retargeting video scripts for Growthify Media clients.
  This skill should be used when the user asks for "video scripts", "ad scripts", "reel scripts",
  "UGC scripts", "VSL script", "retargeting scripts", "30 scripts", or "talking head scripts"
  for a Growthify client.
metadata:
  version: "0.5.0"
---

# Video Ad, VSL & Retargeting Scripts

Follow the `rulebook` 8-step workflow. Load the Agent Profile (Lessons, Winners) and the Research Draft. Read `../rulebook/references/examples/video-scripts.md` (persona-led V2 format plus retargeting).

## Types and default counts
| Type | Count (funnel pack) | Length | Purpose |
|---|---|---|---|
| Cold video ads | 30 | 130 to 190 spoken words (~55 to 80 sec) | Registrations |
| Retargeting (registered leads) | 5 | 60 to 90 words | Show-up |
| VSL | 1 on request | 8 to 20 min | Sell directly |

## Plan first: personas and the diversity grid
Start the doc with **PART 1: THE PERSONAS** (2 to 4 personas from the Research Draft: who · the moment · says vs. feels · deepest pain via the so-what chain · awareness level · what the ad must do). Then plan the batch the same way as `static-ads` (at least 3 personas, 3 awareness levels and 8 angles; no repeated hook ideas). Vary the format too: talking head, story, list, direct challenge, myth-bust, founder story, day-in-the-life, Q&A.

## Script format
```
SCRIPT 01: <Title>
Persona: <A> | Awareness: <level> | Hook type: <type> | Pain: <one line> | Credibility: <form> | CTA type: <type>
Exact Spoken Script:
<line>
<line>
…
<fixed CTA line from profile>
```
- Structure: **Hook (first 1 to 2 lines, under 3 seconds) → Problem → Coach intro + credibility → Reframe → Mechanism → Offer (format · duration · price) → CTA.**
- Optional short versions: if the user asks for 30-second cuts, write them as `SCRIPT 01B` under the full script.

## Coach introduction and credibility (required in every cold script)
After the problem, the coach says who they are and why to listen, in 2 to 4 short lines (20 to 40 words). Use only facts from the profile's claims table. **Vary the form across the batch**; no form more than 6 times in 30 scripts, and never the same wording twice:
| Form | Example shape |
|---|---|
| Name + role | "I'm Dr. Jyoti Shinde. I've been treating patients for 18 years." |
| Story moment | "Ten years ago I was the doctor answering WhatsApps at midnight." |
| Proof by numbers | "I've trained over two thousand doctors on this one system." |
| Student result | "Last month one of my students cut her consultation time in half." (only with permission) |
| Been-there | "I made this exact mistake for six years before I found the fix." |
| Authority | "I've spoken about this at <event> and on <channel>." |
| Method origin | "That's why I built the 4-Step Clinic System." |
| Who it's for | "I work only with practising doctors, and this is what I teach them." |
Tag the form in the script header (`Credibility: <form>`). If the claims table is thin, use Story moment, Been-there, Method origin or Who it's for, which need no numbers. Never invent a number, student or event.
- Write for the ear: short lines, one breath each. Numbers in words ("ninety nine rupees"). No stage directions inside the spoken text.
- Spoken by the coach in first person unless the user says UGC/creator.
- End with the client's fixed CTA line exactly (e.g. "Click on the link below and register for the webinar.").
- Hindi/Hinglish clients: write how the coach actually speaks on camera.
- Finance: no personal-loss openings; add the risk warning as an end-frame note: `[END FRAME: <warning per mode>]` (compliance-finance.md §14).

## Retargeting scripts (5)
Spoken to people already registered. Types: decision reinforcement · coach point of view · credibility · what you'll get on Day 1 · show up live (true reason only). Each one includes a one-line coach reintroduction ("It's <name> here") and a credibility line in a different form from the others. End with "see you there/live".

## VSL (on request)
Hook → who this is for → the problem and its real cause → founder epiphany story → the mechanism → proof (claims table only) → what you get (offer stack) → price justification → honest urgency only if true → CTA → FAQ / objections → final CTA. Keep it plain and spoken; use `[B-ROLL]` and `[ON SCREEN]` notes.

Run `copy-check`, fix the issues, deliver with NOTES FOR THE TEAM (launch set of 8 plus why).
