#!/usr/bin/env python3
"""Two gases with chlorine in the air, CFC-12 and 1,1,1-trichloroethane, as yearly means from 1979 to 2019.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the file into DIR, compare it with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: Figure 4 of the page on greenhouse gases of the Climate Change Indicators of the U.S. Environmental Protection
Agency, web update of July 2022. The values come from the network AGAGE. Date of the first download: 2026-12-24.
"""

import csv
import io
import math
import os
import sys
import urllib.request

URL = "https://www.epa.gov/system/files/other-files/2022-07/ghg-concentrations_fig-4.csv"
GASES = {"CFC-12": "CFC_12_ppt", "Methyl chloroform": "CH3CCl3_ppt"}
HERE = os.path.dirname(os.path.abspath(__file__))
KEPT = os.path.join(HERE, "extract", "yearly.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def yearly(text):
    """The mean of each year with at least ten months of both gases."""
    lines = text.replace("\r", "").split("\n")
    start = next(i for i, line in enumerate(lines) if line.startswith("Year,"))
    months = {}
    for row in csv.DictReader(lines[start:]):
        for name in GASES:
            if row["Year"] and row[name]:
                months.setdefault(int(float(row["Year"])), {}).setdefault(name, []).append(float(row[name]))
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["year", *GASES.values()])
    for year, got in sorted(months.items()):
        if len(got) == 2 and all(len(v) >= 10 for v in got.values()):
            w.writerow([year, *(f"{sum(got[n]) / len(got[n]):.1f}" for n in GASES)])
    return out.getvalue()


def check():
    with open(KEPT, newline="", encoding="utf-8") as f:
        rows = {int(r["year"]): r for r in csv.DictReader(f)}
    if sorted(rows) != list(range(1979, 2020)):
        fault("the years are not 1979 to 2019")
    for name in GASES.values():
        top = max(rows, key=lambda y: float(rows[y][name]))
        old, new = float(rows[2009][name]), float(rows[2019][name])
        print(f"{name}: highest in {top} with {rows[top][name]}; {old} in 2009, {new} in 2019, an e-fold in {10 / math.log(old / new):.0f} years")
        if not (1990 <= top <= 1993 if name.startswith("CH3") else 2001 <= top <= 2004):
            fault(name + ": the highest year is another one")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "fig-4.csv")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8-sig") as f:
        text = yearly(f.read())
    if write:
        with open(KEPT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(KEPT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract does not come from this file")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
