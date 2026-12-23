"""P3, Chapter 7, fig:pot-price-of-one-more. The Gibbs energy of a mixture against the amount of B, from a model."""

import math

from _p3_07 import GIBBS, MATTER, RT, minus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
PRICE = 8.0                                                   # kJ/mol, the start of B in the model


def gibbs(n):
    """1 mol of A with n mol of B, an ideal mixture, in kJ."""
    return RT * math.log(1 / (1 + n)) + n * (PRICE + RT * math.log(n / (1 + n)))


def price(n):
    return PRICE + RT * math.log(n / (1 + n))


assert [round(gibbs(n), 2) for n in (0.1, 0.2, 1.0, 1.1)] == [-0.03, 0.26, 4.56, 5.20]
for _n in (0.15, 1.05):                                       # the slope is the price
    assert abs((gibbs(_n + 1e-5) - gibbs(_n - 1e-5)) / 2e-5 - price(_n)) < 1e-6


@figure("p3-07-price-of-one-more", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The Gibbs energy of a mixture against the amount of B. The curve falls a little at first, is lowest near 0.05 mol, and then climbs, steeper and steeper. Two "
            "short straight lines touch it: at 0.15 mol the slope is 3.0 kJ/mol, at 1.05 mol it is 6.3 kJ/mol.")
def curve(c):
    ph.plot_frame(c, 0, 1.6, -1, 9, x=r"n_\mathrm{B}", xunit="mol", y="G", yunit="kJ", xticks=[0, 0.4, 0.8, 1.2, 1.6],
                  yticks=[0, 2, 4, 6, 8])
    c.function(gibbs, 1e-6, 1.6, color=GIBBS, width=1.6)
    for n, half in ((0.15, 0.15), (1.05, 0.4)):
        g, m = gibbs(n), price(n)
        c.segment((n - half, g - half * m), (n + half, g + half * m), color=MATTER, width=1.5)
        c.point((n, g), color="ink", r=2.2)
    assert round(price(0.15), 1) == 3.0 and round(price(1.05), 1) == 6.3
    c.text((0.05, 3.3), f"slope {minus(price(0.15))} kJ/mol", pos="right", color=MATTER)
    c.text((0.05, 2.6), "little B: cheap", pos="right", color="mutedtext")
    c.text((1.15, 3.4), f"slope {minus(price(1.05))} kJ/mol", pos="right", color=MATTER)
    c.text((1.15, 2.7), "much B: costly", pos="right", color="mutedtext")
