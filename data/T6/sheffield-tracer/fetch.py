"""Fetch the source of the data set sheffield-tracer and check the numbers.

K. Bangert, E. Browncross and C. Omar, "Modular Open-Source Stirred Tank Reactor (MOSTR)", Mendeley Data, version 3 (2026),
doi:10.17632/z24ggxmg5f.3, licence CC BY 4.0. The article is HardwareX (2026), doi:10.1016/j.ohx.2026.e00776.

usage:
  python3 -I fetch.py DIR           download four workbooks to DIR, read them, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the files in extract/ from the workbooks

Date of the first download: 2026-12-28. If the server asks whether you are a robot, open the address of the data in a browser and
save the workbooks to DIR by hand.

The checks: nine records with the number of readings of the workbooks; the straight line through the first eight solutions is the one of
the authors; and with this line and the printed flow the probe saw the share of the salt that the authors print.
"""

import csv
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

BASE = "https://data.mendeley.com/public-files/datasets/z24ggxmg5f/files/"
BOOKS = {
    "MOSTR_Single_System_Residence_Data_1.xlsx": "d0ac301c-7b8c-47f5-bfa9-ef197ea08737",
    "MOSTR_Single_System_Residence_Data_2.xlsx": "02b8491a-8b85-4388-b60b-787cbc3c64b6",
    "MOSTR_Single_System_Residence_Data_3.xlsx": "2adb55a2-1ab9-4884-b38f-221d7d742b00",
    "MOSTR_Triple_System_Residence_Data.xlsx": "e399c85d-e0a5-4234-9ab2-f8c374e55637",
}
S1, S2, S3, ROW = BOOKS
# test: (workbook, first column of its block, stirrer, turns in a minute; both from the article)
TESTS = {
    "1.1": (S1, "Q", "26 mm Rushton", 100),
    "1.3": (S1, "AM", "26 mm Rushton", 100),
    "1.4": (S1, "AX", "26 mm Rushton", 100),
    "2.1": (S2, "Q", "50 mm Smith", 100),
    "3.1": (S3, "Q", "50 mm Smith", 229),
    "3.4": (S3, "AX", "50 mm Smith", 259),
    "row-1": (ROW, "Q", "26 mm Rushton", 100),
    "row-2": (ROW, "AB", "26 mm Rushton", 100),
    "row-3": (ROW, "AL", "26 mm Rushton", 100),
}
COUNT = {"1.1": 357, "1.3": 101, "1.4": 192, "2.1": 73, "3.1": 654, "3.4": 148, "row-1": 372, "row-2": 372, "row-3": 372}
FOUND = {"1.1": 0.36, "1.3": 0.44, "1.4": 0.38, "2.1": 0.60, "3.1": 0.68, "3.4": 0.67, "row-1": 0.41, "row-2": 0.61, "row-3": 0.53}
LINE = 8  # the authors put their line through the first eight solutions, up to 28 mS/cm
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {n: os.path.join(HERE, "extract", n + ".csv") for n in ("readings", "tests", "calibration")}
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def number(column):
    n = 0
    for letter in column:
        n = n * 26 + ord(letter) - 64
    return n


def name(n):
    text = ""
    while n:
        n, r = divmod(n - 1, 26)
        text = chr(65 + r) + text
    return text


def first_sheet(path):
    """The numbers of the first sheet of a workbook: (row, column) to number."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    cells = {}
    for row in root.iter(NS + "row"):
        for c in row.iter(NS + "c"):
            v = c.find(NS + "v")
            if v is None or v.text is None or c.get("t") in ("s", "str", "e", "b"):
                continue
            column = re.match("[A-Z]+", c.get("r")).group()
            cells[int(row.get("r")), column] = float(v.text)
    return cells


def read_books(folder):
    """The three extracts as text."""
    sheets = {b: first_sheet(os.path.join(folder, b)) for b in BOOKS}
    readings, tests = ["test,seconds,mS_per_cm"], ["test,water_mL,flow_L_per_min,salt_g,stirrer,turns_per_min"]
    for test, (book, column, stirrer, turns) in TESTS.items():
        cell, first = sheets[book], number(column)
        for r in range(11, 1100):
            t, reading = cell.get((r, column)), cell.get((r, name(first + 1)))
            if t is not None and reading is not None:
                readings.append(f"{test},{t:.0f},{reading:g}")
        water, salt, flow = cell[6, name(first + 3)], cell[5, name(first + 3)], cell[4, name(first + 1)]
        tests.append(f"{test},{water:.0f},{flow:g},{salt:g},{stirrer},{turns}")
    cal = ["salt_g_in_50_mL,mS_per_cm"]
    cell = sheets[S1]
    for r in range(3, 20):
        cal.append(f"{cell[r, 'B']:g},{cell[r, 'E']:g}")
    return {"readings": "\n".join(readings) + "\n", "tests": "\n".join(tests) + "\n", "calibration": "\n".join(cal) + "\n"}


def table(which):
    with open(OUT[which], encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line():
    """Slope in g/mL for one mS/cm, and the reading that this line calls clear water."""
    p = [(float(r["mS_per_cm"]), float(r["salt_g_in_50_mL"]) / 50) for r in table("calibration")][:LINE]
    n = len(p)
    mx, my = sum(x for x, _ in p) / n, sum(y for _, y in p) / n
    slope = sum((x - mx) * (y - my) for x, y in p) / sum((x - mx) ** 2 for x, _ in p)
    return slope, mx - my / slope


def check():
    slope, zero = line()
    if abs(slope - 0.00058407) > 2e-7 or abs(zero - 0.7673) > 5e-4:
        fault(f"the line has the slope {slope:.8f} and the zero {zero:.4f}, and the authors have 0.00058407 and 0.7673")
    rows = table("readings")
    for t in table("tests"):
        p = [(float(r["seconds"]), max(0.0, slope * (float(r["mS_per_cm"]) - zero))) for r in rows if r["test"] == t["test"]]
        if len(p) != COUNT[t["test"]]:
            fault(f"test {t['test']} has {len(p)} readings, want {COUNT[t['test']]}")
        area = sum((a[1] + b[1]) / 2 * (b[0] - a[0]) for a, b in zip(p, p[1:]))
        found = area * float(t["flow_L_per_min"]) * 1000 / 60 / float(t["salt_g"])
        if abs(found - FOUND[t["test"]]) > 0.006:
            fault(f"test {t['test']}: the probe saw {found:.3f} of the salt, want {FOUND[t['test']]}")
    print(f"{len(rows)} readings of {len(FOUND)} records; the line of the authors is zero at {zero:.3f} mS/cm")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    for book, key in BOOKS.items():
        path = os.path.join(folder, book)
        if os.path.exists(path):
            continue
        request = urllib.request.Request(BASE + key + "/file_downloaded", headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=90) as r, open(path, "wb") as f:
            f.write(r.read())
    for which, text in read_books(folder).items():
        if write:
            with open(OUT[which], "w", encoding="utf-8") as f:
                f.write(text)
        with open(OUT[which], encoding="utf-8") as f:
            if f.read() != text:
                fault(f"{which}.csv is not what the workbooks have")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
