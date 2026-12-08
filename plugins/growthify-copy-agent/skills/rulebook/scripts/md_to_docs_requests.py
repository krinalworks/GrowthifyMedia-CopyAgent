#!/usr/bin/env python3
"""Convert simple Markdown into Google Docs batchUpdate requests for one tab,
so copy can be inserted into a client master doc with real formatting
(headings, bold, bullets) instead of raw Markdown symbols.

Supported Markdown:
  # H1   ## H2   ### H3
  - bullet  (or * bullet)
  **bold** inline
  ---  (section divider; rendered as an empty spacer paragraph)
  blank lines are dropped (Docs heading spacing handles whitespace)

Usage:
  python3 md_to_docs_requests.py draft.md --tab-id t.abc123 [--index 1] > requests.json
Then pass the JSON array as `requests` to the Google Docs update_doc tool.
The tab should be empty (new tab), and --index should be 1 for an empty tab.
For very long assets, use --chunk N to split output into several request files.
"""
import re, sys, json, argparse

def utf16_len(s):
    return len(s.encode("utf-16-le")) // 2

def parse(md):
    paras = []  # (style, text, bold_ranges, bullet)
    for raw in md.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        style, bullet = "NORMAL_TEXT", False
        if line.startswith("### "):
            style, line = "HEADING_3", line[4:]
        elif line.startswith("## "):
            style, line = "HEADING_2", line[3:]
        elif line.startswith("# "):
            style, line = "HEADING_1", line[2:]
        elif re.match(r"^\s*[-*] ", line):
            bullet, line = True, re.sub(r"^\s*[-*] ", "", line)
        elif re.match(r"^-{3,}$", line.strip()):
            paras.append(("NORMAL_TEXT", "", [], False))
            continue
        text, bolds, pos = "", [], 0
        for part in re.split(r"(\*\*[^*]+\*\*)", line):
            if part.startswith("**") and part.endswith("**") and len(part) > 4:
                inner = part[2:-2]
                bolds.append((utf16_len(text), utf16_len(text) + utf16_len(inner)))
                text += inner
            else:
                text += part
        paras.append((style, text, bolds, bullet))
    return paras

def build(paras, tab_id, start):
    full = "".join(p[1] + "\n" for p in paras)
    reqs = [{"insertText": {"location": {"index": start, "tabId": tab_id}, "text": full}}]
    idx = start
    bullet_runs = []
    for style, text, bolds, bullet in paras:
        ln = utf16_len(text) + 1
        rng = {"startIndex": idx, "endIndex": idx + ln, "tabId": tab_id}
        reqs.append({"updateParagraphStyle": {"range": rng, "paragraphStyle": {"namedStyleType": style}, "fields": "namedStyleType"}})
        for b0, b1 in bolds:
            reqs.append({"updateTextStyle": {"range": {"startIndex": idx + b0, "endIndex": idx + b1, "tabId": tab_id}, "textStyle": {"bold": True}, "fields": "bold"}})
        if bullet:
            if bullet_runs and bullet_runs[-1][1] == idx:
                bullet_runs[-1][1] = idx + ln
            else:
                bullet_runs.append([idx, idx + ln])
        idx += ln
    for b0, b1 in bullet_runs:
        reqs.append({"createParagraphBullets": {"range": {"startIndex": b0, "endIndex": b1, "tabId": tab_id}, "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE"}})
    return reqs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--tab-id", required=True)
    ap.add_argument("--index", type=int, default=1)
    ap.add_argument("--chunk", type=int, default=0, help="split into files of N paragraphs (inserted in order)")
    a = ap.parse_args()
    paras = parse(open(a.file, encoding="utf-8").read())
    if not a.chunk:
        print(json.dumps(build(paras, a.tab_id, a.index), ensure_ascii=False))
        return
    idx, out = a.index, []
    for i in range(0, len(paras), a.chunk):
        part = paras[i:i + a.chunk]
        out.append(build(part, a.tab_id, idx))
        idx += sum(utf16_len(p[1]) + 1 for p in part)
    for i, reqs in enumerate(out, 1):
        fn = f"{a.file}.part{i}.json"
        json.dump(reqs, open(fn, "w", encoding="utf-8"), ensure_ascii=False)
        print(fn)

if __name__ == "__main__":
    main()
