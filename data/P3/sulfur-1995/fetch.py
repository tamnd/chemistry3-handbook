#!/usr/bin/env python3
"""Two forms of sulfur and two forms of carbon from Bulletin 2131 of the U.S. Geological Survey: get the report and check the numbers.

usage:
  python3 -I fetch.py DIR       download the report (22 MB) to DIR, compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pubs.usgs.gov/bul/2131/report.pdf"
FILE = "bulletin-2131.pdf"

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
    """The names with "/" are files of this folder; the other one is the source."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def near(what, got, printed, within):
    if abs(got - printed) > within:
        fault(f"{what}: {got:.5g} from the other numbers and {printed} on the page")


def check():
    for name in ("sulfur", "carbon", "values"):
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings differ")
    s, c = table("extract", "sulfur"), table("extract", "carbon")
    values = {r["what"]: float(r["value"]) for r in table("extract", "values")}
    print(len(s), "rows of sulfur,", len(c), "rows of carbon,", len(values), "values")
    entropy, heat, gibbs = "S_J_per_mol_K", "H_minus_H298_over_T_J_per_mol_K", "G_function_J_per_mol_K"
    for r in s + c:
        # the third column is the difference of the two before it
        near(f"{r['phase']} at {r['T_K']} K, S minus H/T", float(r[entropy]) - float(r[heat]), float(r[gibbs]), 0.011)
    # the entropy is the area under C/T: the rule of the trapezium in ln T
    for a, b in zip(s + c, (s + c)[1:]):
        # the heat capacity of liquid sulfur has a peak between 400 and 500 K, so two rows do not give that area
        if a["phase"] == b["phase"] != "liquid" and float(a["T_K"]) >= 300:
            ta, tb = float(a["T_K"]), float(b["T_K"])
            x = [float(r["Cp_J_per_mol_K"]) / t for r, t in ((a, ta), (b, tb))]
            near(f"{a['phase']} from {ta:g} to {tb:g} K", float(a[entropy]) + sum(x) / 2 * (tb - ta), float(b[entropy]), 0.35)
    # at the change of form the Gibbs energy has no step, and at the melting point the heat is the step of the enthalpy
    near("Gibbs energy of the two solids", float(s[2][gibbs]), float(s[3][gibbs]), 0.001)
    near("heat of melting", (float(s[5][heat]) - float(s[4][heat])) * float(s[5]["T_K"]) / 1000, values["heat of melting of monoclinic sulfur"], 0.005)
    # the Gibbs energy of formation of diamond: from 1.9 kJ/mol and the entropies
    k = {(r["phase"], r["T_K"]): r for r in c}
    for t in ("298.15", "600", "1000", "1600"):
        g, d = k["graphite", t], k["diamond", t]
        near(f"diamond at {t} K", 1.9 - float(t) * (float(d[gibbs]) - float(g[gibbs])) / 1000, float(d["dfG_kJ_per_mol"]), 0.12)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, FILE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    if sha256(path) != sums()[FILE]:
        fault(f"{FILE} is not the file that was read for this data set")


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
