#!/usr/bin/env python3
"""One determinant for water in many basis sets, and the integrals of the smallest set. For Chapters 1, 2 and 3 of volume Q2.

usage:
  python fetch.py --check     check the numbers that the chapters print. Only the standard library, no network
  python fetch.py --make      compute the tables of extract/ again with PySCF, about fifteen minutes on two threads
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LENGTH, ANGLE = 0.9578, 104.48            # the shape of the ladder: the O-H length in angstrom, the angle in degrees
SETS = ("sto-3g", "3-21g", "6-31g", "6-31g*", "6-31g**", "6-311++g**", "cc-pvdz", "cc-pvtz", "cc-pvqz", "aug-cc-pvdz", "aug-cc-pvtz",
        "def2-svp", "def2-tzvp", "def2-tzvpd", "def2-qzvp", "cc-pv5z")
# The shape of project 3 of the Crawford Group Programming Projects, in bohr
SMALL = (("O", (0.0, -0.143225816552, 0.0)), ("H", (1.638036840407, 1.136548822547, 0.0)), ("H", (-1.638036840407, 1.136548822547, 0.0)))

# What the chapters print: functions, energy in hartree, dipole moment in debye
LADDER = {
    "sto-3g": (7, -74.96303, 1.725), "3-21g": (13, -75.58541, 2.436), "6-31g": (13, -75.98397, 2.631), "6-31g*": (18, -76.00911, 2.220),
    "6-31g**": (24, -76.02261, 2.183), "cc-pvdz": (24, -76.02677, 2.057), "6-311++g**": (36, -76.05280, 2.240), "cc-pvtz": (58, -76.05713, 2.026),
    "cc-pvqz": (115, -76.06479, 2.008), "cc-pv5z": (201, -76.06705, 2.003), "def2-svp": (24, -75.96098, 2.134), "def2-tzvp": (43, -76.05900, 2.159),
    "aug-cc-pvtz": (92, -76.06057, 1.984),
}


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def different(k):
    """How many different integrals (ab|cd) k functions have."""
    pairs = k * (k + 1) // 2
    return pairs * (pairs + 1) // 2


def check():
    ladder = {r["set"]: r for r in table("ladder")}
    for name, (functions, energy, dipole) in LADDER.items():
        r = ladder[name]
        assert int(r["functions"]) == functions and abs(float(r["energy_Eh"]) - energy) < 6e-6 and abs(float(r["dipole_D"]) - dipole) < 6e-4, name
    # The four Dunning sets have energies that fall, and the steps become smaller
    e = [float(ladder[s]["energy_Eh"]) for s in ("cc-pvdz", "cc-pvtz", "cc-pvqz", "cc-pv5z")]
    assert e[0] > e[1] > e[2] > e[3] and e[0] - e[1] > 3 * (e[1] - e[2]) > 9 * (e[2] - e[3])
    assert [round((a - b) * 2625.4996, 1) for a, b in zip(e, e[1:])] == [79.7, 20.1, 5.9] and len(ladder) == 16
    # The push of the three nuclei, from the shape
    charge, push = {"O": 8, "H": 1}, 0.0
    for i in range(3):
        for j in range(i):
            push += charge[SMALL[i][0]] * charge[SMALL[j][0]] / math.dist(SMALL[i][1], SMALL[j][1])
    one = table("one-electron")
    two = table("two-electron")
    assert abs(push - 8.0023670618) < 1e-9 and len(one) == 28 and len(two) == different(7) == 406 and different(24) == 45150
    assert all(abs(float(r["overlap"]) - 1) < 1e-6 for r in one if r["a"] == r["b"])
    rounds = [float(r["energy_Eh"]) for r in table("rounds")]
    assert abs(rounds[0] + 74.828125) < 1e-5 and abs(rounds[-1] + 74.942079928) < 1e-8 and all(a > b for a, b in zip(rounds, rounds[1:]))
    print("water-ladder: %d sets, %d integrals, %d rounds, all right" % (len(ladder), len(two), len(rounds)))


def make():
    import time

    import numpy as np
    from pyscf import gto, lib, scf

    lib.num_threads(2)
    m = gto.M(atom=SMALL, unit="Bohr", basis="sto-3g", verbose=0)
    s, t, v, g = m.intor("int1e_ovlp"), m.intor("int1e_kin"), m.intor("int1e_nuc"), m.intor("int2e")
    n = m.nao
    names = [x.split(maxsplit=1)[1].replace(" ", "") for x in m.ao_labels()]
    write("functions", ["function", "atom", "name"], [[i + 1, x.split()[0], y] for i, (x, y) in enumerate(zip(m.ao_labels(), names))])
    write("one-electron", ["a", "b", "overlap", "motion_Eh", "nuclei_Eh"], [[a + 1, b + 1] + ["%.12f" % (x[a, b] + 0.0) for x in (s, t, v)] for a in range(n) for b in range(a + 1)])
    pairs = [(a, b) for a in range(n) for b in range(a + 1)]
    write("two-electron", ["a", "b", "c", "d", "value_Eh"], [[a + 1, b + 1, c + 1, d + 1, "%.12f" % (g[a, b, c, d] + 0.0)] for i, (a, b) in enumerate(pairs) for c, d in pairs[: i + 1]])
    steps = []
    f = scf.RHF(m)
    f.init_guess, f.diis, f.conv_tol, f.callback = "1e", None, 1e-10, lambda e: steps.append(e["e_tot"])
    f.kernel()
    write("rounds", ["round", "energy_Eh"], [[i + 1, "%.10f" % x] for i, x in enumerate(steps)])
    write("levels", ["level", "electrons", "energy_Eh"], [[i + 1, int(o), "%.6f" % x] for i, (o, x) in enumerate(zip(f.mo_occ, f.mo_energy))])
    half = math.radians(ANGLE / 2)
    x, z = LENGTH * math.sin(half), LENGTH * math.cos(half)
    rows = []
    for name in SETS:
        m = gto.M(atom=[("O", (0, 0, 0)), ("H", (x, 0, z)), ("H", (-x, 0, z))], basis=name, verbose=0)
        start = time.time()
        f = scf.RHF(m).run(conv_tol=1e-10)
        rows.append([name, m.nao, "%.7f" % f.e_tot, "%.4f" % np.linalg.norm(f.dip_moment(verbose=0)), "%.1f" % (time.time() - start)])
        print(*rows[-1], flush=True)
        write("ladder", ["set", "functions", "energy_Eh", "dipole_D", "seconds"], rows)


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
