#!/usr/bin/env python3
"""The lowest water activity, the lowest pH and the lowest and highest temperature for the growth of bacteria.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the file of the agency into DIR, look for the numbers in its text, then check

The second needs the program pdftotext (poppler). The extract was typed by hand.
Source: U.S. Food and Drug Administration, Appendix 4 of the fish guide (2011), Table A-1.
Date of the first download: 2026-12-27.
"""

import csv
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.fda.gov/media/80390/download"
COLUMNS = ("lowest_water_activity", "lowest_ph", "lowest_temperature_c", "highest_temperature_c")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "limits.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    if len(rows()) != 14:
        fault("a row is missing")
    for r in rows():
        a, p, low, high = (float(r[k]) for k in COLUMNS)
        if not (0.8 < a < 1 and 3 < p < 6 and -2 < low < high < 60):
            fault(f"limits.csv: {r}")
    for k in COLUMNS[:3]:
        first = min(rows(), key=lambda r: float(r[k]))
        print(f"{k:24}{first[k]:>6}  {first['microbe']}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "limits.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    table = [re.split(r"\s{2,}", line.strip()) for line in text.replace("\u2212", "-").splitlines()]
    for r in rows():
        want = [r[k] for k in COLUMNS]
        if not any(all(w in line for w in want[:2]) for line in table):
            fault(f"limits.pdf, water activity and pH: {r}")
        for w in want[2:]:
            if not re.search(r"(?<![\d.])" + re.escape(w) + r"(?![\d.])", text.replace("\u2013", "-")):
                fault(f"limits.pdf, temperature: {r['microbe']} {w}")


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
