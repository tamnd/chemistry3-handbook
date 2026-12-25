#!/usr/bin/env python3
"""How fast three PFAS leave the blood of 26 persons.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the page of the paper into DIR, look for each row in its text, then check

The extract was read out of Table 2 of the paper by a program.
Source: Olsen and others, Environmental Health Perspectives 115 (2007) 1298-1305, doi 10.1289/ehp.10009.
Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import html
import os
import re
import statistics
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC1964923/"
# the arithmetic mean, the median and the range that the paper prints, in years
PRINTED = {"pfos": (5.4, 4.6, 2.4, 21.7), "pfhxs": (8.5, 7.1, 2.2, 27.0), "pfoa": (3.8, 3.4, 1.5, 9.1)}

faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def page(folder, name, url):
    """The text of one page: the cells of a table have one space between them."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        body = f.read()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {n: digest for digest, n in (line.split() for line in f if line.strip())}
    if hashlib.sha256(body).hexdigest() != want.get(name):
        print(f"note: {name} is not byte for byte the file that we read; a page changes, so the numbers are looked for in its text")
    text = html.unescape(re.sub(r"<[^>]+>", " ", body.decode("utf-8", "replace")))
    return re.sub(r"\s+", " ", text)

def check():
    table = rows("persons.csv")
    if len(table) != 26:
        fault(f"{len(table)} persons")
    for name, printed in PRINTED.items():
        years = [float(r[name + "_half_life_years"]) for r in table]
        ours = (statistics.mean(years), statistics.median(years), min(years), max(years))
        print(f"{name}: mean {ours[0]:.2f}, median {ours[1]:.2f}, from {ours[2]} to {ours[3]} years")
        if any(abs(a - b) > 0.06 for a, b in zip(ours, printed)):
            fault(f"{name}: the paper prints {printed}")
        for r in table:
            if abs(float(r[name + "_half_life_days"]) / 365.25 - float(r[name + "_half_life_years"])) > 0.11:
                fault(f"person {r['person']}, {name}: the days and the years do not agree")
            if float(r[name + "_last_ng_per_ml"]) >= float(r[name + "_first_ng_per_ml"]):
                fault(f"person {r['person']}, {name}: it does not fall")


def fetch(out):
    text = page(out, "PMC1964923.html", URL).replace(",", "")
    for r in rows("persons.csv"):
        if " " + " ".join(r.values()) + " " not in text:
            fault(f"person {r['person']}: the row is not in the page")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
