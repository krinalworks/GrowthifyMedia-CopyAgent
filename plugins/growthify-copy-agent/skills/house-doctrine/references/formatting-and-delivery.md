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

## 3. Delivery methods (verified to work with the Google Docs and Drive tools)

### Method A (default): a new tab in the client's master Copy Assets doc
1. Read the master doc once with `read_doc` to get its existing tab titles. The output is large for big docs, so do it once per job.
2. Create the tab: `update_doc` with
   `[{"addDocumentTab": {"tabProperties": {"title": "<Asset> | <YYYY-MM-DD>"}}}]`
   The reply contains the new `tabId`.
3. Convert the Markdown draft to formatted requests:
   - **With code execution:** save the draft to a file and run
     `python3 <house-doctrine>/scripts/md_to_docs_requests.py draft.md --tab-id <tabId>`
     (for assets over ~400 lines add `--chunk 150` and send each part file in order).
   - **Without code execution:** send one `insertText` with the plain text, then `updateParagraphStyle` (HEADING_1/HEADING_2) and `updateTextStyle` (bold) requests. Indexes are UTF-16 positions starting at 1 in an empty tab; count carefully, or skip the bold styling and keep the headings.
4. Send the requests with `update_doc` (documentId = master doc, requests = the JSON array).
5. If any call fails with a permission error, switch to Method B. Do not retry repeatedly.

Tab naming: `Research Draft`, `Research | Internal Notes`, `LP Copy V<n>`, `Static Ads | <date>`, `Video Scripts | <date>`, `Meta Ad Text | <date>`, `Emails`, `WhatsApp Community`, `WhatsApp 1-1`, `Weekly Ads | <YYYY>-W<week>`.

### Method B (fallback): a new formatted Google Doc
Convert the draft into simple HTML (`<h1> <h2> <h3> <p> <b> <ul><li> <hr> <table>`) and create the doc with the Drive `create_file` tool:
- `title`: `<Client> | <Asset> | <YYYY-MM-DD>`
- `contentMimeType`: `text/html`
- `textContent`: the HTML
- `parentId`: the client's folder, if known
Drive converts it to a properly formatted Google Doc. Give the user the link so the team can move the content into the master doc after internal approval.

### Agent Profile doc
Create it with Method B (HTML → Google Doc). Update it later with `update_doc` (`insertText` at the end of the relevant section, or `replaceAllText` for a status change).

## 4. After delivery
1. Add one line to the profile's Asset Log: date | asset | link | Draft.
2. Tell the user: the link, a 2 to 3 line summary, any `[INFORMATION REQUIRED]` items, and that it is ready for **internal review**.
3. The doc opens in pages mode by default. If the team wants pageless: File → Page setup → Pageless.
