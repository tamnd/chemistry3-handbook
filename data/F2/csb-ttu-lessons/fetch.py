#!/usr/bin/env python3
"""Fourteen facts of the Chemical Safety Board's case study 2010-05-I-TX (2011): check the list and our sorting.

usage:
  python3 -I fetch.py DIR       download the report to DIR and compare its checksum, look for each fact on its page, then check the list
  python3 -I fetch.py --check   check the list only, without the network

The look at the pages needs the program pdftotext.
"""

import csv
import hashlib
import os
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "CSB_Study_TTU_.pdf": "https://www.csb.gov/assets/1/20/CSB_Study_TTU_.pdf",
}
# a few words of the report that stand on the page of each fact
WORDS = {
    1: "verbally communicated", 2: "aware of a strict 100 milligram limit", 3: "did not receive any formal training", 4: "were not consulted",
    5: "were not dated", 6: "No formal hazard evaluation", 7: "was a personal choice", 8: "no written restrictions", 9: "primarily on experimental results",
    10: "were not consistently reviewed", 11: "two previous incidents had occurred", 12: "was not reported to anyone outside", 13: "remedial actions were often not taken",
    14: "no direct communication link",
}
COUNTS = {0: 4, 1: 3, 2: 1, 3: 1, 4: 2, 5: 2, 6: 1}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    facts, sorting, slices = table("facts"), table("our-sorting"), table("slices")
    numbers = list(range(1, 15))
    for name, rows in (("facts", facts), ("our-sorting", sorting)):
        if [int(r["number"]) for r in rows] != numbers:
            fault(f"{name}: the numbers do not run from 1 to 14")
    pages = [int(r["page"]) for r in facts]
    if pages != sorted(pages) or not 1 <= pages[0] <= pages[-1] <= 23:
        fault("facts: the pages do not rise, or are not in the report")
    count = {int(r["slice"]): 0 for r in slices}
    for r in sorting:
        count[int(r["slice"])] += 1
    if count != COUNTS:
        fault(f"our-sorting: the counts are {count}")
    for r in slices:
        print(f"{r['slice']}, {r['name']}: {count[int(r['slice'])]}")
    print(f"the headline tells {count[6]} of {len(facts)} facts, {100 * count[6] / len(facts):.0f} percent")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-23; compare the facts by eye")
        text = subprocess.run(["pdftotext", path, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
        pages = [" ".join(p.split()) for p in text.split("\f")]
        for r in table("facts"):
            if WORDS[int(r["number"])] not in pages[int(r["page"]) - 1]:
                fault(f"fact {r['number']}: its words are not on page {r['page']}")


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
