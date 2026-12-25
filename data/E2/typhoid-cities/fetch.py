#!/usr/bin/env python3
"""Deaths from typhoid in five cities of the United States, 1889 to 1931, as sums of the weekly counts of Phillips and colleagues 2020.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the two archives into DIR, compare them with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

Source: https://doi.org/10.1371/journal.pntd.0008048, licence CC BY 4.0, with the files of the authors at
https://github.com/mailephillips/Historical-Typhoid. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

BASE = "https://raw.githubusercontent.com/mailephillips/Historical-Typhoid/master/"
FILES = ("data.zip", "monthly_pops.zip")
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract", "deaths.csv")
# our name, the file of the deaths, the file of the people, and all deaths from 1889 to 1931 in Table 2 of the paper
CITIES = [("Chicago", "chicago", "Chicago", 13161), ("Cincinnati", "cincinnati", "cincinnati", 3292), ("Cleveland", "cleveland", "Cleveland", 3622),
          ("Milwaukee", "milwaukee", "Milwaukee", 1912), ("New York", "NY", "ny", 16991)]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(archive, end):
    name = [n for n in archive.namelist() if n.lower().endswith(end.lower()) and "__" not in n]
    if len(name) != 1:
        raise SystemExit(f"{len(name)} files end with {end}")
    return list(csv.DictReader(io.StringIO(archive.read(name[0]).decode("utf-8"))))


def build(folder):
    """One line for each city and year. The source has 13 months of four weeks a year for the people, so a year is the mean of 13."""
    deaths, people = (zipfile.ZipFile(os.path.join(folder, f)) for f in FILES)
    out = [["city", "year", "deaths", "people", "deaths_per_100000"]]
    for city, a, b, _ in CITIES:
        year = {}
        for r in table(deaths, f"/{a}imputed13.csv"):
            year[int(r["Year"])] = year.get(int(r["Year"]), 0) + float(r["Deaths"])
        crowd = [float(r["x"]) for r in table(people, f"/monthlypop_{b}.csv")]
        if len(crowd) != 13 * len(year):
            fault(f"{city}: {len(crowd)} months for {len(year)} years")
        for k, y in enumerate(sorted(year)):
            mean = sum(crowd[13 * k:13 * k + 13]) / 13
            out.append([city, y, round(year[y]), round(mean), f"{year[y] / mean * 1e5:.1f}"])
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(out)
    return f.getvalue()


def read():
    with open(EXTRACT, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = read()
    for city, _, _, total in CITIES:
        mine = [r for r in rows if r["city"] == city]
        if [int(r["year"]) for r in mine] != list(range(1889, 1932)):
            fault(f"{city}: not one row for each year from 1889 to 1931")
        mine_total = sum(int(r["deaths"]) for r in mine)
        if abs(mine_total - total) > 20:                 # each year is rounded
            fault(f"{city}: {mine_total} deaths, and the paper prints {total}")
        for r in mine:
            if abs(int(r["deaths"]) / int(r["people"]) * 1e5 - float(r["deaths_per_100000"])) > 0.6:
                fault(f"{city} {r['year']}: deaths, people and rate do not agree")
        print(f"{city}: {mine_total} deaths, {mine[0]['deaths_per_100000']} per 100,000 in 1889 and {mine[-1]['deaths_per_100000']} in 1931")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for name in FILES:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want.get(name):
                fault(name + " is not the file that we read")
                return
    text = build(out)
    if write:
        with open(EXTRACT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(EXTRACT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract does not come from these archives")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    print("faults: " + str(len(faults)))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
