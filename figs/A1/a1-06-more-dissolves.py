"""A1, Chapter 6, fig:act-more-dissolves. The solubility of silver chloride and barium sulfate in potassium nitrate, against pure water."""

import math

from _a1_06 import ONE, STRUT, TWO, W, davies, page
from _a1_numbers import KSP

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def solubility(k, z, salt):
    """The solubility in mol/L with the crowd of the salt and of the solid itself."""
    s = math.sqrt(k)
    for _ in range(80):
        s = math.sqrt(k) / davies(z, salt + z * z * s)
    return s


@figure("a1-06-more-dissolves", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="How many times more dissolves, against the potassium nitrate from 0 to 0.2 mol/L. Silver chloride rises from 1 to 1.27 at 0.1 mol/L, barium sulfate from 1 to about 2.6.")
def dissolves(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 0.2), (1, 3.2), box=(1.4, 1.15, W - 2.6, 6.0))
    f.axes("", "", xticks=(0, 0.05, 0.1, 0.15, 0.2), xticklabels=("0", "0.05", "0.10", "0.15", "0.20"), yticks=(1, 1.5, 2, 2.5, 3), yticklabels=("1", "1.5", "2", "2.5", "3"), grid=True)
    c.text((6.1, 0.3), STRUT + "potassium nitrate in mol/L", color="mutedtext")
    c.text((1.4, 6.5), STRUT + "times as much as in pure water", pos="right", gap=0)
    xs = [0.2 * (k / 100) ** 2 for k in range(101)]
    for name, z, ink, word in (("AgCl", 1, ONE, "silver chloride"), ("BaSO4", 2, TWO, "barium sulfate")):
        zero = solubility(KSP[name], z, 0)
        c.path(f.pts(xs, [solubility(KSP[name], z, x) / zero for x in xs]), color=ink, width=1.7)
        c.text(f(0.2, solubility(KSP[name], z, 0.2) / zero), STRUT + word, pos="right", color=ink)
        v = solubility(KSP[name], z, 0.1) / zero
        c.circle(f(0.1, v), 0.09, n=18, fill=ink, color="white", width=0.5)
        c.text(f(0.1, v), f"{v:.2f}" if z == 1 else f"{v:.1f}", pos="below right", color=ink)
        print("more dissolves", name, round(v, 3))
