#!/usr/bin/env python3
"""Growthify copy linter: deterministic checks for AI tells, dashes, long sentences
and (with --finance / --medical) risky compliance phrases.

Usage:
  python3 lint_copy.py draft.md [--finance] [--medical] [--max-words 25]
Prints one line per finding: LINE | SEVERITY | RULE | excerpt
Exit code 1 if any RED finding, else 0.
"""
import re, sys, argparse

BANNED_PUNCT = [
    (r"—", "em dash"),
    (r"–", "en dash"),
    (r"(?<=\w) - (?=\w)", "spaced hyphen used as dash"),
    (r"--", "double hyphen"),
]
AI_WORDS = [
    "unlock", "unleash", "elevate", "empower", "embark", "journey", "transform",
    "game-changer", "game changer", "game changing", "revolution", "seamless", "robust",
    "leverage", "harness", "navigate", "landscape", "realm", "tapestry", "testament",
    "delve", "deep dive", "dive in", "dive into", "crucial", "pivotal", "foster", "holistic",
    "synergy", "cutting-edge", "next level", "supercharge", "skyrocket", "secret sauce",
    "ninja", "in today's", "in this day and age", "it's important to note",
    "it's worth noting", "whether you're", "look no further", "imagine a world",
    "picture this", "here's the thing", "the truth is", "let's be honest", "let's dive",
    "here's the kicker", "the best part", "buckle up", "say goodbye to", "say hello to",
    "the power of", "at the end of the day", "plain and simple", "dream life",
]
FINANCE_RED = [
    r"\byou(?:'ve| have)? (?:lost|lose|losing)\b", r"\byour (?:loss|losses|portfolio|capital|exits?)\b",
    r"\byou (?:booked|exited|entered|held|still lose)\b", r"\bearn(?:ing|s)?\b", r"\bincome\b",
    r"\bprofit(?:s|able)?\b", r"\bguarantee(?:d)?\b", r"\bassured\b", r"\brisk[- ]free\b",
    r"\bsure[- ]shot\b", r"\baccura(?:te|cy)\b", r"\bdouble your\b", r"\brecover\b",
    r"\bfinancial freedom\b", r"\bquit your job\b", r"\bmultibagger\b", r"\bjackpot\b",
    r"\bno\.? ?1\b", r"\bbest\b", r"\btop\b", r"\bleading\b", r"\bpassive income\b",
    r"\bwinning trades?\b", r"\binsider\b", r"\bsecret\b",
]
FINANCE_YELLOW = [
    r"^(?:headline: )?(?:booked|exited|sold|bought|entered|held|lost)\b",
    r"\bknow (?:where|how far|when|the likely)\b", r"\bpredict", r"\bexact(?:ly)?\b",
    r"\bprecise(?:ly)?\b", r"\bconfiden(?:ce|t)\b", r"\bresults?\b", r"\bclarity\b",
    r"\bwill (?:make|help you (?:earn|win|grow))\b", r"\bafter (?:the|this) masterclass,? you\b",
]
MEDICAL_RED = [
    r"\bcure[sd]?\b", r"\breverse\b", r"\bpermanent(?:ly)?\b", r"\bno side effects\b",
    r"\bguarantee(?:d)?\b", r"\bbest doctor\b", r"\bno\.? ?1\b", r"\bare you (?:diabetic|obese|depressed|suffering)\b",
    r"\byour (?:pcos|diabetes|thyroid|depression|anxiety|weight)\b", r"\blose \d+ ?kg\b",
    r"\b\d+ (?:new )?patients (?:a|per|every) (?:month|week)\b",
]

def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--finance", action="store_true")
    ap.add_argument("--medical", action="store_true")
    ap.add_argument("--max-words", type=int, default=25)
    a = ap.parse_args()
    lines = open(a.file, encoding="utf-8").read().splitlines()
    findings = []
    reframes = 0
    excl = 0
    in_notes = False
    for n, line in enumerate(lines, 1):
        low = line.lower()
        if not line.strip() or line.lstrip().startswith(("<!--", "Source:")) or re.fullmatch(r"\s*[-=_*]{3,}\s*", line):
            continue
        if re.match(r"^\s*#*\s*(notes for the team|testing notes|copy compliance self-check)", low):
            in_notes = True  # team notes describe rules; skip compliance scan there
        elif re.match(r"^\s*#{1,2}\s", line):
            in_notes = False
        for pat, name in BANNED_PUNCT:
            if re.search(pat, line):
                findings.append((n, "YELLOW", f"punctuation: {name}", line))
        for w in AI_WORDS:
            if re.search(r"(?<![\w-])" + re.escape(w), low):
                findings.append((n, "YELLOW", f"AI word: '{w}'", line))
        if re.search(r"\bthat(?:'s| is) not\b.*\.\s*(?:that|it)(?:'s| is)\b", low) or re.search(r"\bit'?s not (?:just )?\w+.*,? it'?s\b", low):
            reframes += 1
        excl += line.count("!")
        for s in sentences(line):
            wc = len(s.split())
            if wc > a.max_words:
                findings.append((n, "YELLOW", f"long sentence ({wc} words)", s))
        if a.finance and not in_notes:
            for p in FINANCE_RED:
                if re.search(p, low):
                    findings.append((n, "RED", f"finance banned: /{p}/", line))
            for p in FINANCE_YELLOW:
                if re.search(p, low):
                    findings.append((n, "YELLOW", f"finance implied outcome: /{p}/", line))
        if a.medical and not in_notes:
            for p in MEDICAL_RED:
                if re.search(p, low):
                    findings.append((n, "RED", f"medical banned: /{p}/", line))
    ctas = [re.sub(r"[^a-z0-9 ]", "", l.split(":", 1)[1].strip().lower()) for l in lines if re.match(r"^\s*\**cta\**\s*:", l, re.I)]
    generic = {"register now", "reserve your seat", "join now", "book now", "register", "sign up now", "join the masterclass", "attend the masterclass"}
    from collections import Counter
    for cta, k in Counter(ctas).items():
        if k > 2:
            findings.append((0, "RED", f"CTA repeated {k} times: '{cta}' (max 2; each CTA must follow its own headline)", ""))
    g = sum(1 for c in ctas if c in generic)
    if g > 3:
        findings.append((0, "RED", f"{g} generic CTAs like 'Register Now' (max 3 per batch)", ""))
    if reframes > 1:
        findings.append((0, "YELLOW", f"'not X, it's Y' reframe used {reframes} times (max 1 per asset)", ""))
    if excl > 1:
        findings.append((0, "YELLOW", f"{excl} exclamation marks (max 1)", ""))
    for n, sev, rule, ex in findings:
        print(f"{n} | {sev} | {rule} | {ex.strip()[:140]}")
    reds = sum(1 for f in findings if f[1] == "RED")
    print(f"SUMMARY: {reds} RED, {len(findings) - reds} YELLOW")
    print("Note: the linter is a first pass. Words like 'best' or 'top' can be false positives; judge in context.")
    sys.exit(1 if reds else 0)

if __name__ == "__main__":
    main()
