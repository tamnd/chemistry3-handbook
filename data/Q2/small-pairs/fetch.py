#!/usr/bin/env python3
"""Two neon atoms, the stretched hydrogen molecule, and what one determinant misses in water. For Chapter 2 of volume Q2.

usage:
  python fetch.py --check     check the tables. Only the standard library, no network
  python fetch.py --make      compute the tables with PySCF
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
NEON = (260, 270, 280, 290, 300, 310, 320, 330, 340, 360, 380, 400, 450, 500, 600)
HYDROGEN = (50, 60, 70, 74, 80, 90, 100, 120, 140, 160, 180, 200, 250, 300, 350, 400, 500, 600)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def make():
    os.environ["OMP_WAIT_POLICY"] = "passive"
    from pyscf import cc, dft, fci, gto, lib, mp, scf
    from pyscf.dispersion import dftd4

    lib.num_threads(2)

    # Water in 6-31G at the shape of data/Q1/bonds-hf, all ten electrons in play
    half = math.radians(52.24)
    m = gto.M(atom=[("O", (0, 0, 0)), ("H", (0, 0.9578 * math.sin(half), 0.9578 * math.cos(half))), ("H", (0, -0.9578 * math.sin(half), 0.9578 * math.cos(half)))],
              basis="6-31g", verbose=0)
    f = scf.RHF(m).run(conv_tol=1e-11)
    c = cc.CCSD(f).run(conv_tol=1e-9)
    write("water-steps", ["method", "energy_Eh"], [[k, "%.6f" % e] for k, e in (("HF", f.e_tot), ("MP2", mp.MP2(f).run().e_tot), ("CCSD", c.e_tot), ("CCSD(T)", c.e_tot + c.ccsd_t()))])

    # Hydrogen: the energy above two atoms far apart, in the same set
    atom = scf.UHF(gto.M(atom="H", spin=1, basis="cc-pvtz", verbose=0)).run(conv_tol=1e-12).e_tot
    rows = []
    for r in HYDROGEN:
        m = gto.M(atom=[("H", (0, 0, 0)), ("H", (0, 0, r / 100))], basis="cc-pvtz", verbose=0)
        f = scf.RHF(m).run(conv_tol=1e-11)
        e = [f.e_tot, mp.MP2(f).run().e_tot, fci.FCI(f).kernel()[0]]
        rows.append([r] + ["%.2f" % ((x - 2 * atom) * KJ) for x in e] + ["%.2f" % ((f.mo_energy[1] - f.mo_energy[0]) * 27.211386)])
    write("hydrogen", ["distance_pm", "HF_kJ_mol", "MP2_kJ_mol", "all_kJ_mol", "gap_eV"], rows)

    # Neon: the energy of the pair minus two atoms, each atom with the functions of the other one
    def neon(r, kept):
        a = [("Ne" if i in kept else "ghost-Ne", (0, 0, i * r / 100)) for i in (0, 1)]
        m = gto.M(atom=a, basis="aug-cc-pvqz", verbose=0)
        f = scf.RHF(m).run(conv_tol=1e-12)
        c = cc.CCSD(f, frozen=len(kept)).run(conv_tol=1e-10)
        k = dft.RKS(m)
        k.xc = "b3lyp"
        k.grids.atom_grid = (99, 590)
        k.grids.prune = None
        k.run(conv_tol=1e-11)
        return f.e_tot, k.e_tot, c.e_tot + c.ccsd_t()

    def far(places):
        return float(dftd4.DFTD4Dispersion(gto.M(atom=[("Ne", (0, 0, z)) for z in places], basis="sto-3g", verbose=0), xc="b3lyp").get_dispersion()["energy"])

    there = os.path.join(HERE, "extract", "neon.csv")                       # distances that are there are not computed again
    rows = [list(x.values()) for x in table("neon")] if os.path.exists(there) else []
    for r in NEON[len(rows):]:
        x = [(a - 2 * b) * KJ * 1000 for a, b in zip(neon(r, (0, 1)), neon(r, (0,)))]
        d4 = (far((0, r / 100)) - 2 * far((0,))) * KJ * 1000
        rows.append([r] + ["%.1f" % v for v in (x[0], x[1], x[1] + d4, x[2])])
        print(*rows[-1], flush=True)
        write("neon", ["distance_pm", "HF_J_mol", "B3LYP_J_mol", "B3LYP_D4_J_mol", "CCSD_T_J_mol"], rows)


def check():
    w = {r["method"]: float(r["energy_Eh"]) for r in table("water-steps")}
    assert abs(w["HF"] + 75.983974) < 2e-6 and all(w["HF"] > w[k] > -76.120876 for k in ("MP2", "CCSD", "CCSD(T)"))
    h = table("hydrogen")
    assert len(h) == len(HYDROGEN) and all(float(r["all_kJ_mol"]) < float(r["HF_kJ_mol"]) for r in h) and abs(float(h[-1]["all_kJ_mol"])) < 1
    n = table("neon")
    assert len(n) == len(NEON) and all(float(r["HF_J_mol"]) > -1 for r in n) and min(float(r["CCSD_T_J_mol"]) for r in n) < 0
    low = {k: min(n, key=lambda r: float(r[k])) for k in ("B3LYP_J_mol", "B3LYP_D4_J_mol", "CCSD_T_J_mol")}
    print("small-pairs: water", w, "neon valleys", {k: (r["distance_pm"], r[k]) for k, r in low.items()})


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
