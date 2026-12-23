"""Fetch the sources of the data set alkali-metals, compute the ladders of the five metals and check them.

Heats and Gibbs energies: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical
Thermodynamic Properties", National Bureau of Standards Technical Note 270, parts 3 and 8 (1968 and 1981).
Ionization energies: NIST Atomic Spectra Database, in the data set salt-ladders beside this one.
Conductance in ammonia: C. A. Kraus, "The Properties of Electrically Conducting Systems", 1922, tables CL and CLI.
Lines: NIST, "Strong Lines". Ring: C. M. Choi, J. Heo and N. J. Kim, Chemistry Central Journal 2012, 6, 84, table 2.

usage:
  python3 -I fetch.py DIR       download the two reports to DIR and check their sums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --show    print every number that the chapter takes from here

The free electron is counted as a gas at 25 °C, so an electron that leaves an atom costs the ionization energy and
5/2 RT. The third step, from the ion and the electron in the gas to the ion in water and hydrogen, is what is left of the
enthalpy of formation of the ion in water. PRINTED has the numbers as the chapter prints them. Its potentials are the ones
of the edition of 1982, as in the other chapters of the volume; the one of caesium differs from the Technical Note by 1 mV.
Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SISTER = os.path.join(os.path.dirname(HERE), "salt-ladders", "extract")
NOTE = "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-{}.pdf"
FILES = {f"nbstechnicalnote270-{p}.pdf": NOTE.format(p) for p in "38"}
CAL = 4.184                                             # J, the calorie of the source
F = 96.48533212                                         # kJ/mol for 1 V and one electron
R, T = 8.314462618e-3, 298.15                           # kJ/(mol K) and K
HEAT = 2.5 * R * T                                      # kJ/mol, 5/2 RT at 25 °C
METALS = ["Li", "Na", "K", "Rb", "Cs"]
MASS = {"Li": 6.94, "Na": 22.98977, "K": 39.0983, "Rb": 85.4678, "Cs": 132.90545}    # g/mol
PRINTED = {
    "with water": [-222.7, -184.3, -196.5, -195.3, -202.4],                     # kJ/mol of metal
    "atom": [159.4, 107.3, 89.2, 80.9, 76.1],
    "electron": [526.4, 502.0, 425.0, 409.2, 381.9],
    "into water": [-964.3, -849.5, -766.6, -741.3, -716.2],
    "ion in water": [-278.5, -240.1, -252.4, -251.2, -258.3],
    "Gibbs": [-293.3, -261.9, -283.3, -284.0, -292.0],
    "volt": [-3.040, -2.714, -2.936, -2.943, -3.027],
    "mAh": [3862, 1166, 685, 314, 202],
}
OXIDES = {("Li", "peroxide"): 36.4, ("Na", "peroxide"): 96.7, ("K", "peroxide"): 132.6, ("Rb", "peroxide"): 133.1,
          ("Na", "superoxide"): 9.6, ("K", "superoxide"): 75.7, ("Rb", "superoxide"): 85.4,
          ("Na", "both"): 106.3, ("K", "both"): 208.4, ("Rb", "both"): 218.4, ("Cs", "both"): 226.6}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(name, folder=os.path.join(HERE, "extract")):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def table(column="dfH_kcal"):
    """A column of thermo.csv in kJ/mol (or J/(mol K) for the entropies), without the empty places."""
    return {row["species"]: float(row[column]) * CAL for row in read("thermo.csv") if row[column]}


def steps(metal):
    """Metal to atom, atom to ion and electron, ion and electron to ion in water and hydrogen; kJ/mol."""
    h = table()
    price = {row["element"]: float(row["I1_eV"]) * F for row in read("electrons.csv", SISTER) if row["I1_eV"]}
    atom, electron = h[metal + "(g)"], price[metal] + HEAT
    return atom, electron, h[metal + "+(aq)"] - atom - electron


def with_water(metal, column="dfH_kcal"):
    """M(s) + H2O(l) -> M+(aq) + OH-(aq) + 1/2 H2(g), kJ for one mole of metal."""
    h = table(column)
    return h[metal + "+(aq)"] + h["OH-(aq)"] - h["H2O(l)"]


def volt(metal):
    return table("dfG_kcal")[metal + "+(aq)"] / F


def oxides(metal):
    """The enthalpy that it costs to drive out oxygen, kJ for each M2O2 or M2O that is made."""
    h, out = table(), {}
    oxide, per, sup = (h.get(metal + x + "(cr)") for x in ("2O", "2O2", "O2"))
    if per is not None:
        out["peroxide"] = oxide - per                   # M2O2 -> M2O + 1/2 O2
    if per is not None and sup is not None:
        out["superoxide"] = per - 2 * sup               # 2 MO2 -> M2O2 + O2
    if sup is not None:
        out["both"] = oxide - 2 * sup                   # 2 MO2 -> M2O + 3/2 O2
    return out


def charge(metal):
    return F * 1e6 / 3600 / MASS[metal]                 # mAh for one gram


def exchange():
    """CsF + LiI -> CsI + LiF, enthalpy in kJ/mol; the heats of the crystals are in the sister data set."""
    h = {row["species"]: float(row["dfH_kcal"]) * CAL for row in read("heats.csv", SISTER)} | table()
    return h["CsI(cr)"] + h["LiF(cr)"] - h["CsF(cr)"] - h["LiI(cr)"]


def ring():
    """Constants of dibenzo-18-crown-6 in water from the measured energies, as decimal logarithms."""
    return {row["ion"]: float(row["measured_water_kcal"]) * CAL / (R * T * math.log(10)) for row in read("ring.csv")}


def columns():
    a = [steps(m) for m in METALS]
    return {"with water": [with_water(m) for m in METALS], "atom": [x[0] for x in a], "electron": [x[1] for x in a],
            "into water": [x[2] for x in a], "ion in water": [sum(x) for x in a],
            "Gibbs": [table("dfG_kcal")[m + "+(aq)"] for m in METALS], "volt": [volt(m) for m in METALS],
            "mAh": [charge(m) for m in METALS]}


def check(show=False):
    got = columns()
    for name, want in PRINTED.items():
        if show:
            print(f"{name:13}", " ".join(f"{x:9.3f}" for x in got[name]))
        unit = {"volt": 0.0011, "mAh": 0.51}.get(name, 0.051)
        for metal, a, b in zip(METALS, got[name], want):
            if abs(a - b) > unit:
                fault(f"{metal}, {name}: {a:.3f}, the chapter prints {b}")
    for (metal, name), want in OXIDES.items():
        value = oxides(metal)[name]
        if show:
            print(f"{metal} {name}: {value:.1f}")
        if abs(value - want) > 0.051:
            fault(f"{metal}, {name}: {value:.2f}, the chapter prints {want}")
    if show:
        print("CsF + LiI:", round(exchange(), 1))
        print("log K of the ring in water:", {k: round(v, 2) for k, v in ring().items()})
        print("Gibbs energy with water:", [round(with_water(m, "dfG_kcal"), 1) for m in METALS])
        print("heat of one gram with water:", [round(with_water(m) / MASS[m], 2) for m in METALS])
    print(f"{len(table())} enthalpies, {len(PRINTED) * 5} numbers of the metals and {len(OXIDES)} of the oxides were computed")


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
        if name in want and got != want[name]:
            fault(f"{name} has another sum than on the first day")
        print(name, got)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1].startswith("-") and sys.argv[1] not in ("--check", "--show"):
        sys.exit(__doc__)
    if not sys.argv[1].startswith("-"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--show")
    sys.exit(1 if faults else 0)
