"""Fetch the sources of the data set sulfur-sources, read the two charts again and check the numbers of the chapter "Sulfuric Acid".

Mined and recovered sulfur of the United States: J. A. Ober, "Materials Flow of Sulfur", U.S. Geological Survey Open-File Report
02-298 (2002), Figures 7 and 8. The charts are drawn with lines, and the ends of these lines were read from the PDF.
World production: U.S. Geological Survey, Data Series 140, from an open copy of its tables.

usage:
  python3 -I fetch.py DIR      download the two files to DIR, check them, read the charts again (needs pdftocairo of poppler), check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import os
import re
import shutil
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"of02-298.pdf": "https://pubs.usgs.gov/of/2002/of02-298/of02-298.pdf",
         "mineral-statistics.csv": "https://raw.githubusercontent.com/datasets/us-mineral-statistics/main/data/mineral-statistics.csv"}
LIVING = {"mineral-statistics.csv"}                     # this file grows, so its sum may change and its rows are compared

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mined():
    """Sulfur from mines of the United States, {year: Mt}."""
    return {int(row["year"]): float(row["mined_Mt"]) for row in read("mined-and-recovered.csv")}


def recovered():
    """Sulfur taken out of oil and gas in the United States, {year: Mt}, from 1938 on."""
    return {int(row["year"]): float(row["recovered_Mt"]) for row in read("mined-and-recovered.csv") if row["recovered_Mt"]}


def world():
    """Sulfur of the world in all forms, {year: Mt}."""
    return {int(row["year"]): float(row["world_t"]) / 1e6 for row in read("world.csv") if row["world_t"]}


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    m, r, w = mined(), recovered(), world()
    out = {"most mined, Mt": max(m.values()), "year of most mined": max(m, key=m.get)}
    out["first year with more recovered"] = min(y for y in r if r[y] > m[y])
    out["years with more mined after it"] = sum(m[y] > r[y] for y in range(1982, 2001))
    for y in (1950, 1974, 1981, 1982, 2000):
        out[f"mined in {y}"], out[f"recovered in {y}"] = m[y], r[y]
    out["recovered in 1960"] = r[1960]
    out["mined, sum of the century"], out["recovered, sum of the century"] = sum(m.values()), sum(r.values())
    for y in (1900, 1950, 2000, 2022):
        out[f"world in {y}"] = w[y]
    return out


PRINTED = {"most mined, Mt": "8.0", "year of most mined": "1974", "first year with more recovered": "1982", "years with more mined after it": "0",
           "mined in 1950": "5.3", "recovered in 1950": "0.2", "mined in 1981": "6.4", "recovered in 1981": "4.3", "mined in 1982": "4.2", "recovered in 1982": "4.4",
           "mined in 2000": "0.9", "recovered in 2000": "8.4", "world in 1900": "1.4", "world in 1950": "10.8", "world in 2000": "59", "world in 2022": "82"}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:34} {value:10.3f}")
    for name, words in PRINTED.items():
        digits = len(words.partition(".")[2])
        if name not in got or abs(got[name] - float(words)) > 0.5001 * 10 ** -digits:
            faults.append(name)
            print(f"fault: {name} is {got.get(name)}, the chapter prints {words}")
    m, r = mined(), recovered()
    for row in read("world.csv"):                       # mined and recovered are a part of all sulfur of the country
        y = int(row["year"])
        if y in r and m[y] + r[y] > float(row["us_t"]) / 1e6:
            faults.append(y)
            print(f"fault: {y}: the two parts are more than the whole")
    print(f"{len(got)} numbers were computed, {len(PRINTED)} of them compared with the chapter")


def paths(pdf, page):
    """The long polylines of a page, in points of the PDF."""
    svg = subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), pdf, "-"], check=True, capture_output=True, text=True).stdout
    out, seen = [], set()
    for a in re.findall(r"<path ([^>]*)>", svg):
        d = re.search(r'(?:^| )d="([^"]*)"', a).group(1)
        if d in seen or "stroke-width" in a or "C" in d:
            continue
        seen.add(d)
        p = [tuple(map(float, q)) for q in re.findall(r"(-?[\d.]+) (-?[\d.]+)", d)]
        if len(p) > 30:
            out.append(p)
    return out


def again(pdf):
    """The two charts, read again: each point against the table."""
    first = paths(pdf, 14)[0]
    area = next(p for p in paths(pdf, 15) if len(p) == 112)
    turn = next(k for k in range(1, 112) if area[k][0] == area[k - 1][0])
    charts = ((mined(), [(1900 + (x - 70.8) / 4.85, (465.6 - y) / 34.427) for x, y in first[1:-2]]),
              (recovered(), [(2000 - (577.2 - x) / 8.124, (676.262 - y) / 28.253) for x, y in area[1:turn]]))
    for table, points in charts:
        for year, value in points:
            if round(year) in table and abs(table[round(year)] - value) > 0.0051:
                faults.append(year)
                print(f"fault: {round(year)}: the chart has {value:.3f}, the table {table[round(year)]}")


def compare(path):
    """The rows of the open copy of Data Series 140 against ours."""
    with open(path, encoding="utf-8") as f:
        there = {(int(r["year"]), r["measure"]): float(r["value"]) for r in csv.DictReader(f) if r["commodity"] == "Sulfur" and r["value"]}
    for row in read("world.csv"):
        for key, measure in (("world_t", "World production"), ("us_t", "Production")):
            if row[key] and there.get((int(row["year"]), measure)) != float(row[key]):
                faults.append(row["year"])
                print(f"fault: {row['year']}: {measure} is {there.get((int(row['year']), measure))}, the table has {row[key]}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        if name not in LIVING and got != want[name]:
            faults.append(name)
            print("fault:", name, "has another sum than on the first day")
        print(name, got)
    compare(os.path.join(out, "mineral-statistics.csv"))
    if shutil.which("pdftocairo"):
        again(os.path.join(out, "of02-298.pdf"))
    else:
        print("pdftocairo is not here, so the charts were not read again")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
