#!/usr/bin/env python3
"""Acrylamide and sugars of twenty varieties of potato from two fields (Muttucumaru and others 2017), as one row for each sample.

usage:
  python3 -I fetch.py --check    check the table, without the network
  python3 -I fetch.py DIR        get the full text into DIR, take the table out again and compare it with extract/potatoes.csv

Source: Table 2b in the open full text of Europe PMC, PMC5119237. Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5119237/fullTextXML"
SAMPLES = (("Doncaster", "2"), ("Doncaster", "6"), ("Woburn", "2"), ("Woburn", "6"))
COLUMNS = ("acrylamide_ug_per_kg", "glucose_mmol_per_kg", "fructose_mmol_per_kg", "reducing_sugars_mmol_per_kg")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "potatoes.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    names = list(dict.fromkeys(r["variety"] for r in rows))
    if len(rows) != 80 or len(names) != 20:
        fault("want eighty rows and twenty varieties")
    for k, r in enumerate(rows):
        if (r["site"], r["months"]) != SAMPLES[k % 4]:
            fault(f"row {k + 1}: the site or the months are not in order")
        glucose, fructose, total = (float(r[c]) for c in COLUMNS[1:])
        if abs(glucose + fructose - total) > 0.05 * total:
            fault(f"row {k + 1}: glucose and fructose are far from the sum")
    for site, months in SAMPLES:
        part = sorted((float(r[COLUMNS[0]]), r["variety"]) for r in rows if (r["site"], r["months"]) == (site, months))
        print(f"{site:10}{months} months  {part[0][1]} {part[0][0]:.0f} to {part[-1][1]} {part[-1][0]:.0f}, factor {part[-1][0] / part[0][0]:.1f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "PMC5119237.xml")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        raw = f.read()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f)}
    if hashlib.sha256(raw).hexdigest() != want.get("PMC5119237.xml"):
        print("note: the file is not the one of 2026-12-28")
    found = {}
    for row in re.findall(r"<tr.*?</tr>", raw.decode("utf-8"), re.S):
        cells = [html.unescape(re.sub(r"<[^>]*>", "", c)).strip() for c in re.findall(r"<td.*?</td>", row, re.S)]
        try:
            values = [float(c) for c in cells[-16:]]
        except ValueError:
            continue
        if len(values) == 16 and len(cells) > 16 and values[0] > 1000:
            found[cells[-17]] = values
    for k, r in enumerate(table()):
        values = found.get(r["variety"])
        if values is None or any(float(r[c]) != values[4 * j + k % 4] for j, c in enumerate(COLUMNS)):
            fault(f"row {k + 1}, {r['variety']}: not the numbers of the paper")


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
