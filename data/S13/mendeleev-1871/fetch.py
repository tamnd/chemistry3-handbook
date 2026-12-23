#!/usr/bin/env python3
"""Mendeleev's printed table of 1869, his forecasts of 1871, and what was found.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the picture of the table and the scanned text of the book into FOLDER, and check them and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URLS = {
    "Mendeleevs_1869_periodic_table.png": "https://upload.wikimedia.org/wikipedia/commons/b/bb/Mendeleev%27s_1869_periodic_table.png",
    "principleschemi01lawsgoog_djvu.txt": "https://archive.org/download/principleschemi01lawsgoog/principleschemi01lawsgoog_djvu.txt",
}
TYPED = ("forecasts", "table-1869")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name in TYPED:
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings differ")
    rows = table("extract", "table-1869")
    known = [r for r in rows if r["doubt"] != "no element"]
    count = {r["year"]: int(r["count"]) for r in table("extract", "known")}
    if len(known) != count["1869"]:
        fault(f"the table has {len(known)} elements, and known.csv says {count['1869']}")
    if [r["mass_1869"] for r in rows if r["doubt"] == "no element"] != ["45", "68", "70", "180"]:
        fault("the four places with a question mark have other masses")
    for column in "123456":       # down a column the mass never goes down, but for the places that he printed so
        mass = [float(r["mass_1869"]) for r in rows if r["column"] == column]
        falls = [(a, b) for a, b in zip(mass, mass[1:]) if b < a]
        if falls != {"5": [(128, 127)], "6": [(200, 197), (210, 204)]}.get(column, []):
            fault(f"column {column}: the mass falls at {falls}")
    pairs = table("extract", "forecasts")
    for r in pairs:
        off = 100 * (float(r["forecast"]) / float(r["found"]) - 1)
        if abs(off) > 5:
            fault(f"{r['symbol']}, {r['property']}: the forecast is off by {off:.1f} percent")
    years = [int(r["year"]) for r in table("extract", "finds")]
    if years != sorted(years) or {r["symbol"] for r in table("extract", "finds")} != {r["symbol"] for r in pairs}:
        fault("finds.csv and forecasts.csv have other elements")
    print(f"{len(known)} elements in the table of 1869; {len(pairs)} forecasts; the typings are the same")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in URLS.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set; compare the numbers by eye")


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
