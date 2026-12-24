#!/usr/bin/env python3
"""The study of six cities of the United States: people, deaths and fine particles in two periods, typed from a paper.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the page of the paper into DIR, look for each number in it, then check

Source: Laden, Schwartz, Speizer and Dockery 2006, Tables 1 and 2, https://pmc.ncbi.nlm.nih.gov/articles/PMC2662950/, read on
2026-12-24.
"""

import csv
import html
import os
import re
import sys
import urllib.request

URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC2662950/"
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read():
    with open(os.path.join(HERE, "extract", "cities.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """The sums and the rates that the table prints, again from its own numbers."""
    rows = read()
    for period, deaths, years in (("1974 to 1989", 1364, 104243), ("1990 to 1998", 1368, 54735)):
        part = [r for r in rows if r["period"] == period]
        got = sum(int(r["deaths"]) for r in part), sum(int(r["person_years"]) for r in part)
        print(f"{period}: {got[0]} deaths in {got[1]} years of life")
        if got[0] != deaths or got[1] != years:
            fault(f"{period}: the paper has {deaths} deaths and {years} years of life")
        for r in part:
            if abs(1000 * int(r["deaths"]) / int(r["person_years"]) - float(r["deaths_per_1000"])) > 0.051:
                fault(f"{r['city']}, {period}: the rate does not fit")
            if r["low"] != "nan" and not float(r["low"]) < float(r["rate_ratio"]) < float(r["high"]):
                fault(f"{r['city']}, {period}: the ratio is not in its range")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "PMC2662950.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8", errors="replace") as f:
        text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", f.read())).split())
    for r in read():
        for name in ("person_years", "deaths", "deaths_per_1000", "PM25_ug_m3", "rate_ratio", "low", "high"):
            want = f"{int(r[name]):,}" if name == "person_years" else r[name]
            if want != "nan" and want not in text:
                fault(f"{r['city']}, {r['period']}: {want} is not in the page")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
