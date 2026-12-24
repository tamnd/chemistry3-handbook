#!/usr/bin/env python3
"""The 21 relative weights that John Dalton printed in 1805, and the 14 of his notebook of 6 September 1803.

usage:
  python fetch.py --check     add the simple weights again and compare them with the two tables, without the network
  python fetch.py FOLDER      get the transcription of the paper into FOLDER, and look for the 21 lines in it

The notebook was read in the book of Roscoe and Harden, and this program does not read it.
"""

import csv
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://web.lemoyne.edu/giunta/dalton52.html"
# lines whose printed weight is not the sum of the simple weights
SLIPS = {"nitrous gas": -0.4, "nitrous oxide": -0.2}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name, weight, slips, digits in (
        ("table-1803", "weight_printed", SLIPS, 1),
        ("notebook-6-september-1803", "weight_in_the_notebook", {}, 2),
    ):
        table = rows(name)
        simple = {r["atoms_read_by_us"]: float(r[weight]) for r in table if len(r["atoms_read_by_us"]) == 1}
        exact = 0
        for r in table:
            label = r[list(r)[1]]
            total = sum(simple[a] for a in r["atoms_read_by_us"].split())
            if abs(total - float(r["sum_of_the_simple_weights"])) > 0.0051:
                fault(f"{name}, {label}: the sum is {total:.2f}")
            # the notebook has two sums with one digit after the point
            places = len(r[weight].partition(".")[2])
            gap = float(r[weight]) - round(total + 1e-9, min(places, digits))
            if abs(gap - slips.get(label, 0)) > 0.001:
                fault(f"{name}, {label}: printed {r[weight]}, sum {total:.2f}")
            exact += abs(gap) < 0.001 and " " in r["atoms_read_by_us"]
        print(f"{name}: {len(table)} lines, {len(simple)} simple weights, {exact} sums that fit")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    ask = urllib.request.Request(PAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=60).read()
    with open(os.path.join(folder, "dalton52.html"), "wb") as f:
        f.write(data)
    text = html.unescape(re.sub(r"<[^>]+>", " ", data.decode("utf-8", "replace")))
    text = re.sub(r"\s+", " ", text).lower()
    for r in rows("table-1803"):
        words = r["name_in_the_paper"] + " " + r["weight_printed"]
        if words not in text:
            fault(f"the page does not have: {words}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
