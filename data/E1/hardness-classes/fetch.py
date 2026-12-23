#!/usr/bin/env python3
"""Five classes for the hardness of water, from the page of the Drinking Water Inspectorate.

usage:
  python3 -I fetch.py DIR       get the page into DIR and look for the limits in it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.dwi.gov.uk/consumers/learn-more-about-your-water/water-hardness-hard-water/"
PAGE = "water-hardness.html"
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "classes.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    if len(rows) != 5 or rows[-1]["to_mg_per_L"]:
        fault("the table has not five classes with an open end")
    for a, b in zip(rows, rows[1:]):
        if a["to_mg_per_L"] != b["from_mg_per_L"]:
            fault(f"there is a gap between {a['class']} and {b['class']}")
    print("five classes with the limits " + ", ".join(r["to_mg_per_L"] for r in rows[:-1]) + " mg/L")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        words = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", f.read()))).replace("\u2013", "-").lower()
    for r in table():
        low, high = r["from_mg_per_L"], r["to_mg_per_L"]
        limits = f"more than {low}" if not high else f"up to {high}" if low == "0" else f"{low} - {high}"
        if not re.search(re.escape(r["class"]) + r"\W+" + re.escape(limits), words):
            fault(f"the page has no line '{r['class']} {limits}'")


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
