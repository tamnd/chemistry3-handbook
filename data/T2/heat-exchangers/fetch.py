#!/usr/bin/env python3
"""A measured heat exchanger for the air of a house: four temperatures and four flows in 15 steady states.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the table into FOLDER, and compare it with extract/ as well
"""

import csv
import math
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC6811974.1/mmc2.xlsx"
SPACE = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
FROM = [("T_out_C", "T_amb_device_mean", 2), ("T_fresh_C", "T_sup_device_mean", 2), ("T_room_C", "T_ext_device_mean", 2),
        ("T_used_C", "T_exh_device_mean", 2), ("V_out_m3h", "Vdot_amb", 1), ("V_fresh_m3h", "Vdot_sup", 1),
        ("V_room_m3h", "Vdot_ext", 1), ("V_used_m3h", "Vdot_exh", 1), ("p_Pa", "p_abs", 0)]
HEAD = ["flow_set_m3h", "outside_set_C"] + [f[0] for f in FROM]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows():
    with open(os.path.join(HERE, "extract", "exchanger.csv"), newline="", encoding="utf-8") as f:
        lines = list(csv.reader(line for line in f if not line.startswith("#")))
    if lines[0] != HEAD:
        fault("the columns are not as asked")
    return lines[1:]


def state(row):
    """The heat taken and given in W, the mean step in K, the share handed back and the transfer units of the cold air."""
    v = dict(zip(HEAD, map(float, row)))
    mass = lambda flow, t: v[flow] / 3600 * v["p_Pa"] / (287.05 * (v[t] + 273.15))                # noqa: E731  kg/s of dry air
    taken = mass("V_out_m3h", "T_out_C") * 1006 * (v["T_fresh_C"] - v["T_out_C"])
    given = mass("V_used_m3h", "T_used_C") * 1006 * (v["T_room_C"] - v["T_used_C"])
    a, b = v["T_room_C"] - v["T_fresh_C"], v["T_used_C"] - v["T_out_C"]
    step = (a - b) / math.log(a / b)
    return taken, given, step, (v["T_fresh_C"] - v["T_out_C"]) / (v["T_room_C"] - v["T_out_C"]), (v["T_fresh_C"] - v["T_out_C"]) / step


def check():
    table = rows()
    if len(table) != 15:
        fault(f"{len(table)} states in place of 15")
    for r in table:
        taken, given, step, share, units = state(r)
        print(f"{r[0]:>3} m3/h, {r[1]:>3} C outside: taken {taken:5.0f} W, given {given:5.0f} W, step {step:.2f} K, "
              f"share {share:.3f}, units {units:.1f}, U times A {taken / step:.0f} W/K")
        if not 0.95 < given / taken < 1.05:
            fault(f"{r[0]}, {r[1]}: the heat given and the heat taken differ by more than 5 %")
        if not 0.8 < share < 0.95:
            fault(f"{r[0]}, {r[1]}: a share that cannot be right")


def make(path):
    """The rows of extract/ from the table of the paper."""
    with zipfile.ZipFile(path) as z:
        words = ["".join(t.text or "" for t in s.iter(SPACE + "t")) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        sheet = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    table = []
    for r in sheet.iter(SPACE + "row"):
        cells = {}
        for c in r:
            v = c.find(SPACE + "v")
            if v is not None:
                cells[re.sub(r"\d", "", c.get("r"))] = words[int(v.text)] if c.get("t") == "s" else v.text
        table.append(cells)
    column = {name: letter for letter, name in table[0].items()}
    out = []
    for cells in table[1:]:
        m = re.match(r"HE: ([+-]?\d+)°C / (\d+)m³/h", cells.get("A", ""))
        if m:
            out.append([m[2], str(int(m[1]))] + [f"{float(cells[column[name]]):.{digits}f}" for _, name, digits in FROM])
    return out


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "mmc2.xlsx")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    new, old = make(path), rows()
    if len(new) != len(old):
        fault(f"{len(new)} states in the table and {len(old)} in extract/")
    for a, b in zip(new, old):
        if a != b:
            fault(f"now {a}, and in extract/ {b}")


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
