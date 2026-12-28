"""Shares of a gene that a repressor leaves, measured in cells: tables from the repository of razomejia2018.

usage:
  python3 -I fetch.py --check   check the three tables, without the network
  python3 -I fetch.py FOLDER    get the two source files again into FOLDER, make the tables a second time and compare
"""

import csv
import hashlib
import math
import os
import statistics
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://raw.githubusercontent.com/RPGroup-PBoC/mwc_induction/publication/data/"
FILES = ("flow_master.csv", "tidy_lacI_titration_data.csv")
PLACE = {"O1": "A", "O2": "B", "O3": "C"}
TABLES = ("copies.csv", "sugar.csv", "other-meter.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    copies, sugar, other = (read(n) for n in TABLES)
    hands = {"22", "60", "124", "260", "1220", "1740"}
    for p in "ABC":
        row = [r for r in copies if r["place"] == p]
        if {r["hands"] for r in row} != hands:
            fault(f"place {p} does not have the six numbers of hands")
    if {r["hands"] for r in sugar} != hands or {r["place"] for r in sugar} != {"B"}:
        fault("the table with sugar has other rows")
    for r in copies + sugar:
        if not 0 < float(r["share"]) < 1.2 or float(r["scatter"]) <= 0 or int(r["runs"]) < 3:
            fault(f"a row is out of range: {r}")
    for h in hands:
        a, b, c = (float(next(r["share"] for r in copies if (r["place"], r["hands"]) == (p, h))) for p in "ABC")
        if not a < 1.2 * b < 1.2 * c:
            fault(f"with {h} hands the three places are not in order")
    print(f"{len(copies)}, {len(sugar)} and {len(other)} rows")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    for name in FILES:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(SITE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as page, open(path, "wb") as f:
                f.write(page.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that we read")
    runs = {}
    with open(os.path.join(out, FILES[0]), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if int(r["repressors"]) and r["operator"] in PLACE and r["fold_change_A"]:
                key = (PLACE[r["operator"]], 2 * int(r["repressors"]), f"{float(r['IPTG_uM']):g}")
                runs.setdefault(key, []).append(float(r["fold_change_A"]))
    for table in TABLES[:2]:
        for r in read(table):
            x = runs[r["place"], int(r["hands"]), r.get("sugar_umol_L", "0")]
            if len(x) != int(r["runs"]) or not math.isclose(statistics.mean(x), float(r["share"]), abs_tol=0.0006) or not math.isclose(statistics.stdev(x), float(r["scatter"]), abs_tol=0.0006):
                fault(f"{table}: another value for {r}")
    with open(os.path.join(out, FILES[1]), newline="", encoding="utf-8") as f:
        new = {(PLACE[r["operator"]], round(float(r["repressor"])), float(r["fold_change"])) for r in csv.DictReader(f) if r["author"] == "garcia" and r["operator"] in PLACE}
    if new != {(r["place"], int(r["hands"]), float(r["share"])) for r in read("other-meter.csv")}:
        fault("other-meter.csv has other values")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
