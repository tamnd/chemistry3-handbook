#!/usr/bin/env python3
"""Rows of seven gases from the NIST-JANAF tables: get the text files and check the numbers.

usage:
  python3 -I fetch.py DIR       download the seven text files to DIR, compare checksums and rows, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://janaf.nist.gov/tables/{}.txt"
COLUMNS = {"Cp_J_per_K_mol": 1, "H_minus_H298_kJ_per_mol": 4, "dfH_kJ_per_mol": 5, "log10_Kf": 7}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are the sources."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)


def near(what, got, printed, within):
    if abs(got - printed) > within:
        fault(f"{what}: {got:.6g} from the other numbers and {printed} on the page")


def check():
    rows = table("extract", "gases")
    gas = {}
    for r in rows:
        gas.setdefault(r["gas"], {})[float(r["T_K"])] = r
    print(f"{len(gas)} gases, {len(rows)} rows")
    # the enthalpy is the area under the heat capacity: the rule of Simpson, with the slopes at the ends as a correction
    for g, d in gas.items():
        ts = sorted(d)
        for a, b in zip(ts, ts[1:]):
            if b > 800:
                break
            ca, cb = (float(d[t]["Cp_J_per_K_mol"]) for t in (a, b))
            ha, hb = (float(d[t]["H_minus_H298_kJ_per_mol"]) for t in (a, b))
            near(f"{g} from {a:g} to {b:g} K", (ca + cb) / 2 * (b - a) / 1000, hb - ha, 0.03)
    # the enthalpy of formation moves with the heat that the gas and its elements take
    made = {"NH3": {"N2": 0.5, "H2": 1.5}, "H2O": {"H2": 1, "O2": 0.5}}
    for g, elements in made.items():
        start = float(gas[g][298.15]["dfH_kJ_per_mol"])
        for t, r in gas[g].items():
            h = lambda x: float(gas[x][t]["H_minus_H298_kJ_per_mol"])
            near(f"{g} at {t:g} K", start + h(g) - sum(n * h(e) for e, n in elements.items()), float(r["dfH_kJ_per_mol"]), 0.004)
    # the slope of the logarithm of the constant gives the same enthalpy
    for g in made:
        a, b = gas[g][400.0], gas[g][500.0]
        slope = (float(b["log10_Kf"]) - float(a["log10_Kf"])) * math.log(10) / (1 / 500 - 1 / 400) * -8.314462618 / 1000
        near(f"{g} from its constants", slope, (float(a["dfH_kJ_per_mol"]) + float(b["dfH_kJ_per_mol"])) / 2, 0.15)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want, rows = sums(), table("extract", "gases")
    for name in sorted({r["table"] for r in rows}):
        path = os.path.join(out, name + ".txt")
        get(URL.format(name), path)
        if sha256(path) != want[name + ".txt"]:
            fault(f"{name}.txt is not the file that was read for this data set")
        with open(path, encoding="utf-8") as f:
            source = {line.split("\t")[0]: line.split("\t") for line in f}
        for r in rows:
            if r["table"] == name:
                for column, k in COLUMNS.items():
                    if float(source[r["T_K"]][k]) != float(r[column]):
                        fault(f"{name} at {r['T_K']} K: {column}")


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
