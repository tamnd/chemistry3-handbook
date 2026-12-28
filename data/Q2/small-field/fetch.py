#!/usr/bin/env python3
"""Shapes of small molecules with the force field MMFF94 and with GFN2-xTB. Nothing here is measured; raw/make.py makes the tables again.

usage:
  python fetch.py --check          check the tables and compute the fits again, without the network
"""

import csv
import os
import sys
from math import cos, dist, radians, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
HARTREE = 2625.4996
PARTS = ("stretch", "bend", "stretch_bend", "twist", "push_and_pull", "charges")
faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fault(text):
    faults.append(text)
    print("fault: " + text)


def fit(columns, e):
    """Least squares: the normal equations, solved by hand rules."""
    n = len(columns)
    m = [[sum(a * b for a, b in zip(columns[i], columns[j])) for j in range(n)] + [sum(a * b for a, b in zip(columns[i], e))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        for k in range(n):
            if k != i:
                q = m[k][i] / m[i][i]
                m[k] = [a - q * b for a, b in zip(m[k], m[i])]
    c = [m[i][n] / m[i][i] for i in range(n)]
    left = [y - sum(a * b[k] for a, b in zip(c, columns)) for k, y in enumerate(e)]
    return c, sqrt(sum(v * v for v in left) / len(e))


def cosines(angles):
    p = [radians(a) for a in angles]
    return [[(1 + cos(x)) / 2 for x in p], [(1 - cos(2 * x)) / 2 for x in p], [(1 + cos(3 * x)) / 2 for x in p]]


def spring(x, e, middle, wide):
    """E = k (x - x0)^2 + low, fitted to the points nearer than `wide` to `middle`. Gives k, x0 and low."""
    q = [(a - middle, b) for a, b in zip(x, e) if abs(a - middle) < wide]
    (k, s, c), _ = fit([[a * a for a, _ in q], [a for a, _ in q], [1.0] * len(q)], [b for _, b in q])
    return k, middle - s / (2 * k), c - s * s / (4 * k)


def check():
    for name in ("butane", "butane-valleys", "ethane-stretch", "ethane-twist", "propane-bend", "cyclohexane"):
        for r in table(name):
            if abs(sum(float(r[p]) for p in PARTS) - float(r["mmff94_kJ_mol"])) > 0.004:
                fault(f"{name}: the terms do not give the sum")
    b = table("butane")
    angle = [float(r["angle_deg"]) for r in b]
    g = [(float(r["gfn2_xtb_Eh"]) - float(b[-1]["gfn2_xtb_Eh"])) * HARTREE for r in b]
    f = [float(r["mmff94_kJ_mol"]) - float(b[-1]["mmff94_kJ_mol"]) for r in b]
    want = {"GFN2-xTB": (8.21, -4.72, 12.17, 0.26), "MMFF94": (5.73, -1.89, 16.13, 0.44)}
    for name, e in (("GFN2-xTB", g), ("MMFF94", f)):
        c, left = fit(cosines(angle[::2]), e[::2])
        print(f"butane, {name}, seven points: V1, V2, V3 =", *(f"{v:.2f}" for v in c), f"kJ/mol, rest {left:.2f}")
        if any(abs(a - w) > 0.006 for a, w in zip((*c, left), want[name])):
            fault(f"the fit of {name}")
    others = [sum(float(r[p]) - float(b[-1][p]) for p in PARTS if p != "twist") for r in b]
    left = [a - o for a, o in zip(g, others)]
    print("left for the twist beside the other terms of MMFF94:", *(f"{v:.1f}" for v in left))
    e = table("ethane-stretch")
    k, r0, low = spring([100 * float(r["gfn2_angstrom"]) for r in e], [HARTREE * float(r["gfn2_xtb_Eh"]) for r in e], 152, 6)
    print(f"ethane, stretch of CC, GFN2-xTB: k = {k:.4f} kJ/(mol pm^2), r0 = {r0:.1f} pm")
    if abs(k - 0.1313) > 0.0002 or abs(r0 - 152.3) > 0.06:
        fault("the stretch")
    p = table("propane-bend")
    k, t0, low = spring([float(r["gfn2_deg"]) for r in p], [HARTREE * float(r["gfn2_xtb_Eh"]) for r in p], 112, 6)
    print(f"propane, bend of CCC, GFN2-xTB: k = {k:.4f} kJ/(mol degree^2), angle {t0:.1f} degrees")
    if abs(k - 0.0935) > 0.0002 or abs(t0 - 111.8) > 0.06:
        fault("the bend")
    shapes = {}
    for r in table("shapes"):
        shapes.setdefault((r["shape"], r["method"]), []).append((r["atom"], tuple(float(r[c]) for c in ("x_angstrom", "y_angstrom", "z_angstrom"))))
    for name, atoms in shapes.items():
        near = min(dist(p, q) for i, (_, p) in enumerate(atoms) for _, q in atoms[:i])
        if len(atoms) != (18 if name[0].startswith("cyclo") else 14) or not 1.05 < near < 1.13:
            fault(f"{name}: the shape")
    print(len(shapes), "shapes, each with the right number of atoms")


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
