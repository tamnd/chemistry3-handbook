"""Calculate the data set ethane-turned and check its numbers.

Nobody measures the shape of ethane on top of its hill or the four parts of its energy, so there is no source to fetch.
The program PySCF solves the equations of the electrons, and scipy finds the best shape for each turn.

  turn.csv      seven turns, each with its best shape (C-C, C-H, the angle H-C-C), and the energy above the gap form
  corners.csv   two turns, each with the best shapes of both: the total energy and its four parts, that is the motion of the
                electrons, the pull of the nuclei on the electrons, the push between electrons, the push between nuclei
  overlap.csv   the overlap of a full C-H bond with the empty partner of a C-H bond at the other end, against the angle. These
                orbitals are models: each carbon atom has four equal mixes of its s and p orbitals along its bonds, a bond is the
                sum of such a mix and the orbital of hydrogen, and the empty partner is what is left when the bond is taken out

usage:
  python3 -I fetch.py DIR       calculate the three tables again with PySCF and write them to DIR (B3LYP takes a day)
  python3 -I fetch.py --check   check the numbers only, without PySCF and without the network
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.499639
BOHR = 0.529177210903
BASIS = "def2-tzvp"


def places(shape, turn):
    import numpy as np

    cc, ch, angle = shape
    a, z, r = np.radians(180 - angle), cc / 2, ch
    rows = [("C", (0, 0, -z)), ("C", (0, 0, z))]
    for i in range(3):
        f = np.radians(120 * i)
        rows.append(("H", (r * np.sin(a) * np.cos(f), r * np.sin(a) * np.sin(f), -z - r * np.cos(a))))
    for i in range(3):
        f = np.radians(120 * i + turn)
        rows.append(("H", (r * np.sin(a) * np.cos(f), r * np.sin(a) * np.sin(f), z + r * np.cos(a))))
    return rows


def run(method, shape, turn, dm=None):
    from pyscf import dft, gto, scf

    mol = gto.M(atom=places(shape, turn), basis=BASIS, verbose=0)
    if method == "HF":
        mf = scf.RHF(mol)
    else:
        mf = dft.RKS(mol)
        mf.xc = "b3lyp"
        mf.grids.level = 5
    mf.conv_tol = 1e-11
    mf.conv_tol_grad = 1e-7
    mf.kernel(dm0=dm)
    assert mf.converged
    return mf


def parts(mf):
    import numpy as np

    mol, dm = mf.mol, mf.make_rdm1()
    motion = np.einsum("ij,ji", mol.intor("int1e_kin"), dm)
    pull = np.einsum("ij,ji", mol.intor("int1e_nuc"), dm)
    nuclei = mol.energy_nuc()
    return mf.e_tot, motion, pull, mf.e_tot - motion - pull - nuclei, nuclei


def best(method, turn, start):
    import numpy as np
    from scipy.optimize import minimize

    state = {"dm": None}

    def f(x):
        mf = run(method, x, turn, state["dm"])
        state["dm"] = mf.make_rdm1()
        g = mf.nuc_grad_method()
        if method != "HF":
            g.grid_response = True
        force = g.kernel() / BOHR
        slope = []
        for k in range(3):
            h = np.zeros(3)
            h[k] = 1e-4
            up = np.array([p[1] for p in places(np.array(x) + h, turn)])
            down = np.array([p[1] for p in places(np.array(x) - h, turn)])
            slope.append(np.sum(force * (up - down)) / 2e-4)
        return mf.e_tot * 1000, np.array(slope) * 1000 * np.array(scale)

    scale = (1, 1, 30)
    g = lambda y: f([y[0], y[1], y[2] * 30])
    r = minimize(g, [start[0], start[1], start[2] / 30], jac=True, method="BFGS", options={"gtol": 1e-4})
    return [r.x[0], r.x[1], r.x[2] * 30], float(np.abs(r.jac).max())


def turns(out):
    with open(f"{out}/turn.csv", "w", newline="") as h1, open(f"{out}/corners.csv", "w", newline="") as h2:
        t, c = csv.writer(h1, lineterminator="\n"), csv.writer(h2, lineterminator="\n")
        t.writerow(["method", "turn_deg", "cc_angstrom", "ch_angstrom", "hcc_deg", "energy_hartree", "above_gap_form_kj_mol", "largest_slope_left"])
        c.writerow(["method", "turn_deg", "shape_of", "total_hartree", "motion_hartree", "pull_hartree", "electrons_push_hartree", "nuclei_push_hartree"])
        for method in ("HF", "B3LYP"):
            shape, rows = [1.53, 1.09, 111.3], {}
            for turn in (60, 50, 40, 30, 20, 10, 0):
                shape, left = best(method, turn, shape)
                rows[turn] = (shape, run(method, shape, turn).e_tot, left)
                t.writerow([method, turn, *(f"{v:.6f}" for v in shape), f"{rows[turn][1]:.9f}", f"{(rows[turn][1] - rows[60][1]) * KJ:.4f}", f"{left:.1e}"])
                h1.flush()
            for turn in (60, 0):
                for own in (60, 0):
                    p = parts(run(method, rows[own][0], turn))
                    c.writerow([method, turn, own, *(f"{v:.8f}" for v in p)])
                    h2.flush()


CC, CH, HCC = 1.536, 1.091, 110.9


def along(a, b):
    import numpy as np

    return (b - a) / np.linalg.norm(b - a)


def pair(turn):
    """The overlap of the bond C1-H1 with the empty partner of C2-H2, and with the bond C2-H2 itself."""
    import numpy as np
    from pyscf import gto

    a = np.radians(180 - HCC)
    c1, c2 = np.array([0, 0, 0.0]), np.array([0, 0, CC])
    f = np.radians(turn)
    h1 = c1 + CH * np.array([np.sin(a), 0, -np.cos(a)])
    h2 = c2 + CH * np.array([np.sin(a) * np.cos(f), np.sin(a) * np.sin(f), np.cos(a)])
    mol = gto.M(atom=[("C", c1), ("C", c2), ("H", h1), ("H", h2)], basis="sto-3g", verbose=0)
    s = mol.intor("int1e_ovlp")
    labels = mol.ao_labels(fmt=False)
    where = {(i, name + axis): n for n, (i, _, name, axis) in enumerate(labels)}

    def bond(carbon, hydrogen, start, end):
        d = along(start, end)
        v, w = np.zeros(len(s)), np.zeros(len(s))
        v[where[carbon, "2s"]] = 0.5
        for k, axis in enumerate("xyz"):
            v[where[carbon, "2p" + axis]] = np.sqrt(0.75) * d[k]
        w[where[hydrogen, "1s"]] = 1
        full = v + w
        full /= np.sqrt(full @ s @ full)
        empty = v - w
        empty -= full * (full @ s @ empty)
        return full, empty / np.sqrt(empty @ s @ empty)

    full1, _ = bond(0, 2, c1, h1)
    full2, empty2 = bond(1, 3, c2, h2)
    return full1 @ s @ empty2, full1 @ s @ full2


def overlaps(out):
    with open(f"{out}/overlap.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["angle_deg", "full_with_empty", "full_with_full"])
        for turn in range(0, 181, 5):
            w.writerow([turn, *(f"{v:.5f}" for v in pair(turn))])


def check(folder):
    faults = []

    def rows(name):
        with open(os.path.join(folder, name + ".csv"), newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def want(ok, text):
        if not ok:
            faults.append(text)
            print("fault: " + text)

    turn, corners, overlap = rows("turn"), rows("corners"), rows("overlap")
    for method in ("HF", "B3LYP"):
        mine = [r for r in turn if r["method"] == method]
        high = [float(r["above_gap_form_kj_mol"]) for r in mine]
        want([r["turn_deg"] for r in mine] == ["60", "50", "40", "30", "20", "10", "0"], f"{method}: seven turns")
        want(high == sorted(high) and 11 < high[-1] < 14, f"{method}: the energy goes up to a hill near 12 kJ/mol")
        for r, h in zip(mine, high):
            want(abs((float(r["energy_hartree"]) - float(mine[0]["energy_hartree"])) * KJ - h) < 0.001, f"{method}, {r['turn_deg']}: the energy and its height agree")
        own = [r for r in corners if r["method"] == method]
        want(len(own) == 4, f"{method}: four corners")
        for r in own:
            total = float(r["total_hartree"])
            four = [float(r[k]) for k in ("motion_hartree", "pull_hartree", "electrons_push_hartree", "nuclei_push_hartree")]
            want(abs(total - sum(four)) < 1e-6, f"{method}: the four parts give the total")
            want(r["turn_deg"] != r["shape_of"] or abs(four[0] / total + 1) < 0.01, f"{method}: the motion is about minus the total at the best shape")
        print(f"{method}: the hill is {high[-1]:.2f} kJ/mol")
    want([int(r["angle_deg"]) for r in overlap] == list(range(0, 181, 5)), "the angles go from 0 to 180 in steps of 5")
    curve = [float(r["full_with_empty"]) for r in overlap]
    want(curve == sorted(curve, reverse=True) and curve[0] > 0 > curve[-1], "the overlap falls and changes its sign once")
    print(f"overlap {curve[0]} at 0 degrees and {curve[-1]} at 180")
    return 1 if faults else 0


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        overlaps(args[0])
        turns(args[0])
        return check(args[0])
    return check(os.path.join(HERE, "extract"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
