"""Fetch the source of the data set zawidzki-1900 and check the numbers.

J. v. Zawidzki, "Über die Dampfdrucke binärer Flüssigkeitsgemische", Zeitschrift für Physikalische Chemie 35, 129-203
(1900), doi:10.1515/zpch-1900-3514.

usage:
  python3 -I fetch.py DIR       download the four pages of the scan to DIR and check them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images, so the program cannot read them from the scan. The scan is there for a person
who wants to compare. Date of the first download: 2026-12-23.

The checks:
  * in each row the two parts of the pressure add up to the total;
  * in Tables 28 to 30 the part of the first substance is the total times its share in the vapour, as the author computed it;
  * in Table 39 the computed columns follow from the equation of the paper with its two constants, and each row is the mean
    of rows of Table 29.
The one number that does not fit is in KNOWN. The extract keeps the printed number.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

ITEM = "https://archive.org/download/sim_zeitschrift_physikalische_chemie_1900_35/page/"
PAGES = ("n163.jpg", "n164.jpg", "n165.jpg", "n186.jpg")          # pages 154, 155, 156 and 177
HERE = os.path.dirname(os.path.abspath(__file__))
CHLOROFORM, ACETONE = 293.1, 344.5                                # mmHg, the pure liquids of Table 29
A2, A3 = -2.434, 1.478                                            # the constants under Table 39
KNOWN = {
    (39, 4): "x is 0.2630 in print; runs 8 and 9 of Table 29 have 0.2657 and 0.2704, and their mean is 0.2680",
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(number):
    with open(os.path.join(HERE, "extract", f"table-{number}.csv"), encoding="utf-8") as f:
        return [{k: float(v) if v else None for k, v in row.items()} for row in csv.DictReader(f)]


def check():
    count = 0
    for number in (28, 29, 30, 39):
        for i, r in enumerate(table(number), 1):
            count += 1
            if abs(r["p1_mmHg"] + r["p2_mmHg"] - r["total_mmHg"]) > 0.11:
                fault(f"Table {number}, row {i}: the two parts do not add up to the total")
            if number != 39 and r["y_percent"] is not None and abs(r["y_percent"] * r["total_mmHg"] / 100 - r["p1_mmHg"]) > 0.25:
                fault(f"Table {number}, row {i}: the part of the first substance does not follow from the vapour")
    runs, worst = [r for r in table(29) if r["y_percent"] is not None], 0
    for i, r in enumerate(table(39), 1):
        x, z = r["x"], 1 - r["x"]
        first = CHLOROFORM * x * math.exp(A2 / 2 * z**2 + A3 / 3 * z**3)
        second = ACETONE * z * math.exp((A2 + A3) / 2 * x**2 - A3 / 3 * x**3)
        off = max(abs(first - r["p1_calc_mmHg"]), abs(second - r["p2_calc_mmHg"]))
        worst = max(worst, off)
        if off > 0.45:
            fault(f"Table 39, row {i}: the computed columns do not follow from the equation")
        near = [q["x_percent"] / 100 for q in runs if abs(q["p1_mmHg"] - r["p1_mmHg"]) < 1.8]
        fits = min(near) - 1e-4 <= x <= max(near) + 1e-4
        if fits == ((39, i) in KNOWN):
            fault(f"Table 39, row {i}: x = {x} and the runs {near}")
    print(f"{count} rows; the computed columns of Table 39 follow from its equation within {worst:.2f} mmHg")
    print(f"{len(KNOWN)} number of the paper is known not to fit; see KNOWN")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for page in PAGES:
        path = os.path.join(out, page)
        if not os.path.exists(path):
            request = urllib.request.Request(ITEM + page, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        if sha256(path) != want[page]:
            fault(f"{page} is not the image that was read for this data set; compare the tables by eye")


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
