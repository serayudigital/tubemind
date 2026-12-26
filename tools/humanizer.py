#!/usr/bin/env python3
"""The AI-fingerprint pass: remove slop, keep the meaning.

Replacements come from shared/knowledge/slop.json. Invisible
characters are deleted, em dashes become plain hyphens, and every
change is reported so nothing is silently rewritten.

Usage:
    python3 tools/humanizer.py script.txt
    python3 tools/humanizer.py script.txt --report
    python3 tools/humanizer.py script.txt --json
"""
import argparse
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_LEXICON = os.path.join(REPO, "shared", "knowledge", "slop.json")


def load_lexicon(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def humanize(text, lexicon):
    report = []
    for item in lexicon.get("invisible", []):
        ch = chr(int(item["cp"].replace("U+", ""), 16))
        count = text.count(ch)
        if count:
            text = text.replace(ch, "")
            report.append({"change": "removed %s x%d" % (item["name"], count)})
    for dash in ("—", "–"):
        if dash in text:
            report.append({"change": "replaced %d dash(es) with plain hyphen"
                           % text.count(dash)})
            text = text.replace(dash, "-")
    replacements = sorted(lexicon.get("replacements", []),
                          key=lambda r: len(r["from"]), reverse=True)
    for r in replacements:
        pattern = re.compile(r"\b" + re.escape(r["from"]) + r"\b", re.I)
        def sub(m, to=r["to"]):
            if not to:
                return ""
            if m.group(0)[:1].isupper():
                return to[:1].upper() + to[1:]
            return to
        text, n = pattern.subn(sub, text)
        if n:
            report.append({"change": "%r -> %r x%d" % (r["from"], r["to"], n)})
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r" +([,.!?;:])", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n", report


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-",
                    help="file, or - for stdin")
    ap.add_argument("-o", "--out", help="write cleaned text here instead of stdout")
    ap.add_argument("--report", action="store_true",
                    help="print what changed, to stderr")
    ap.add_argument("--json", action="store_true",
                    help="emit {text, report} as JSON")
    ap.add_argument("--lexicon", default=DEFAULT_LEXICON,
                    help="path to slop.json")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    cleaned, report = humanize(text, load_lexicon(args.lexicon))
    if args.json:
        print(json.dumps({"text": cleaned, "report": report}, indent=2))
    elif args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(cleaned)
    else:
        sys.stdout.write(cleaned)
    if args.report:
        for item in report:
            print(item["change"], file=sys.stderr)
        if not report:
            print("no changes", file=sys.stderr)
    sys.exit(0)


if __name__ == "__main__":
    main()
