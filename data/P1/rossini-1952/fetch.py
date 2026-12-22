"""Fetch the sources of the data set rossini-1952 and check the numbers.

F. D. Rossini and co-authors, Selected Values of Chemical Thermodynamic Properties, Circular 500 of the National Bureau of
Standards (1952), Series II, and Selected Values of Properties of Hydrocarbons, Circular 461 (1947), Tables 1m to 4m.

usage:
  python3 -I fetch.py DIR       download both books to DIR (100 MB) and compare them with SHA256SUMS
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-22.

The books are scans, and the letters that a program reads out of them have many faults. So the numbers were typed from the
pictures of the pages, and 23 of the rows a second time. The check uses that the books print each value twice: the
temperature in kelvin and in degrees Celsius, and the heat of boiling and the entropy, which is the heat over the
temperature. In 1952 the zero of Celsius was taken as 273.16 K.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/"
BOOKS = ("nbscircular500.pdf", "nbscircular461.pdf")
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(*name):
    with open(os.path.join(HERE, *name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = rows("extract", "boiling-points.csv")
    for r in table:
        whole = "." not in r["T_K"]
        if abs(float(r["T_K"]) - float(r["t_C"]) - 273.16) > (0.5 if whole else 0.07):
            fault(f"{r['name']}: {r['T_K']} K is not {r['t_C']} degrees Celsius")
    first = {r["formula"]: r for r in table}
    again = rows("extract", "entropies.csv")
    for r in again:
        a = first[r["formula"]]
        if (a["T_K"], a["t_C"]) != (r["T_K"], r["t_C"]):
            fault(f"{r['formula']}: the two typed values differ")
        if a["dH_kcal_mol"]:
            s = float(a["dH_kcal_mol"]) / float(a["T_K"]) * 1000
            if abs(s - float(r["dS_cal_mol_K"])) > 0.005 * s + 0.05:
                fault(f"{r['formula']}: the heat over the temperature is {s:.2f}, and the book has {r['dS_cal_mol_K']}")
    print(f"{len(table)} rows, {len(again)} of them typed twice")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name in BOOKS:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SITE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set")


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
