#!/usr/bin/env python3
"""Carbon dioxide for one kilowatt-hour in the parts of the grid of the United States: make extract/grids-2023.csv and check the numbers of the book.

usage:
  python3 -I fetch.py DIR           download the page of the EPA to DIR and compare the table with it
  python3 -I fetch.py --write DIR   the same, and write the table
  python3 -I fetch.py --check       check the numbers of the book only, without the network

The page changes when a new edition comes. Then the comparison fails, and that is no fault of the table.
"""

import csv
import html
import io
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "grids-2023.csv")
URL = "https://www.epa.gov/egrid/summary-data"
POUND = 0.45359237
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(path):
    with open(path, encoding="utf-8") as f:
        page = f.read()
    first = re.search(r"<table.*?</table>", page, flags=re.S).group(0)
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(("region", "co2e_lb_per_mwh", "co2e_kg_per_kwh"))
    for row in re.findall(r"<tr.*?</tr>", first, flags=re.S)[1:]:
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, flags=re.S)]
        w.writerow((cells[0], cells[4], f"{float(cells[4]) * POUND / 1000:.4f}"))
    return text.getvalue()


def check():
    with open(OUT, encoding="utf-8", newline="") as f:
        rows = {r["region"]: (float(r["co2e_lb_per_mwh"]), float(r["co2e_kg_per_kwh"])) for r in csv.DictReader(f)}
    if len(rows) != 28:
        fault(f"{len(rows)} rows, and the page has 27 regions and the whole country")
    for name, (pounds, kilograms) in rows.items():
        if abs(pounds * POUND / 1000 - kilograms) > 6e-5:
            fault(f"{name}: the two columns do not agree")
    for name, want in {"NYUP": 0.110, "CAMX": 0.195, "U.S.": 0.350, "PRMS": 0.702}.items():
        got = rows[name][1]
        print(f"{name}: {got:.4f} kg for 1 kWh, fifty turns of a shirt in a dryer (3.75 kWh) {3.75 * got:.2f} kg")
        if abs(got - want) > 0.0006:
            fault(f"the book says {want} for {name}")
    parts = [r[1] for n, r in rows.items() if n != "U.S."]
    if min(parts) != rows["NYUP"][1] or max(parts) != rows["PRMS"][1]:
        fault("the lowest and the highest region are others")


def main(argv):
    if argv != ["--check"]:
        folder = [a for a in argv if a != "--write"]
        if len(folder) != 1:
            print(__doc__)
            return 2
        path = os.path.join(folder[0], "egrid.html")
        if not os.path.exists(path):
            ask = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
            with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        text = table(path)
        if "--write" in argv:
            with open(OUT, "w", encoding="utf-8") as f:
                f.write(text)
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text:
                fault("extract/grids-2023.csv is not what the page gives today")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
