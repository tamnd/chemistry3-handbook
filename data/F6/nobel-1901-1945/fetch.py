#!/usr/bin/env python3
"""The Nobel Prizes in Chemistry from 1901 to 1945, from the open interface of the Nobel Foundation.

usage:
  python fetch.py --check     check the table, without the network
  python fetch.py FOLDER      get the list again into FOLDER, and compare it with the table
"""

import collections
import csv
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "laureates-chemistry.json"
URL = "https://api.nobelprize.org/2.1/laureates?limit=300&nobelPrizeCategory=che"
NO_PRIZE = [1916, 1917, 1919, 1924, 1933, 1940, 1941, 1942]
WORK = {"Germany": 19, "United Kingdom": 6, "France": 6, "Sweden": 4, "USA": 3, "Switzerland": 3, "Austria": 1, "Finland": 1}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "laureates.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    years = collections.defaultdict(list)
    for r in rows:
        years[int(r["prize_year"])].append(1 if r["share"] == "1" else 0.5 if r["share"] == "1/2" else 0)
    if len(rows) != 43:
        fault(f"{len(rows)} people and not 43")
    if any(sum(v) != 1 for v in years.values()):
        fault("the shares of a year do not add to one prize")
    if [y for y in range(1901, 1946) if y not in years] != NO_PRIZE:
        fault("the years without a prize are not the eight that we know")
    women = [r["name"] for r in rows if r["gender"] == "female"]
    if women != ["Marie Curie", "Irène Joliot-Curie"]:
        fault(f"the women are {women}")
    if collections.Counter(r["work_country"] for r in rows) != WORK:
        fault("the countries of work do not add up")
    print(f"{len(rows)} people in {len(years)} years, {len(women)} of them women")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    ask = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    raw = urllib.request.urlopen(ask, timeout=120).read()
    with open(os.path.join(out, SOURCE), "wb") as f:
        f.write(raw)
    found = set()
    for person in json.loads(raw)["laureates"]:
        for prize in person["nobelPrizes"]:
            if prize["category"]["en"] == "Chemistry" and int(prize["awardYear"]) <= 1945:
                found.add((prize["awardYear"], person["knownName"]["en"], person["gender"], prize["portion"], prize["affiliations"][0]["country"]["en"]))
    ours = {(r["prize_year"], r["name"], r["gender"], r["share"], r["work_country"]) for r in table()}
    for r in sorted(found ^ ours):
        fault(f"only in one of the two lists: {r}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
