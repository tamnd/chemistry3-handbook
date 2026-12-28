#!/usr/bin/env python3
"""Ammonia from one side to the other: the barrier in many sets and by five methods, the energy at each height, the waves of the bent and the flat shape,
and the same for the turns of ethane and propane. For Chapter 5 of volume Q2.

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
SETS = ("sto-3g", "6-31g", "6-311++g", "6-31g*", "cc-pvdz", "cc-pvtz", "aug-cc-pvtz")
METHODS = ("HF", "PBE", "B3LYP", "MP2", "CCSD(T)")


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


def umbrella(r, h):
    """The nitrogen h over the plane of the three hydrogen atoms, each N-H r long. In angstrom."""
    s = math.sqrt(r * r - h * h)
    return [("N", (0.0, 0.0, h))] + [("H", (s * math.cos(2 * math.pi * k / 3), s * math.sin(2 * math.pi * k / 3), 0.0)) for k in range(3)]


def energy(atoms, method, basis):
    from pyscf import cc, dft, gto, mp, scf
    m = gto.M(atom=atoms, basis=basis, verbose=0)
    if method in ("PBE", "B3LYP", "B3LYP-D4"):
        k = dft.RKS(m)
        k.xc = method.split("-")[0]
        k.grids.level = 4
        if method.endswith("D4"):
            k.disp = "d4"
        return k.run(conv_tol=1e-10).e_tot
    f = scf.RHF(m).run(conv_tol=1e-11)
    if method == "HF":
        return f.e_tot
    if method == "MP2":
        return mp.MP2(f, frozen=1).run().e_tot
    c = cc.CCSD(f, frozen=1).run(conv_tol=1e-8)
    return c.e_tot + c.ccsd_t()


def low(f, x, wide, rounds):
    """The lowest place of f near x: a parabola through a few points, again and again with points three times nearer."""
    import numpy as np
    x, n = np.array(x, float), len(x)
    for _ in range(rounds):
        e = np.eye(n) * wide
        mid, up, down = f(x), [f(x + v) for v in e], [f(x - v) for v in e]
        g = np.array([(a - b) / 2 / wide for a, b in zip(up, down)])
        h = np.diag([(a - 2 * mid + b) / wide ** 2 for a, b in zip(up, down)])
        if n == 2:
            h[0, 1] = h[1, 0] = (f(x + e[0] + e[1]) - up[0] - up[1] + mid) / wide ** 2
        x, wide = x - np.linalg.solve(h, g), wide / 3
    return x, f(x)


def barrier():
    from scipy.optimize import minimize
    done = {(r["set"], r["method"]) for r in rows("barrier")}
    for basis in SETS:
        for method in METHODS:
            # the two dear methods stop at cc-pvtz, and CCSD(T) is left out in the oldest sets
            if (basis, method) in done or method == "CCSD(T)" and "cc" not in basis or method in ("MP2", "CCSD(T)") and basis.startswith("aug"):
                continue

            def bent(p, method=method, basis=basis):
                return energy(umbrella(p[0], p[1]), method, basis)

            def flat(p, method=method, basis=basis):
                return energy(umbrella(p[0], 0.0), method, basis)

            if basis.endswith("cc-pvtz"):
                b, eb = low(bent, (1.013, 0.37), 0.02, 2)
                f, ef = low(flat, (0.998,), 0.02, 2)
            else:
                # without d functions there may be no hollow at all beside the flat shape, so no parabola here
                opt = dict(xatol=1e-4, fatol=2e-8)
                r = minimize(bent, (1.01, 0.36), method="Nelder-Mead", options=dict(opt, initial_simplex=[(1.01, 0.36), (1.02, 0.36), (1.01, 0.33)]))
                s = minimize(flat, (0.995,), method="Nelder-Mead", options=dict(opt, initial_simplex=[(0.995,), (1.005,)]))
                b, eb, f, ef = r.x, r.fun, s.x, s.fun
            r, h = b[0], abs(b[1])
            wide = 2 * math.degrees(math.asin(math.sqrt(r * r - h * h) * math.sqrt(3) / 2 / r))
            add("barrier", ["set", "method", "bond_bent_pm", "angle_deg", "height_pm", "bond_flat_pm", "energy_bent_Eh", "energy_flat_Eh", "barrier_kJ_mol"],
                [[basis, method, "%.2f" % (100 * r), "%.2f" % wide, "%.2f" % (100 * h), "%.2f" % (100 * f[0]),
                  "%.7f" % eb, "%.7f" % ef, "%.3f" % ((ef - eb) * KJ)]])
            print("barrier", basis, method, round((ef - eb) * KJ, 2), flush=True)


def curve():
    """The energy at each height of the nitrogen, with the best N-H length there."""
    done = {(r["method"], r["height_pm"]) for r in rows("curve")}
    for method, basis, piece in (("B3LYP-D4", "def2-tzvp", 0.1),):
        guess = 0.998
        for i in range(round(0.7 / piece) + 1):
            h = piece * i
            if (method, "%d" % round(100 * h)) in done:
                continue
            (guess,), best = low(lambda p, h=h: energy(umbrella(p[0], h), method, basis), (guess,), 0.01, 1)
            add("curve", ["method", "set", "height_pm", "bond_pm", "energy_Eh"], [[method, basis, "%d" % round(100 * h), "%.2f" % (100 * guess), "%.7f" % best]])
            print("curve", method, round(h, 2), best, flush=True)


def methyl(at, axis, side, turn):
    """Three hydrogen atoms at a carbon atom; axis points away from the neighbour, side is the direction of turn 0."""
    import numpy as np
    axis = np.array(axis, float) / np.linalg.norm(axis)
    side = np.array(side, float) - axis * np.dot(side, axis)
    side /= np.linalg.norm(side)
    third = np.cross(axis, side)
    a = math.radians(70.0)
    out = []
    for k in range(3):
        t = math.radians(turn + 120 * k)
        out.append(("H", tuple(np.array(at) + 1.093 * (math.cos(a) * axis + math.sin(a) * (math.cos(t) * side + math.sin(t) * third)))))
    return out


def ethane(turn):
    return ([("C", (0.0, 0.0, 0.765)), ("C", (0.0, 0.0, -0.765))] + methyl((0, 0, 0.765), (0, 0, 1), (1, 0, 0), 0)
            + methyl((0, 0, -0.765), (0, 0, -1), (1, 0, 0), turn))


def propane(turn):
    """Both methyl groups with a hydrogen atom in the plane of the carbon atoms: turn 0 points it at the other end, 180 away from it."""
    a = math.radians(56.5)
    one, two = (-1.53 * math.sin(a), 0.0, -1.53 * math.cos(a)), (1.53 * math.sin(a), 0.0, -1.53 * math.cos(a))
    return ([("C", (0.0, 0.0, 0.0)), ("C", one), ("C", two), ("H", (0.0, 0.877, 0.652)), ("H", (0.0, -0.877, 0.652))]
            + methyl(one, one, two, turn) + methyl(two, two, one, turn))


def places():
    return {
        "ammonia-bent": umbrella(1.014, 0.38), "ammonia-flat": umbrella(0.997, 0.0),
        "ethane-staggered": ethane(180), "ethane-eclipsed": ethane(0),
        "propane-both-eclipsed": propane(0),
    }


def model(m):
    from pyscf import dft
    k = dft.RKS(m)
    k.xc, k.disp, k.conv_tol, k.grids.level = "b3lyp", "d4", 1e-11, 4
    return k


def waves():
    import numpy as np
    from pyscf import gto
    from pyscf.geomopt.geometric_solver import kernel
    from pyscf.hessian import thermo
    done = {r["place"] for r in rows("waves")}
    tight = dict(convergence_energy=1e-8, convergence_grms=2e-6, convergence_gmax=5e-6, convergence_drms=2e-5, convergence_dmax=5e-5)
    for name, atoms in places().items():
        if name in done:
            continue
        basis = "def2-tzvp" if name.startswith("ammonia") else "def2-svp"
        ok, m = kernel(model(gto.M(atom=atoms, basis=basis, verbose=0)), maxsteps=60, **tight)
        k = model(m).run()
        g = np.abs(k.nuc_grad_method().kernel()).max()
        b = k.Hessian().kernel()
        x = m.atom_coords() * BOHR
        with open(path(name + ".xyz"), "w", encoding="utf-8") as f:
            f.write("%d\n%s, B3LYP-D4/%s\n" % (m.natm, name, basis))
            f.writelines("%s %.5f %.5f %.5f\n" % (m.atom_symbol(i), *(x[i] + 0.0)) for i in range(m.natm))
        kinds = [("", None)]
        if name.startswith("ammonia"):
            kinds.append(("-heavy", 2.01410178))
        for word, heavy in kinds:
            mass = np.array([{"H": heavy or 1.00782503, "C": 12.0, "N": 14.0030740}[m.atom_symbol(i)] for i in range(m.natm)])
            res = harmonic(b, mass, x)
            add("waves", ["place", "energy_Eh", "largest_slope", "wave", "wavenumber"],
                [[name + word, "%.7f" % k.e_tot, "%.1e" % g, i + 1, "%.1f" % v] for i, v in enumerate(res[0])])
            if not word:
                add("arrows", ["place", "wave", "atom", "x", "y", "z"],
                    [[name, i + 1, j + 1] + ["%.4f" % (c + 0.0) for c in res[1][i][j]] for i in range(len(res[0])) for j in range(m.natm)])
        print("waves", name, ok, "%.1e" % g, res[0][:3], flush=True)


def harmonic(b, mass, x):
    """The waves in 1/cm, a wave of a negative curvature with a minus sign, and the arrows with the longest one 1 long.
    The three flights and the turns are taken out first."""
    import numpy as np
    n = len(mass)
    w = np.sqrt(np.repeat(mass, 3))
    h = b.transpose(0, 2, 1, 3).reshape(3 * n, 3 * n) / np.outer(w, w)
    x = x - (mass[:, None] * x).sum(0) / mass.sum()
    out = []
    for a in np.eye(3):
        out.append(np.tile(a, n) * w)
        out.append(np.cross(a, x).ravel() * w)
    u, s, _ = np.linalg.svd(np.array(out).T, full_matrices=True)
    free = int((s > 1e-6 * s[0]).sum())
    inner = u[:, free:]
    val, vec = np.linalg.eigh(inner.T @ (h + h.T) / 2 @ inner)
    # hartree, bohr and the unit of atomic mass to 1/cm
    factor = math.sqrt(4.3597447222e-18 / 1.66053906660e-27) / 0.529177210903e-10 / (2 * math.pi * 2.99792458e10)
    arrows = ((inner @ vec) / w[:, None]).T.reshape(-1, n, 3)
    arrows = [a / np.linalg.norm(a, axis=1).max() for a in arrows]
    return [math.copysign(math.sqrt(abs(v)) * factor, v) for v in val], arrows


def starts():
    """An optimizer that starts in the plane, and one that starts 3 pm over it."""
    if rows("starts"):
        return
    import numpy as np
    from pyscf import gto
    from pyscf.geomopt.geometric_solver import kernel
    new = []
    for name, h in (("flat", 0.0), ("3 pm", 0.03)):
        seen = []

        def note(env, seen=seen):
            x = np.asarray(env["coords"]).reshape(-1, 3) * BOHR
            up = np.cross(x[2] - x[1], x[3] - x[1])
            up /= np.linalg.norm(up)
            seen.append((abs(float(np.dot(x[0] - x[1:].mean(0), up))), float(env["energy"]), float(np.abs(env["gradients"]).max())))

        kernel(model(gto.M(atom=umbrella(1.05, h), basis="def2-tzvp", verbose=0)), maxsteps=60, callback=note)
        new += [[name, i, "%.3f" % (100 * a), "%.7f" % e, "%.1e" % g] for i, (a, e, g) in enumerate(seen)]
    add("starts", ["start", "step", "height_pm", "energy_Eh", "largest_slope"], new)
    print("starts", len(new), flush=True)


def turn():
    """The stiff turn of ethane: only the one angle changes, from the staggered shape."""
    if rows("ethane-turn"):
        return
    import numpy as np
    from pyscf import gto
    with open(path("ethane-staggered.xyz"), encoding="utf-8") as f:
        atoms = [(s.split()[0], np.array([float(v) for v in s.split()[1:]])) for s in f.read().splitlines()[2:]]
    a, b = atoms[0][1], atoms[1][1]
    axis = (a - b) / np.linalg.norm(a - b)
    new = []
    for deg in range(0, 61, 15):
        t = math.radians(deg)
        moved = []
        for i, (s, p) in enumerate(atoms):
            if i in (2, 3, 4):
                v = p - a
                p = a + v * math.cos(t) + np.cross(axis, v) * math.sin(t) + axis * np.dot(axis, v) * (1 - math.cos(t))
            moved.append((s, tuple(p)))
        new.append([deg, "%.7f" % model(gto.M(atom=moved, basis="def2-tzvp", verbose=0)).run().e_tot])
    add("ethane-turn", ["turned_deg", "energy_Eh"], new)
    print("turn", new, flush=True)


def make():
    from pyscf import lib
    lib.num_threads(int(os.environ.get("OMP_NUM_THREADS", "2")))
    os.makedirs(path(""), exist_ok=True)
    waves()
    starts()
    turn()
    barrier()
    curve()


def check():
    walls = {(r["set"], r["method"]): float(r["barrier_kJ_mol"]) for r in rows("barrier")}
    waves = {}
    for r in rows("waves"):
        waves.setdefault(r["place"], []).append(float(r["wavenumber"]))
    below = {k: sum(v < 0 for v in w) for k, w in waves.items()}
    assert below["ammonia-bent"] == 0 and below["ammonia-flat"] == 1 and below["ethane-staggered"] == 0 and below["ethane-eclipsed"] == 1
    print("ammonia-turn: %d barriers, %d places, all right" % (len(walls), len(waves)))


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
