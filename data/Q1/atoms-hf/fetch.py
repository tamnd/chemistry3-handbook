#!/usr/bin/env python3
"""What one determinant gives for the first ten atoms, for argon and for some small molecules. For Chapter 13 of volume Q1.

usage:
  python fetch.py --check       check the numbers that the chapter prints. Only the standard library, no network
  python fetch.py --make FILE   compute the tables of extract/ with PySCF, about ten minutes. FILE is the table of the ionization
                                energies of H to Ne from the NIST Atomic Spectra Database, as text with tabs, in eV
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EV = 27.211386245981
ATOMS = ("H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne")
SPIN = dict(zip(ATOMS, (1, 0, 1, 0, 1, 2, 3, 2, 1, 0)))
ION_SPIN = dict(zip(ATOMS, (0, 1, 0, 1, 0, 1, 2, 3, 2, 1)))
HEADS = {
    "ionization.csv": ("atom", "stage", "energy_ev"),
    "atoms.csv": ("atom", "one_determinant_hartree", "measured_hartree", "highest_level_hartree", "ion_anew_minus_atom_hartree", "measured_first_ionization_hartree"),
    "terms.csv": ("atom", "set", "quantity", "value_hartree"),
    "argon.csv": ("r_bohr", "radial_distribution"),
    "sets.csv": ("molecule", "distance_bohr", "set", "functions", "one_determinant_hartree", "all_arrangements_hartree"),
    "water.csv": ("set", "functions", "orbital", "level_ev"),
    "lengths.csv": ("molecule", "length_pm", "angle_degrees"),
    "relativity.csv": ("atom", "one_determinant_hartree", "with_relativity_hartree")}


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows([HEADS[name], *rows])
    print(name, len(rows), flush=True)


def ionization(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for cells in csv.reader(f, delimiter="\t"):
            if len(cells) > 5 and cells[0].strip().isdigit():
                rows.append((ATOMS[int(cells[0]) - 1], int(cells[2]) + 1, cells[4].strip()))
    return rows


def make(path):
    import numpy as np
    from pyscf import ao2mo, fci, gto, scf
    from scipy.optimize import minimize, minimize_scalar

    def molecule(atoms, basis, spin=0, charge=0, unit="B"):
        return gto.M(atom=atoms, basis=basis, spin=spin, charge=charge, unit=unit, verbose=0)

    def run(m, kind=scf.RHF):
        f = kind(m)
        f.conv_tol = 1e-11
        f.kernel()
        if not f.converged:
            raise SystemExit("a calculation did not come to its end")
        return f

    energies = ionization(path)
    write("ionization.csv", energies)

    rows = []
    for s in ATOMS:
        f = run(molecule([[s, (0, 0, 0)]], "cc-pv5z", SPIN[s]), scf.UHF)
        level = max(max(e[o > 0], default=-1e9) for e, o in zip(f.mo_energy, f.mo_occ))
        ion = 0.0 if s == "H" else run(molecule([[s, (0, 0, 0)]], "cc-pv5z", ION_SPIN[s], 1), scf.UHF).e_tot
        mine = {n: float(e) for a, n, e in energies if a == s}
        rows.append((s, *(f"{x:.6f}" for x in (f.e_tot, -sum(mine.values()) / EV, level, ion - f.e_tot, mine[1] / EV))))
    write("atoms.csv", rows)

    rows = []
    for s, basis in (("He", "cc-pv5z"), ("Li", "cc-pvqz"), ("Be", "cc-pvqz")):
        m = molecule([[s, (0, 0, 0)]], basis, SPIN[s])
        f = run(m, scf.ROHF if SPIN[s] else scf.RHF)
        n = (m.nelectron + 1) // 2
        c = f.mo_coeff[:, :n]
        one = c.T @ f.get_hcore() @ c
        two = ao2mo.restore(1, ao2mo.kernel(m, c), n)
        found = {"E": f.e_tot, "h1": one[0, 0], "J11": two[0, 0, 0, 0]}
        if n == 2:
            found |= {"h2": one[1, 1], "J12": two[0, 0, 1, 1], "K12": two[0, 1, 0, 1]}
        if s == "Be":
            found["J22"] = two[1, 1, 1, 1]
        if s == "Li":
            u = run(m, scf.UHF)
            found |= {"E_two_sets": u.e_tot, "level1_up": u.mo_energy[0][0], "level2_up": u.mo_energy[0][1], "level1_down": u.mo_energy[1][0]}
        else:
            found |= {f"level{k + 1}": f.mo_energy[k] for k in range(n)}
        rows += [(s, basis, name, f"{value:.6f}") for name, value in found.items()]
    write("terms.csv", rows)

    m = molecule([["Ar", (0, 0, 0)]], "cc-pvqz")
    f = run(m)
    r = np.arange(601) / 100
    values = m.eval_gto("GTOval", np.c_[0 * r, 0 * r, r])
    density = np.einsum("pi,ij,pj->p", values, f.make_rdm1(), values)
    write("argon.csv", [(f"{x:.2f}", f"{4 * math.pi * x * x * d:.5f}") for x, d in zip(r, density)])

    rows = []
    for name, first, charge, distance in (("H2", "H", 0, 1.4), ("HeH+", "He", 1, 1.4632)):
        for basis in ("sto-3g", "6-31g", "cc-pvdz", "cc-pvtz", "cc-pvqz"):
            m = molecule([[first, (0, 0, 0)], ["H", (0, 0, distance)]], basis, 0, charge)
            f = run(m)
            rows.append((name, distance, basis, m.nao, f"{f.e_tot:.6f}", f"{float(fci.FCI(f).kernel()[0]):.6f}"))
    write("sets.csv", rows)

    rows = []
    for basis in ("cc-pvtz", "cc-pvqz"):
        m = molecule([["O", (0, 0, 0)], ["H", (0, 0.7572, 0.5865)], ["H", (0, -0.7572, 0.5865)]], basis, unit="A")
        f = run(m)
        rows += [(basis, m.nao, k + 1, f"{e * EV:.4f}") for k, e in enumerate(f.mo_energy[:5])]
    write("water.csv", rows)

    rows = []
    for s in ("He", "Be", "Ne"):
        f = scf.RHF(molecule([[s, (0, 0, 0)]], "unc-cc-pv5z"))
        rows.append((s, *(f"{g.run(conv_tol=1e-11).e_tot:.6f}" for g in (f, f.x2c()))))
    write("relativity.csv", rows)

    rows = []
    for name, a, b, charge, start in (("H2", "H", "H", 0, 0.74), ("HF", "H", "F", 0, 0.90), ("N2", "N", "N", 0, 1.07), ("CO", "C", "O", 0, 1.10),
                                      ("F2", "F", "F", 0, 1.33), ("LiH", "Li", "H", 0, 1.60), ("HeH+", "He", "H", 1, 0.77)):
        best = minimize_scalar(lambda x: run(molecule([[a, (0, 0, 0)], [b, (0, 0, x)]], "cc-pvtz", 0, charge, "A")).e_tot,
                               bracket=(start * 0.96, start, start * 1.05), tol=1e-5)
        rows.append((name, f"{100 * best.x:.2f}", ""))

    def water(p):
        half = math.radians(p[1]) / 2
        y, z = p[0] * math.sin(half), p[0] * math.cos(half)
        return run(molecule([["O", (0, 0, 0)], ["H", (0, y, z)], ["H", (0, -y, z)]], "cc-pvtz", unit="A")).e_tot

    best = minimize(water, (0.941, 106), method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-9})
    rows.append(("H2O", f"{100 * best.x[0]:.2f}", f"{best.x[1]:.2f}"))
    write("lengths.csv", rows)


def check():
    faults = 0

    def near(what, value, printed, digits):
        nonlocal faults
        if abs(value - printed) > 0.51 * 10.0**-digits:
            print(f"fault: {what} is {value:.6f}, and the chapter prints {printed}")
            faults += 1

    atoms = {r["atom"]: [float(x) for x in list(r.values())[1:]] for r in read("atoms.csv")}
    sums = {}
    for r in read("ionization.csv"):
        sums[r["atom"]] = sums.get(r["atom"], 0) + float(r["energy_ev"])
    missing = dict(zip(ATOMS[1:], (1.14, 1.23, 2.60, 3.40, 4.41, 5.64, 7.92, 10.64, 13.76)))
    table = {"He": (0.918, 0.904, 0.862), "Li": (0.196, 0.198, 0.196), "Be": (0.309, 0.343, 0.296), "B": (0.319, 0.305, 0.296), "C": (0.439, 0.414, 0.397),
             "N": (0.571, 0.534, 0.511), "O": (0.522, 0.500, 0.442), "F": (0.680, 0.640, 0.575), "Ne": (0.850, 0.792, 0.722)}
    for s, (one, measured, level, ion, first) in atoms.items():
        near(f"the sum of the ionization energies of {s}", -sums[s] / EV, measured, 5)
        if s != "H":
            near(f"the missing part of {s} in eV", (one - measured) * EV, missing[s], 2)
            near(f"the level of {s}", -level, table[s][0], 3)
            near(f"the price of {s}", first, table[s][1], 3)
            near(f"the ion of {s}", ion, table[s][2], 3)
    t = {(r["atom"], r["quantity"]): float(r["value_hartree"]) for r in read("terms.csv")}
    near("the sum for He", 2 * t["He", "h1"] + t["He", "J11"], t["He", "E"], 4)
    near("the sum for Li", 2 * t["Li", "h1"] + t["Li", "h2"] + t["Li", "J11"] + 2 * t["Li", "J12"] - t["Li", "K12"], t["Li", "E"], 4)
    near("the sum for Be", 2 * t["Be", "h1"] + 2 * t["Be", "h2"] + t["Be", "J11"] + t["Be", "J22"] + 4 * t["Be", "J12"] - 2 * t["Be", "K12"], t["Be", "E"], 4)
    argon = [float(r["radial_distribution"]) for r in read("argon.csv")]
    hills = [k / 100 for k in range(1, 600) if argon[k - 1] < argon[k] > argon[k + 1]]
    valleys = [k for k in range(1, 600) if argon[k - 1] > argon[k] < argon[k + 1]]
    if hills != [0.06, 0.29, 1.24] or valleys != [14, 80]:
        print("fault: the hills of argon are at", hills, valleys)
        faults += 1
    near("the area up to the first valley", sum(argon[:14]) / 100 + argon[14] / 200, 2.1, 1)
    near("the area up to the second valley", sum(argon[:80]) / 100 + argon[80] / 200, 10.3, 1)
    last = {(r["molecule"], r["set"]): r for r in read("sets.csv")}
    near("H2, one determinant", float(last["H2", "cc-pvqz"]["one_determinant_hartree"]), -1.1335, 4)
    near("HeH+, one determinant", float(last["HeH+", "cc-pvqz"]["one_determinant_hartree"]), -2.9329, 4)
    near("HeH+, all arrangements", float(last["HeH+", "cc-pvqz"]["all_arrangements_hartree"]), -2.9775, 4)
    for r, printed in zip((r for r in read("water.csv") if r["set"] == "cc-pvtz"), (-559.33, -36.61, -19.30, -15.72, -13.73)):
        near("a level of water", float(r["level_ev"]), printed, 2)
    neon = next(r for r in read("relativity.csv") if r["atom"] == "Ne")
    if not 3 < (float(neon["one_determinant_hartree"]) - float(neon["with_relativity_hartree"])) * EV < 4:
        print("fault: the chapter says 3 to 4 eV of relativity for neon")
        faults += 1
    for r in read("lengths.csv"):
        printed = {"H2": 73.4, "HF": 89.8, "N2": 106.7, "CO": 110.4, "F2": 132.9, "H2O": 94.1}.get(r["molecule"])
        if printed:
            near(f"the length of {r['molecule']}", float(r["length_pm"]), printed, 1)
    print("faults:", faults)
    return faults


def main(args):
    if len(args) == 2 and args[0] == "--make":
        make(args[1])
    elif args != ["--check"]:
        print(__doc__)
        return 2
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
