"""Fetch the source of the data set oxides and check the numbers.

R. A. Robie and B. S. Hemingway, "Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5
Pascals) Pressure and at Higher Temperatures", U.S. Geological Survey Bulletin 2131 (1995).

usage:
  python3 -I fetch.py DIR       download the report (22 MB) to DIR and check that it is the file that was read, then check
  python3 -I fetch.py --check   check the numbers only, without the network

The text layer of the report has errors of the scan program, so the tables were typed from the page images too. Date of the
download: 2026-12-23.

The checks:
  * the report prints log10 K beside the Gibbs energy of formation; each row must give the same number from both;
  * the enthalpy minus the temperature times the entropy of formation at 298.15 K, from the entropies of the elements, must
    give the Gibbs energy;
  * the uncertainties stand beside the same Gibbs energies.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL, NAME = "https://pubs.usgs.gov/bul/2131/report.pdf", "report.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.31451                               # J/(mol K), the value of the report
MADE_OF = {                               # the elements in one formula unit
    "Al2O3": {"Al": 2, "O2": 1.5}, "CO": {"C": 1, "O2": 0.5}, "CO2": {"C": 1, "O2": 1}, "Cu2O": {"Cu": 2, "O2": 0.5},
    "Fe0.947O": {"Fe": 0.947, "O2": 0.5}, "Fe2O3": {"Fe": 2, "O2": 1.5}, "H2O(g)": {"H2": 1, "O2": 0.5},
    "MgO": {"Mg": 1, "O2": 0.5}, "PbO": {"Pb": 1, "O2": 0.5}, "SnO2": {"Sn": 1, "O2": 1}, "ZnO": {"Zn": 1, "O2": 0.5},
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check():
    rows, worst = table("oxides.csv"), 0
    for r, k in zip(rows, table("log-k.csv"), strict=True):
        t, g = float(r["T_K"]), float(r["dfG_kJ_per_mol"])
        off = abs(-1000 * g / (R * t * math.log(10)) - float(k["log10_Kf"]))
        room = 1000 * 0.05 / (R * t * math.log(10)) + 0.005
        worst = max(worst, off / room)
        if (r["substance"], r["T_K"]) != (k["substance"], k["T_K"]) or off > 3.5 * room:
            fault(f"{r['substance']} at {r['T_K']} K: log K of the report does not follow from the Gibbs energy")
    print(f"{len(rows)} rows; log K follows from the Gibbs energy within {worst:.1f} times the rounding")
    s = {r["element"]: float(r["S298_J_per_molK"]) for r in table("elements.csv")}
    off, first = 0, [r for r in rows if r["T_K"] == "298.15"]
    for r, u in zip(first, table("uncertainty.csv"), strict=True):
        entropy = float(r["S_J_per_molK"]) - sum(n * s[e] for e, n in MADE_OF[r["substance"]].items())
        d = float(r["dfH_kJ_per_mol"]) - 298.15 * entropy / 1000 - float(r["dfG_kJ_per_mol"])
        off = max(off, abs(d))
        if abs(d) > 0.15:
            fault(f"{r['substance']}: the entropies of the elements give another Gibbs energy at 298.15 K, by {d:.2f}")
        if (u["substance"], u["dfG298_kJ_per_mol"]) != (r["substance"], r["dfG_kJ_per_mol"]):
            fault(f"{r['substance']}: the uncertainty stands beside another number")
    print(f"at 298.15 K the entropies of the elements give the Gibbs energies within {off:.2f} kJ/mol")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault("the report is not the file that was read for this data set; compare the tables by eye")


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
