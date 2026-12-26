#!/usr/bin/env python3
"""Pairs of bald eagles in the 48 states of the United States between Canada and Mexico.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the two texts into DIR, look for each number in them, then check

The second needs the program pdftotext (poppler). The extract was typed by hand from the two texts.
Source: rules and notices of the U.S. Fish and Wildlife Service, 60 FR 36000 (1995) and 71 FR 8238 (2006).
Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import html
import math
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RULE = "https://www.animallaw.info/administrative/us-eagle-endangered-and-threatened-species-bald-eagle-reclassification-final-rule"
NOTICE = "https://www.govinfo.gov/content/pkg/FR-2006-02-16/pdf/06-1442.pdf"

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
    last = (0, 0)
    for r in rows("pairs.csv"):
        here = (int(r["year"]), int(r["pairs"]))
        if here[0] <= last[0] or here[1] <= last[1]:
            fault(f"{here[0]}: order")
        last = here
    pairs = {int(r["year"]): int(r["pairs"]) for r in rows("pairs.csv")}
    growth = (pairs[1994] / pairs[1974]) ** (1 / 20) - 1
    print(f"1974 to 1994: {100 * growth:.1f} percent in a year, doubled in {math.log(2) / math.log(1 + growth):.1f} years")


def fetch(out):
    rule = page(out, "rule-1995.html", RULE)
    page(out, "notice-2006.pdf", NOTICE)
    text = subprocess.run(["pdftotext", "-layout", os.path.join(out, "notice-2006.pdf"), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    for r in rows("pairs.csv"):
        if r["source"] == "rule of 1995" and not re.search(r["year"] + r"\.+ ?" + r["pairs"] + r"\b", rule):
            fault(r["year"] + ": not in the rule of 1995")
        if r["source"] == "notice of 2006" and f"{int(r['pairs']):,}" not in text:
            fault(r["year"] + ": not in the notice of 2006")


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
