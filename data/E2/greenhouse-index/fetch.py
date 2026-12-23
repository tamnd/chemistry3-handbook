#!/usr/bin/env python3
"""The greenhouse gases that stay long: how much is in the air, how fast methane grows, and their radiative forcing.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           read the two pages again into DIR, and count the numbers that the laboratory has changed

Sources: https://gml.noaa.gov/ccgg/trends_ch4/ and https://gml.noaa.gov/aggi/ of the NOAA Global Monitoring Laboratory, a
work of the government of the United States. The folder "webdata" of this site is closed to programs, so the numbers come
from the two pages. Both pages change each year. Date of the first reading: 2026-12-24.
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {"methane.html": "https://gml.noaa.gov/ccgg/trends_ch4/", "index.html": "https://gml.noaa.gov/aggi/"}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(*path):
    with open(os.path.join(HERE, *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def growth():
    """{year: the growth of methane from 1 January to 31 December, in ppb}"""
    return {int(r["year"]): float(r["growth_ppb"]) for r in read("extract", "methane-growth.csv")}


def mean_amount(first, last):
    """The mean of methane over the years from first to last, in ppb, from the mean of 2025 and the growth, year by year backward."""
    g, amount = growth(), {2025: next(float(r["mean_2025"]) for r in read("extract", "amounts.csv") if r["gas"] == "CH4")}
    for y in range(2025, first, -1):
        amount[y - 1] = amount[y] - (g[y - 1] + g[y]) / 2          # from the middle of one year to the middle of the next
    return sum(amount[y] for y in range(first, last + 1)) / (last - first + 1)


def check():
    rows = read("extract", "methane-growth.csv")
    if rows != read("typed-again", "methane-growth.csv"):
        fault("the two readings of the growth of methane differ")
    if [int(r["year"]) for r in rows] != list(range(1984, 2026)):
        fault("the years of the growth are not 1984 to 2025")
    forcing = read("extract", "forcing.csv")
    if [int(r["year"]) for r in forcing] != list(range(1979, 2026)):
        fault("the years of the forcing are not 1979 to 2025")
    base = next(float(r["all_W_per_m2"]) for r in forcing if r["year"] == "1990")
    for r in forcing:
        total = float(r["all_W_per_m2"])
        parts = sum(float(r[k + "_W_per_m2"]) for k in ("co2", "ch4", "n2o", "cfcs", "hcfcs", "hfcs"))
        if abs(parts - total) > 0.004:
            fault(f"{r['year']}: the gases give {parts:.3f} and the sum is {total:.3f}")
        if abs(total / base - float(r["index_1990_is_1"])) > 0.002:
            fault(f"{r['year']}: the index is {r['index_1990_is_1']} and not {total / base:.3f}")
    g = growth()
    late = sum(g[y] for y in range(2023, 2026)) / 3
    print(f"methane: mean of 2010 to 2019 {mean_amount(2010, 2019):.0f} ppb, growth of 2023 to 2025 {late:.1f} ppb a year; forcing of 2025 {forcing[-1]['all_W_per_m2']} W/m2")
    if round(mean_amount(2010, 2019), -1) != 1830:
        fault("the mean of methane over 2010 to 2019 is not near 1830 ppb")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    text = {}
    for name, url in PAGES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, encoding="utf-8", errors="replace") as f:
            text[name] = " ".join(html.unescape(re.sub(r"<[^>]*>", " ", f.read())).split())
    for name, file, start in (("methane.html", "methane-growth.csv", "Annual Increase in Globally"), ("index.html", "forcing.csv", "Table 2.")):
        table = text[name][text[name].find(start):]
        gone = [r["year"] for r in read("extract", file) if " ".join(r.values()) not in table]
        print(f"{file}: {len(gone)} of {len(read('extract', file))} rows are not on the page as we read them" + (": " + ", ".join(gone) if gone else ""))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
