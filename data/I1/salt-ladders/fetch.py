"""Fetch the sources of the data set salt-ladders, build the ladders of the salts and check them.

Heats of atoms and crystals: D. D. Wagman, W. H. Evans, V. B. Parker and others, "Selected Values of Chemical
Thermodynamic Properties", National Bureau of Standards Technical Note 270, parts 3, 4, 6 and 8 (1968 to 1981).
Cells: H. E. Swanson and others, "Standard X-ray Diffraction Powder Patterns", National Bureau of Standards Circular 539,
volumes 1 to 5 and 7 (1953 to 1957).
Ionization energies: NIST Atomic Spectra Database. Electron affinities: NIST Chemistry WebBook.

usage:
  python3 -I fetch.py DIR       download the ten reports to DIR and check their sums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --ladders print the ladder of each salt and the heat of the twelve formulas of the milestone

An ion in the gas is built from its atom. Each electron that leaves costs its ionization energy and 5/2 RT, because the
table counts the free electron as a gas at 25 °C. An electron that is taken gives the electron affinity and 5/2 RT back.
The reports hold their own values for these ions. They are left out: the older parts have other electron affinities, and
part 8 has the ion of lithium without the 5/2 RT. The edition of 1982 repaired both. The chapter cites that edition, and
PRINTED has the values that the chapter prints from it.
Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = "https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-{}.pdf"
CIRC = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular539v{}.pdf"
FILES = {f"nbstechnicalnote270-{p}.pdf": NOTE.format(p) for p in "3468"} | {
    f"nbscircular539v{v}.pdf": CIRC.format(v) for v in "123457"}
CAL = 4.184                                             # J, the calorie of the source
EV = 96.48533212                                        # kJ/mol for 1 eV
HEAT = 2.5 * 8.314462618e-3 * 298.15                    # kJ/mol, 5/2 RT at 25 °C
C = 138935.46                                           # kJ pm/mol, N_A e^2 / (4 pi eps0)
PATTERN = {"NaCl": (1.747565, 2), "CsCl": (1.762675, 3 ** 0.5 / 2), "ZnS": (1.638055, 3 ** 0.5 / 4),
           "CaF2": (2.519392, 3 ** 0.5 / 4)}            # Madelung constant, shortest distance as a part of the edge
NOBLE = {"Li": 5, "F": 7, "Na": 7, "Mg": 7, "O": 7, "Cl": 9, "K": 9, "Ca": 9, "Cu": 9, "Br": 10, "Rb": 10, "Ag": 10,
         "I": 12, "Cs": 12, "Tl": 12, "Sr": 10, "Ba": 12}
CHARGE = {"MgO": 4, "CaO": 4, "CaF2": 2, "SrF2": 2, "BaF2": 2}
PRINTED = {"H+": 1536.2, "H-": 139.0, "Li+": 685.8, "Li2+": 7990.1, "Na+": 609.4, "Na2+": 5177.0, "K+": 514.3,
           "K2+": 3572.3, "Rb+": 490.1, "Cs+": 458.0, "Mg+": 891.6, "Mg2+": 2348.5, "Mg3+": 10087.3, "Ca+": 774.3,
           "Ca2+": 1925.9, "Sr2+": 1790.5, "Ba2+": 1660.4, "Al+": 909.4, "Al2+": 2732.2, "Al3+": 5483.2, "Cu+": 1090.0,
           "Ag+": 1021.7, "Tl+": 777.8,
           "Ne+": 2087.0, "Ar+": 1526.8, "Xe+": 1176.5, "F-": -255.4, "Cl-": -233.1, "Br-": -219.1, "I-": -197.0}
LOANS = [("Na", 2, "Cl", "MgCl2", 2187), ("K", 2, "Cl", "CaCl2", 851), ("Li", 2, "F", "MgF2", 4518),
         ("Mg", 3, "Cl", "AlCl3", 3900), ("Mg", 1, "Cl", "NaCl", -129), ("Ca", 1, "Cl", "KCl", -177),
         ("Al", 2, "Cl", "MgCl2", -258), ("Ar", 1, "Cl", "KCl", 576), ("Ne", 1, "F", "NaF", 904),
         ("Xe", 1, "F", "CsF", 165), ("Xe", 1, "Cl", "CsCl", 275), ("H", 1, "Cl", "LiCl", 442)]
WIDER = {"I-": 2.6,                                     # kJ/mol; the edition of 1982 prints -197 without a decimal
         "Na2+": 1.1, "Al+": 0.8, "Al2+": 0.8, "Al3+": 0.8}   # a newer ionization energy or heat of the atom

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def heats():
    return {row["species"]: float(row["dfH_kcal"]) * CAL for row in read("heats.csv")}


def ions():
    """The enthalpy of formation of each ion in the gas, from the atom and the prices of its electrons."""
    table, out = heats(), {}
    for row in read("electrons.csv"):
        atom = 0.0 if row["element"] in ("Ne", "Ar", "Xe") else table[row["element"] + "(g)"]
        up = atom
        for n in (1, 2, 3):
            if not row[f"I{n}_eV"]:
                break
            up += float(row[f"I{n}_eV"]) * EV + HEAT
            out[row["element"] + (f"{n}+" if n > 1 else "+")] = up
        if row["Eea_eV"]:
            out[row["element"] + "-"] = atom - float(row["Eea_eV"]) * EV - HEAT
    return out


def parts(salt):
    """The metal, the number of halide ions and the halogen of a salt such as MgCl2."""
    n = int(salt[-1]) if salt[-1].isdigit() else 1
    body = salt.rstrip("23")
    cut = max(i for i, letter in enumerate(body) if letter.isupper())
    return body[:cut], n, body[cut:]


def lattice(salt, table, ion):
    metal, n, halogen = parts(salt)
    return ion[metal + (f"{n}+" if n > 1 else "+")] + n * ion[halogen + "-"] - table[salt + "(cr)"]


def estimate(row):
    """The distance in pm, the bare pull and the estimate of Born and Lande in kJ/mol."""
    constant, part = PATTERN[row["pattern"]]
    metal, _, other = parts(row["salt"])
    r = 100 * float(row["a_A"]) * part
    if row["pattern"] == "NaCl":
        r = 50 * float(row["a_A"])
    pull = constant * C * CHARGE.get(row["salt"], 1) / r
    n = (NOBLE[metal] + NOBLE[other]) / 2
    return r, pull, pull * (1 - 1 / n)


def check(show=False):
    table, ion = heats(), ions()
    for name, value in PRINTED.items():
        if abs(ion[name] - value) > WIDER.get(name, 0.6):
            fault(f"{name}: {ion[name]:.2f}, the chapter prints {value}")
    cells = {row["salt"]: estimate(row) for row in read("cells.csv")}
    count = 0
    for species in table:
        salt = species.removesuffix("(cr)")
        if salt == species:
            continue
        e = lattice(salt, table, ion)
        count += 1
        if show:
            r = "  ".join(f"{x:8.1f}" for x in cells[salt]) if salt in cells else ""
            print(f"{salt:6} {e:8.1f}  {r}")
        if salt in cells and parts(salt)[0] in ("Li", "Na", "K", "Rb") and not 0.93 < cells[salt][2] / e < 0.975:
            fault(f"{salt}: the estimate is {cells[salt][2]:.1f} and the ladder {e:.1f}")
    for metal, n, halogen, lender, want in LOANS:
        got = ion[metal + (f"{n}+" if n > 1 else "+")] + n * ion[halogen + "-"] - lattice(lender, table, ion)
        if show:
            print(f"{metal}{halogen}{n if n > 1 else '':1} with the lattice of {lender}: {got:+.0f}")
        if abs(got - want) > 1.5:
            fault(f"{metal}{halogen}{n} comes out as {got:.1f}, the chapter prints {want}")
    print(f"{len(ion)} ions, {count} ladders, {len(cells)} cells and {len(LOANS)} formulas with a loan were computed")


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
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if not sys.argv[1].startswith("--"):
        fetch(sys.argv[1])
    check(show=sys.argv[1] == "--ladders")
    sys.exit(1 if faults else 0)
