"""Fetch the source of the data set morse-1914 and check the numbers.

H. N. Morse, The Osmotic Pressure of Aqueous Solutions, Carnegie Institution of Washington, Publication 198 (1914).

usage:
  python3 -I fetch.py DIR       download the text layer of the scan to DIR, then check the numbers with it and alone
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the images of pages 104, 107 and 184. The text layer was made by another program, so it is
a second reading. Date of the first download: 2026-12-23.

The checks:
  * Table 60: in each column the pressure rises with the strength, and the pressure for each mole is smooth;
  * Table 7: the volume rises by 20.5 to 20.8 cm3 for each 0.1 mol of sugar;
  * Table 8: the lowering for each mole is the printed one, 1.95 to 2.07 K for cane sugar and 1.91 to 1.92 K for glucose;
  * with DIR: each number of the three files is in the text layer, near the table that it comes from.
"""

import csv
import hashlib
import os
import sys
import urllib.request

ITEM = "osmoticpressureo00morsuoft"
TEXT = ITEM + "_djvu.txt"
URL = f"https://archive.org/download/{ITEM}/{TEXT}"
HERE = os.path.dirname(os.path.abspath(__file__))
PRINTED = (1.95, 1.96, 1.95, 1.96, 1.97, 1.98, 1.99, 2.02, 2.03, 2.07)      # the third column of Table 8
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(number):
    with open(os.path.join(HERE, "extract", f"table-{number}.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    sixty, seven, eight = table(60), table(7), table(8)
    for t in (sixty, seven, eight):
        if [float(r["molality"]) for r in t] != [i / 10 for i in range(1, 11)]:
            fault("the strengths are not 0.1 to 1.0")
    count = 0
    for name in sixty[0]:
        if name == "molality":
            continue
        got = [(float(r["molality"]), float(r[name])) for r in sixty if r[name]]
        count += len(got)
        each = [p / m for m, p in got]
        if any(b[1] <= a[1] for a, b in zip(got, got[1:])):
            fault(f"Table 60, {name}: the pressure does not rise")
        for i in range(1, len(each) - 1):
            if got[i][0] > 0.25 and abs(each[i - 1] - 2 * each[i] + each[i + 1]) > 0.35:
                fault(f"Table 60, {name}, {got[i][0]}: the pressure for each mole jumps")
    volume = [float(r["solution_cm3"]) for r in seven]
    if any(not 20.5 <= b - a <= 20.8 for a, b in zip([1000.13] + volume, volume)):
        fault("Table 7: a step of the volume is not 20.5 to 20.8 cm3")
    for r, want in zip(eight, PRINTED):
        m = float(r["molality"])
        if abs(float(r["cane_sugar_K"]) / m - want) > 0.0065 or not 1.904 <= float(r["glucose_K"]) / m <= 1.9301:
            fault(f"Table 8, {m}: the lowering for each mole is not the printed one")
    print(f"{count} pressures, {len(volume)} volumes, {2 * len(eight)} lowerings")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, TEXT)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if hashlib.sha256(data).hexdigest() != want[TEXT]:
        print("note: the text layer is not the file of 2026-12-23")
    text = data.decode("utf-8", "replace")
    for number, title in ((60, "Mean  osmotic  pressures  between"), (7, "Volume  of  weight-normal  solutions  of  cane"),
                          (8, "Depression  of  the  freezing-points")):
        start = text.find(title)
        words = text[start:start + 9000].replace("  .  ", ".").split()
        lost = [v for r in table(number) for k, v in r.items() if v and k != "molality" and v not in words
                and f"({v})" not in words]
        if lost:
            fault(f"Table {number}: the text layer has no {' '.join(lost)}")
        print(f"Table {number}: {len(lost)} numbers are not in the text layer")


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
