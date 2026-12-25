"""Four forms of ethane, computed with PySCF: two turns times two shapes.

A form has three lengths and angles (C-C, C-H, the angle H-C-C) and one turn. The program
finds the best shape for a turn (three numbers, with the forces of the program), then it puts
each of the two best shapes into each of the two turns. For every form it prints the total
energy and its four parts: the motion of the electrons, the pull of the nuclei on the
electrons, the push between electrons, the push between nuclei.

  python ethane.py OUTFOLDER
"""
import csv
import sys

import numpy as np
from pyscf import dft, gto, lib, scf
from scipy.optimize import minimize

lib.num_threads(2)
OUT = sys.argv[1]
KJ = 2625.499639
BOHR = 0.529177210903
BASIS = "def2-tzvp"


def places(shape, turn):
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
    mol, dm = mf.mol, mf.make_rdm1()
    motion = np.einsum("ij,ji", mol.intor("int1e_kin"), dm)
    pull = np.einsum("ij,ji", mol.intor("int1e_nuc"), dm)
    nuclei = mol.energy_nuc()
    return mf.e_tot, motion, pull, mf.e_tot - motion - pull - nuclei, nuclei


def best(method, turn, start):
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


def main():
    with open(f"{OUT}/turn.csv", "w", newline="") as h1, open(f"{OUT}/corners.csv", "w", newline="") as h2:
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


main()
