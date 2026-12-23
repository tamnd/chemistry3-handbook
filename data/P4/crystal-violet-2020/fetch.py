"""Fetch the source of the data set crystal-violet-2020 and check the numbers.

N. Salahudeen and A. A. Rasheed, "Kinetics and thermodynamics of hydrolysis of crystal violet at ambient and below ambient
temperatures", Scientific Reports 10, 21929 (2020), doi:10.1038/s41598-020-78937-4, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the page of Table 1 to DIR, read the table, compare it with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/rate-constants.csv from the table

The address is the page of Table 1 at the journal. Date of the first download: 2026-12-23.

The checks: the two orders in hydroxide that the paper prints, 0.76 at 21 degrees and 0.62 at 6 degrees, follow from the
constants, and so do the "36.5 percent" and "29 percent" of its text.
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request

URL = "https://www.nature.com/articles/s41598-020-78937-4/tables/1"
PAGE = "table-1.html"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "rate-constants.csv")
HEAD = "temperature_C,hydroxide_mol_per_L,k_per_min"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read_table(path):
    """Table 1 of the paper as the text of the extract, one row for each mixture, the thin hydroxide first."""
    with open(path, encoding="utf-8") as f:
        table = re.search(r"<table.*?</table>", f.read(), re.S).group(0)
    rows = []
    for row in re.findall(r"<tr>(.*?)</tr>", table, re.S):
        cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, re.S)
        rows.append([html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in cells])
    lines = [HEAD]
    for column, temperature in enumerate(rows[0][1:], 1):
        for r in reversed(rows[2:]):
            if r[column] != "Not determined":
                lines.append(f"{temperature},{r[0]},{r[column]}")
    return "\n".join(lines) + "\n"


def check():
    with open(OUT, encoding="utf-8") as f:
        k = {(float(r["temperature_C"]), float(r["hydroxide_mol_per_L"])): float(r["k_per_min"]) for r in csv.DictReader(f)}
    if len(k) != 5:
        fault(f"{len(k)} rows, want 5")
        return
    for t, want in ((21, 0.76), (6, 0.62)):
        order = math.log(k[t, 0.024] / k[t, 0.016]) / math.log(0.024 / 0.016)
        if abs(order - want) > 0.0051:
            fault(f"the order in hydroxide at {t} degrees is {order:.3f}, and the paper has {want}")
    if abs(1 - k[21, 0.008] / k[21, 0.016] - 0.365) > 0.001 or abs(k[6, 0.024] / k[6, 0.016] - 1 - 0.29) > 0.006:
        fault("the percentages of the text do not follow from the table")
    print("5 rows; the orders in hydroxide of the paper, 0.76 and 0.62, follow from them")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    text = read_table(path)
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract is not Table 1 of the paper")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
