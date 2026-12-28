#!/usr/bin/env python3
"""The errors of six methods for the four gaps between the shapes of butane and of pentane. For Chapters 2, 7 and 12 of volume Q2.

usage:
  python fetch.py --check        check the tables. Only the standard library, no network
  python fetch.py --cut FOLDER   take the shapes and the reference gaps from the folder ACONF of GMTKN55
  python fetch.py --make         compute the energies with PySCF, about half an hour of processor time; an ended line is not computed again
"""

import csv
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
METHODS = [("HF", "def2-svp"), ("PBE", "def2-tzvp"), ("B3LYP", "6-31g*"), ("B3LYP", "def2-tzvp"), ("B3LYP-D4", "def2-tzvp"), ("MP2", "def2-tzvp")]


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
    gaps = []
    with open(os.path.join(folder, ".res"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\$tmer (\w)_\{([^,]+),([^}]+)\}/\$f\s+x\s+-1 1\s+\$w\s+([\d.]+)", line)
            if m and m[1] in "BP":          # butane and pentane
                gaps.append([m[1] + "_" + m[2], m[1] + "_" + m[3], m[4]])
    write("reference", ["lowest", "shape", "gap_kcal_mol"], gaps)
    rows = []
    for n in sorted({x for g in gaps for x in g[:2]}):
        with open(os.path.join(folder, n, "struc.xyz"), encoding="utf-8") as f:
            lines = f.read().split("\n")
        rows += [[n] + line.split() for line in lines[2:2 + int(lines[0])]]
    write("shapes", ["shape", "atom", "x_angstrom", "y_angstrom", "z_angstrom"], rows)


def energy(atoms, method, basis):
    """All pushes are fitted (density fitting), for each shape in the same way."""
    from pyscf import dft, gto, mp, scf

    m = gto.M(atom=atoms, basis=basis, verbose=0)
    if method in ("HF", "MP2"):
        f = scf.RHF(m).density_fit().run(conv_tol=1e-10)
        core = sum(1 for z in m.atom_charges() if z > 2)
        return m.nao, f.e_tot if method == "HF" else mp.MP2(f, frozen=core).run().e_tot
    k = dft.RKS(m).density_fit()
    k.xc = method.removesuffix("-D4")
    k.grids.level = 4
    if method.endswith("-D4"):
        k.disp = "d4"
    return m.nao, k.run(conv_tol=1e-9).e_tot


def make():
    os.environ["OMP_WAIT_POLICY"] = "passive"
    from pyscf import lib

    lib.num_threads(1)
    shapes = {}
    for r in table("shapes"):
        shapes.setdefault(r["shape"], []).append((r["atom"], tuple(float(r[a + "_angstrom"]) for a in "xyz")))
    head = ["method", "set", "shape", "functions", "energy_Eh", "processor_s"]
    rows = [[r[h] for h in head] for r in table("energies")]
    done = {tuple(r[:3]) for r in rows}
    for method, basis in METHODS:
        for name in sorted(shapes):
            if (method, basis, name) in done:
                continue
            start = time.process_time()
            k, e = energy(shapes[name], method, basis)
            rows.append([method, basis, name, k, "%.8f" % e, "%.2f" % (time.process_time() - start)])
            print(*rows[-1], flush=True)
            write("energies", head, rows)
    write("errors", ["method", "set", "shape", "reference_kJ_mol", "error_kJ_mol"], errors())


def errors():
    e = {(r["method"], r["set"], r["shape"]): float(r["energy_Eh"]) for r in table("energies")}
    rows = []
    for method, basis in METHODS:
        for r in table("reference"):
            known = float(r["gap_kcal_mol"]) * 4.184
            rows.append([method, basis, r["shape"], "%.3f" % known, "%.3f" % ((e[method, basis, r["shape"]] - e[method, basis, r["lowest"]]) * KJ - known)])
    return rows


def check():
    assert len(table("reference")) == 4 and len(METHODS) == 6 and len({r["shape"] for r in table("shapes")}) == 6
    assert len(table("energies")) == 6 * 6
    old = [[r[h] for h in ("method", "set", "shape", "reference_kJ_mol", "error_kJ_mol")] for r in table("errors")]
    assert old == errors()
    for method, basis in METHODS:
        x = [float(r[4]) for r in old if r[:2] == [method, basis]]
        print("%-9s %-10s mean %6.2f  absolute %5.2f  worst %6.2f" % (method, basis, sum(x) / len(x), sum(map(abs, x)) / len(x), max(x, key=abs)))
    print("alkane-shapes: 4 gaps, 6 methods, all right")


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    else:
        if "--make" in sys.argv:
            make()
        check()
