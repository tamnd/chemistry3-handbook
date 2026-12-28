#!/usr/bin/env python3
"""The energies of four free atoms with the eleven methods of the folder methods-15. For Chapter 12 of volume Q2.

usage:
  python fetch.py --check   check the table. Only the standard library, no network
  python fetch.py --make    compute the energies with PySCF, a few minutes on one thread; an ended line is not computed again
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "extract", "energies.csv")
HEAD = ["method", "set", "atom", "functions", "energy_Eh"]
SPIN = {"H": 1, "C": 2, "N": 3, "O": 2}                   # unpaired electrons of the atom in its lowest state
METHODS = [("HF", "sto-3g"), ("HF", "def2-tzvp"), ("LDA", "def2-tzvp"), ("PBE", "def2-tzvp"), ("B3LYP", "6-31g*"), ("B3LYP", "def2-tzvp"),
           ("B3LYP-D4", "def2-tzvp"), ("PBE0", "def2-tzvp"), ("wB97X-V", "def2-tzvp"), ("MP2", "cc-pvtz"), ("CCSD(T)", "cc-pvtz")]


def table():
    if not os.path.exists(FILE):
        return []
    with open(FILE, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def settle(f, tight):
    """Run a calculation, and start again from a lower place as long as there is one."""
    f.conv_tol = tight
    f.kernel()
    for _ in range(5):
        orbitals = f.stability()[0]
        old = f.e_tot
        f.kernel(f.make_rdm1(orbitals, f.mo_occ))
        if f.e_tot > old - 1e-7:
            break
    assert f.converged
    return f


def energy(atom, method, basis):
    from pyscf import cc, dft, gto, mp, scf

    m = gto.M(atom=atom, spin=SPIN[atom], basis=basis, verbose=0)
    if method in ("HF", "MP2", "CCSD(T)"):
        f = settle(scf.UHF(m), 1e-10)
        if method == "HF" or atom == "H":                 # one electron has no partner, so there is nothing to add
            return m.nao, f.e_tot
        if method == "MP2":
            return m.nao, mp.UMP2(f, frozen=1).run().e_tot
        c = cc.UCCSD(f, frozen=1).run()
        return m.nao, c.e_tot + c.ccsd_t()
    k = dft.UKS(m)
    k.xc = {"LDA": "LDA,VWN", "B3LYP-D4": "B3LYP"}.get(method, method)
    k.grids.level = 4
    if method.endswith("-D4"):
        k.disp = "d4"
    return m.nao, (k.run(conv_tol=1e-9) if method == "wB97X-V" else settle(k, 1e-9)).e_tot


def make():
    os.environ["OMP_WAIT_POLICY"] = "passive"
    from pyscf import lib

    lib.num_threads(1)
    rows = [[r[h] for h in HEAD] for r in table()]
    done = {tuple(r[:3]) for r in rows}
    for method, basis in METHODS:
        for atom in SPIN:
            if (method, basis, atom) not in done:
                k, e = energy(atom, method, basis)
                rows.append([method, basis, atom, k, "%.8f" % e])
                print(*rows[-1], flush=True)
                os.makedirs(os.path.dirname(FILE), exist_ok=True)
                with open(FILE, "w", encoding="utf-8", newline="") as f:
                    w = csv.writer(f, lineterminator="\n")
                    w.writerow(HEAD)
                    w.writerows(rows)


def check():
    e = {(r["method"], r["set"], r["atom"]): float(r["energy_Eh"]) for r in table()}
    assert len(e) == len(METHODS) * len(SPIN)
    for method, basis in METHODS:
        a = [e[method, basis, x] for x in SPIN]
        assert a == sorted(a, reverse=True)               # the more electrons, the lower the energy
        assert -0.51 < a[0] < -0.45                       # the exact value for H is -0.5, and only a density functional can go below it
        if method in ("HF", "MP2", "CCSD(T)"):
            assert a[0] >= -0.5
        print("%-9s %-10s" % (method, basis), *("%s %.5f" % p for p in zip(SPIN, a)))
    for atom in SPIN:                                     # a better treatment of the pairs lowers the energy, but not for one electron
        assert e["CCSD(T)", "cc-pvtz", atom] <= e["MP2", "cc-pvtz", atom] + 1e-9
    print("free-atoms: 4 atoms, 11 methods, all right")


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
