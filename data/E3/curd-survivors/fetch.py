#!/usr/bin/env python3
"""How fast two bacteria die in warm curd: ten rates from two tables of an open paper.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the open text of the paper into DIR, look for each row in it, then check

The extract was typed by hand.
Source: Marquez-Gonzalez and colleagues 2022, doi 10.1155/2022/2507867, Tables 2 and 3, CC BY 4.0.
Date of the first download: 2026-12-27.
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9262580/fullTextXML"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "rates.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def z_value(points):
    """The z value of the straight line of log10 D against the temperature."""
    n = len(points)
    mx, my = sum(t for t, _ in points) / n, sum(y for _, y in points) / n
    return -sum((t - mx) ** 2 for t, _ in points) / sum((t - mx) * (y - my) for t, y in points)


def check():
    if len(rows()) != 10:
        fault("a row is missing")
    for r in rows():
        if abs(-1 / float(r["rate_per_min"]) - float(r["d_min"])) > 0.011:
            fault(f"D is not one over the rate: {r}")
    for name in ("Salmonella enterica", "Listeria monocytogenes"):
        points = [(float(r["temperature_c"]), math.log10(float(r["d_min"]))) for r in rows() if r["microbe"] == name]
        print(f"{name:24} z from five values {z_value(points):.1f}, without 48 degrees {z_value(points[1:]):.1f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "paper.xml")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", f.read()))).replace("\u2212", "-")
    for r in rows():
        want = [r["temperature_c"], r["rate_per_min"], "\u00b1", r["rate_sd"], r["d_min"], r["r_squared"], r["se_of_fit"]]
        if not re.search(r"\s*".join(map(re.escape, want)), text):
            fault(f"paper.xml: {r}")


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
