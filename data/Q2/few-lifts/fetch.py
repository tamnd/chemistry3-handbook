#!/usr/bin/env python3
"""Water and hydrogen in the set STO-3G: what one determinant misses, and how much of it MP2, CCSD and CCSD(T) find. For Chapter 2 of volume Q2.

usage:
  python fetch.py --check   check the tables. Only the standard library
  python fetch.py --make    compute them again with NumPy, in some seconds, from the integrals in data/Q2/water-ladder and data/Q1/bonds-hf
"""

import csv
import itertools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.dirname(os.path.dirname(HERE))
KJ = 2625.4996                     # kJ/mol for one hartree
ELECTRONS, REPULSION = 10, 8.0023670618            # water; the push between the three nuclei at the shape of the tables


def table(*path):
    with open(os.path.join(*path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def orbitals():
    """HF for water: the levels, the matrix of one electron and the pushes, all for the orbitals."""
    import numpy as np

    folder = os.path.join(DATA, "Q2", "water-ladder", "extract")
    one = table(folder, "one-electron.csv")
    n = max(int(r["a"]) for r in one)
    s, h, g = np.zeros((n, n)), np.zeros((n, n)), np.zeros((n, n, n, n))
    for r in one:
        a, b = int(r["a"]) - 1, int(r["b"]) - 1
        s[a, b] = s[b, a] = float(r["overlap"])
        h[a, b] = h[b, a] = float(r["motion_Eh"]) + float(r["nuclei_Eh"])
    for r in table(folder, "two-electron.csv"):
        a, b, c, d = (int(r[k]) - 1 for k in "abcd")
        for p in ((a, b, c, d), (b, a, c, d), (a, b, d, c), (b, a, d, c), (c, d, a, b), (d, c, a, b), (c, d, b, a), (d, c, b, a)):
            g[p] = float(r["value_Eh"])
    v, u = np.linalg.eigh(s)
    x = u @ np.diag(v ** -0.5) @ u.T
    f, full = h, ELECTRONS // 2
    for _ in range(200):
        levels, c = np.linalg.eigh(x @ f @ x)
        c = x @ c
        cloud = 2 * c[:, :full] @ c[:, :full].T
        f = h + np.einsum("cd,abcd->ab", cloud, g) - np.einsum("cd,acbd->ab", cloud, g) / 2
    energy = REPULSION + np.sum(cloud * (h + f)) / 2
    return energy, levels, c.T @ h @ c, np.einsum("pa,qb,rc,sd,pqrs->abcd", c, c, c, c, g, optimize=True)


def spins(h, g):
    """The same matrices for orbitals with a spin. The pushes become <pq||rs>."""
    import numpy as np

    n = 2 * len(h)
    same = np.array([[(p - q) % 2 == 0 for q in range(n)] for p in range(n)], dtype=float)
    big = np.repeat(np.repeat(h, 2, 0), 2, 1) * same
    wide = g
    for axis in range(4):
        wide = np.repeat(wide, 2, axis)
    push = np.einsum("prqs,pr,qs->pqrs", wide, same, same)           # <pq|rs> = (pr|qs)
    return big, push - push.transpose(0, 1, 3, 2)


def everything(h, w, electrons):
    """The lowest energy with all determinants that have equal numbers of both spins, by the rules of Slater and Condon."""
    import numpy as np

    n, half = len(h), electrons // 2
    sets = [tuple(sorted(a + b)) for a in itertools.combinations(range(0, n, 2), half) for b in itertools.combinations(range(1, n, 2), half)]
    m = np.zeros((len(sets), len(sets)))
    for i, a in enumerate(sets):
        m[i, i] = sum(h[p, p] for p in a) + sum(w[p, q, p, q] for p in a for q in a) / 2
        for j in range(i):
            b = sets[j]
            out, new = [p for p in a if p not in b], [p for p in b if p not in a]
            if len(out) > 2:
                continue
            sign = (-1) ** (sum(a.index(p) for p in out) + sum(b.index(p) for p in new))
            if len(out) == 1:
                m[i, j] = sign * (h[out[0], new[0]] + sum(w[out[0], q, new[0], q] for q in a if q in b))
            else:
                m[i, j] = sign * w[out[0], out[1], new[0], new[1]]
            m[j, i] = m[i, j]
    return len(sets), np.linalg.eigvalsh(m)[0]


def coupled(levels, w, electrons):
    """MP2, CCSD and the triples of CCSD(T) in orbitals with a spin, by the equations of Stanton, Gauss, Watts and Bartlett (1991)."""
    import numpy as np

    e = np.repeat(levels, 2)
    o, v = slice(0, electrons), slice(electrons, len(e))
    eo, ev = e[o], e[v]
    d1 = eo[:, None] - ev[None, :]
    d2 = eo[:, None, None, None] + eo[None, :, None, None] - ev[None, None, :, None] - ev[None, None, None, :]
    t1, t2 = np.zeros_like(d1), w[o, o, v, v] / d2
    mp2 = np.einsum("ijab,ijab", w[o, o, v, v], t2) / 4
    es = np.einsum
    for _ in range(300):
        pair = es("ia,jb->ijab", t1, t1) - es("ib,ja->ijab", t1, t1)
        tilde, tau = t2 + pair / 2, t2 + pair
        fae = es("mf,mafe->ae", t1, w[o, v, v, v]) - es("mnaf,mnef->ae", tilde, w[o, o, v, v]) / 2
        fmi = es("ne,mnie->mi", t1, w[o, o, o, v]) + es("inef,mnef->mi", tilde, w[o, o, v, v]) / 2
        fme = es("nf,mnef->me", t1, w[o, o, v, v])
        x = es("je,mnie->mnij", t1, w[o, o, o, v])
        wo = w[o, o, o, o] + x - x.transpose(0, 1, 3, 2) + es("ijef,mnef->mnij", tau, w[o, o, v, v]) / 4
        x = es("mb,amef->abef", t1, w[v, o, v, v])
        wv = w[v, v, v, v] - x + x.transpose(1, 0, 2, 3) + es("mnab,mnef->abef", tau, w[o, o, v, v]) / 4
        wx = w[o, v, v, o] + es("jf,mbef->mbej", t1, w[o, v, v, v]) - es("nb,mnej->mbej", t1, w[o, o, v, o])
        wx = wx - es("jnfb,mnef->mbej", t2 / 2 + es("jf,nb->jnfb", t1, t1), w[o, o, v, v])
        n1 = es("ie,ae->ia", t1, fae) - es("ma,mi->ia", t1, fmi) + es("imae,me->ia", t2, fme) - es("nf,naif->ia", t1, w[o, v, o, v])
        n1 = n1 - es("imef,maef->ia", t2, w[o, v, v, v]) / 2 - es("mnae,nmei->ia", t2, w[o, o, v, o]) / 2
        n2 = w[o, o, v, v].copy()
        x = es("ijae,be->ijab", t2, fae - es("mb,me->be", t1, fme) / 2)
        n2 += x - x.transpose(0, 1, 3, 2)
        x = es("imab,mj->ijab", t2, fmi + es("je,me->mj", t1, fme) / 2)
        n2 -= x - x.transpose(1, 0, 2, 3)
        n2 += es("mnab,mnij->ijab", tau, wo) / 2 + es("ijef,abef->ijab", tau, wv) / 2
        x = es("imae,mbej->ijab", t2, wx) - es("ie,ma,mbej->ijab", t1, t1, w[o, v, v, o])
        n2 += x - x.transpose(1, 0, 2, 3) - x.transpose(0, 1, 3, 2) + x.transpose(1, 0, 3, 2)
        x = es("ie,abej->ijab", t1, w[v, v, v, o])
        n2 += x - x.transpose(1, 0, 2, 3)
        x = es("ma,mbij->ijab", t1, w[o, v, o, o])
        n2 -= x - x.transpose(0, 1, 3, 2)
        t1, t2 = n1 / d1, n2 / d2
    ccsd = es("ijab,ijab", w[o, o, v, v], t2) / 4 + es("ijab,ia,jb", w[o, o, v, v], t1, t1) / 2

    def turn(x, axes):
        """P(first/second third) for three indices: the sum with a minus sign for each exchange with the first one."""
        a, b, c = axes
        return x - x.swapaxes(a, b) - x.swapaxes(a, c)

    d3 = eo[:, None, None, None, None, None] + eo[None, :, None, None, None, None] + eo[None, None, :, None, None, None]
    d3 = d3 - ev[None, None, None, :, None, None] - ev[None, None, None, None, :, None] - ev[None, None, None, None, None, :]
    apart = turn(turn(es("ia,jkbc->ijkabc", t1, w[o, o, v, v]), (0, 1, 2)), (3, 4, 5)) / d3
    x = es("jkae,eibc->ijkabc", t2, w[v, o, v, v]) - es("imbc,majk->ijkabc", t2, w[o, v, o, o])
    tied = turn(turn(x, (0, 1, 2)), (3, 4, 5)) / d3
    triples = es("ijkabc,ijkabc,ijkabc", tied, d3, tied + apart) / 36
    return mp2, ccsd, triples


def make():
    hf, levels, h, g = orbitals()
    big, w = spins(h, g)
    count, lowest = everything(big, w, ELECTRONS)
    mp2, ccsd, triples = coupled(levels, w, ELECTRONS)
    found = {"HF": hf, "MP2": hf + mp2, "CCSD": hf + ccsd, "CCSD(T)": hf + ccsd + triples, "all": lowest + REPULSION}
    write("water-steps", ["method", "energy_Eh", "missing_kJ_mol"], [[k, f"{e:.8f}", f"{(e - found['all']) * KJ:.3f}"] for k, e in found.items()])
    print(count, "determinants", {k: round(v, 9) for k, v in found.items()}, "mp2", mp2, "ccsd", ccsd, "(t)", triples)
    rows = []
    for r in table(DATA, "Q1", "bonds-hf", "extract", "h2-small.csv"):
        rows.append(hydrogen(r))
    write("hydrogen", ["R_bohr", "HF_Eh", "MP2_Eh", "all_Eh", "gap_MP2_Eh"], rows)


def hydrogen(r):
    """Two electrons in two orbitals: the formulas of Q1, and the square of the tie over the gap of MP2, from the integrals of one line."""
    q = {k: float(v) for k, v in r.items()}
    s, near = q["S"], 1 / q["R_bohr"]
    h1, h2 = (q["H11"] + q["H12"]) / (1 + s), (q["H11"] - q["H12"]) / (1 - s)
    plus, minus = 1 / (2 * (1 + s)), 1 / (2 * (1 - s))
    # <11|11>, <22|22>, <12|12> and the tie, from the pushes over the atoms
    j11 = plus ** 2 * (2 * q["J1111"] + 2 * q["J1122"] + 8 * q["J1112"] + 4 * q["J1212"])
    j22 = minus ** 2 * (2 * q["J1111"] + 2 * q["J1122"] - 8 * q["J1112"] + 4 * q["J1212"])
    j12 = plus * minus * (2 * q["J1111"] + 2 * q["J1122"] - 4 * q["J1212"])
    tie = plus * minus * (2 * q["J1111"] - 2 * q["J1122"])
    low, high = 2 * h1 + j11 + near, 2 * h2 + j22 + near
    e1, e2 = h1 + j11, h2 + 2 * j12 - tie
    gap = 2 * (e2 - e1)
    both = (low + high) / 2 - math.sqrt(((high - low) / 2) ** 2 + tie ** 2)
    return [r["R_bohr"], f"{low:.6f}", f"{low - tie ** 2 / gap:.6f}", f"{both:.6f}", f"{gap:.6f}"]


def check():
    steps = {r["method"]: float(r["energy_Eh"]) for r in table(HERE, "extract", "water-steps.csv")}
    assert list(steps) == ["HF", "MP2", "CCSD", "CCSD(T)", "all"]
    for r in table(HERE, "extract", "water-steps.csv"):
        assert abs((float(r["energy_Eh"]) - steps["all"]) * KJ - float(r["missing_kJ_mol"])) < 0.001
    last = table(DATA, "Q2", "water-ladder", "extract", "rounds.csv")[-1]
    assert abs(steps["HF"] - float(last["energy_Eh"])) < 1e-7, (steps["HF"], last)
    assert steps["HF"] > steps["MP2"] > steps["CCSD"] > steps["CCSD(T)"] and abs(steps["CCSD(T)"] - steps["all"]) < 1e-3
    small = table(DATA, "Q1", "bonds-hf", "extract", "h2-small.csv")
    mine = table(HERE, "extract", "hydrogen.csv")
    assert len(small) == len(mine) == 14
    for r, m in zip(small, mine):
        assert [m[k] for k in ("R_bohr", "HF_Eh", "MP2_Eh", "all_Eh", "gap_MP2_Eh")] == hydrogen(r)
        assert abs(float(r["E_one"]) - float(m["HF_Eh"])) < 3e-6 and abs(float(r["E_all"]) - float(m["all_Eh"])) < 3e-6, (r, m)
    print("few-lifts: the tables agree with their sources")


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    elif "--check" in sys.argv:
        check()
    else:
        print(__doc__)
