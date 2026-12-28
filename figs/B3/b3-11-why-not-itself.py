"""B3, Chapter 11, fig:gtl-why-not-itself. The pair of the second A of GAATTC with T, without and with the methyl group, and the oxygen of the finger."""

import numpy as np
from _b3 import DNA, PROTEIN, WRONG, cross, page, tint
from _b3_01 import words
from _b3_02 import ATOMS, SOFT, base, bond, dots, frame, group, protons
from chb.figlib import FULL, figure

S = 0.44


@figure("b3-11-why-not-itself", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Twice the pair of A and T with two dotted lines. Left: the second hydrogen at the nitrogen of A points up to the oxygen of the side chain of the enzyme, and a dotted line joins them. Right: a red methyl group stands in the place of this hydrogen, and the oxygen of the enzyme cannot come near.")
def why_not(c):
    page(c, FULL, 2.8)
    for x, marked in ((3.4, False), (10.2, True)):
        y = 2.45
        at = frame((x, y), S)
        p = base(c, "A", at, tint(DNA, 0.86), gives=() if marked else None)
        q = base(c, "T", frame((x, y), S, True), tint(SOFT, 0.85))
        h, k = protons("A", "N6", {n: at(v) for n, v in ATOMS["A"].items()})
        if marked:
            bond(c, p["N6"], h, 0.165, 0.165)
            group(c, h, "H")
            far = p["N6"] + 1.45 * (k - p["N6"])
            bond(c, p["N6"], far, 0.165, 0.2, WRONG, 1.6)
            group(c, far, "CH3", "left", WRONG)
        dots(c, h, q["O4"], a=0.14, b=0.15)
        dots(c, p["N1"], q["HN3"], a=0.15, b=0.14)
        u = (k - p["N6"]) / np.linalg.norm(k - p["N6"])
        o = p["N6"] + (3.55 if marked else 2.9) * S * u * (1.0 if not marked else 1.1)
        m = o + np.array([0.55, 0.45])
        for d in (-0.045, 0.045):
            v = np.array([-0.63, 0.77]) * d
            bond(c, m + v, o + v, 0.0, 0.18, PROTEIN)
        bond(c, m, m + (0.75, 0.05), 0, 0.2, PROTEIN)
        group(c, m + (0.75, 0.05), "NH2", colour=PROTEIN)
        bond(c, m, m + (0.0, 0.6), 0, 0, PROTEIN)
        group(c, o, "O")
        if marked:
            mid = (o + far) / 2
            cross(c, mid[0], mid[1], 0.13)
        else:
            dots(c, k, o, a=0.15, b=0.18)
        words(c, x, 6.75, "the finger of the enzyme", colour=PROTEIN)
        words(c, x, 0.4, "with the methyl group: no cut" if marked else "without a mark: cut", colour=WRONG if marked else "ink")
