"""S14, Chapter 4, fig:shr-first-pair-second-pair. The two pairs of C=C as clouds.

The clouds are drawn from simple functions: 2s and 2p functions of Slater for carbon (1.625 for each bohr) at the measured
distance of ethene. The first pair is a sum of two sp2 functions that point to each other, and the second pair is a sum of
two p functions across the line."""

import math

import numpy as np
from _s14_04 import CLOUD, page, symbol, words
from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph

Z, BOHR, HALF_BOND = 1.625, 52.918, 133.9 / 2
K = 0.0155                                         # cm in the drawing for 1 pm


def first(z, x):
    v = 0.0
    for s in (-1, 1):
        u, r = z - s * HALF_BOND, math.hypot(z - s * HALF_BOND, x)
        v += (math.sqrt(1 / 3) * r / math.sqrt(3) - s * math.sqrt(2 / 3) * u) * math.exp(-Z * r / BOHR)
    return v * v


def second(z, x):
    return sum(x * math.exp(-Z * math.hypot(z - s * HALF_BOND, x) / BOHR) for s in (-1, 1)) ** 2


@figure("s14-04-first-pair-second-pair", size=(WIDE, 2.0), kind="orbital",
        alt="Two pictures of the same two carbon atoms. Left, the first pair: one cloud that covers the line between the nuclei. Right, the "
            "second pair: one half of the cloud above the line and one half below it, and nothing on the line.")
def pairs(c):
    page(c, WIDE, 2.0)
    for g, x, t in ((first, 2.7, "the first pair"), (second, 8.1, "the second pair")):
        top = max(g(z, u) for z in np.linspace(-150, 150, 121) for u in np.linspace(0, 150, 61))
        for n, part in enumerate((0.08, 0.25, 0.55)):
            for line in ph.contour(g, (-160, 160, -140, 140), part * top, 150):
                c.polygon([(x + K * a, 2.95 + K * b) for a, b in line], fill=tint(CLOUD, 0.86 - 0.2 * n), color=CLOUD, width=0.6)
        c.segment((x - 2.3, 2.95), (x + 2.3, 2.95), color="muted", width=0.7, dash="dashed")
        for s in (-1, 1):
            c.point((x + s * K * HALF_BOND, 2.95), r=2.0)
            symbol(c, (x + s * (K * HALF_BOND + 0.05), 2.62), "C", size="footnotesize")
        words(c, (x, 0.35), t, size="footnotesize")
