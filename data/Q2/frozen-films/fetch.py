#!/usr/bin/env python3
"""Six measured infrared curves of thin frozen films, for Chapter 10 of volume Q2.

usage:
  python fetch.py --check      check extract/films.csv. Only the standard library, no network
  python fetch.py --make DIR   get the three workbooks into the empty folder DIR and write extract/films.csv again
"""

import csv
import html
import math
import os
import re
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://science.gsfc.nasa.gov/691/cosmicice/"
BOOKS = {
    "ices.xlsx": SITE + "spectra/8_compounds/Combined_spectra_2018-12-20.xlsx",
    "dimethyl-ether.xlsx": SITE + "constants/dimethyl_ether/dimethyl_ether_IR_optical_constants_2019-12.xlsx",
    "acetone.xlsx": SITE + "constants/acetone/acetone_n_k_amorphous.xlsx",
}
# name: workbook, column of the wavenumber, column of the number, thickness in micrometres for an absorbance and None for a constant k
CURVES = {
    "ethanol": ("ices.xlsx", "AI", "AJ", 1.6),
    "dimethyl-ether": ("dimethyl-ether.xlsx", "C", "E", None),
    "acetone": ("acetone.xlsx", "C", "E", None),
    "methanol": ("ices.xlsx", "AD", "AE", 0.8),
    "propene": ("ices.xlsx", "O", "P", 1.5),
    "acetic-acid": ("ices.xlsx", "T", "U", 2.1),
}
STEP, FIRST, LAST = 4, 600, 3500


def table():
    with open(os.path.join(HERE, "extract", "films.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    places = [int(r["wavenumber_per_cm"]) for r in rows]
    assert places == list(range(LAST, FIRST - 1, -STEP)), "the wavenumbers"
    # the strongest place of each curve between 600 and 3500 per centimetre in the workbooks, before the means are taken
    want = {"ethanol": 1050, "dimethyl-ether": 1164, "acetone": 1712, "methanol": 1027, "propene": 910, "acetic-acid": 1711}
    for name, place in want.items():
        got = max(places, key=lambda p: float(rows[(LAST - p) // STEP][name]))
        assert abs(got - place) <= 8, (name, got)
    print(len(rows), "places of six curves, and the strongest band of each where it was seen")


def sheet(path, x, y):
    with zipfile.ZipFile(path) as z:
        text = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
    cells = {x: {}, y: {}}
    for col, row, kind, inner in re.findall(r'<c r="([A-Z]+)(\d+)"((?:[^>/]|/(?!>))*)>(.*?)</c>', text, re.S):
        if col in cells and 't="s"' not in kind:
            v = re.search(r"<v>(.*?)</v>", inner)
            if v:
                cells[col][int(row)] = float(html.unescape(v.group(1)))
    return [(cells[x][r], cells[y][r]) for r in sorted(cells[x]) if r in cells[y]]


def make(folder):
    columns = {}
    for name, (book, x, y, thick) in CURVES.items():
        path = os.path.join(folder, book)
        if not os.path.exists(path):
            with urllib.request.urlopen(urllib.request.Request(BOOKS[book], headers={"User-Agent": "book-writer/1.0"}), timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        bins = {}
        for wave, value in sheet(path, x, y):
            place = STEP * round(wave / STEP)
            if FIRST <= place <= LAST:
                # the absorbance (base ten) of one micrometre of the film
                bins.setdefault(place, []).append(value / thick if thick else 4 * math.pi * value * wave * 1e-4 / math.log(10))
        columns[name] = {p: sum(v) / len(v) for p, v in bins.items()}
    with open(os.path.join(HERE, "extract", "films.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["wavenumber_per_cm", *CURVES])
        for p in range(LAST, FIRST - 1, -STEP):
            w.writerow([p, *("%.4f" % columns[n][p] for n in CURVES)])
    check()


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif len(sys.argv) == 3 and sys.argv[1] == "--make":
        make(sys.argv[2])
    else:
        sys.exit(__doc__)
