#!/usr/bin/env python3
"""Heats of formation of nine gases at 298 K for Chapter 12 of volume Q1: read the pages of the NIST Chemistry WebBook, and
check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network
  python fetch.py FOLDER    get the pages into FOLDER (or read them, if they are there), write extract/gases.csv from them, and
                            check the numbers. Five seconds between two pages.
"""

import csv
import html
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "extract", "gases.csv")
PAGE = "https://webbook.nist.gov/cgi/cbook.cgi?ID=C{}&Units=SI&Mask=1"
GASES = {
    "benzene": 71432, "cyclohexane": 110827, "cyclohexene": 110838, "cyclohexa-1-3-diene": 592574, "buta-1-3-diene": 106990,
    "but-1-ene": 106989, "butane": 106978, "naphthalene": 91203, "trans-decalin": 493027}
# The value that the chapter uses for each molecule, and a part of its reference.
USED = {
    "benzene": (82.9, "Roux"), "cyclohexane": (-123.1, "1946"), "cyclohexene": (-4.32, "Steele"),
    "cyclohexa-1-3-diene": (104.58, "Steele"), "buta-1-3-diene": (108.8, "1951"), "but-1-ene": (-0.63, "1951"),
    "butane": (-127.1, "1951"), "naphthalene": (150.0, "Average"), "trans-decalin": (-182.2, "Speros")}
# Heats that come out when hydrogen is added, as the chapter prints them.
STEPS = {
    ("benzene", "cyclohexane"): 206.0, ("cyclohexene", "cyclohexane"): 118.8, ("cyclohexa-1-3-diene", "cyclohexane"): 227.7,
    ("buta-1-3-diene", "butane"): 235.9, ("but-1-ene", "butane"): 126.5, ("naphthalene", "trans-decalin"): 332.2}
HEAD = ("molecule", "value_kJ_mol", "error_kJ_mol", "method", "reference")


def check():
    faults = 0
    with open(FILE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if {r["molecule"] for r in rows} != set(GASES):
        print("fault: a molecule is missing, or there is one too many")
        faults += 1
    for name, (value, source) in USED.items():
        if not any(r["molecule"] == name and float(r["value_kJ_mol"]) == value and source in r["reference"] for r in rows):
            print(f"fault: {name} with {value} kJ/mol is not in the file")
            faults += 1
    for (start, end), printed in STEPS.items():
        heat = USED[start][0] - USED[end][0]
        print(f"{start} to {end}: {heat:.1f} kJ/mol")
        if abs(heat - printed) > 0.051:
            print(f"fault: the chapter prints {printed}")
            faults += 1
    return faults


def page(folder, name, cas):
    path = os.path.join(folder, name + ".html")
    if not os.path.exists(path):
        request = urllib.request.Request(PAGE.format(cas), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)
    with open(path, encoding="utf-8") as f:
        return f.read()


def table(text):
    """The rows of the heat of formation of the gas: value, error, method and reference."""
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S):
        cells = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", "", c))).strip()
                 for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        if len(cells) > 5 and cells[0] == "ΔfH°gas" and cells[2] == "kJ/mol":
            value, _, error = cells[1].partition("±")
            yield value.strip().rstrip("."), error.strip().rstrip("."), cells[3], (cells[5].split(";")[0] if cells[4] == "N/A" else cells[4])


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    body = [(name, *row) for name, cas in GASES.items() for row in table(page(folder, name, cas))]
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows([HEAD, *body])


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
