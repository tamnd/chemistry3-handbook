#!/usr/bin/env python3
"""Published melting points: of six white solids one by one, and of about 20 000 substances as a count.

usage:
  python3 -I fetch.py DIR       download the open collection to DIR, compare its checksum, and compare the numbers with it
  python3 -I fetch.py --check   check the numbers only, without the network

The rows from PubChem have the address of their page. Pages change, so nothing compares them by program.
"""

import collections
import csv
import hashlib
import math
import os
import re
import statistics
import sys
import urllib.request
import xml.etree.ElementTree
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "BradleyMeltingPointDataset.xlsx"
URL = "https://ndownloader.figshare.com/files/1503990"
SPACE = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
SOLIDS = {"2157": "aspirin", "238": "benzoic acid", "392447": "cinnamic acid", "331": "salicylic acid", "5768": "sucrose", "1143": "urea"}
STEP = 2

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def workbook(path):
    """The rows of the first sheet, each as a dict from the letter of the column to the text in it."""
    with zipfile.ZipFile(path) as z:
        if sum(i.file_size for i in z.infolist()) > 300_000_000:
            raise ValueError("the workbook is too large")
        words = ["".join(t.text or "" for t in s.iter(SPACE + "t")) for s in xml.etree.ElementTree.fromstring(z.read("xl/sharedStrings.xml"))]
        with z.open("xl/worksheets/sheet1.xml") as f:
            for _, row in xml.etree.ElementTree.iterparse(f):
                if row.tag != SPACE + "row":
                    continue
                out = {}
                for cell in row:
                    v = cell.find(SPACE + "v")
                    if v is not None:
                        out[re.match("[A-Z]+", cell.get("r"))[0]] = words[int(v.text)] if cell.get("t") == "s" else v.text
                row.clear()
                yield out


def compare(path):
    """The columns are A key, D melting point in °C, E number of the substance, G source, H mark of the authors for a bad value."""
    seen, ours = collections.defaultdict(list), {}
    for row in workbook(path):
        if not row.get("A", "").isdigit() or row.get("H", "").strip():
            continue
        t = float(row["D"])
        seen[row["E"]].append(t)
        if row["E"] in SOLIDS:
            ours[row["A"]] = (SOLIDS[row["E"]], round(t, 2))
    here = {r["row"]: (r["substance"], float(r["low_c"])) for r in table("values.csv") if r["through"] == "bradley2014"}
    # a value that came from DrugBank stays out: its licence does not allow each use
    if any(ours.get(k) != v for k, v in here.items()) or len(ours) - len(here) != 2:
        fault("the rows of the six solids are not the rows of the collection")
    count = collections.Counter(STEP * math.floor(statistics.median(v) / STEP) for v in seen.values())
    if {int(r["from_c"]): int(r["substances"]) for r in table("count.csv")} != {k: count.get(k, 0) for k in range(min(count), max(count) + 1, STEP)}:
        fault("the count is not the count of the collection")


def check():
    rows = table("values.csv")
    if {r["substance"] for r in rows} != set(SOLIDS.values()):
        fault("the six solids are not there")
    for r in rows:
        low, high = float(r["low_c"]), float(r["high_c"])
        if not 100 < low <= high < 200:
            fault(f"{r['substance']}: {low} to {high}")
    for name in SOLIDS.values():
        t = [float(r["low_c"]) for r in rows if r["substance"] == name]
        print(f"{name}: {len(t)} values, {min(t):g} to {max(float(r['high_c']) for r in rows if r['substance'] == name):g} °C")
    count = {int(r["from_c"]): int(r["substances"]) for r in table("count.csv")}
    print(sum(count.values()), "substances, between 130 and 136 °C:", sum(count[t] for t in (130, 132, 134)))


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[SOURCE]:
            fault(f"{SOURCE} is not the file of 2026-12-23")
            return
    compare(path)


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
