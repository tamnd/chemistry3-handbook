#!/usr/bin/env python3
"""The ring of cyclohexane: chair, half-chair, twist and boat with their waves, and the way down from the half-chair. For Chapter 5 of volume Q2.

usage:
  python fetch.py --check     check the numbers that the chapter prints. Only the standard library, no network
  python fetch.py --make      compute the tables of extract/ with PySCF. A stopped run goes on where it ended, so delete extract/ for a new one
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996
BOHR = 0.529177210903
MASS = {"H": 1.00782503, "C": 12.0}


def path(name):
    return os.path.join(HERE, "extract", name)


def rows(name):
    if not os.path.exists(path(name + ".csv")):
        return []
    with open(path(name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def add(name, head, new):
    """Adds rows at the end of a table, so that a stopped run loses nothing."""
    old = os.path.exists(path(name + ".csv"))
    with open(path(name + ".csv"), "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if not old:
            w.writerow(head)
        w.writerows(new)


def write(name, atoms, word):
    with open(path(name + ".xyz"), "w", encoding="utf-8") as f:
        f.write("%d\n%s\n" % (len(atoms), word))
        f.writelines("%s %.6f %.6f %.6f\n" % (s, *p) for s, p in atoms)


def read(name):
    with open(path(name + ".xyz"), encoding="utf-8") as f:
        return [(s.split()[0], tuple(float(v) for v in s.split()[1:])) for s in f.read().splitlines()[2:]]


def first():
    """Four starting shapes from the force field MMFF94. The first six atoms are the carbon atoms of the ring, in order."""
    from rdkit import Chem
    from rdkit.Chem import AllChem
    from rdkit.Chem import rdForceFieldHelpers as F
    from rdkit.Chem import rdMolTransforms
    q = Chem.AddHs(Chem.MolFromSmiles("C1CCCCC1"))
    ids = list(AllChem.EmbedMultipleConfs(q, 60, randomSeed=5))
    e = [x[1] for x in F.MMFFOptimizeMoleculeConfs(q, maxIters=5000)]
    chair = min(ids, key=lambda i: e[i])
    twist = min((i for i in ids if e[i] - e[chair] > 3), key=lambda i: e[i])
    names = [a.GetSymbol() for a in q.GetAtoms()]
    out = {"chair": q.GetConformer(chair).GetPositions(), "twist": q.GetConformer(twist).GetPositions()}
    # The chair is turned about one bond in pieces of 5 degrees. The hill of the force field ends just behind the flat angle:
    # at -5 the ring is still on the side of the chair, and one piece more lets it fall into a boat
    # The boat has two opposite flat angles
    turned = [[((0, 1, 2, 3), float(d))] for d in range(50, -6, -5)]
    for name, start, steps in (("half-chair", chair, turned), ("boat", twist, [[((0, 1, 2, 3), 0.0), ((3, 4, 5, 0), 0.0)]])):
        m = Chem.Mol(q)
        sign = math.copysign(1, rdMolTransforms.GetDihedralDeg(m.GetConformer(start), 0, 1, 2, 3))
        for step in steps:
            ff = F.MMFFGetMoleculeForceField(m, F.MMFFGetMoleculeProperties(m), confId=start)
            for four, d in step:
                ff.MMFFAddTorsionConstraint(*four, False, sign * d, sign * d, 500.0)
            ff.Minimize(maxIts=5000)
        out[name] = m.GetConformer(start).GetPositions()
    return {k: [(s, tuple(float(c) for c in p)) for s, p in zip(names, v)] for k, v in out.items()}


def model(atoms, basis="def2-svp"):
    from pyscf import dft, gto
    m = atoms if hasattr(atoms, "natm") else gto.M(atom=atoms, basis=basis, verbose=0, max_memory=1200)
    k = dft.RKS(m).density_fit()
    k.xc, k.disp, k.conv_tol = "b3lyp", "d4", 1e-10
    return k


def harmonic(b, mass, x):
    """The waves in 1/cm, a wave of a negative curvature with a minus sign, and the arrows with the longest one 1 long.
    The three flights and the three turns are taken out first."""
    import numpy as np
    n = len(mass)
    w = np.sqrt(np.repeat(mass, 3))
    h = b / np.outer(w, w)
    x = x - (mass[:, None] * x).sum(0) / mass.sum()
    out = []
    for a in np.eye(3):
        out.append(np.tile(a, n) * w)
        out.append(np.cross(a, x).ravel() * w)
    u, s, _ = np.linalg.svd(np.array(out).T, full_matrices=True)
    inner = u[:, int((s > 1e-6 * s[0]).sum()):]
    val, vec = np.linalg.eigh(inner.T @ (h + h.T) / 2 @ inner)
    factor = math.sqrt(4.3597447222e-18 / 1.66053906660e-27) / 0.529177210903e-10 / (2 * math.pi * 2.99792458e10)
    arrows = ((inner @ vec) / w[:, None]).T.reshape(-1, n, 3)
    arrows = [a / np.linalg.norm(a, axis=1).max() for a in arrows]
    return [math.copysign(math.sqrt(abs(v)) * factor, v) for v in val], arrows


def shapes():
    import numpy as np
    from pyscf.geomopt.geometric_solver import kernel
    done = {r["shape"] for r in rows("shapes")}
    start = None
    for name in ("chair", "half-chair", "twist", "boat"):
        if name in done:
            continue
        start = start or first()
        more = dict(transition=True, hessian=True) if name in ("half-chair", "boat") else {}
        ok, m = kernel(model(start[name]), maxsteps=80, convergence_energy=1e-7, convergence_grms=1e-4, convergence_gmax=1.5e-4, convergence_drms=6e-4, convergence_dmax=9e-4, **more)
        k = model(m).run()
        b = k.Hessian().kernel().transpose(0, 2, 1, 3).reshape(3 * m.natm, -1)
        x = m.atom_coords() * BOHR
        atoms = [(m.atom_symbol(i), tuple(x[i])) for i in range(m.natm)]
        write(name, atoms, name + ", B3LYP-D4/def2-SVP")
        np.save(os.path.join(HERE, name + "-curvature.npy"), b)
        wave, arrows = harmonic(b, np.array([MASS[s] for s, _ in atoms]), x)
        big = model(atoms, "def2-tzvp").run().e_tot
        add("waves", ["shape", "wave", "wavenumber"], [[name, i + 1, "%.1f" % v] for i, v in enumerate(wave)])
        add("arrows", ["shape", "wave", "atom", "x", "y", "z"],
            [[name, i + 1, j + 1] + ["%.4f" % (c + 0.0) for c in arrows[i][j]] for i in range(3) for j in range(m.natm)])
        add("shapes", ["shape", "settled", "energy_small_set_Eh", "energy_large_set_Eh"], [[name, ok, "%.7f" % k.e_tot, "%.7f" % big]])
        print("shape", name, ok, k.e_tot, big, [round(v, 1) for v in wave[:4]], flush=True)


def follow(slope, b, x, size, most, small):
    """The steepest way down in coordinates that are weighed with the masses. In each step the land is a parabola,
    and the way on the parabola is followed for the length `size` (Page and McIver). The curvatures are mended on the way."""
    import numpy as np
    val, vec = np.linalg.eigh(b)
    down = vec[:, 0]
    out = []
    for side in (1, -1):
        y, hess, gone = x + side * size * down, b.copy(), side * size
        e, g = slope(y)
        out.append((gone, e, y))
        for _ in range(most):
            if np.linalg.norm(g) < small:
                break
            v, u = np.linalg.eigh(hess)
            c = u.T @ g
            # length of the way on the parabola against its own time, by small pieces
            t, long, step = 0.0, 0.0, 0.02 / max(abs(v).max(), 1e-12)
            for _ in range(20000):
                piece = np.linalg.norm(c * np.exp(-v * t)) * step
                if long + piece >= size:
                    t += step * (size - long) / piece
                    break
                long, t = long + piece, t + step
            part = np.where(abs(v * t) < 1e-9, -c * t, c * (np.exp(-v * t) - 1) / np.where(v == 0, 1, v))
            s = u @ part
            y = y + s
            new, h = slope(y)
            # Bofill's mixture for the curvatures
            z, ss = h - g - hess @ s, s @ s
            if ss > 1e-14 and z @ z > 1e-20:
                phi = (s @ z) ** 2 / (ss * (z @ z))
                powell = (np.outer(z, s) + np.outer(s, z)) / ss - (s @ z) * np.outer(s, s) / ss ** 2
                murtagh = np.outer(z, z) / (z @ s) if abs(z @ s) > 1e-12 else 0 * hess
                hess = hess + phi * murtagh + (1 - phi) * powell
            g, gone = h, gone + side * np.linalg.norm(s)
            out.append((gone, new, y))
            yield_note(side, gone, new, np.linalg.norm(g))
            if len(out) > 4 and abs(new - e) < 1e-7:
                break
            e = new
    return out


def yield_note(side, gone, e, g):
    print("way %+d %.3f %.7f %.1e" % (side, gone, e, g), flush=True)


def way():
    """The way down from the half-chair, on both sides, in at most 18 steps of 0.5 (unit of mass)^(1/2) angstrom."""
    if rows("way"):
        return
    import numpy as np
    atoms = read("half-chair")
    names = [s for s, _ in atoms]
    w = np.sqrt(np.repeat([MASS[s] for s in names], 3))
    x = np.array([p for _, p in atoms]).ravel() / BOHR * w
    b = np.load(os.path.join(HERE, "half-chair-curvature.npy")) / np.outer(w, w)

    def slope(y):
        k = model([(s, tuple(p)) for s, p in zip(names, (y / w).reshape(-1, 3) * BOHR)])
        k.kernel()
        return k.e_tot, k.nuc_grad_method().kernel().ravel() / w

    points = follow(slope, b, x, 0.5 / BOHR, 18, 4e-5)
    top = slope(x)[0]
    points = sorted(points + [(0.0, top, x)], key=lambda p: p[0])
    new = [["%.3f" % (a * BOHR), "%.7f" % e] + ["%.5f" % c for c in (y / w * BOHR)[:18]] for a, e, y in points]
    add("way", ["gone", "energy_Eh"] + [c + str(i) for i in range(1, 7) for c in "xyz"], new)
    for word, p in (("way-end-one", points[0]), ("way-end-two", points[-1])):
        write(word, [(s, tuple(q)) for s, q in zip(names, (p[2] / w * BOHR).reshape(-1, 3))], word + ", B3LYP-D4/def2-SVP")


def make():
    from pyscf import lib
    lib.num_threads(int(os.environ.get("OMP_NUM_THREADS", "2")))
    os.makedirs(path(""), exist_ok=True)
    shapes()
    way()


def check():
    waves = {}
    for r in rows("waves"):
        waves.setdefault(r["shape"], []).append(float(r["wavenumber"]))
    below = {k: sum(v < 0 for v in w) for k, w in waves.items()}
    assert below == {"chair": 0, "half-chair": 1, "twist": 0, "boat": 1} and all(len(w) == 48 for w in waves.values()), below
    print("ring-flip: %d shapes, %d places on the way, all right" % (len(waves), len(rows("way"))))


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
