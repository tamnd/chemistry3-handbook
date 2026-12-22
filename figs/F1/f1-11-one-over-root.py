"""F1, Chapter 11, fig:cha-one-over-root. The relative spread against the count, from a few flashes to a mole."""

import math

from _f1_11 import HEAVY, IONS, LIGHT, NA
from _f1_11c import AIR

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

MARKS = ((IONS, "ions in the cell"), (AIR * 1e-18, "air in 1 µm³"), (1e-10 * NA, "ions in 1 mL of water"), (NA, "a mole"))


@figure("f1-11-one-over-root", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A straight line on two logarithmic axes. The count goes from 1 to ten to the 24, and the relative spread from 1 down to ten to the minus "
            "12. Four points lie on the line: 29 ions in the cell at 19 percent, air in a cubic micrometre at 0.02 percent, ions in a millilitre "
            "of water at one in eight million, and a mole at about one in a million million.")
def one_over_root(c):
    pl.plot_frame(c, 0, 24.5, -12.3, 0, x=r"\text{count}", y=r"\text{relative spread}", xticks=range(0, 25, 6), yticks=(-12, -9, -6, -3, 0),
                  xticklabels=("1", *(rf"10^{{{k}}}" for k in (6, 12, 18, 24))), yticklabels=(r"10^{-12}", r"10^{-9}", r"10^{-6}", r"10^{-3}", "1"))
    c.segment((0, 0), (24.5, -12.25), color=LIGHT, width=1.8)
    want = ("1.9e-01", "2.0e-04", "1.3e-07", "1.3e-12")
    for (n, words), w in zip(MARKS, want, strict=True):
        assert f"{1 / math.sqrt(n):.1e}" == w
        at = (math.log10(n), -math.log10(n) / 2)
        c.points([at], color=HEAVY, r=3)
        c.text(at, words, pos="right" if n < 1e23 else "above", gap=8, color=HEAVY)
