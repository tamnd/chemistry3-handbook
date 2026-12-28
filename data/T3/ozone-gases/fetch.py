#!/usr/bin/env python3
"""The use of the gases that harm ozone, whole world, six groups, 1986 and 1989 to 2021, in ODP tonnes.

usage:
  python3 -I fetch.py --check       check the numbers of the chapter, without the network
  python3 -I fetch.py DIR           get the table from Our World in Data into DIR, compare the extract with it, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Our World in Data renews its tables. Then the second gives a fault, and one has to look which numbers have changed.
Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "world.csv")
NAME = "ozone-depleting-substance-consumption"
GROUPS = (("methyl_chloroform", "Methyl Chloroform"), ("methyl_bromide", "Methyl Bromide"), ("hcfc", "Hydrochlorofluorocarbons (HCFCs)"),
          ("carbon_tetrachloride", "Carbon Tetrachloride"), ("halons", "Halons"), ("cfc", "Chlorofluorocarbons (CFCs)"))
YEARS = [1986, *range(1989, 2022)]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(["year"] + [short for short, _ in GROUPS])
    with open(os.path.join(folder, NAME + ".csv"), encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if r["Entity"] == "World":
                w.writerow([r["Year"]] + [f"{float(r[long]):.1f}" for _, long in GROUPS])
    return text.getvalue()


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, NAME + ".csv")
    if not os.path.exists(path):
        request = urllib.request.Request(f"https://ourworldindata.org/grapher/{NAME}.csv", headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME + ".csv"]:
            fault("the table is not the file that we read")
    new = table(folder)
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(new)
    with open(OUT, encoding="utf-8") as f:
        if f.read() != new:
            fault("the extract is not what the table gives")


def when(points, level):
    """The first year in which straight lines through the points fall to the level."""
    for (a, p), (b, q) in zip(points, points[1:]):
        if p >= level >= q:
            return a + (b - a) * (p - level) / (p - q)
    return None


def near(name, value, want, room):
    print(f"{name}: {value:.4g}")
    if abs(value - want) > room:
        fault(f"{name}: the book has {want}")


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        rows = {int(r["year"]): {k: float(v) for k, v in r.items() if k != "year"} for r in csv.DictReader(f)}
    if list(rows) != YEARS:
        fault("a year is missing")
    cfc = [(y, r["cfc"]) for y, r in rows.items()]
    total = {y: sum(r.values()) for y, r in rows.items()}
    near("CFCs in 1986", cfc[0][1], 1084638.5, 0.1)
    near("CFCs in 2009", rows[2009]["cfc"], 2200, 0.1)
    near("CFCs, 2009 in percent of 1986", 100 * rows[2009]["cfc"] / cfc[0][1], 0.203, 0.001)
    near("all groups in 1986", total[1986], 1302624.9, 0.2)
    near("all groups in 1989", total[1989], 1658188.5, 0.2)
    near("all groups in 2009", total[2009], 49241.1, 0.2)
    near("all groups, 2009 in percent of 1986", 100 * total[2009] / total[1986], 3.78, 0.01)
    near("HCFCs in percent of all groups in 2009", 100 * rows[2009]["hcfc"] / total[2009], 83.4, 0.1)
    for part, want in ((2, 1992.3), (4, 1995.1), (8, 2000.3), (16, 2003.8)):
        near(f"CFCs at one part in {part}", when(cfc, cfc[0][1] / part), want, 0.05)
    first = min(y for y, v in cfc if v < 0)
    near("first year below zero", first, 2010, 0)
    near("CFCs from 2010 to 2021 together", sum(v for y, v in cfc if y >= 2010), -16141.2, 0.2)
    near("the highest use of HCFCs, year", max(rows, key=lambda y: rows[y]["hcfc"]), 2007, 0)
    near("HCFCs in 2021", rows[2021]["hcfc"], 16232.8, 0.1)
    near("tonnes of gas in 2009, if all HCFCs were HCFC-22", rows[2009]["hcfc"] / 0.055, 746555, 10)


def main(args):
    write = "--write" in args
    args = [a for a in args if a != "--write"]
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
