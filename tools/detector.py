#!/usr/bin/env python3
"""Report how much a draft reads as generated: five checks, one score.

This does not detect AI authorship. It measures surface fingerprints -
slop density, sentence rhythm, stock phrases, punctuation habits, and
specificity - that make a script sound like nobody in particular.

Usage:
    python3 tools/detector.py script.txt
    python3 tools/detector.py before.txt after.txt
    python3 tools/detector.py script.txt --json

Exit code: 0 when the (last) verdict is PASS, 1 otherwise.
"""
import argparse
import json
import math
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_LEXICON = os.path.join(REPO, "shared", "knowledge", "slop.json")
FIXES = {
    "slop_density": "Replace the flagged words with the plain words you "
                    "would say out loud.",
    "sentence_rhythm": "Vary the sentence length. Short. Then a longer "
                       "one that carries the explanation.",
    "stock_phrases": "Cut the stock phrases. They are the sound of a "
                     "template, not a person.",
    "punctuation": "Plain hyphens, rationed exclamation marks, no "
                   "shouting in all caps.",
    "specificity": "Add the concrete thing: a number, a name, a place, "
                   "a mistake only you made.",
}


def sentences(text):
    return [s for s in re.split(r"[.!?]+", text) if s.strip()]


def detect(text, lexicon):
    words = re.findall(r"[A-Za-z']+", text.lower())
    n = len(words)
    checks = {}

    slop_hits = []
    for r in lexicon.get("replacements", []):
        if re.search(r"\b" + re.escape(r["from"]) + r"\b", text, re.I):
            slop_hits.append(r["from"])
    density = (len(slop_hits) / n * 100) if n else 0
    checks["slop_density"] = {
        "score": max(0, round(100 - density * 25)),
        "detail": "%d slop terms in %d words" % (len(slop_hits), n),
        "found": slop_hits[:12],
    }

    lens = [len(re.findall(r"\S+", s)) for s in sentences(text)]
    if len(lens) >= 3:
        mean = sum(lens) / len(lens)
        var = sum((x - mean) ** 2 for x in lens) / len(lens)
        sd = math.sqrt(var)
        score = 100 if sd >= 6 else (70 if sd >= 3.5 else 35)
        detail = "sentence length mean %.1f words, spread %.1f" % (mean, sd)
    else:
        score, detail = 50, "too short to judge rhythm"
    checks["sentence_rhythm"] = {"score": score, "detail": detail}

    stock = [p for p in lexicon.get("stock_phrases", [])
             if re.search(r"\b" + re.escape(p) + r"\b", text, re.I)]
    checks["stock_phrases"] = {
        "score": max(0, 100 - 25 * len(stock)),
        "detail": "%d stock phrases" % len(stock),
        "found": stock[:12],
    }

    dashes = text.count("—") + text.count("–")
    bangs = text.count("!")
    caps = len(re.findall(r"\b[A-Z]{4,}\b", text))
    punct = 100 - 20 * dashes - max(0, bangs - 1) * 10 - 5 * caps
    checks["punctuation"] = {
        "score": max(0, punct),
        "detail": "%d em/en dashes, %d exclamation marks, %d shouted words"
                  % (dashes, bangs, caps),
    }

    numbers = len(re.findall(r"\d", text))
    proper = len(re.findall(r"(?<=[.!?]\s)[A-Z][a-z]+|\b[A-Z][a-z]+(?:\s[A-Z][a-z]+)+", text))
    spec = min(100, 30 + 12 * numbers + 8 * proper) if n >= 30 else 50
    checks["specificity"] = {
        "score": spec,
        "detail": "%d digits, %d named things" % (numbers, proper),
    }

    total = round(sum(c["score"] for c in checks.values()) / len(checks), 1)
    weakest = min(checks, key=lambda k: checks[k]["score"])
    return {
        "score": total,
        "verdict": "PASS" if total >= 65 else "REVISE",
        "checks": checks,
        "weakest": weakest,
        "fix": FIXES[weakest],
        "note": "Surface fingerprints only. This does not detect who or "
                "what wrote the text.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-", help="file, or - for stdin")
    ap.add_argument("compare", nargs="?",
                    help="second file, to show before/after")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=DEFAULT_LEXICON)
    args = ap.parse_args()
    with open(args.lexicon, encoding="utf-8") as f:
        lexicon = json.load(f)
    paths = [args.input] + ([args.compare] if args.compare else [])
    payload = []
    for path in paths:
        text = sys.stdin.read() if path == "-" else open(
            path, encoding="utf-8").read()
        payload.append(detect(text, lexicon))
    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2))
    else:
        for path, r in zip(paths, payload):
            print("%s: %.1f %s" % (path, r["score"], r["verdict"]))
            for name, c in r["checks"].items():
                print("  %-16s %3d  %s" % (name, c["score"], c["detail"]))
            print("  weakest: %s - %s" % (r["weakest"], r["fix"]))
    sys.exit(0 if payload[-1]["verdict"] == "PASS" else 1)


if __name__ == "__main__":
    main()
