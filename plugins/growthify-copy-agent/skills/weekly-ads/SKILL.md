---
name: weekly-ads
description: >
  Produces Growthify Media's recurring weekly ad batch for a retainer client: fresh static ad headlines
  and video ad scripts that build on winners and lessons while adding new concepts for Meta Andromeda.
  This skill should be used when the user says "weekly ads", "this week's ads", "weekly headlines",
  "weekly scripts", "new ad batch", "refresh creatives" or "ads for <client> this week".
metadata:
  version: "0.5.0"
---

# Weekly Ad Batch

Follow the `rulebook` 8-step workflow. Load the Agent Profile (**Winners, Lessons and Asset Log are essential here**) and the Research Draft.

## Default batch (adjust if the user specifies)
- **10 static ad concepts** (static-ads format)
- **5 video ad scripts** (video-scripts format)
- Optional: **5 Meta ad text sets** (`ad-text`) paired with the new creatives, if the user asks

## Step 1: Review what came before
- Read the last 2 to 4 weeks of ads from the Asset Log links. List the hook ideas already used.
- Read Winners. If none are marked, ask the user once: "Which ads/hooks did best last week?" If there's no answer, continue and note it.
- Read Lessons (feedback) and apply every one.

## Step 2: Plan the mix (70 / 30)
- **~70% iterate:** new executions of winning *angles*, with a new hook idea, a new persona or a new format (not rewordings; Andromeda merges look-alikes).
- **~30% explore:** brand-new concepts from unused Research Draft items (an untested pain, a search query, an alternative solution, an objection) or a new awareness level.
- Never repeat a hook idea used in the last 4 weeks.
- Write the plan table first (internal): # | iterate/explore | source (which winner or research item) | persona | awareness | angle | format.

## Step 3: Write, check, deliver
- Write per the static-ads and video-scripts rules.
- Run `copy-check` (diversity checks are mandatory here, including against previous weeks).
- Deliver to a tab named `Weekly Ads | <YYYY>-W<week>` in the client's Copy Assets doc.
- Team notes: what each new ad tests, which 5 to launch first, and a reminder to mark winners in the profile (section 9) before next week.
- Log it in the Asset Log.

## Running for many clients
If the user says "weekly ads for all clients" or names several, process clients one at a time. Finish and deliver each before starting the next, and give a summary table at the end (client · batch link · flags). If usage limits interrupt, report which clients are done and which remain.
