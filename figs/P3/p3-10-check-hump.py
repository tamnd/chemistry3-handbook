"""P3, Chapter 10, fig:mix-check-hump. One pair of liquids at three temperatures, for the questions."""

import math

from _p3 import GIBBS, page
from _p3_10 import pl

from chb.figlib import WIDE, figure

H = 2.4


def curve(omega, rt):
    """In kJ/mol, for one pair (one omega) at a temperature with this RT."""
    return lambda x: rt * sum(z * math.log(z) for z in (x, 1 - x) if z > 0) + omega * x * (1 - x)


@figure("p3-10-check-hump", size=(WIDE, H), kind="graph",
        alt="Three curves of the Gibbs energy of mixing against the mole fraction, without numbers. Curve 1 is the deepest and has one "
            "valley. Curve 2 is less deep and flat in the middle. Curve 3 is the highest and has two valleys with a hump between them.")
def check_hump(c):
    page(c, WIDE, H)
    f = pl.Frame(c, (0, 1), (-1.4, 0), box=(1.0, 0.8, 8.6, 5.2))
    f.axes("x", r"\Delta_{\mathrm{mix}}G_{\mathrm{m}}", xticks=(0, 0.5, 1), yticks=(0,))
    for rt, dash, name in ((3.95, "solid", "1"), (3.0, "dashed", "2"), (2.45, "solid", "3")):
        g = curve(6.0, rt)
        f.curve(g, color=GIBBS, dash=dash, n=400)
        c.text(f(0.5, g(0.5)) + (0, -0.06), name, pos="below")
