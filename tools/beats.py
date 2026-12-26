#!/usr/bin/env python3
"""Turn a script into a timed beat sheet and flag dead stretches.

Each line (or sentence) is a beat. Beats are timed at a speaking rate,
long beats are flagged, chapters are detected, and for Shorts the
loop join between last and first line is checked.

Usage:
    python3 tools/beats.py script.txt --target 600
    python3 tools/beats.py short.txt --target 45
    python3 tools/beats.py script.txt --json
"""
import argparse
import json
import re
import sys

CHAPTER = re.compile(r"^\s*(?:#+\s*)?(?:chapter\s+\d+[:.-]?\s*)?(.+)$", re.I)
TIMESTAMP = re.compile(r"^\s*\d{1,2}:[0-5]\d(?::[0-5]\d)?\b")


def split_beats(text):
    beats = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if TIMESTAMP.match(line) or line.startswith("#"):
            beats.append({"text": line, "chapter": True})
            continue
        parts = re.split(r"(?<=[.!?])\s+", line)
        for part in parts:
            if part.strip():
                beats.append({"text": part.strip(), "chapter": False})
    return beats


def analyze(text, wpm, target):
    raw = split_beats(text)
    beats = []
    clock = 0.0
    for b in raw:
        words = len(re.findall(r"\S+", b["text"]))
        seconds = 0.0 if b["chapter"] else words / wpm * 60.0
        beats.append({
            "text": b["text"], "chapter": b["chapter"], "words": words,
            "seconds": round(seconds, 1), "starts_at": round(clock, 1),
            "long": seconds > 20,
        })
        clock += seconds
    spoken = [b for b in beats if not b["chapter"]]
    longest = max(spoken, key=lambda b: b["seconds"]) if spoken else None
    first_words = set(re.findall(r"[a-z']+", spoken[0]["text"].lower())) if spoken else set()
    last_words = set(re.findall(r"[a-z']+", spoken[-1]["text"].lower())) if spoken else set()
    stop = {"the", "a", "an", "and", "or", "to", "of", "in", "is", "it", "you", "i"}
    loop_echo = sorted((first_words & last_words) - stop)
    result = {
        "beats": beats,
        "total_seconds": round(clock, 1),
        "total_words": sum(b["words"] for b in spoken),
        "chapters": sum(1 for b in beats if b["chapter"]),
        "long_beats": [b["text"] for b in spoken if b["long"]],
        "longest_beat": longest,
        "loop_echo": loop_echo,
        "weakest": None,
        "fix": "No dead stretch found. Check the opening confirms the title.",
    }
    if target:
        result["target_seconds"] = target
        result["target_diff"] = round(clock - target, 1)
    if longest and longest["long"]:
        result["weakest"] = "longest beat: " + longest["text"][:80]
        result["fix"] = ("Split the longest beat or put a change inside it: "
                         "a cut, a screen, a number, a new angle.")
    elif spoken and len(spoken[0]["text"].split()) > 25:
        result["weakest"] = "opening beat is one long sentence"
        result["fix"] = ("The opening confirms the title in one breath. "
                         "Cut it to the promise and the first loop.")
    return result


def fmt_time(seconds):
    m, s = divmod(int(round(seconds)), 60)
    return "%d:%02d" % (m, s)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-",
                    help="script file, or - for stdin")
    ap.add_argument("--wpm", type=float, default=150,
                    help="speaking rate (default 150)")
    ap.add_argument("--target", type=float,
                    help="target length in seconds")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    if not text.strip():
        print("nothing to time", file=sys.stderr)
        sys.exit(2)
    result = analyze(text, args.wpm, args.target)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for b in result["beats"]:
            mark = " CHAPTER" if b["chapter"] else (" LONG" if b["long"] else "")
            print("%s  %5.1fs%s  %s" % (fmt_time(b["starts_at"]),
                                        b["seconds"], mark, b["text"][:90]))
        print("total %s (%d words, %d chapters)" % (
            fmt_time(result["total_seconds"]), result["total_words"],
            result["chapters"]))
        if args.target:
            print("target %s, difference %+.1fs" % (
                fmt_time(args.target), result["target_diff"]))
        if result["loop_echo"]:
            print("loop echo words: " + ", ".join(result["loop_echo"]))
        if result["weakest"]:
            print("weakest: " + result["weakest"])
        print("fix: " + result["fix"])
    sys.exit(0)


if __name__ == "__main__":
    main()
