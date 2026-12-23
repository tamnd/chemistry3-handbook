"""Three hydrogen atoms: the energy of each arrangement, computed once and kept as tables.

The energy of the three electrons is the exact one inside a set of basis functions (full configuration interaction, FCI). It needs PySCF
(https://pyscf.org), and nothing is downloaded. `--grid` makes the map for three atoms in a row with cc-pVTZ. `--pass` finds the pass
and the curvatures there with cc-pVQZ, and the curve of H2 near its lowest point. A distance is in pm, an energy in kJ/mol above
H + H2 at rest, with the nuclei fixed. `--check` looks at the tables only."""

import csv
import math
import os
import sys

HARTREE = 2625.4996                      # kJ/mol
OUT = sys.argv[2] if len(sys.argv) > 2 else "extract"


def lowest(h, eri):
    """The lowest energy of two electrons of one spin and one of the other (or of one and one), exact for these orbitals.

    c[i, j, k] holds how much electron 1 in orbital i, 2 in j and 3 in k takes part. Electrons 1 and 2 have the same spin, so c changes
    its sign when i and j change places. The operator is a sum over the electrons (h) and over the pairs (v). Davidson's method finds the
    lowest state."""
    import numpy as np
    three, n = eri[1], h.shape[0]
    v = eri[0].transpose(0, 2, 1, 3).reshape(n * n, n * n)          # v[p q, i j] = (p i | q j)

    def apply(c):
        if not three:
            return h @ c + c @ h + (v @ c.reshape(-1)).reshape(n, n)
        s = np.tensordot(h, c, 1) + np.einsum("qj,pjr->pqr", h, c, optimize=True) + np.tensordot(c, h, 1)
        s += (v @ c.reshape(n * n, n)).reshape(n, n, n)
        t = (c.reshape(n, n * n) @ v).reshape(n, n, n)                # electrons 2 and 3
        return s + t - t.transpose(1, 0, 2)                           # and 1 and 3, by the change of places
    d = np.diag(h).copy()
    coul = np.einsum("iijj->ij", eri[0])
    exch = np.einsum("ijji->ij", eri[0])
    if three:
        diag = (d[:, None, None] + d[None, :, None] + d[None, None, :] + (coul - exch)[:, :, None] + coul[:, None, :] + coul[None, :, :])
        c = np.zeros((n, n, n))
        c[0, 1, 0], c[1, 0, 0] = 1, -1
    else:
        diag = d[:, None] + d[None, :] + coul
        c = np.zeros((n, n))
        c[0, 0] = 1
    c /= np.linalg.norm(c)
    basis, images, last = [], [], 0.0
    for step in range(200):
        for u in basis:
            c -= np.vdot(u, c) * u
        for u in basis:
            c -= np.vdot(u, c) * u
        c /= np.linalg.norm(c)
        basis.append(c)
        images.append(apply(c))
        m = np.array([[np.vdot(x, y) for y in images] for x in basis])
        w, z = np.linalg.eigh((m + m.T) / 2)
        x = sum(a * u for a, u in zip(z[:, 0], basis))
        r = sum(a * u for a, u in zip(z[:, 0], images)) - w[0] * x
        if np.linalg.norm(r) < 1e-5 and abs(w[0] - last) < 1e-9:
            return float(w[0])
        last = w[0]
        if len(basis) == 14:
            basis, images = [x], [r + w[0] * x]
        gap = w[0] - diag
        gap[abs(gap) < 1e-2] = 1e-2
        c = r / gap
        if three:
            c = (c - c.transpose(1, 0, 2)) / 2
    raise RuntimeError("the lowest state was not found in 200 steps")


def energy(points, basis):
    """Total energy in hartree of hydrogen atoms at the points, which are in pm."""
    from pyscf import ao2mo, gto, scf
    n = len(points)
    mol = gto.M(atom=[("H", tuple(x / 100 for x in p)) for p in points], basis=basis, spin=n % 2, verbose=0)
    mf = scf.ROHF(mol).run(conv_tol=1e-10)
    if n == 1:
        return mf.e_tot
    h = mf.mo_coeff.T @ mf.get_hcore() @ mf.mo_coeff
    eri = ao2mo.restore(1, ao2mo.kernel(mol, mf.mo_coeff), h.shape[0])
    return lowest(h, (eri, n == 3)) + mol.energy_nuc()


def row(a, b, bend=0.0):
    """Three atoms with the distances a and b; the last one is turned out of the line by bend degrees."""
    t = math.radians(bend)
    return [(-a, 0, 0), (0, 0, 0), (b * math.cos(t), b * math.sin(t), 0)]


def bottom(basis):
    """H + H2 far apart, with H2 at its lowest point: the energy and the distance."""
    h = energy([(0, 0, 0)], basis)
    f = {r: energy([(0, 0, 0), (r, 0, 0)], basis) for r in (73.0, 74.0, 75.0)}
    slope, curve = (f[75.0] - f[73.0]) / 2, f[75.0] + f[73.0] - 2 * f[74.0]
    return h + f[74.0] - slope**2 / (2 * curve), 74.0 - slope / curve, h


def grid(basis="cc-pvtz"):
    zero, re, h = bottom(basis)
    path = f"{OUT}/map.csv"
    done = set()
    if os.path.exists(path):
        done = {(r["a_pm"], r["b_pm"]) for r in csv.DictReader(open(path))}
    else:
        with open(path, "w") as f:
            f.write("a_pm,b_pm,energy_kJ_per_mol\n")
    print(f"zero {zero:.8f} hartree, H2 at {re:.2f} pm", flush=True)
    steps = [50 + 5 * i for i in range(43)]              # 50 to 260 pm
    for a in steps:
        for b in steps:
            if b < a or (str(a), str(b)) in done:
                continue
            e = (energy(row(a, b), basis) - zero) * HARTREE
            with open(path, "a") as f:
                f.write(f"{a},{b},{e:.3f}\n")
        print(a, flush=True)


def the_pass(basis="cc-pvqz"):
    zero, re, h = bottom(basis)
    out = open(f"{OUT}/near-the-pass.csv", "w")
    out.write("what,a_pm,b_pm,bend_deg,energy_kJ_per_mol\n")

    def put(what, a, b, bend=0.0):
        e = (energy(row(a, b, bend), basis) - zero) * HARTREE
        out.write(f"{what},{a:g},{b:g},{bend:g},{e:.5f}\n")
        out.flush()
        return e
    for r in (66.0, 70.0, 72.0, 74.0, 76.0, 78.0, 82.0):
        e = (energy([(0, 0, 0), (r, 0, 0)], basis) + h - zero) * HARTREE
        out.write(f"H2,{r:g},,,{e:.5f}\n")
        out.flush()
    for s in (89.0, 91.0, 92.0, 93.0, 94.0, 95.0, 97.0):
        put("both", s, s)
    for d in (1.0, 2.0, 4.0, 6.0, 8.0, 12.0):
        put("one-longer", 93.0 + d, 93.0 - d)
    for t in (4.0, 8.0, 12.0, 20.0):
        put("bent", 93.0, 93.0, t)
    print("done", flush=True)


def check():
    """The numbers of the tables that the chapter uses, without PySCF and without the network."""
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract")
    with open(os.path.join(here, "map.csv"), newline="") as f:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]
    side = {r["a_pm"] for r in rows} | {r["b_pm"] for r in rows}
    assert len(rows) == len(side) * (len(side) + 1) // 2 == 946, "a point of the map is missing"
    with open(os.path.join(here, "near-the-pass.csv"), newline="") as f:
        near = list(csv.DictReader(f))
    both = {float(r["a_pm"]): float(r["energy_kJ_per_mol"]) for r in near if r["what"] == "both"}
    assert min(both, key=both.get) == 93.0 and round(both[93.0], 2) == 40.64, "the pass is at another place"
    assert all(float(r["energy_kJ_per_mol"]) < both[93.0] for r in near if r["what"] == "one-longer"), "the way does not go down"
    assert all(float(r["energy_kJ_per_mol"]) > both[93.0] for r in near if r["what"] == "bent"), "a bent row is lower"
    print("the tables are right")


if __name__ == "__main__":
    {"--grid": grid, "--pass": the_pass, "--check": check}[sys.argv[1]]()
