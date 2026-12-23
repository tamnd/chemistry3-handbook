"""Fetch the sources of the data set group-15, build the numbers of the chapter "Nitrogen and Phosphorus" and check them.

Heats: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical Thermodynamic Properties",
National Bureau of Standards Technical Note 270-3 (1968).
Phosphate rock: U.S. Geological Survey, "Mineral Commodity Summaries", nine sheets of the years 2000 to 2025.

usage:
  python3 -I fetch.py DIR      download the reports to DIR and check their sums, then check the numbers
  python3 -I fetch.py --check  check the numbers only, without the network
  python3 -I fetch.py --show   print the numbers too

Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OLD = "https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/mcs/mcs{0}.pdf"
NEW = "https://pubs.usgs.gov/periodicals/mcs{0}/mcs{0}-phosphate.pdf"
FILES = {"nbstechnicalnote270-3.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf"}
FILES.update({f"mcs{year}.pdf": OLD.format(year) for year in (2000, 2005, 2010, 2011, 2015)})
FILES.update({f"mcs{year}-phosphate.pdf": NEW.format(year) for year in (2020, 2021, 2023, 2025)})
CAL = 4.184                                             # J, the calorie of the source
T = 298.15                                              # K
P, O, C = 30.973762, 15.999, 12.011                     # g/mol

faults = []


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def heats():
    """Enthalpies of formation, kJ/mol."""
    return {row["species"]: float(row["dfH_kcal"]) * CAL for row in read("heats.csv")}


def entropies():
    """Standard entropies, J/(K mol)."""
    return {row["species"]: float(row["S_cal"]) * CAL for row in read("heats.csv") if row["S_cal"]}


def rock():
    """Year, production and reserves in million tonnes, for the nine sheets."""
    return [(int(r["year"]), int(r["production_kt"]) / 1000, int(r["reserves_kt"]) / 1000) for r in read("phosphate-world.csv")]


def countries():
    """Country, production and reserves of 2024 in million tonnes."""
    return [(r["country"], int(r["production_kt"]) / 1000, int(r["reserves_kt"]) / 1000) for r in read("phosphate-countries.csv")]


def numbers():
    """Every number of the chapter that comes from the tables, by name."""
    h, s = heats(), entropies()
    n, p, a = h["N(g)"], h["P(g)"], h["As(g)"]
    n_h = (n + 3 * h["H(g)"] - h["NH3(g)"]) / 3
    p_h = (p + 3 * h["H(g)"] - h["PH3(g)"]) / 3
    out = {
        "N#N": 2 * n, "N-H": n_h, "N-N": 2 * n + 4 * h["H(g)"] - h["N2H4(g)"] - 4 * n_h,
        "P#P": 2 * p - h["P2(g)"], "P-P in P4": (4 * p - h["P4(g)"]) / 6,
        "P-H": p_h, "P-P in P2H4": 2 * p + 4 * h["H(g)"] - h["P2H4(g)"] - 4 * p_h,
        "As#As": 2 * a - h["As2(g)"], "As-As": (4 * a - h["As4(g)"]) / 6,
        "O=O": 2 * h["O(g)"], "O-H": (2 * h["H(g)"] + h["O(g)"] - h["H2O(g)"]) / 2,
        "C=O": (h["C(g)"] + 2 * h["O(g)"] - h["CO2(g)"]) / 2,
        "red": h["P(cr red)"], "black": h["P(cr black)"], "P4(g) per P": h["P4(g)"] / 4, "P2(g) per P": h["P2(g)"] / 2,
        "P(g)": p, "burn P4": h["P4O10(cr hexagonal)"], "burn P, kJ/g": -h["P4O10(cr hexagonal)"] / (4 * P),
        "burn C, kJ/g": -h["CO2(g)"] / C, "burn red P, kJ/g": -(h["P4O10(cr hexagonal)"] - 4 * h["P(cr red)"]) / (4 * P),
        "NO": h["NO(g)"], "two NO2 join, H": h["N2O4(g)"] - 2 * h["NO2(g)"], "two NO2 join, S": s["N2O4(g)"] - 2 * s["NO2(g)"],
        "P4O10 + 6 H2O to crystals": 4 * h["H3PO4(cr)"] - h["P4O10(cr hexagonal)"] - 6 * h["H2O(liq)"],
        "H4P2O7 + H2O": 2 * h["H3PO4(aq)"] - h["H4P2O7(aq)"] - h["H2O(liq)"],
        "H2P2O7 2- + H2O": 2 * h["H2PO4-(aq)"] - h["H2P2O7^2-(aq)"] - h["H2O(liq)"],
    }
    out["four N, gap"] = 2 * out["N#N"] - 6 * out["N-N"]
    out["four P, gap"] = 6 * out["P-P in P4"] - 2 * out["P#P"]
    out["four As, gap"] = 6 * out["As-As"] - 2 * out["As#As"]
    out["two NO2 join, balance K"] = 1000 * out["two NO2 join, H"] / out["two NO2 join, S"]
    out["P in P2O5, percent"] = 100 * 2 * P / (2 * P + 5 * O)
    return out


PRINTED = {"N#N": 945.4, "N-H": 390.9, "N-N": 158.3, "P#P": 484.9, "P-P in P4": 199.9, "P-H": 321.0, "P-P in P2H4": 196.1,
           "As#As": 382.8, "As-As": 177.7, "O=O": 498.3, "O-H": 463.5, "C=O": 804.3, "red": -17.6, "black": -39.3,
           "P4(g) per P": 14.7, "P2(g) per P": 72.2, "P(g)": 314.6, "burn P4": -2984.0, "burn P, kJ/g": 24.1, "burn C, kJ/g": 32.8,
           "burn red P, kJ/g": 23.5, "NO": 90.2, "two NO2 join, H": -57.2, "two NO2 join, S": -175.7,
           "P4O10 + 6 H2O to crystals": -417.2, "H4P2O7 + H2O": -22.3, "H2P2O7 2- + H2O": -28.1,
           "four N, gap": 941.2, "four P, gap": 229.8, "four As, gap": 300.4, "two NO2 join, balance K": 325.5,
           "P in P2O5, percent": 43.64}


def check(show=False):
    got = numbers()
    for name, value in got.items():
        if show:
            print(f"{name:28} {value:10.3f}")
        if abs(value - PRINTED[name]) > 0.06:
            faults.append(name)
            print(f"fault: {name} is {value:.3f}, the chapter prints {PRINTED[name]}")
    if show:
        for year, made, left in rock():
            print(year, made, left, round(left / made, 1), "years")
    print(f"{len(got)} numbers were computed again")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3 data check"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        if got != want[name]:
            faults.append(name)
            print("fault:", name, "has another sum than on the first day")
        print(name, got)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
