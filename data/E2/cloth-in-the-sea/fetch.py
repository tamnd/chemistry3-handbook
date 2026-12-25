#!/usr/bin/env python3
"""How long eight kinds of cloth lasted in the sea, and how much of each became carbon dioxide.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the page of the paper into DIR, look for each row in its text, then check

The extract was typed by hand from Table 2 of the paper.
Source: Royer and others, PLoS ONE 18 (2023) e0284681, doi 10.1371/journal.pone.0284681, licence CC BY 4.0.
Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC10208507/"
LONGEST = (231, 196)  # days of the experiment at the surface and on the sea floor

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
    table = rows("cloth.csv")
    for r in table:
        gone = r["surface_days"] != ""
        if gone != (r["made_from"] == "cellulose"):
            fault(f"{r['fabric']}: gone or not")
        if gone and (float(r["surface_days"]) > LONGEST[0] or float(r["seafloor_days"]) > LONGEST[1]):
            fault(f"{r['fabric']}: longer than the experiment")
    days = [float(r["surface_days"]) for r in table if r["surface_days"]]
    print(f"cellulose at the surface: mean {sum(days) / len(days):.1f} days")


def fetch(out):
    text = page(out, "PMC10208507.html", URL)
    for r in rows("cloth.csv"):
        cells = [r[k] for k in list(r)[2:]]
        cells = [c or ("NA" if r["surface_days"] else "ND") for c in cells]
        if " ".join(cells) not in text:
            fault(f"{r['fabric']}: the row is not in the page")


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
