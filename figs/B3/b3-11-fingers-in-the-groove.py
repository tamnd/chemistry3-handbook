"""B3, Chapter 11, fig:gtl-fingers. The side chain of Asn141 over the two letters A of GAATTC. The distances are computed from data/B3/scissors-and-insulin."""

import math

import numpy as np
from _b3 import DNA, PROTEIN, page, tint
from _b3_01 import words
from _b3_02 import base, bond, dots, frame, group
from _b3_11 import rows
from chb.figlib import FULL, figure

AT = {(r["chain"], int(r["number"]), r["atom"]): [float(r[k]) for k in ("x_A", "y_A", "z_A")] for r in rows("scissors-and-insulin/extract/scissors")}
FAR = {k: math.dist(AT["A", 141, k[0]], AT["D", k[1], k[2]]) for k in (("ND2", 6, "N7"), ("OD1", 6, "N6"), ("OD1", 7, "N6"))}
if [round(v, 2) for v in FAR.values()] != [3.06, 2.75, 2.69]:
    raise ValueError(FAR)


@figure("b3-11-fingers-in-the-groove", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Two letters A lie side by side, with the edge of the wide groove at the top. Above them is the end of a side chain with C=O and NH2. Its NH2 gives a hydrogen to the ring nitrogen of the first A, 3.06 angstroms. Its oxygen takes a hydrogen from the NH2 of the first A, 2.75, and one from the NH2 of the second A, 2.69.")
def fingers(c):
    page(c, FULL, 3.0)
    s = 0.62
    one = base(c, "A", frame((6.5, 2.25), s), tint(DNA, 0.86))
    two = base(c, "A", frame((11.1, 2.25), s), tint(DNA, 0.86))
    n, o, m = np.array([4.35, 5.05]), np.array([6.95, 5.05]), np.array([5.65, 5.8])
    h, k = n + 0.62 * np.array([-0.15, -1.0]), n + 0.62 * np.array([-0.92, 0.35])
    group(c, m, "C")
    bond(c, m, m + (0, 0.75), 0.2, 0, PROTEIN, 1.6)
    group(c, n, "N")
    group(c, o, "O")
    bond(c, m, n, 0.2, 0.2)
    for d in (-0.045, 0.045):
        q = np.array([0.5, 0.866]) * d
        bond(c, m + q, o + q, 0.2, 0.2)
    for p in (h, k):
        bond(c, n, p, 0.18, 0.18)
        group(c, p, "H")
    for a, b, key, d in ((h, one["N7"], ("ND2", 6, "N7"), (-0.65, 0.0)), (o, one["KN6"], ("OD1", 6, "N6"), (-0.62, 0.12)), (o, two["KN6"], ("OD1", 7, "N6"), (0.3, 0.4))):
        dots(c, a, b, a=0.2, b=0.2)
        words(c, (a[0] + b[0]) / 2 + d[0], (a[1] + b[1]) / 2 + d[1], f"{FAR[key]:.2f} Å", colour="#1D4ED8")
    words(c, 5.95, 6.75, "asparagine 141 of the enzyme", "right", PROTEIN)
    words(c, 4.6, 0.35, "first A")
    words(c, 9.2, 0.35, "second A")
    words(c, 0.2, 3.6, "wide", "right", "mutedtext")
    words(c, 0.2, 3.18, "groove", "right", "mutedtext")
