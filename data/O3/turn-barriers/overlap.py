"""The overlap of a full C-H bond with the empty partner of a C-H bond at the other end of ethane, against the angle.

The orbitals are models: each carbon atom has four equal mixes of its s and p orbitals that point along its bonds, a bond
is the sum of such a mix and the orbital of hydrogen, the empty partner is what is left when the bond is taken out. The
basis is STO-3G, the shape is the measured one of the gap form. Nothing is fitted, and no energy is computed.

  python overlap.py OUTFILE.csv
"""
import csv
import sys

import numpy as np
from pyscf import gto

CC, CH, HCC = 1.536, 1.091, 110.9


def along(a, b):
    return (b - a) / np.linalg.norm(b - a)


def pair(turn):
    """The overlap of the bond C1-H1 with the empty partner of C2-H2, and with the bond C2-H2 itself."""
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


def main():
    with open(sys.argv[1], "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["angle_deg", "full_with_empty", "full_with_full"])
        for turn in range(0, 181, 5):
            w.writerow([turn, *(f"{v:.5f}" for v in pair(turn))])


main()
