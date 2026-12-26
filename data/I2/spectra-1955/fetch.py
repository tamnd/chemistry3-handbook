#!/usr/bin/env python3
"""Three spectra of NBS Letter Circular 1017, 1955: get the circular and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the circular to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = "https://nvlpubs.nist.gov/nistpubs/Legacy/LC/nbslettercircular1017.pdf"
NAME = "nbslettercircular1017.pdf"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    rows = table("absorbance.csv")
    for r in rows:
        a, t = float(r["absorbance"]), float(r["transmittance"])
        # Both numbers are rounded on the page: A in its last digit, T to 0.001.
        half = 0.5 * 10 ** -len(r["absorbance"].split(".")[1])
        if not 10 ** -(a + half) - 0.0011 <= t <= 10 ** -(a - half) + 0.0011:
            fault(f"{r['solution']} at {r['wavelength_nm']} nm: {a} gives {10 ** -a:.4f}, the page has {t}")
    count = {s["solution"]: sum(r["solution"] == s["solution"] for r in rows) for s in table("solutions.csv")}
    if count != {"copper": 49, "cobalt": 49, "chromate": 54}:
        fault(f"the numbers of rows are {count}")
    print(f"{len(rows)} rows, A and T agree in all of them" if not faults else "look at the faults")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(PDF, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()[NAME]:
        fault("the circular is not the file of 2026-12-24; compare the numbers by eye")
    print(path)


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
