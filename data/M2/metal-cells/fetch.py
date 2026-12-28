"""The cells of twenty-three metals, typed from five volumes of an old circular, and a check of each with two densities.

usage:
  python3 -I fetch.py --check     check the numbers, without the network
  python3 -I fetch.py DIR         get the five volumes, the table of densities and three records into DIR, compare, then check

The check: the edge and the kind of cell give a density. It must be the one that the circular prints for the same metal, which nobody
used for the typing, and it must lie near the density of the metal in a table of the same office.
"""

import csv
import hashlib
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {f"v{i}.pdf": f"https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular539v{i}.pdf" for i in range(1, 6)}
SOURCES["tab1.html"] = "https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html"
SOURCES |= {f"{n}.cif": f"https://www.crystallography.net/cod/{n}.cif" for n in (5000216, 9012001, 1509138)}
MASS = {"Mg": 24.305, "Al": 26.982, "Ti": 47.867, "Cr": 51.996, "Fe": 55.845, "Ni": 58.693, "Cu": 63.546, "Zn": 65.38, "Mo": 95.95,
        "Ru": 101.07, "Rh": 102.91, "Pd": 106.42, "Ag": 107.87, "Cd": 112.41, "Hf": 178.49, "Ta": 180.95, "W": 183.84, "Re": 186.21,
        "Os": 190.23, "Ir": 192.22, "Pt": 195.08, "Au": 196.97, "Pb": 207.2}
IN_CELL = {"hcp": 2, "fcc": 4, "bcc": 2}
GRAM = 6.02214076e-7                                        # units of mass in 1 g, for one cubic picometre in cm3

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for r in rows("cells.csv"):
        a, stack = float(r["a_pm"]), r["stack"]
        volume = a * a * float(r["c_pm"]) * math.sqrt(3) / 2 if stack == "hcp" else a ** 3
        rho = IN_CELL[stack] * MASS[r["symbol"]] / GRAM / volume
        if r["density_circular"] and abs(rho / float(r["density_circular"]) - 1) > 0.007:
            fault(f"{r['symbol']}: {rho:.3f} g/cm3, and the circular prints {r['density_circular']}")
        if abs(rho / float(r["density_table"]) - 1) > 0.012:
            fault(f"{r['symbol']}: {rho:.3f} g/cm3, and the table has {r['density_table']}")
        ratio = f", c/a = {float(r['c_pm']) / a:.4f}" if r["c_pm"] else ""
        print(f"{r['symbol']:3}{stack}  {rho:7.3f}  {r['density_circular']:>7}  {r['density_table']:>7}{ratio}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "handbook-data-fetch"})
            with urllib.request.urlopen(request, timeout=600) as r:
                got = r.read()
            with open(path, "wb") as f:
                f.write(got)
            time.sleep(6)
        with open(path, "rb") as f:
            if name != "tab1.html" and hashlib.sha256(f.read()).hexdigest() != want.get(name):
                print(f"note: {name} is not the file of 2026-12-28; the numbers count")
    with open(os.path.join(out, "tab1.html"), encoding="utf-8", errors="replace") as f:
        words = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", f.read()))
    for r in rows("cells.csv"):
        m = re.search(rf"\b{r['number']} {r['symbol']} [A-Z][a-z]+ [\d.]+ [\d.]+ ([\d.]+E[+-]\d+)", words)
        if not m or abs(float(m.group(1)) - float(r["density_table"])) > 1e-6:
            fault(f"{r['symbol']}: the table has {m and m.group(1)}")
    for r in rows("records.csv"):
        with open(os.path.join(out, r["record"] + ".cif"), encoding="utf-8") as f:
            text = f.read()
        for k in "ac":
            if r[k + "_pm"] and abs(100 * float(re.search(rf"_cell_length_{k}\s+([\d.]+)", text).group(1)) - float(r[k + "_pm"])) > 1e-6:
                fault(f"record {r['record']}: the edge {k} differs")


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
