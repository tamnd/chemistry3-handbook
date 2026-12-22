#!/usr/bin/env python3
"""Three retention factors on silica, Pyka-Pająk and others, 2018: get the paper and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the text of the paper to DIR, compare its checksum and look for the three values in it
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "PMC6320878.xml"
ADDRESS = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6320878/fullTextXML"
SHORT = {"ascorbic acid": "AA", "salicylic acid": "SA", "acetylsalicylic acid": "ASA"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the paper."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def table():
    with open(os.path.join(HERE, "extract", "rf.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    if [r["substance"] for r in rows] != list(SHORT):
        fault("the table should have the rows " + ", ".join(SHORT))
    for r in rows:
        if not 0 < float(r["plus_minus"]) < float(r["rf"]) < 1:
            fault(r["substance"] + ": not a retention factor")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(name + ": the checksum differs")
    print(f"rf: {len(rows)} rows")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAPER)
    if not os.path.exists(path):
        request = urllib.request.Request(ADDRESS, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()[PAPER]:
        fault(PAPER + " is not the file of 2026-12-23; compare the numbers by eye")
    with open(path, encoding="utf-8") as f:
        text = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", f.read()))
    for r in table():
        value = f"RF({SHORT.get(r['substance'])})={r['rf']}±{r['plus_minus']}"
        if value not in text:
            fault(f"{r['substance']}: the paper does not have {value}")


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
