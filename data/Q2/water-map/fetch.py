#!/usr/bin/env python3
"""One water molecule by seven methods in seven sets: energy, bonds, dipole moment and time. For Chapters 2 and 3 of volume Q2.

usage:
  python fetch.py --check     check the tables. Only the standard library, no network
  python fetch.py --make      compute the table with PySCF; an ended line is not computed again
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
DEBYE = 2.541746                                  # debye for one atomic unit
LENGTH, ANGLE = 0.9578, 104.48                    # the shape of data/Q2/water-ladder: angstrom and degrees
SETS = ("sto-3g", "6-31g", "6-31g*", "cc-pvdz", "aug-cc-pvdz", "cc-pvtz", "aug-cc-pvtz", "cc-pvqz")
METHODS = ("HF", "LDA", "PBE", "B3LYP", "PBE0", "MP2", "CCSD(T)")
FIELD = 0.002                                     # a weak field in atomic units: the dipole moment is the slope of the energy


def table(name):
    path = os.path.join(HERE, "extract", name + ".csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def energy(atoms, basis, method, spin=0, field=0.0):
    from pyscf import cc, dft, gto, mp, scf

    m = gto.M(atom=atoms, spin=spin, basis=basis, verbose=0)
    wave = method in ("HF", "MP2", "CCSD(T)")
    f = (scf.UHF(m) if spin else scf.RHF(m)) if wave else (dft.UKS(m) if spin else dft.RKS(m))
    if not wave:
        f.xc = {"LDA": "LDA,VWN"}.get(method, method)
        f.grids.level = 5
    if field:
        h = f.get_hcore() + field * m.intor("int1e_r")[2]
        f.get_hcore = lambda *a: h
    f.run(conv_tol=1e-12)
    push = -field * sum(z * r[2] for z, r in zip(m.atom_charges(), m.atom_coords())) if field else 0.0
    core = 1 if m.nelectron > 2 else None
    if method in ("HF", "LDA", "PBE", "B3LYP", "PBE0") or m.nelectron == 1:
        return m.nao, f.e_tot + push
    if method == "MP2":
        return m.nao, (mp.UMP2 if spin else mp.MP2)(f, frozen=core).run().e_tot + push
    c = (cc.UCCSD if spin else cc.CCSD)(f, frozen=core).run(conv_tol=1e-10)
    return m.nao, c.e_tot + c.ccsd_t() + push


def make():
    import time

    os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
    from pyscf import lib

    lib.num_threads(1)
    half = math.radians(ANGLE / 2)
    water = [("O", (0, 0, 0))] + [("H", (s * LENGTH * math.sin(half), 0, LENGTH * math.cos(half))) for s in (1, -1)]
    head = ["method", "set", "functions", "energy_Eh", "to_atoms_kJ_mol", "dipole_D", "processor_s"]
    rows = [[r[h] for h in head] for r in table("map")]
    done = {tuple(r[:2]) for r in rows}
    energy(water, "sto-3g", "PBE")                # the first run loads the program and is not counted
    for basis in SETS:
        for method in METHODS:
            if (method, basis) in done:
                continue
            start = time.process_time()
            k, e = energy(water, basis, method)
            seconds = time.process_time() - start
            atoms = energy([("O", (0, 0, 0))], basis, method, 2)[1] + 2 * energy([("H", (0, 0, 0))], basis, method, 1)[1]
            up, down = (energy(water, basis, method, 0, s * FIELD)[1] for s in (1, -1))
            rows.append([method, basis, k, "%.6f" % e, "%.1f" % ((atoms - e) * KJ), "%.4f" % (abs(up - down) / (2 * FIELD) * DEBYE), "%.2f" % seconds])
            print(*rows[-1], flush=True)
            write("map", head, rows)


def check():
    rows = {(r["method"], r["set"]): r for r in table("map")}
    assert len(rows) == len(SETS) * len(METHODS)
    # The one determinant agrees with data/Q2/water-ladder: the energy and the dipole moment, there from the cloud and here from the slope
    for name, e, d in (("sto-3g", -74.96303, 1.725), ("6-31g*", -76.00911, 2.220), ("cc-pvdz", -76.02677, 2.057), ("cc-pvtz", -76.05713, 2.026), ("cc-pvqz", -76.06479, 2.008)):
        r = rows["HF", name]
        assert abs(float(r["energy_Eh"]) - e) < 1e-5 and abs(float(r["dipole_D"]) - d) < 2e-3, name
    print("water-map: %d methods, %d sets, all right" % (len(METHODS), len(SETS)))


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
