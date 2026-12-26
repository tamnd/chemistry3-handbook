"""O2, Chapter 9, fig:bnz-ring-or-chain. The energy of the cloud of a ring minus that of the open chain, with one electron for each carbon atom."""

import math

from _o2_09 import RIGHT, WRONG, bar, filling, page, polygon_levels, words

from chb.figlib import FULL, figure

H = 2.8


def gain(n):
    """Ring minus chain in units of beta. A positive number says that the ring lies lower."""
    x = polygon_levels(n)
    ring = sum(a * b for a, b in zip(x, filling(x, n), strict=True))
    return ring - 2 * sum(2 * math.cos(math.pi * k / (n + 1)) for k in range(1, n // 2 + 1))


@figure("o2-09-ring-against-chain", size=(FULL, H), aspect="auto", kind="graph",
        alt="Bars for rings of 4, 6, 8, 10, 12 and 14 carbon atoms. The bar of 4 hangs down to minus 0.47. The others stand up: 6 has 1.01, 8 has 0.14, 10 has 0.89, 12 has 0.34 and 14 has 0.84, in "
            "units of beta.")
def zigzag(c):
    page(c, FULL, H)
    zero, unit = 2.95, 3.0
    for v in (-0.5, 0.5, 1.0):
        c.path([(1.2, zero + unit * v), (13.2, zero + unit * v)], color="muted", width=0.5, dash="dotted")
        words(c, 1.05, zero + unit * v, f"${v}$", "muted", "left")
    words(c, 1.05, zero, "$0$", "muted", "left")
    for k, n in enumerate(range(4, 16, 2)):
        x, v = 2.6 + 1.95 * k, gain(n)
        good = n % 4 == 2
        bar(c, x, zero, zero + unit * v, 1.05, RIGHT if good else WRONG, 0.6)
        words(c, x, zero + unit * v + (0.33 if v > 0 else -0.33), f"${v:+.2f}$" if v > 0 else f"$-{abs(v):.2f}$", RIGHT if good else WRONG)
        words(c, x, 0.8, f"${n}$")
    c.path([(1.2, zero), (13.2, zero)], color="ink", width=1.3)
    words(c, 1.2, 6.75, "the ring is better", RIGHT, "right")
    words(c, 13.2, zero - 0.4, "the chain is better", WRONG, "left")
    words(c, 7.45, 0.3, "carbon atoms", "muted")
