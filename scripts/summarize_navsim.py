"""Summarise a NAVSIM per-scene results CSV: mean of each metric, and the worst scenes.

Usage: python scripts/summarize_navsim.py results.csv --worst 20
Uses only the Python standard library.
"""
import argparse
import csv
import math


def number(text):
    try:
        value = float(text)
    except (TypeError, ValueError):
        return None
    return value if math.isfinite(value) else None


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("csv_file")
    p.add_argument("--score", default="score", help="name of the score column")
    p.add_argument("--id", default="token", help="name of the scene ID column")
    p.add_argument("--worst", type=int, default=20)
    a = p.parse_args()

    with open(a.csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames or []
        rows = list(reader)
    for name in (a.score, a.id):
        if name not in columns:
            p.error(f"no column '{name}'. Columns found: {', '.join(columns)}")

    # Summary rows (such as "average") would be counted twice, so leave them out.
    scenes = [r for r in rows if not (r[a.id] or "").lower().startswith(("average", "extended", "pseudo_closed_loop"))]
    valid = [r for r in scenes if (r.get("valid") or "true").lower() in ("true", "1", "1.0")]
    scored = [r for r in valid if number(r[a.score]) is not None]
    print(f"{len(rows) - len(scenes)} summary rows ignored, "
          f"{len(scenes) - len(scored)} scenes invalid or without a score, "
          f"{len(scored)} scenes used\n")
    if not scored:
        return

    print("Mean over scenes used (plain average, so v2's weighted score will differ):")
    for c in columns:
        if c in ("", a.id, "valid") or c.lower().startswith("unnamed"):
            continue
        values = [v for v in (number(r[c]) for r in scored) if v is not None]
        if values:
            print(f"  {c:45s} {sum(values) / len(values):.4f}")

    scored.sort(key=lambda r: number(r[a.score]))
    print(f"\nLowest {min(a.worst, len(scored))} scenes:")
    for r in scored[:a.worst]:
        print(f"  {number(r[a.score]):.4f}  {r[a.id]}")


if __name__ == "__main__":
    main()
