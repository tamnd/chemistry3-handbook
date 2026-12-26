"""Fetch the source of the data set cobalt-voltammograms and check the numbers.

H. Sheng and others, data on Zenodo, 2024, https://zenodo.org/records/10587576, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       read one file from the network, make the tables in DIR and compare them with extract/
  python3 -I fetch.py --check   check the tables only, without the network

The workbook "Fig. 2.xlsx" has voltammograms as currents against a common column of potentials, one row for each millivolt.
We take two of its sheets, keep each fourth row for the curves, and read the peaks from all rows. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import math
import os
import sys
import urllib.request
import zipfile
from xml.etree import ElementTree

URL = "https://zenodo.org/records/10587576/files/Source%20Data.zip?download=1"
SOURCE = "source-data.zip"                      # the name in SHA256SUMS
INNER = "Source Data/Fig. 2.xlsx"
SHEETS = {"0": "Fig. 2a (0 mM n-BuBr)", "20": "Fig. 2a (20 mM n-BuBr)"}     # millimoles of 1-bromobutane in a litre
STEP = 4                                        # millivolts between two rows of the curves

HERE = os.path.dirname(os.path.abspath(__file__))
CURVES, PEAKS = "curves.csv", "peaks.csv"

faults = []


def fault(words):
    faults.append(words)
    print("fault:", words)


def sheets(raw):
    """name -> rows of a workbook, each row a dict column letter -> number or words. Only the standard library is needed."""
    box = zipfile.ZipFile(io.BytesIO(raw))
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    rel = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
    words = []
    if "xl/sharedStrings.xml" in box.namelist():
        words = ["".join(t.text or "" for t in s.iter(ns + "t")) for s in ElementTree.fromstring(box.read("xl/sharedStrings.xml"))]
    where = {r.get("Id"): r.get("Target") for r in ElementTree.fromstring(box.read("xl/_rels/workbook.xml.rels"))}
    out = {}
    for s in ElementTree.fromstring(box.read("xl/workbook.xml")).iter(ns + "sheet"):
        rows = []
        for row in ElementTree.fromstring(box.read("xl/" + where[s.get(rel)].removeprefix("/xl/"))).iter(ns + "row"):
            cells = {}
            for c in row:
                v = c.find(ns + "v")
                if v is not None and v.text is not None:
                    letter = c.get("r").rstrip("0123456789")
                    cells[letter] = words[int(v.text)] if c.get("t") == "s" else v.text if c.get("t") in ("str", "b", "e") else float(v.text)
            rows.append(cells)
        out[s.get("name")] = rows
    return out


def text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def tables(raw):
    book = sheets(zipfile.ZipFile(io.BytesIO(raw)).read(INNER))
    curves, peaks = [["bromobutane_mmol_L", "v_V_s", "branch", "E_V", "I_uA"]], [["bromobutane_mmol_L", "v_V_s", "E_there_V", "I_there_uA", "E_back_V", "I_back_uA"]]
    for amount, name in SHEETS.items():
        rows = book[name]
        potentials = [r["A"] for r in rows[1:]]
        turn = potentials.index(min(potentials))
        for column in "BCDEFG":
            v = rows[0][column].split(" at ")[1].split()[0]
            i = [r[column] for r in rows[1:]]
            for k in range(0, len(i), STEP):
                curves.append([amount, v, "there" if k <= turn else "back", f"{potentials[k]:.4f}", f"{i[k]:.4g}"])
            a = min(range(turn + 1), key=lambda k: i[k])
            b = max(range(turn, len(i)), key=lambda k: i[k])
            peaks.append([amount, v, f"{potentials[a]:.4f}", f"{i[a]:.4g}", f"{potentials[b]:.4f}", f"{i[b]:.4g}"])
    return {CURVES: text(curves), PEAKS: text(peaks)}


def check():
    curves, peaks = table(CURVES), table(PEAKS)
    roots = []
    for p in peaks:
        mine = [r for r in curves if (r["bromobutane_mmol_L"], r["v_V_s"]) == (p["bromobutane_mmol_L"], p["v_V_s"])]
        there, back = min(float(r["I_uA"]) for r in mine), max(float(r["I_uA"]) for r in mine)
        size = abs(float(p["I_there_uA"]))
        if abs(there - float(p["I_there_uA"])) > 0.01 * size or abs(back - float(p["I_back_uA"])) > 0.01 * size:
            fault(f"{p}: the curve and the table of peaks do not fit")
        if p["bromobutane_mmol_L"] == "0":
            roots.append(size / math.sqrt(float(p["v_V_s"])))
            if not 1000 * (float(p["E_back_V"]) - float(p["E_there_V"])) > 57:
                fault(f"{p}: the peaks are nearer than those of the fastest couple")
    if max(roots) / min(roots) > 1.03:
        fault("without bromobutane the peak does not follow the root of the speed within 3 percent")
    print(f"{len(peaks)} curves with {len(curves)} rows; peak over root of speed {min(roots):.1f} to {max(roots):.1f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=100) as answer:
        raw = answer.read()
    if hashlib.sha256(raw).hexdigest() != want[SOURCE]:
        fault("the source is not the file that was read for this data set")
    for name, made in tables(raw).items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(made)
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != made:
                fault(f"the table {name} that comes out of the source is not the one in extract/")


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
