# Formatting and Delivery

The reviewer's second most common rejection is bad formatting. Every asset must be easy to scan in Google Docs.

## 1. Layout rules (all assets)
- **H1:** the asset title, once. e.g. `STATIC AD CONCEPTS | <Client> | <Offer>`
- **Header block** under the H1: 3 to 5 bold-label lines (Offer, Audience, Language, Date, Status). No paragraphs.
- **H2:** each item or section (`AD 01: <short name>`, `SECTION 1 | HERO`, `Email 3: 4 Days To Go`).
- **Bold labels** only for defined fields (Headline:, Supporting Copy:, Subject A:). Never bold whole sentences.
- **Short paragraphs:** 1 to 3 lines. Blank line between paragraphs.
- **Bullets** only for real lists (3 to 7 items).
- **Tables** only for the headline bank and plan tables.
- **No Markdown symbols in the final doc** (`#`, `**`, `|---|`). Use real Docs formatting (see section 3).
- **No dash punctuation anywhere** (see `ai-tells.md`). Metadata separator: ` | `.
- Order inside every asset: header block → content items → NOTES FOR THE TEAM (H2, max 10 bullets).

## 2. Write the draft in simple Markdown first
Draft using only `#`, `##`, `###`, `- ` bullets, `**bold**` and `---` dividers. The delivery methods below convert this into real Docs formatting.

## 3. Delivery: one Google Doc per client, one tab per asset

**The rule:** every client has exactly ONE Copy Assets doc. Every asset (research, LP, static ads, video scripts, ad text, emails, WhatsApp, weekly batches) goes into that doc as a NEW TAB. **Never create a separate Google Doc for an asset.** The only other doc the agent creates is the internal Agent Profile.

### Step 1: Find the client's Copy Assets doc
Open the Agent Profile, section 0, line `Copy Assets doc (agent writes here)`. Use that document ID. If the profile has no such line, follow Step 4 below once, then save it in the profile.

### Step 2: Add a tab and write into it
1. Create the tab: `update_doc` with
   `[{"addDocumentTab": {"tabProperties": {"title": "<Asset> | <YYYY-MM-DD>"}}}]`
   The reply contains the new `tabId`. You do not need to read the whole doc first.
2. Convert the Markdown draft to formatted requests:
   - **With code execution:** save the draft to a file and run
     `python3 <rulebook>/scripts/md_to_docs_requests.py draft.md --tab-id <tabId>`
     (for assets over ~400 lines add `--chunk 150` and send each part file in order).
   - **Without code execution:** send one `insertText` (location index 1, tabId) with the plain text. Then style only the headings with `updateParagraphStyle` (HEADING_1 for the title, HEADING_2 for each item), computing each heading's UTF-16 start and end from the text you inserted. Skip bold if unsure. A plainer tab is always better than a separate doc.
3. Send the requests with `update_doc` (documentId = the Copy Assets doc).
4. If a write fails, fix the request and retry once (most failures are a wrong index or a missing tabId). Do not fall back to a new doc.

### Step 3: If the tab cannot be created at all
If `addDocumentTab` is refused with a permission error on the doc in the profile, the connector cannot edit that doc (this can happen with docs the team made by hand). Then do Step 4 ONCE for this client, put this asset there, and update the profile so every later asset goes there too.

### Step 4: Create the client's Copy Assets doc (once per client, ever)
1. Create it with the Drive `create_file` tool: `title` = `<Client> | Copy Assets`, `contentMimeType` = `text/html`, `textContent` = `<h1><Client> | Copy Assets</h1><p>One tab per asset. Newest tabs are listed in the Asset Log of the Agent Profile.</p>`, `parentId` = the client's folder if known.
2. Save its link in the profile, section 0: `Copy Assets doc (agent writes here): <link>`.
3. Tell the user once: "I've created <Client> | Copy Assets. Every asset for this client will be added to it as a new tab. Share it with the client as commenter when an asset is approved."
Because the agent created this doc, adding tabs to it always works.

### Tab names
`Research Draft`, `Research | Internal Notes`, `LP Copy V<n>`, `Static Ads | <date>`, `Video Scripts | <date>`, `Meta Ad Text | <date>`, `Google Ads | <date>`, `Emails`, `WhatsApp Community`, `WhatsApp 1-1`, `Weekly Ads | <YYYY>-W<week>`. If a tab with that title exists, add ` V2`, ` V3`.

### Agent Profile doc (internal, separate)
Create it with the Drive `create_file` tool (HTML → Google Doc). Update it later with `update_doc` (`insertText` at the end of the relevant section, or `replaceAllText` for a status change). Never put the profile inside the Copy Assets doc: clients can see that doc.

## 4. After delivery
1. Add one line to the profile's Asset Log: date | asset | tab name | Draft.
2. Tell the user: the Copy Assets doc link and the new tab's name, a 2 to 3 line summary, any `[INFORMATION REQUIRED]` items, and that it is ready for **internal review**.
3. The doc opens in pages mode by default. If the team wants pageless: File → Page setup → Pageless.
