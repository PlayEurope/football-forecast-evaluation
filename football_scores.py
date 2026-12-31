"""Score pre-match football probabilities. Python 3.9+, standard library only."""
import csv
import math
import sys
from io import StringIO


OUTCOMES = "HDA"  # home win, draw, away win
EXAMPLE = """match,result,h,d,a
01,H,0.50,0.30,0.20
02,D,0.50,0.30,0.20
03,A,0.20,0.30,0.50
04,H,0.20,0.30,0.50
05,D,0.30,0.50,0.20
"""




def load_rows(stream):
    rows = {}
    parser = csv.DictReader(stream)
    if parser.fieldnames != ["match", "result", "h", "d", "a"]:
        raise ValueError("Expected header: match,result,h,d,a")
    for line, row in enumerate(parser, start=2):
        key = (row["match"] or "").strip()
        result = (row["result"] or "").strip().upper()
        if not key or key in rows or result not in OUTCOMES or len(result) != 1:
            raise ValueError(f"Line {line}: check match ID and result")
        p = tuple(float(row[k]) for k in "hda")
        if not all(0 <= x <= 1 for x in p) or abs(sum(p) - 1) > 1e-6:
            raise ValueError(f"Line {line}: probabilities must sum to 1")
        rows[key] = (result, p)
    if not rows:
        raise ValueError("No completed matches")
    return rows




def score(rows):
    hits = picks = 0
    losses = []
    for result, p in rows.values():
        y = OUTCOMES.index(result)
        if p.count(max(p)) == 1:
            picks += 1
            hits += int(p[y] == max(p))
        losses.append(sum((v - int(i == y)) ** 2 for i, v in enumerate(p)))
    rate = f"{hits / picks:.1%}" if picks else "n/a"
    return f"top pick {hits}/{picks} ({rate}), Brier {math.fsum(losses)/len(rows):.4f} over {len(rows)}"




def compare(a, b):
    if a.keys() != b.keys() or any(a[k][0] != b[k][0] for k in a):
        raise ValueError("Use the same match IDs and final results in both files")
    print("A:", score(a))
    print("B:", score(b))




if __name__ == "__main__":
    if len(sys.argv) == 1:
        first = load_rows(StringIO(EXAMPLE))
        second = {k: (r, tuple(0.9 if x == max(p) else 0.05 for x in p))
                  for k, (r, p) in first.items()}
        compare(first, second)
    elif len(sys.argv) == 3:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as f1, \
             open(sys.argv[2], encoding="utf-8-sig", newline="") as f2:
            compare(load_rows(f1), load_rows(f2))
    else:
        sys.exit("Run with no arguments or with two CSV file paths.")
