"""Compute the places of the atoms and the energies of small molecules for the chapter "Boron and Aluminium".

Method: density functional B3LYP with density fitting, basis def2-SVPD, the program PySCF 2.15.1. Each molecule keeps its symmetry, and
the few lengths and angles that are left are changed until the energy is least. Then one energy is computed there with the larger basis
def2-TZVPD. The energies are those of still atoms: the shaking of the atoms (zero-point energy) and heat are not in them.
It needs numpy, scipy and pyscf. It ran on 2026-12-23.

usage:
  python3 compute.py          compute, and write extract/computed-places.csv and extract/computed-energies.csv
  python3 compute.py --scan   compute boron trifluoride and ammonia at five distances, and write extract/computed-scan.csv
"""

import csv
import os
import sys

import numpy as np
from pyscf import dft, gto
from scipy.optimize import minimize

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract")
BOHR = 0.529177210903                                   # angstrom
rad = np.radians


def tetrahedron(x, arm, p):
    corners = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 3**0.5 * p[0]
    return [(x, (0, 0, 0))] + [(arm, tuple(v)) for v in corners]


def triangle(x, arm, p):
    return [(x, (0, 0, 0))] + [(arm, (p[0] * np.cos(a), p[0] * np.sin(a), 0)) for a in rad([0, 120, 240])]


def pyramid(x, arm, p):
    r, a = p[0], rad(p[1] * 50)
    return [(x, (0, 0, 0))] + [(arm, (r * np.sin(a) * np.cos(t), r * np.sin(a) * np.sin(t), -r * np.cos(a))) for t in rad([0, 120, 240])]


def adduct(p):
    """Boron trifluoride and ammonia. p: B to N, B to F, angle of F to the axis / 50 degrees, N to H, angle of H to the axis / 50 degrees."""
    bn, bf, ab, nh, an = p[0], p[1], rad(p[2] * 50), p[3], rad(p[4] * 50)
    return ([("B", (0, 0, 0)), ("N", (0, 0, bn))]
            + [("F", (bf * np.sin(ab) * np.cos(t), bf * np.sin(ab) * np.sin(t), -bf * np.cos(ab))) for t in rad([0, 120, 240])]
            + [("H", (nh * np.sin(an) * np.cos(t), nh * np.sin(an) * np.sin(t), bn + nh * np.cos(an))) for t in rad([60, 180, 300])])


#        name, form, middle atom, neighbour, first guess, charge
JOBS = [("BF3", triangle, "B", "F", [1.31], 0), ("BF4-", tetrahedron, "B", "F", [1.41], -1),
        ("BH3", triangle, "B", "H", [1.19], 0), ("BH4-", tetrahedron, "B", "H", [1.24], -1),
        ("NH3", pyramid, "N", "H", [1.02, 1.35], 0)]
SCAN = (1.9, 2.2, 2.6, 3.2, 1.673)                      # boron to nitrogen; the last is the measured distance in the gas


def least(atoms, start, charge, stop=2e-4):
    """The numbers for which the energy is least, the energy there, and the energy with the larger basis (hartree)."""
    dm = [None]

    def run(x, basis="def2-svpd", slope=True):
        k = dft.RKS(gto.M(atom=atoms(x), basis=basis, charge=charge, unit="Angstrom", verbose=0), xc="b3lyp").density_fit()
        k.grids.level, k.conv_tol = 3, 1e-8
        e = k.kernel(dm0=dm[0] if slope else None)
        assert k.converged
        if not slope:
            return e
        dm[0] = k.make_rdm1()
        pull = k.nuc_grad_method()
        pull.grid_response = True
        pull = pull.kernel() / BOHR
        out = []
        for i in range(len(x)):
            h = np.zeros(len(x))
            h[i] = 1e-4
            step = np.array([v for _, v in atoms(x + h)], float) - np.array([v for _, v in atoms(x - h)], float)
            out.append((pull * step).sum() / 2e-4)
        return e, np.array(out)

    r = minimize(run, start, jac=True, method="BFGS", options={"gtol": stop, "maxiter": 25})
    return r.x, r.fun, run(r.x, "def2-tzvpd", False)


def write(name, head, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


if __name__ == "__main__":
    places, energies, scan = [], [], []
    if sys.argv[1:] == ["--scan"]:
        guess = [1.37, 1.50, 1.02, 1.40]
        for bn in SCAN:
            guess, small, large = least(lambda y, bn=bn: adduct([bn, *y]), guess, 0, 5e-4)
            scan.append([round(100 * bn), *(f"{v:.2f}" for v in (100 * guess[0], 50 * guess[1], 100 * guess[2], 50 * guess[3])), f"{small:.6f}", f"{large:.6f}"])
        write("computed-scan.csv", ["BN_pm", "BF_pm", "F_to_axis_deg", "NH_pm", "H_to_axis_deg", "E_small_hartree", "E_large_hartree"], sorted(scan))
    else:
        for name, form, x, arm, start, charge in JOBS:
            p, small, large = least(lambda y, form=form, x=x, arm=arm: form(x, arm, y), start, charge)
            places += [[name, s, *(f"{100 * float(v):.2f}" for v in q)] for s, q in form(x, arm, p)]
            energies.append([name, charge, f"{small:.6f}", f"{large:.6f}"])
        write("computed-places.csv", ["molecule", "atom", "x_pm", "y_pm", "z_pm"], places)
        write("computed-energies.csv", ["molecule", "charge", "E_small_hartree", "E_large_hartree"], energies)
