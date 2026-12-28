"""Fetch the source of the data set mineral-energies and check the numbers.

R. A. Robie and B. S. Hemingway, "Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5
Pascals) Pressure and at Higher Temperatures", U.S. Geological Survey Bulletin 2131 (1995).

usage:
  python3 -I fetch.py DIR       download the report (22 MB) to DIR and check that it is the file that was read, then check
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the download: 2026-12-28.

The checks:
  * the two typings are the same;
  * the report prints log10 K beside the Gibbs energy of formation; each row must give the same number from both;
  * the uncertainties stand beside the same Gibbs energies;
  * the four buffers of Chapter 10 are computed from the rows and printed;
  * the pressures of Chapter 6 are computed from the rows and the volumes and printed.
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
BUFFERS = {                               # what stands on each side of a reaction with one O2
    "hematite, magnetite": {"hematite": 6, "magnetite": -4},
    "nickel oxide, nickel": {"bunsenite": 2},
    "quartz, fayalite, magnetite": {"magnetite": 2, "quartz": 3, "fayalite": -3},
    "wustite, iron": {"wustite": 2},
}
PRESSURES = {                             # what stands on each side of a reaction between solids, for Chapter 6
    "kyanite to andalusite": ({"kyanite": -1, "andalusite": 1}, ("700", "800", "900")),
    "kyanite to sillimanite": ({"kyanite": -1, "sillimanite": 1}, ("800", "900", "1000")),
    "anorthite to grossular, kyanite, quartz": ({"anorthite": -3, "grossular": 1, "kyanite": 2, "quartz": 1}, ("800", "900", "1000")),
    "graphite to diamond": ({"graphite": -1, "diamond": 1}, ("298.15", "900", "1200", "1500")),
    "calcite to aragonite": ({"calcite": -1, "aragonite": 1}, ("298.15", "500", "700")),
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def typed_twice(name):
    """The rows of a table that was typed two times, with the Gibbs energy compared with the logarithm beside it."""
    rows, worst = table(f"extract/{name}"), 0
    if rows != table(f"typed-again/{name}"):
        fault(f"{name}: the two typings are not the same")
    for r in rows:
        t, g = float(r["T_K"]), float(r["dfG_kJ_per_mol"])
        off = abs(-1000 * g / (R * t * math.log(10)) - float(r["log10_Kf"]))
        room = 1000 * 0.05 / (R * t * math.log(10)) + 0.005
        worst = max(worst, off / room)
        if off > 3.5 * room:
            fault(f"{r['mineral']} at {r['T_K']} K: log K of the report does not follow from the Gibbs energy")
    print(f"{name}: {len(rows)} rows; log K follows from the Gibbs energy within {worst:.1f} times the rounding")
    return {(r["mineral"], r["T_K"]): float(r["dfG_kJ_per_mol"]) for r in rows}


def buffers():
    energy = typed_twice("minerals.csv")
    for u in table("extract/uncertainty.csv"):
        if energy[u["mineral"], "298.15"] != float(u["dfG298_kJ_per_mol"]):
            fault(f"{u['mineral']}: the uncertainty stands beside another number")
    for name, parts in BUFFERS.items():
        words = []
        for t in ("1200", "1300", "1400"):
            d = sum(n * energy[m, t] for m, n in parts.items())
            words.append(f"{t} K {d:.1f} kJ, log f {1000 * d / (R * float(t) * math.log(10)):.2f}")
        print(f"{name}: " + "; ".join(words))


def pressures():
    energy, volume = typed_twice("pressure.csv"), {}
    for v in table("extract/volumes.csv"):
        volume[v["mineral"]] = float(v["V_cm3_per_mol"])
        here = float(v["dfG298_kJ_per_mol"])
        if energy.get((v["mineral"], "298.15"), here) != here:
            fault(f"{v['mineral']}: the volume stands beside another Gibbs energy")
    for name, (parts, kelvins) in PRESSURES.items():
        dv, words = sum(n * volume[m] for m, n in parts.items()), []
        for t in kelvins:
            d = sum(n * energy.get((m, t), 0) for m, n in parts.items())
            words.append(f"{t} K {d:.1f} kJ, {-d / dv:.2f} GPa")
        print(f"{name}: {dv:.2f} cm3; " + "; ".join(words))
    swap = volume["pyrope"] + volume["annite"] - volume["almandine"] - volume["phlogopite"]
    print(f"iron and magnesium between garnet and mica: {swap:.2f} cm3")


def check():
    buffers()
    pressures()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault("the report is not the file that was read for this data set; compare the tables by eye")


def main(args):
    if len(args) != 1 or (args[0].startswith("-") and args[0] != "--check"):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
