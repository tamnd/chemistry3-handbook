#!/usr/bin/env python3
"""A normal 15 July at two airports in California, hour by hour.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the source into FOLDER, check its sum, and compare it with extract/
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


PAGE = ("https://www.ncei.noaa.gov/access/services/data/v1?dataset=normals-hourly-1991-2020&stations={}&startDate=0001-07-15"
        "&endDate=0001-07-15&dataTypes=HLY-TEMP-NORMAL&includeStationName=true&includeStationLocation=1&units=metric&format=csv")
URLS = {"san-diego.csv": PAGE.format("USW00023188"), "imperial.csv": PAGE.format("USW00003144")}


def check():
    rows = read("hours.csv")
    if [int(r["hour"]) for r in rows] != list(range(24)):
        fault("not 24 hours in order")
    for column, low, high in (("san_diego_C", 19.3, 23.0), ("imperial_C", 26.7, 41.2)):
        t = [float(r[column]) for r in rows]
        if (min(t), max(t)) != (low, high):
            fault(f"{column}: from {min(t)} to {max(t)}")
        if max(abs(a - b) for a, b in zip(t, t[1:] + t[:1])) > 2.6:
            fault(f"{column}: a jump from one hour to the next")
        print(f"{column}: from {min(t)} to {max(t)} degrees Celsius")


def compare(out):
    rows = read("hours.csv")
    for name, column in (("san-diego.csv", "san_diego_C"), ("imperial.csv", "imperial_C")):
        with open(os.path.join(out, name), newline="", encoding="utf-8") as f:
            page = [r["HLY-TEMP-NORMAL"].strip() for r in csv.DictReader(f)]
        if page != [r[column] for r in rows]:
            fault(f"{column}: not the numbers of the page")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for name, url in URLS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
                f.write(page.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(name + " is not the file that we read")
    compare(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
