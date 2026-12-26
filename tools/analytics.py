#!/usr/bin/env python3
"""Read your own video metrics back as a decision.

Input is a TSV you fill in by hand from your own analytics. No
scraping, no benchmark: every comparison is your rows against each
other, and the tool says so when the sample is too small to conclude.

Columns (header row required, tab separated):
    title  format  views  ctr  avg_view_min  likes  comments  shares
    subscribers  packaging_score

Only title and views are required. ctr is the percentage as shown in
your analytics (for example 6.4). packaging_score is the score from
tools/content_scorer.py when you recorded it.

Usage:
    python3 tools/analytics.py videos.tsv
    python3 tools/analytics.py videos.tsv --out report.md
    python3 tools/analytics.py videos.tsv --json

Exit code: 2 when there are no usable rows.
"""
import argparse
import csv
import io
import json
import math
import statistics
import sys

LEVERS = {
    "ctr": ("ctr", "Title and thumbnail as one promise. Fix the weakest "
                   "packaging component before changing topics."),
    "retention": ("avg_view_min", "Opening lines and chapter escalation. "
                                  "Confirm the promise, then keep paying it."),
    "comments": ("comments", "A point of view worth arguing with, and one "
                             "clear question."),
    "shares": ("shares", "Name the one person this video is for, inside "
                         "the video."),
    "subscribers": ("subscribers", "A named series and a channel page that "
                                   "keeps the promise."),
}


def num(value):
    try:
        return float(str(value).replace(",", "").replace("%", "").strip())
    except (TypeError, ValueError):
        return None


def pearson(xs, ys):
    n = len(xs)
    if n < 5:
        return None
    mx, my = sum(xs) / n, sum(ys) / n
    num_ = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) *
                    sum((y - my) ** 2 for y in ys))
    if den == 0:
        return None
    return round(num_ / den, 3)


def analyze(rows):
    usable = []
    for row in rows:
        views = num(row.get("views"))
        title = (row.get("title") or "").strip()
        if not title or views is None or views <= 0:
            continue
        entry = {"title": title,
                 "format": (row.get("format") or "unknown").strip() or "unknown",
                 "views": views}
        for col in ("ctr", "avg_view_min", "likes", "comments", "shares",
                    "subscribers", "packaging_score"):
            entry[col] = num(row.get(col))
        parts = [entry[c] for c in ("likes", "comments", "shares")
                 if entry[c] is not None]
        entry["engagement_rate"] = (round(sum(parts) / views, 4)
                                    if len(parts) == 3 else None)
        usable.append(entry)
    if not usable:
        return None

    lever_rates = {}
    for lever, (col, _fix) in LEVERS.items():
        vals = []
        for e in usable:
            if e[col] is None:
                continue
            vals.append(e[col] if col in ("ctr", "avg_view_min")
                        else e[col] / e["views"])
        if vals:
            lever_rates[lever] = {
                "median": round(statistics.median(vals), 4),
                "rows": len(vals),
            }
    # Rank levers against their own best row: how much of its own best
    # the median achieves. That is the only honest cross-lever scale.
    lever_strength = {}
    for lever, (col, _fix) in LEVERS.items():
        vals = []
        for e in usable:
            if e[col] is None:
                continue
            vals.append(e[col] if col in ("ctr", "avg_view_min")
                        else e[col] / e["views"])
        if len(vals) >= 3 and max(vals) > 0:
            lever_strength[lever] = round(
                statistics.median(vals) / max(vals), 3)
    weakest_lever = (min(lever_strength, key=lever_strength.get)
                     if lever_strength else None)

    by_format = {}
    for e in usable:
        if e["engagement_rate"] is not None:
            by_format.setdefault(e["format"], []).append(e)
    format_medians = {}
    eligible = {}
    for fmt, entries in by_format.items():
        med = round(statistics.median(
            e["engagement_rate"] for e in entries), 4)
        format_medians[fmt] = {"median_engagement_rate": med,
                               "rows": len(entries)}
        if len(entries) >= 3:
            eligible[fmt] = med
    best_format = max(eligible, key=eligible.get) if eligible else None

    pairs = [(e["packaging_score"], e["ctr"]) for e in usable
             if e["packaging_score"] is not None and e["ctr"] is not None]
    correlation = pearson([p[0] for p in pairs], [p[1] for p in pairs])

    small = len(usable) < 5
    recommendation = None
    if weakest_lever and not small:
        recommendation = ("Weakest lever on your rows: %s. %s"
                          % (weakest_lever, LEVERS[weakest_lever][1]))
    return {
        "rows": len(usable),
        "videos": usable,
        "lever_rates": lever_rates,
        "lever_strength": lever_strength,
        "weakest_lever": weakest_lever,
        "format_medians": format_medians,
        "best_format": best_format,
        "packaging_ctr_correlation": correlation,
        "correlation_rows": len(pairs),
        "small_sample": small,
        "recommendation": recommendation,
        "note": ("Too few rows to conclude. Describe, collect more, "
                 "then decide." if small else
                 "Your rows compared to each other. No external "
                 "benchmark exists in this tool, on purpose."),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-", help="TSV file, or - for stdin")
    ap.add_argument("--out", help="also write the report as markdown here")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    rows = list(csv.DictReader(io.StringIO(text), delimiter="\t"))
    result = analyze(rows)
    if result is None:
        print("no usable rows: need title and views columns", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("%d videos" % result["rows"])
        for lever, info in result["lever_rates"].items():
            print("  %-12s median %s over %d rows"
                  % (lever, info["median"], info["rows"]))
        for fmt, info in result["format_medians"].items():
            print("  format %-12s median engagement %s over %d rows"
                  % (fmt, info["median_engagement_rate"], info["rows"]))
        if result["best_format"]:
            print("best format with enough rows: " + result["best_format"])
        if result["packaging_ctr_correlation"] is not None:
            print("packaging score vs CTR correlation on your rows: %s "
                  "(%d rows)" % (result["packaging_ctr_correlation"],
                                 result["correlation_rows"]))
        if result["recommendation"]:
            print(result["recommendation"])
        print(result["note"])
    if args.out:
        lines = ["# Analytics read-back", "",
                 "%d videos. Your rows compared to each other; no "
                 "external benchmark." % result["rows"], ""]
        if result["recommendation"]:
            lines += [result["recommendation"], ""]
        lines += [result["note"], ""]
        with open(args.out, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    sys.exit(0)


if __name__ == "__main__":
    main()
