"""Compute the places of the atoms and the energies of small molecules for the chapter "Boron and Aluminium".

Method: density functional B3LYP with density fitting, basis def2-SVPD, the program PySCF 2.15.1. Each molecule keeps its symmetry, and
the few lengths and angles that are left are changed until the energy is least. Then one energy is computed there with the larger basis
def2-TZVPD. The energies are those of still atoms: the shaking of the atoms (zero-point energy) and heat are not in them.
It needs numpy, scipy and pyscf. It ran on 2026-12-23.

usage:
  python3 compute.py   compute, and write extract/computed-places.csv and extract/computed-energies.csv
"""

import csv
import os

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


#        name, form, middle atom, neighbour, first guess, charge
JOBS = [("BF3", triangle, "B", "F", [1.31], 0), ("BF4-", tetrahedron, "B", "F", [1.41], -1),
        ("BH3", triangle, "B", "H", [1.19], 0), ("BH4-", tetrahedron, "B", "H", [1.24], -1),
        ("NH3", pyramid, "N", "H", [1.02, 1.35], 0)]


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
    places, energies = [], []
    for name, form, x, arm, start, charge in JOBS:
        p, small, large = least(lambda y, form=form, x=x, arm=arm: form(x, arm, y), start, charge)
        places += [[name, s, *(f"{100 * float(v):.2f}" for v in q)] for s, q in form(x, arm, p)]
        energies.append([name, charge, f"{small:.6f}", f"{large:.6f}"])
    write("computed-places.csv", ["molecule", "atom", "x_pm", "y_pm", "z_pm"], places)
    write("computed-energies.csv", ["molecule", "charge", "E_small_hartree", "E_large_hartree"], energies)
