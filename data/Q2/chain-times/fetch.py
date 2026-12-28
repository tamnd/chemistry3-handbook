#!/usr/bin/env python3
"""The processor time of five methods for unbranched alkanes with one to six carbon atoms. For Chapter 2 of volume Q2.

usage:
  python fetch.py --check     check the tables. Only the standard library, no network
  python fetch.py --make      measure the times again with PySCF on one thread
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET = "def2-svp"
METHODS = ("PBE", "HF", "B3LYP", "MP2", "CCSD(T)")
CC, CH = 1.53, 1.09                               # the bonds of our chain in angstrom, chosen; all angles are those of a tetrahedron
REPEATS = {1: 5, 2: 5, 3: 3, 4: 3, 5: 2, 6: 2}


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def chain(n):
    """The places of the atoms of the straight chain with n carbon atoms: a flat zigzag along x."""
    half = math.acos(-1 / 3) / 2
    c, s = math.cos(half), math.sin(half)
    carbon = [(i * CC * s, (i % 2) * CC * c, 0.0) for i in range(n)]
    atoms = [("C", p) for p in carbon]
    for i, (x, y, z) in enumerate(carbon):
        up = 1 if i % 2 else -1
        atoms += [("H", (x, y + up * CH * c, z + side * CH * s)) for side in (1, -1)]
        if i == 0:
            atoms.append(("H", (x - CH * s, y + CH * c, z)))
        if i == n - 1:
            atoms.append(("H", (x + CH * s, y - up * CH * c, z)))
    return atoms


def clocked(clock, part, f):
    """The function f, with its processor time added to clock[part]."""
    import time

    def g(*a, **k):
        start = time.process_time()
        try:
            return f(*a, **k)
        finally:
            clock[part] = clock.get(part, 0.0) + time.process_time() - start
    return g


def run(atoms, method):
    """The parts of one run in seconds: integrals, matrix, grid, levels, lifts, triples, and the number of rounds."""
    import time

    from pyscf import cc, dft, gto, mp, scf

    m = gto.M(atom=atoms, basis=SET, verbose=0)
    clock, begin = {}, time.process_time()
    functional = method in ("PBE", "B3LYP")
    f = dft.RKS(m) if functional else scf.RHF(m)
    if functional:
        f.xc = method
        f.grids.level = 3
    if method == "PBE":                           # a functional without exchange of the orbitals: its pushes are fitted, as programs do it
        f = f.density_fit()
        f.with_df.build = clocked(clock, "integrals", f.with_df.build)
        f.with_df.build()
    else:
        f._eri = clocked(clock, "integrals", m.intor)("int2e", aosym="s8")
    for name in ("get_j", "get_jk"):
        setattr(f, name, clocked(clock, name, getattr(f, name)))
    f.eig = clocked(clock, "levels", f.eig)
    f.get_veff = clocked(clock, "veff", f.get_veff)
    f.run(conv_tol=1e-9)
    clock["matrix"] = clock.get("get_jk", 0) or clock.get("get_j", 0)
    clock["grid"] = max(0.0, clock.pop("veff") - clock["matrix"]) if functional else 0.0
    core = sum(1 for a, _ in atoms if a == "C")
    if method == "MP2":
        clocked(clock, "lifts", mp.MP2(f, frozen=core).run)()
    if method == "CCSD(T)":
        c = clocked(clock, "lifts", cc.CCSD(f, frozen=core).run)()
        clocked(clock, "triples", c.ccsd_t)()
    clock["total"] = time.process_time() - begin
    return m.nao, m.nelectron, f.cycles, clock


def make():
    os.environ["OMP_NUM_THREADS"] = os.environ["OPENBLAS_NUM_THREADS"] = "1"
    from pyscf import lib

    lib.num_threads(1)
    parts = ["total", "integrals", "matrix", "grid", "levels", "lifts", "triples"]
    run(chain(1), "PBE")                          # the first run loads the program and is not counted
    rows = []
    for n in range(1, 7):
        for method in METHODS:
            best = min((run(chain(n), method) for _ in range(REPEATS[n])), key=lambda r: r[3]["total"])
            rows.append([n, method, best[0], best[1], best[2]] + ["%.3f" % best[3].get(p, 0) for p in parts] + [REPEATS[n], "%.1f" % os.getloadavg()[0]])
            print(*rows[-1], flush=True)
            write("times", ["carbon", "method", "functions", "electrons", "rounds"] + [p + "_s" for p in parts] + ["repeats", "load"], rows)


def slope(method, first=3):
    """The power of the time between `first` and six carbon atoms: the slope of a straight line through the logarithms."""
    p = [(math.log(float(r["functions"])), math.log(float(r["total_s"]))) for r in table("times") if r["method"] == method and int(r["carbon"]) >= first]
    mx, my = (sum(q[i] for q in p) / len(p) for i in (0, 1))
    return sum((x - mx) * (y - my) for x, y in p) / sum((x - mx) ** 2 for x, y in p)


def check():
    for n in range(1, 7):
        a = chain(n)
        d = [math.dist(p[1], q[1]) for i, p in enumerate(a) for q in a[:i]]
        assert len(a) == 3 * n + 2 and sum(x < 1.10 for x in d) == 2 * n + 2 and sum(1.10 < x < 1.60 for x in d) == n - 1
    rows = table("times")
    assert len(rows) == 30 and all(int(r["functions"]) == 24 * int(r["carbon"]) + 10 for r in rows)
    print("chain-times: the powers of the last four chains:", ", ".join("%s %.1f" % (m, slope(m)) for m in METHODS))


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
