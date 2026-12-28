#!/usr/bin/env python3
"""Yields of whole acetyl radicals from acetone against helium at eleven wavelengths, from an open archive (Link and co-workers, 2025).

usage:
  python3 -I fetch.py --check          fit the lines again from extract/points.csv and compare with extract/lines.csv; no network
  python3 -I fetch.py --check FILE     read the sheet from the archive (the zip file) and compare both files with it
  python3 -I fetch.py --write FILE     the same, and write the files of extract/
  python3 -I fetch.py --download FILE  get the archive (790 kB) from Zenodo, after a look at its robots.txt

The sheet "RawData" of the workbook Blitz_sensitivityStudies.xlsx has the measurements of M. A. Blitz, D. E. Heard and M. J. Pilling (2006).
A value is the ratio of two signals, the one at 248 nm divided by the one at this wavelength. So a large value is a small yield.
A line value = a + b [He] is fitted to the points of each wavelength, each point with the weight 1/error^2. A point that stands twice in the sheet is used once.
The value 7571 at 310.5 nm is an error of the file and is left out. The file has the temperature 295 K for all points that are taken here.
"""

import csv
import io
import math
import os
import re
import sys
import urllib.request
import urllib.robotparser
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://zenodo.org/records/14610830/files/Manuscript_DataAnalyses.zip"
BOOK, SHEET, KELVIN = "Blitz_sensitivityStudies.xlsx", "RawData", 295
MAIN = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
LINK = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
HEAD = ("wavelength_nm", "helium_per_cm3", "value", "error", "row_in_sheet", "remark")


def download(path):
    robots = urllib.robotparser.RobotFileParser("https://zenodo.org/robots.txt")
    robots.read()
    if not robots.can_fetch("*", URL):
        sys.exit("robots.txt does not allow this address")
    with urllib.request.urlopen(URL, timeout=120) as r, open(path, "wb") as f:
        f.write(r.read())


def sheet(path):
    """Rows of the sheet as (row, {column: number})."""
    with zipfile.ZipFile(path) as outer:
        name = next(n for n in outer.namelist() if n.endswith("/" + BOOK) or n == BOOK)
        book = zipfile.ZipFile(io.BytesIO(outer.read(name)))
    where = {r.get("Id"): r.get("Target") for r in ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))}
    target = next(where[s.get(LINK + "id")] for s in ET.fromstring(book.read("xl/workbook.xml")).iter(MAIN + "sheet") if s.get("name") == SHEET)
    for row in ET.fromstring(book.read("xl/" + target.lstrip("/").removeprefix("xl/"))).iter(MAIN + "row"):
        cells = {}
        for c in row.iter(MAIN + "c"):
            v = c.find(MAIN + "v")
            if v is not None and c.get("t", "n") == "n":
                cells[re.sub(r"\d", "", c.get("r"))] = float(v.text)
        yield int(row.get("r")), cells


def points(path):
    raw = [(d["F"], d["A"], d["B"], d["C"], n) for n, d in sheet(path) if 4 <= n <= 400 and all(k in d for k in "ABCDF") and d["D"] == KELVIN]
    seen, out = set(), []
    for lam, helium, value, error, n in sorted(raw, key=lambda r: r[:2] + (0,)):
        same = (lam, helium, value, error) in seen
        seen.add((lam, helium, value, error))
        remark = "error of the file" if value > 100 else "twice in the file" if same else ""
        out.append((f"{lam:g}", f"{helium:.3g}", f"{value:.5g}", f"{error:.3g}", str(n), remark))
    return out


def lines(rows):
    out = []
    for lam in sorted({float(r[0]) for r in rows}):
        p = [(float(r[1]) / 1e18, float(r[2]), 1 / float(r[3]) ** 2) for r in rows if float(r[0]) == lam and not r[5]]
        s, sx, sy = sum(w for _, _, w in p), sum(w * x for x, _, w in p), sum(w * y for _, y, w in p)
        sxx, sxy = sum(w * x * x for x, _, w in p), sum(w * x * y for x, y, w in p)
        d = s * sxx - sx * sx
        a, b = (sxx * sy - sx * sxy) / d, (s * sxy - sx * sy) / d
        ea, eb = math.sqrt(sxx / d), math.sqrt(s / d)
        chi = sum(w * (y - a - b * x) ** 2 for x, y, w in p) / (len(p) - 2)
        out.append((f"{lam:g}", str(len(p)), f"{a:.4f}", f"{ea:.4f}", f"{b:.4f}", f"{eb:.4f}", f"{chi:.1f}", f"{1 / a:.4f}", f"{ea / a / a:.4f}"))
    return out


def table(head, rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([head, *rows])
    return out.getvalue()


def main():
    kind = next((a for a in ("--download", "--write", "--check") if a in sys.argv), "")
    path = sys.argv[-1] if kind and sys.argv[-1] != kind else ""
    if kind in ("--download", "--write") and not path:
        sys.exit("name the zip file")
    if kind == "--download":
        return download(path)
    old = os.path.join(HERE, "extract", "points.csv")
    if path:
        rows = points(path)
    else:
        with open(old, encoding="utf-8") as f:
            rows = [tuple(r) for r in csv.reader(f)][1:]
    texts = {"points.csv": table(HEAD, rows),
             "lines.csv": table(("wavelength_nm", "points", "a", "a_error", "b_per_1e18", "b_error", "chi2_per_freedom", "yield_against_248", "yield_error"), lines(rows))}
    for name, text in texts.items():
        full = os.path.join(HERE, "extract", name)
        if kind == "--write":
            with open(full, "w", encoding="utf-8") as f:
                f.write(text)
        with open(full, encoding="utf-8") as f:
            if f.read() != text:
                sys.exit(f"extract/{name} differs")
        print(f"{name}: ok, {text.count(chr(10)) - 1} rows")


if __name__ == "__main__":
    main()
