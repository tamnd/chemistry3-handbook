"""Fetch the source of the data set ferrocyanide-voltammograms and check the numbers.

D. Vanegas, data on Zenodo, 2024, https://zenodo.org/records/11179882, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       read one file from the network, make the tables in DIR and compare them with extract/
  python3 -I fetch.py --check   check the tables only, without the network

The workbook has six pairs of columns (volts, amperes), one row for each millivolt. The last two pairs, headed 150 and 200 mV/s, hold the
same numbers in each row. We keep the pair once, with the heading 150. We keep each fifth row, and read the peaks from all rows.
Date of the first download: 2026-12-24.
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

URL = "https://zenodo.org/records/11179882/files/Example%20CV%20data_Boot%20Camp.xlsx?download=1"
SOURCE = "example-cv-data.xlsx"                 # the name in SHA256SUMS
PAIRS = {"20": ("B", "C"), "50": ("D", "E"), "100": ("F", "G"), "125": ("H", "I"), "150": ("J", "K"), "200": ("L", "M")}     # mV/s
STEP = 5                                        # millivolts between two rows of the curves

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
    rows = sheets(raw)["Sheet1"]
    runs = {v: [(r[a], r[b]) for r in rows if isinstance(r.get(a), float) and isinstance(r.get(b), float)] for v, (a, b) in PAIRS.items()}
    runs = {v: [p for p in run if abs(p[1]) < 0.01] for v, run in runs.items()}        # the heads of the columns hold the speeds
    if runs.pop("200") != runs["150"]:
        fault("the last two pairs of columns are no longer the same")
    curves, peaks = [["v_mV_s", "branch", "E_V", "I_uA"]], [["v_mV_s", "E_there_V", "I_there_uA", "E_back_V", "I_back_uA", "I_at_0.10_V_uA"]]
    for v, run in runs.items():
        turn = max(range(len(run)), key=lambda k: run[k][0])
        for k in range(STEP - 1, len(run), STEP):
            curves.append([v, "there" if k <= turn else "back", f"{run[k][0]:.3f}", f"{1e6 * run[k][1]:.4g}"])
        # above 0.45 V another reaction begins, so the first peak is looked for below it
        a = max((p for p in run[: turn + 1] if 0.15 < p[0] < 0.45), key=lambda p: p[1])
        b = min((p for p in run[turn:] if 0.05 < p[0] < 0.35), key=lambda p: p[1])
        low = min(run[: turn + 1], key=lambda p: abs(p[0] - 0.10))
        peaks.append([v, f"{a[0]:.3f}", f"{1e6 * a[1]:.4g}", f"{b[0]:.3f}", f"{1e6 * b[1]:.4g}", f"{1e6 * low[1]:.4g}"])
    return {CURVES: text(curves), PEAKS: text(peaks)}


def check():
    curves, peaks = table(CURVES), table(PEAKS)
    roots = []
    for p in peaks:
        mine = [r for r in curves if r["v_mV_s"] == p["v_mV_s"]]
        there = max(float(r["I_uA"]) for r in mine if r["branch"] == "there" and 0.15 < float(r["E_V"]) < 0.45)
        back = min(float(r["I_uA"]) for r in mine if r["branch"] == "back" and 0.05 < float(r["E_V"]) < 0.35)
        if abs(there / float(p["I_there_uA"]) - 1) > 0.01 or abs(back / float(p["I_back_uA"]) - 1) > 0.01:
            fault(f"{p}: the curve and the table of peaks do not fit")
        roots.append((float(p["I_there_uA"]) - float(p["I_at_0.10_V_uA"])) / math.sqrt(float(p["v_mV_s"]) / 1000))
    if max(roots) / min(roots) > 1.05:
        fault("the height above the current at 0.10 V does not follow the root of the speed within 5 percent")
    print(f"{len(peaks)} curves with {len(curves)} rows; height over root of speed {min(roots):.0f} to {max(roots):.0f}")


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
