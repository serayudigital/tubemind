#!/usr/bin/env python3
"""Rank trends you collected by hand, against your pillars.

No scraping, no trend database. You collect the rows; the tool ranks
them on crowding, freshness, momentum and pillar fit, and names the
weakest component of each so "should I jump on this" gets a reason.

Columns (header row required, tab separated):
    trend  pillar  crowding  age_days  momentum

crowding and momentum are 0-100 as you judge them from what you
counted; age_days is how long the trend has been visible to you.

Usage:
    python3 tools/trend_analyzer.py trends.tsv --pillars "education,systems"
    python3 tools/trend_analyzer.py trends.tsv --json

Exit code: 2 when there are no usable rows.
"""
import argparse
import csv
import io
import json
import sys

FIXES = {
    "crowding": "Too many channels already made this. Only join with "
                "proof or experience the early ones lacked.",
    "freshness": "It has been visible a while. Late answers read as "
                 "copies unless the angle is genuinely new.",
    "momentum": "Interest is flat or falling on your own counts. Wait "
                "for a reason, or skip it.",
    "pillar_fit": "It does not serve your pillars. Borrowed attention "
                  "that does not fit teaches viewers the wrong channel.",
}


def num(value):
    try:
        return float(str(value).replace(",", "").replace("%", "").strip())
    except (TypeError, ValueError):
        return None


def clamp(v):
    return max(0.0, min(100.0, v))


def analyze(rows, pillars):
    pillars = [p.strip().lower() for p in pillars if p.strip()]
    ranked = []
    for row in rows:
        name = (row.get("trend") or "").strip()
        crowding = num(row.get("crowding"))
        age = num(row.get("age_days"))
        momentum = num(row.get("momentum"))
        if not name or crowding is None or age is None or momentum is None:
            continue
        pillar = (row.get("pillar") or "").strip()
        if not pillars:
            fit, fit_note = 60, "no pillars given, so fit was not scored"
        elif not pillar:
            fit, fit_note = 60, "no pillar on the row, so fit was not scored"
        elif pillar.lower() in pillars:
            fit, fit_note = 100, "serves your %s pillar" % pillar
        else:
            fit, fit_note = 25, "%s is not one of your pillars" % pillar
        components = {
            "crowding": {"score": round(clamp(100 - crowding), 1),
                         "note": "crowding %g as you counted it" % crowding},
            "freshness": {"score": round(clamp(100 - age * 7), 1),
                          "note": "visible for %g days" % age},
            "momentum": {"score": round(clamp(momentum), 1),
                         "note": "momentum %g on your counts" % momentum},
            "pillar_fit": {"score": fit, "note": fit_note},
        }
        weights = {"crowding": 0.30, "freshness": 0.25,
                   "momentum": 0.20, "pillar_fit": 0.25}
        total = sum(components[k]["score"] * weights[k] for k in weights)
        weakest = min(components, key=lambda k: components[k]["score"])
        verdict = ("MAKE" if total >= 65 else
                   "CONSIDER" if total >= 45 else "SKIP")
        ranked.append({
            "trend": name, "pillar": pillar, "score": round(total, 1),
            "verdict": verdict, "components": components,
            "weakest": weakest, "fix": FIXES[weakest],
        })
    if not ranked:
        return None
    ranked.sort(key=lambda r: r["score"], reverse=True)
    return {
        "rows": len(ranked),
        "ranked": ranked,
        "recommendation": ("Worth making first: %s (%s). Weakest part: "
                           "%s. %s" % (ranked[0]["trend"],
                                       ranked[0]["verdict"],
                                       ranked[0]["weakest"],
                                       ranked[0]["fix"])),
        "note": "Your collected rows compared to each other. Fit and "
                "timing are judgments, labeled as such; nothing here "
                "predicts performance.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("input", nargs="?", default="-", help="TSV file, or - for stdin")
    ap.add_argument("--pillars", default="",
                    help="comma-separated pillar names from content-pillars.md")
    ap.add_argument("--out", help="also write the analysis as markdown here")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = sys.stdin.read() if args.input == "-" else open(
        args.input, encoding="utf-8").read()
    rows = list(csv.DictReader(io.StringIO(text), delimiter="\t"))
    result = analyze(rows, args.pillars.split(",") if args.pillars else [])
    if result is None:
        print("no usable rows: need trend, crowding, age_days, momentum",
              file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for r in result["ranked"]:
            print("%5.1f %-8s %s (weakest: %s)"
                  % (r["score"], r["verdict"], r["trend"], r["weakest"]))
        print(result["recommendation"])
        print(result["note"])
    if args.out:
        lines = ["# Trend analysis", ""]
        for r in result["ranked"]:
            lines.append("- %.1f %s %s (weakest: %s)"
                         % (r["score"], r["verdict"], r["trend"],
                            r["weakest"]))
        lines += ["", result["recommendation"], "", result["note"], ""]
        with open(args.out, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
    sys.exit(0)


if __name__ == "__main__":
    main()
