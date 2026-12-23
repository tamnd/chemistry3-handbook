"""P3, Chapter 7, fig:pot-check-price. For a question: which curve is higher, and which is steeper?"""

import math

from _p3_07 import GIBBS, MATTER, RT

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

COLOURS = "real"


def model(n, base, price):
    return base + RT * math.log(1 / (1 + n)) + n * (price + RT * math.log(n / (1 + n)))


ONE = (1.3, 4.8, 3.0)                                         # the place of the dot, the height at 0, the price of B
TWO = (0.7, 0.2, 8.0)
G1, G2 = (model(a, b, p) for a, b, p in (ONE, TWO))
S1, S2 = (p + RT * math.log(a / (1 + a)) for a, _, p in (ONE, TWO))
assert G1 > G2 + 0.5 and S2 > 3 * S1


@figure("p3-07-check-price", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="The Gibbs energy of two mixtures against the amount of B. Curve 1 starts high and rises slowly. Curve 2 starts "
            "low and rises fast. The dot on curve 1 lies higher; at the dot on curve 2 the curve is steeper.")
def check(c):
    ph.plot_frame(c, 0, 1.6, 0, 9, x=r"n_\mathrm{B}", xunit="mol", y="G", yunit="kJ", xticks=[0, 0.4, 0.8, 1.2, 1.6],
                  yticks=[0, 2, 4, 6, 8])
    c.function(lambda n: model(n, *ONE[1:]), 1e-6, 1.6, color=GIBBS, width=1.6)
    c.function(lambda n: model(n, *TWO[1:]), 1e-6, 1.42, color=MATTER, width=1.6, dash="dashed")
    c.point((ONE[0], G1), r=2.6)
    c.point((TWO[0], G2), r=2.6)
    c.text((0.35, model(0.35, *ONE[1:])), "mixture 1", pos="above", color=GIBBS, gap=5)
    c.text((0.5, model(0.5, *TWO[1:])), "mixture 2", pos="below right", color=MATTER, gap=5)
