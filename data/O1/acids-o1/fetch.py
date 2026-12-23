"""Fetch the source of the data set acids-o1 and check the numbers.

IUPAC Digitized pKa Dataset, version 2.4a, J. W. Zheng and O. Lafontant-Joseph, 2026, doi:10.5281/zenodo.7236452.
Copyright of IUPAC, CC BY-NC 4.0.

usage:
  python3 -I fetch.py DIR       download the table to DIR (7 MB) and compare all values with their records
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "iupac_high-confidence_v2_4.csv"
URL = "https://raw.githubusercontent.com/IUPAC/Dissociation-Constants/main/" + NAME
TEN = {"F": 3, "Cl": 3, "Br": 3, "I": 1}                     # the ten acids of the lab

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    acids, warm, more = table("acids.csv"), table("warm.csv"), table("problems.csv")
    if len(more) != 18 or {r["acid"] for r in more} & {r["acid"] for r in acids}:
        fault("the acids of the problems")
    ring = {r["acid"]: float(r["pKa"]) for r in acids + more if r["acid"][0] in "34"}
    for g, sharing in (("methyl", False), ("methoxy", False), ("chloro", False), ("bromo", False), ("cyano", True), ("nitro", True)):
        if (ring[f"4-{g}phenol"] < ring[f"3-{g}phenol"]) != sharing:
            fault(f"{g}: the far corner against the one before it")
    pka = {r["acid"]: float(r["pKa"]) for r in acids}
    if len(pka) != len(acids) or len(acids) != 35 or len(warm) != 10:
        fault(f"{len(acids)} acids, {len(pka)} names, {len(warm)} warm values")
    row = {(r["halogen"], int(r["halogens"])): float(r["pKa"]) for r in acids if r["halogen"] and "ethanoic" in r["acid"]}
    if sorted(row) != sorted((h, n + 1) for h, k in TEN.items() for n in range(k)):
        fault("the ten acids of the lab")
    if not row["F", 1] < row["Cl", 1] < row["Br", 1] < row["I", 1]:
        fault("the row of the halogens")
    for h in ("F", "Cl", "Br"):
        steps = [pka["ethanoic acid"], row[h, 1], row[h, 2], row[h, 3]]
        drops = [a - b for a, b in zip(steps, steps[1:])]
        if not drops[0] > drops[1] > drops[2] > 0:
            fault(f"{h}: each next atom adds less")
        print(h, "drops", *(f"{d:.2f}" for d in drops))
    first = {r["t_C"]: float(r["pKa"]) for r in warm if r["acid"] == "chloroethanoic acid"}
    if abs(first["25"] - pka["chloroethanoic acid"]) > 1e-9 or sorted(first, key=int) != sorted(first, key=lambda t: first[t]):
        fault("the warm row of chloroethanoic acid")
    x, y = [1 / (t + 273.15) for t in (15, 25, 35)], [first[t] for t in ("15", "25", "35")]
    mx, my = sum(x) / 3, sum(y) / 3
    heat = 8.314462618e-3 * math.log(10) * sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    print(f"{len(acids) + len(more)} values, heat of the proton transfer of chloroethanoic acid {heat:.1f} kJ/mol near 25 degrees")


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as answer, open(path, "wb") as f:
            f.write(answer.read())
    with open(path, "rb") as f:
        found = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        if f"{found}  {NAME}" not in f.read():
            print("note: the file on the net is not the file of 2026-12-23")
    with open(path, encoding="utf-8") as f:
        source = list(csv.DictReader(f))
    for r in table("acids.csv") + table("problems.csv") + [dict(r, constant="pKa1") for r in table("warm.csv")]:
        same = [s for s in source if s["unique_ID"] == r["record"] and s["pka_type"] == r["constant"] and s["ref"] == r["paper"]
                and s["T"] and float(s["T"]) == float(r.get("t_C") or 25) and (s["assessment"].lower() or "none") == r["assessment"]]
        if not any(float(s["pka_value"]) == float(r["pKa"]) for s in same):
            fault(f"{r['acid']}: {r['pKa']} is not in {r['record']}")
    print("compared with the source")


def main(args):
    if not args:
        print(__doc__)
        return 2
    check()
    if args[0] != "--check":
        compare(args[0])
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
