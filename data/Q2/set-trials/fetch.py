#!/usr/bin/env python3
"""What different basis sets can do and cannot do: shape and waves of water, the angle of ammonia, the outer cloud of the chloride ion, water in a field,
the cloud of a bond with and without a star, MP2 on the ladder, and the exponents of nine sets. For Chapter 3 of volume Q2.

usage:
  python fetch.py --check     check the tables. Only the standard library, no network
  python fetch.py --make      compute the tables with PySCF, some minutes; a table that is there is not computed again
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
BOHR = 0.529177211                                # angstrom
LENGTH, ANGLE = 0.9578, 104.48                    # the shape of data/Q2/water-ladder: angstrom and degrees
SHAPES = ("sto-3g", "3-21g", "6-31g", "6-31g*", "cc-pvdz", "aug-cc-pvdz", "def2-tzvp", "cc-pvtz", "aug-cc-pvtz")
AMMONIA = ("sto-3g", "6-31g", "6-31g*", "cc-pvdz", "aug-cc-pvdz", "cc-pvtz")
CHLORIDE = ("cc-pvdz", "aug-cc-pvdz", "cc-pvtz", "aug-cc-pvtz", "cc-pvqz", "aug-cc-pvqz")
PULLED = ("sto-3g", "6-31g", "6-31g*", "cc-pvdz", "cc-pvtz", "cc-pvqz", "aug-cc-pvdz", "aug-cc-pvtz", "aug-cc-pvqz")
PRINTED = ("sto-3g", "3-21g", "6-31g", "6-31g*", "cc-pvdz", "aug-cc-pvdz", "cc-pvtz", "def2-tzvp", "aug-cc-pvtz")
RUNGS = ("cc-pvdz", "cc-pvtz", "cc-pvqz", "cc-pv5z")
FIELD = 0.002                                     # a weak field in atomic units


def path(name):
    return os.path.join(HERE, "extract", name + ".csv")


def table(name):
    with open(path(name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(path(name), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    print(name, len(rows), flush=True)


def water(length=LENGTH, angle=ANGLE):
    """Oxygen at the start, the axis of the molecule along z, the molecule in the plane of x and z."""
    half = math.radians(angle / 2)
    return [("O", (0, 0, 0))] + [("H", (s * length * math.sin(half), 0, length * math.cos(half))) for s in (1, -1)]


def ammonia(length, angle):
    """Three equal bonds with equal angles between them, the axis along z."""
    side = 2 * length * math.sin(math.radians(angle / 2)) / math.sqrt(3)
    z = -math.sqrt(max(0.0, length ** 2 - side ** 2))
    return [("N", (0, 0, 0))] + [("H", (side * math.cos(t), side * math.sin(t), z)) for t in (0, 2 * math.pi / 3, 4 * math.pi / 3)]


def make():
    os.environ["OMP_WAIT_POLICY"] = "passive"
    import numpy as np
    from pyscf import dft, gto, lib, scf
    from pyscf.hessian import thermo
    from pyscf.mp.dfmp2_native import DFRMP2
    from scipy.optimize import minimize

    lib.num_threads(2)

    def one(atoms, basis, charge=0, spin=0, field=0.0, **kw):
        m = gto.M(atom=atoms, basis=basis, charge=charge, spin=spin, verbose=0)
        f = scf.UHF(m) if spin else scf.RHF(m)
        if field:
            h = f.get_hcore() + field * m.intor("int1e_r")[2]
            f.get_hcore = lambda *a: h
        return f.run(conv_tol=1e-12, **kw)

    def lowest(shape, basis, start):
        r = minimize(lambda p: one(shape(p[0], 100 * p[1]), basis).e_tot, start, method="Nelder-Mead",
                     options={"xatol": 2e-5, "fatol": 1e-10, "initial_simplex": [start, [start[0] + 0.02, start[1]], [start[0], start[1] + 0.03]]})
        return r.x[0], 100 * r.x[1]

    if not os.path.exists(path("exponents")):
        rows = []
        for basis in PRINTED:
            for atom in "HO":
                count = {}
                for kind, *lines in gto.basis.load(basis, atom):
                    for k in range(1, len(lines[0])):                        # one column of weights is one function of this kind
                        count[kind] = count.get(kind, 0) + 1
                        rows += [[basis, atom, "spdfgh"[kind], count[kind], line[0], line[k]] for line in lines if line[k]]
        write("exponents", ["set", "atom", "kind", "function", "exponent", "weight"], rows)

    if not os.path.exists(path("shapes")):
        rows = []
        for basis in SHAPES:
            length, angle = lowest(water, basis, [0.95, 1.05])
            f = one(water(length, angle), basis)
            waves = sorted(thermo.harmonic_analysis(f.mol, f.Hessian().kernel())["freq_wavenumber"].real)[-3:]
            rows.append([basis, f.mol.nao, "%.2f" % (100 * length), f"{angle:.2f}", f"{np.linalg.norm(f.dip_moment(verbose=0)):.4f}"] + [f"{w:.0f}" for w in waves])
            print(*rows[-1], flush=True)
        write("shapes", ["set", "functions", "length_pm", "angle_deg", "dipole_D", "wave1_cm", "wave2_cm", "wave3_cm"], rows)

    if not os.path.exists(path("ammonia")):
        rows = []
        for basis in AMMONIA:
            length, angle = lowest(ammonia, basis, [1.0, 1.08])
            rows.append([basis, one(ammonia(length, angle), basis).mol.nao, "%.2f" % (100 * length), f"{angle:.2f}"])
            print(*rows[-1], flush=True)
        write("ammonia", ["set", "functions", "length_pm", "angle_deg"], rows)

    if not os.path.exists(path("chloride")):
        rows, far = [], {}
        steps = np.arange(5, 601, 5)                                       # distance from the nucleus in pm
        for basis in CHLORIDE:
            ion, atom = one([("Cl", (0, 0, 0))], basis, charge=-1), one([("Cl", (0, 0, 0))], basis, spin=1)
            ao = dft.numint.eval_ao(ion.mol, np.array([(0.2, 0.3, 0.93273791) for _ in steps]) * (steps / 100 / BOHR)[:, None])
            far[basis] = 4 * np.pi * (steps / 100 / BOHR) ** 2 * dft.numint.eval_rho(ion.mol, ao, ion.make_rdm1())
            rows.append([basis, ion.mol.nao, f"{ion.e_tot:.6f}", f"{atom.e_tot:.6f}", "%.1f" % ((atom.e_tot - ion.e_tot) * KJ)])
        write("chloride", ["set", "functions", "ion_Eh", "atom_Eh", "gain_kJ_mol"], rows)
        write("chloride-cloud", ["distance_pm", *CHLORIDE], [[int(r)] + [f"{far[b][i]:.5g}" for b in CHLORIDE] for i, r in enumerate(steps)])

    if not os.path.exists(path("pulled")):
        rows = []
        for basis in PULLED:
            up, down = (np.asarray(one(water(), basis, field=s * FIELD).dip_moment(unit="AU", verbose=0))[2] for s in (1, -1))
            rows.append([basis, one(water(), basis).mol.nao, "%.4f" % (abs(up - down) / (2 * FIELD) * BOHR ** 3)])
        write("pulled", ["set", "functions", "polarizability_A3"], rows)

    if not os.path.exists(path("clouds")):
        x = np.arange(-2.0, 2.01, 0.1)                                       # places in the plane of the molecule in angstrom
        z = np.arange(-1.6, 2.01, 0.1)
        places = np.array([(a, 0, b) for b in z for a in x]) / BOHR

        def cloud(basis, field=0.0):
            f = one(water(), basis, field=field)
            return dft.numint.eval_rho(f.mol, dft.numint.eval_ao(f.mol, places), f.make_rdm1())

        c = [cloud("6-31g"), cloud("6-31g**")] + [cloud(b, 0.02) - cloud(b, 0.0) for b in ("6-31g", "aug-cc-pvtz")]
        write("clouds", ["x_angstrom", "z_angstrom", "plain", "starred", "moved_small", "moved_large"],
              [["%.1f" % (p[0] * BOHR), "%.1f" % (p[2] * BOHR)] + [f"{v[i]:.6f}" for v in c] for i, p in enumerate(places)])

    if not os.path.exists(path("rungs")):
        rows = []
        for n, basis in enumerate(RUNGS, 2):
            m = gto.M(atom=water(), basis=basis, verbose=0)
            f = scf.RHF(m).density_fit(auxbasis="cc-pv5z-jkfit").run(conv_tol=1e-11)
            c = DFRMP2(f, frozen=1, auxbasis="cc-pv5z-ri")
            c.kernel()
            rows.append([n, basis, m.nao, f"{f.e_tot:.6f}", f"{c.e_corr:.6f}"])
            write("rungs", ["rung", "set", "functions", "HF_Eh", "MP2_part_Eh"], rows)


def check():
    known = {"sto-3g": -74.9630265, "cc-pvdz": -76.0267709, "cc-pvtz": -76.0571257, "cc-pvqz": -76.0647899, "cc-pv5z": -76.0670452}          # data/Q2/water-ladder
    there = os.path.exists(path("rungs"))                                   # the run of this table has not ended on 28 December 2026
    if there:
        rungs = table("rungs")
        assert len(rungs) == 4 and all(abs(float(r["HF_Eh"]) - known[r["set"]]) < 2e-4 for r in rungs)
        part = [float(r["MP2_part_Eh"]) for r in rungs]
        assert part == sorted(part, reverse=True)
    assert [len(table(n)) for n in ("shapes", "ammonia", "chloride", "chloride-cloud", "pulled", "clouds")] == [9, 6, 6, 120, 9, 41 * 37]
    gain = {r["set"]: float(r["gain_kJ_mol"]) for r in table("chloride")}
    assert all(abs((float(r["atom_Eh"]) - float(r["ion_Eh"])) * KJ - gain[r["set"]]) < 0.06 for r in table("chloride"))
    for r in table("chloride-cloud"):
        assert all(float(r[b]) >= 0 for b in CHLORIDE)
    for b in CHLORIDE:                                                       # the cloud of the ion adds up to 18 electrons
        n = sum(float(r[b]) for r in table("chloride-cloud")) * 0.05 / BOHR
        assert abs(n - 18) < 0.6, (b, n)
    exponents = table("exponents")
    assert len(exponents) == 221 and all(float(r["exponent"]) > 0 for r in exponents)
    shells = {(r["set"], r["atom"], r["kind"], r["function"]) for r in exponents}
    for basis, functions in (("sto-3g", 7), ("6-31g", 13), ("cc-pvdz", 24), ("cc-pvtz", 58), ("aug-cc-pvtz", 92), ("def2-tzvp", 43)):
        assert functions == sum((2 * "spdf".index(k) + 1) * (2 if a == "H" else 1) for b, a, k, _ in shells if b == basis), basis
    print("set-trials: %d tables, all right" % (8 if there else 7))


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
