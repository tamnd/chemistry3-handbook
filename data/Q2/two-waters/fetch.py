#!/usr/bin/env python3
"""The pull between two water molecules in eight basis sets, with and without borrowed functions. For Chapter 3 of volume Q2.

usage:
  python fetch.py --check        check the tables. Only the standard library, no network
  python fetch.py --cut FOLDER   take the shape of the pair from the folder S22 of GMTKN55
  python fetch.py --make         compute the energies with PySCF
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
SETS = ("6-31g*", "def2-svp", "cc-pvdz", "aug-cc-pvdz", "cc-pvtz", "def2-tzvp", "aug-cc-pvtz")
METHODS = ("HF", "MP2", "B3LYP-D4")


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


def cut(folder):
    names = [n for n in ("H2O_2", "02", "02a", "2") if os.path.isdir(os.path.join(folder, n))]
    with open(os.path.join(folder, names[0], "struc.xyz"), encoding="utf-8") as f:
        lines = f.read().split("\n")
    atoms = [(a, tuple(map(float, x))) for a, *x in (line.split() for line in lines[2:8])]
    oxygen = [x for a, x in atoms if a == "O"]
    rows = [[1 + min((0, 1), key=lambda k: math.dist(oxygen[k], x)), a, *x] for a, x in atoms]          # a hydrogen belongs to the nearest oxygen
    write("shape", ["molecule", "atom", "x_angstrom", "y_angstrom", "z_angstrom"], sorted(rows, key=lambda r: r[0]))


def energies(atoms, basis, kept):
    """The energies of the molecules `kept` by the three methods. The other molecule lends its functions and has no nuclei and no electrons."""
    from pyscf import dft, gto, mp, scf
    from pyscf.dispersion import dftd4

    m = gto.M(atom=[(a if k in kept else "ghost-" + a, x) for k, a, x in atoms], basis=basis, verbose=0)
    f = scf.RHF(m).run(conv_tol=1e-11)
    second = mp.MP2(f, frozen=len(kept)).run()
    k = dft.RKS(m)
    k.xc = "b3lyp"
    k.grids.level = 5
    k.run(conv_tol=1e-10)
    real = gto.M(atom=[(a, x) for k2, a, x in atoms if k2 in kept], basis="sto-3g", verbose=0)
    far = float(dftd4.DFTD4Dispersion(real, xc="b3lyp").get_dispersion()["energy"])
    return m.nao, (f.e_tot, second.e_tot, k.e_tot + far)


def make():
    os.environ["OMP_WAIT_POLICY"] = "passive"
    from pyscf import lib

    lib.num_threads(1)
    atoms = [(r["molecule"], r["atom"], tuple(float(r[a + "_angstrom"]) for a in "xyz")) for r in table("shape")]
    rows = []
    for basis in SETS:
        functions, pair = energies(atoms, basis, "12")
        plain = [energies([a for a in atoms if a[0] == k], basis, k)[1] for k in "12"]
        lent = [energies(atoms, basis, k)[1] for k in "12"]
        for i, method in enumerate(METHODS):
            rows.append([method, basis, functions] + ["%.3f" % ((pair[i] - x[0][i] - x[1][i]) * KJ) for x in (plain, lent)])
            print(*rows[-1], flush=True)
        write("pull", ["method", "set", "functions", "plain_kJ_mol", "borrowed_kJ_mol"], rows)


def check():
    assert [r["molecule"] + r["atom"] for r in table("shape")] == ["1O", "1H", "1H", "2O", "2H", "2H"]
    rows = table("pull")
    if not os.path.exists(os.path.join(HERE, "extract", "pull.csv")):          # the runs have not ended on 28 December 2026
        print("two-waters: the shape, all right; the energies are still to come")
        return
    assert len(rows) == len(SETS) * len(METHODS)
    assert all(float(r["plain_kJ_mol"]) < float(r["borrowed_kJ_mol"]) < 0 for r in rows)      # the lent functions make the pull smaller
    print("two-waters: %d sets, %d methods, all right" % (len(SETS), len(METHODS)))


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    else:
        if "--make" in sys.argv:
            make()
        check()
