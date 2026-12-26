"""M1, Chapter 7: a few among many."""

import math

from _m1_07 import AVOGADRO, GREY, INITIATOR, LIVES, MONOMER, ONE, RADICAL, TWO, graph, page, tint, words

from chb.figlib import FULL, figure


H = 1.9


@figure("m1-07-a-few-among-many", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left a cube with an edge of 1 millimetre. Right three bars on an axis in steps of ten: 4.0 times ten to the 17 monomers, 3.0 times ten to the 16 "
            "molecules of the initiator, and 1.8 times ten to the 10 living chains.")
def few(c):
    page(c, FULL, H)
    s, d, x, y = 1.35, 0.45, 0.45, 1.6
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint(ONE, 0.9), color="ink", width=1.0)
    c.polygon([(x, y + s), (x + d, y + s + d), (x + s + d, y + s + d), (x + s, y + s)], fill=tint(ONE, 0.95), color="ink", width=1.0)
    c.polygon([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], fill=tint(ONE, 0.84), color="ink", width=1.0)
    words(c, x + s / 2, y - 0.35, "1 mm")
    f = graph(c, (8, 18), (0, 3), (5.45, 1.15, 13.0, 4.4), (8, 10, 12, 14, 16, 18), (), "how many in the cube", "", xl=[f"$10^{{{k}}}$" for k in (8, 10, 12, 14, 16, 18)])
    m = LIVES["styrene"][0]
    for k, (name, n, ink, t) in enumerate((("monomer", MONOMER, GREY, r"$4.0\times10^{17}$"), ("initiator", INITIATOR, TWO, r"$3.0\times10^{16}$"), ("living chains", m, RADICAL, r"$1.8\times10^{10}$"))):
        number = n * AVOGADRO * 1e-6
        a, b = f(8, 2.5 - k), f(math.log10(number), 2.5 - k)
        c.polygon([(a[0], a[1] - 0.3), (b[0], a[1] - 0.3), (b[0], a[1] + 0.3), (a[0], a[1] + 0.3)], fill=tint(ink, 0.35), color=ink, width=1.0)
        words(c, 5.3, a[1], name, pos="left")
        if k < 2:
            words(c, b[0] - 0.12, a[1], t, pos="left")
        else:
            words(c, b[0] + 0.12, a[1], t, pos="right")
