#!/usr/bin/env python3
"""Lead in the ice of Greenland from 1772 to 2002, as means of five years.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the file into DIR, compute the means, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: the file of McConnell and Edwards at the National Centers for Environmental Information of the United States.
Date of the first download: 2026-12-24.
"""

import csv
import io
import os
import sys
import urllib.request

URL = "https://www.ncei.noaa.gov/pub/data/paleo/icecore/greenland/act2metals2008.txt"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "lead-in-ice.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def years(text):
    """Year and lead in ng/g for each row of the table. The year stands as 1772.5, the middle of the year."""
    for line in text.split("\n"):
        w = line.split()
        if len(w) == 4 and w[0][:4].isdigit() and w[0].endswith(".5"):
            yield int(w[0][:4]), float(w[2])


def extract(text):
    groups = {}
    for y, lead in years(text):
        groups.setdefault(y // 5 * 5, []).append((y, lead))
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["first_year", "last_year", "years", "lead_ng_per_kg"])
    for k in sorted(groups):
        g = groups[k]
        w.writerow([g[0][0], g[-1][0], len(g), f"{1000 * sum(v for _, v in g) / len(g):.1f}"])
    return out.getvalue()


def check():
    with open(OUT, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if sum(int(r["years"]) for r in rows) != 231:
        fault("the means do not cover 231 years")
    old = 1771
    for r in rows:
        if int(r["first_year"]) != old + 1 or int(r["last_year"]) - int(r["first_year"]) + 1 != int(r["years"]):
            fault(f"a gap or an overlap at {r['first_year']}")
        old = int(r["last_year"])
        if not 5 < float(r["lead_ng_per_kg"]) < 300:
            fault(f"a mean out of the range of the file at {r['first_year']}")
    top = max(rows, key=lambda r: float(r["lead_ng_per_kg"]))
    if top["first_year"] != "1965":
        fault("the highest mean is not that of 1965 to 1969")
    print(f"{len(rows)} means checked, {len(faults)} faults")


def main(args):
    write = "--write" in args
    folder = [a for a in args if not a.startswith("--")]
    if folder:
        path = os.path.join(folder[0], "act2metals2008.txt")
        if not os.path.exists(path):
            os.makedirs(folder[0], exist_ok=True)
            ask = urllib.request.Request(URL, headers={"User-Agent": "handbook-reader/1.0"})
            with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, encoding="latin-1") as f:
            new = extract(f.read())
        if write:
            with open(OUT, "w", encoding="utf-8", newline="") as f:
                f.write(new)
        else:
            with open(OUT, encoding="utf-8", newline="") as f:
                if f.read() != new:
                    fault("the extract differs from the means of the file")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
