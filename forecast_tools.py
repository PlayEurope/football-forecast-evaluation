"""Educational forecast checks for Rowdie readers; no API, credentials or live data.

Uses synthetic examples or a CSV you supply. Not the proprietary Rowdie model.
"""
import argparse
import math
from io import StringIO

from football_scores import EXAMPLE, OUTCOMES, load_rows


def calibration(rows, bins=10, outcome="all"):
    """Return (lower, upper, count, mean predicted, actual frequency) per bin."""
    if not 2 <= bins <= 20 or outcome not in ("all", "H", "D", "A"):
        raise ValueError("Use 2–20 bins and outcome all/H/D/A")
    groups = [[] for _ in range(bins)]
    for result, probabilities in rows.values():
        for label, p in zip(OUTCOMES, probabilities):
            if outcome != "all" and label != outcome:
                continue
            index = min(int(p * bins), bins - 1)  # p=1 belongs in last bin
            groups[index].append((p, int(label == result)))
    return [
        (i / bins, (i+1) / bins, len(group),
         math.fsum(p for p, _ in group) / len(group),
         math.fsum(y for _, y in group) / len(group))
        for i, group in enumerate(groups) if group
    ]


def probability_shift(before, after):
    """Compare two H/D/A percentage vectors; output signed percentage points."""
    for values in (before, after):
        if len(values) != 3 or not all(math.isfinite(x) and 0 <= x <= 100 for x in values):
            raise ValueError("Provide three finite percentages between 0 and 100")
        if abs(math.fsum(values) - 100) > 0.150000001:
            raise ValueError("Each vector must sum to 100% (0.15 pp rounding tolerance)")
    return [b - a for a, b in zip(before, after)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    cal = commands.add_parser("calibration", help="Compare predicted and observed frequencies")
    cal.add_argument("csv_path", nargs="?", help="Fixture CSV; omit for synthetic example")
    cal.add_argument("--bins", type=int, default=10, choices=range(2, 21), metavar="N")
    cal.add_argument("--outcome", choices=("all", "H", "D", "A"), default="all")
    shift = commands.add_parser("shift", help="Compare two already-computed 1/X/2 forecasts")
    shift.add_argument("--before", type=float, nargs=3, required=True, metavar=("H", "D", "A"))
    shift.add_argument("--after", type=float, nargs=3, required=True, metavar=("H", "D", "A"))
    args = parser.parse_args()
    try:
        if args.command == "calibration":
            if args.csv_path:
                with open(args.csv_path, encoding="utf-8-sig", newline="") as stream:
                    rows = load_rows(stream)
            else:
                print("Synthetic example — not actual Rowdie results")
                rows = load_rows(StringIO(EXAMPLE))
            report = calibration(rows, args.bins, args.outcome)
            print(f"{len(rows)} matches; {sum(r[2] for r in report)} outcome forecasts")
            print("Band (%)       N    Predicted    Observed    Gap (pp)")
            for lo, hi, count, mean, actual in report:
                print(f"{lo*100:5.1f}–{hi*100:5.1f}  {count:5d}  {mean:10.1%}  {actual:10.1%}  {(actual-mean)*100:+10.1f}")
            print("Gap = observed minus predicted. Outcomes within a match are dependent.")
            print("Use recorded pre-kickoff forecasts, identical outcome definitions and a large sample.")
        else:
            deltas = probability_shift(args.before, args.after)
            print("Outcome   Before (%)   After (%)   Change (pp)")
            for label, a, b, delta in zip(("1/H", "X/D", "2/A"), args.before, args.after, deltas):
                print(f"{label:7} {a:11.2f} {b:11.2f} {delta:+12.2f}")
            print("A shift is a difference between two forecasts, not evidence that a player caused it.")
            print("Use the same fixture, market, time and model; inputs are not automatically retrieved.")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(2, f"Input error: {exc}\n")


if __name__ == "__main__":
    main()
