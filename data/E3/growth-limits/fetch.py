#!/usr/bin/env python3
"""The lowest water activity for the growth of bacteria, and the water activity of twelve foods.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the two files of the agency into DIR, look for the numbers in their text, then check

The second needs the program pdftotext (poppler). The extract was typed by hand.
Source: U.S. Food and Drug Administration, Appendix 4 of the fish guide (2011) and Inspection Technical Guide 39 (1984).
Date of the first download: 2026-12-27.
"""

import csv
import html
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {
    "limits.pdf": "https://www.fda.gov/media/80390/download",
    "foods.html": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-technical-guides/water-activity-aw-foods",
}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    if len(rows("limits.csv")) != 15 or len(rows("foods.csv")) != 12:
        fault("a row is missing")
    for name, column in (("limits.csv", "lowest_water_activity"), ("foods.csv", "water_activity")):
        for r in rows(name):
            if not 0.5 < float(r[column]) < 1:
                fault(f"{name}: {r}")
    lowest = min(float(r["lowest_water_activity"]) for r in rows("limits.csv"))
    for r in rows("foods.csv"):
        above = sum(float(q["lowest_water_activity"]) <= float(r["water_activity"]) for q in rows("limits.csv"))
        print(f"{r['food']:22}{r['water_activity']:>6}  {above:2} limits at or below it")
    print("the lowest limit of a bacterium in the table:", lowest)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
    text = subprocess.run(["pdftotext", "-layout", os.path.join(out, "limits.pdf"), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    for r in rows("limits.csv"):
        if not re.search(r"\s" + re.escape(r["lowest_water_activity"]) + r"\s", text):
            fault(f"limits.pdf: {r['microbe']} {r['lowest_water_activity']}")
    with open(os.path.join(out, "foods.html"), encoding="utf-8", errors="replace") as f:
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", f.read()))).lower()
    for r in rows("foods.csv"):
        if r["source"] == "itg39" and not re.search(re.escape(r["food"]) + r"[^.]{0,30}" + re.escape(r["water_activity"]), text):
            fault(f"foods.html: {r['food']} {r['water_activity']}")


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
