"""O1, Chapter 10, fig:alk-three-panels. Ethene and bromine: the arrows from the record, the path as a drawing, and the atoms in space."""

import math

from _o1_10 import GREY, LOW, bridge, built, flat, mol, page, state, step, together, way, words

from chb.figlib import FULL, figure

H = 3.6
X = (2.1, 6.7, 11.3)
LEVEL = (5.3, 6.15, 5.6, 5.95, 4.25)                        # heights on the page, drawn


@figure("o1-10-three-panels-bromine", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three rows with the same three states. Above, the curved arrows: ethene and bromine, the ring with bromine and a plus sign with a bromide ion below it, "
            "and 1,2-dibromoethane. In the middle, a path over two hills, 1 and 2, with a valley for the bridge between them. Below, ball "
            "models: bromine above ethene, the bridge with the bromide ion on the other side, and the product with the two bromine atoms on opposite sides.")
def three_panels(c):
    page(c, FULL, H)
    m = step("ethene-and-bromine")
    for k, (x, y) in enumerate(((1.1, 7.8), (5.85, 7.85), (10.0, 7.9))):
        state(c, m, k + 1, x, y, bond=0.8, letters=(1, 2))
    for k in (0, 1):
        x = (X[k] + X[k + 1]) / 2
        way(c, x - 0.5, 7.8, 1.0)
        words(c, x, 8.13, f"step {k + 1}")
    xs = (X[0], (X[0] + X[1]) / 2, X[1], (X[1] + X[2]) / 2, X[2])
    pts = [(xs[0] - 1.0, LEVEL[0])]
    for i in range(4):
        for j in range(41):
            u = j / 40
            pts.append((xs[i] + u * (xs[i + 1] - xs[i]), LEVEL[i] + (LEVEL[i + 1] - LEVEL[i]) * (1 - math.cos(math.pi * u)) / 2))
    c.curve([*pts, (xs[4] + 1.0, LEVEL[4])], color=LOW)
    for k, i in ((1, 1), (2, 3)):
        words(c, xs[i], LEVEL[i] + 0.28, str(k), LOW)
    words(c, xs[2], LEVEL[2] - 0.35, "the bridge, a valley", GREY)
    c.path([(0.35, 4.2), (0.35, 6.3)], width=0.5, arrow="->")
    words(c, 0.5, 6.3, "energy", pos="right")
    words(c, X[0] + 0.1, 4.5, "drawn, not measured", GREY)
    s = 0.47
    e = built("C=C", flat(mol("ethene"), 1, 2))
    together(c, [e, built("[Br][Br]", [(0, 2.9, 0), (0, 5.2, 0)])], 12, 14, s, (X[0], 1.05))
    together(c, bridge((1.3, -3.0, 0.0)), 12, 14, s, (X[1], 2.2))
    product = built("BrCCBr", _product())
    together(c, [product], 12, 14, s, (X[2], 2.0))
    words(c, X[0], 0.25, "from above", GREY)
    words(c, X[1], 0.25, "the back is free", GREY)
    words(c, X[2], 0.25, "opposite sides", GREY)


def _product():
    """Br-CH2-CH2-Br with the bromine atoms opposite, from round lengths and the angle 109.5 degrees at carbon."""
    a = math.radians(109.5)
    u, v = -math.cos(a), math.sin(a)
    out = [(-0.75 - 1.95 * u, 1.95 * v, 0), (-0.75, 0, 0), (0.75, 0, 0), (0.75 + 1.95 * u, -1.95 * v, 0)]
    for s in (-1, 1):
        for t in (-1, 1):
            out.append((s * (0.75 + 1.09 * u), s * 1.09 * v * 0.5, t * 1.09 * v * math.sqrt(0.75)))
    return out
