"""S13, Chapter 6, fig:tea-lab-nine-strangers-graph. Strips 7 and 2 of the lab, sodium and potassium, on one scale."""

from _s13 import page
from _s13_06 import PRICES, bars, eV, fence

from chb.figlib import FULL, figure

NA, K = PRICES["Na"][:8], PRICES["K"][:8]
assert all(a > b for a, b in zip(NA, K, strict=True))


@figure("s13-06-lab-nine-strangers-graph", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with eight bars each, on the same scale. Strip 7 goes from 5.14 to 264 electronvolts and strip 2 from 4.34 to "
            "155. In both a fence stands after the first bar. Each bar of strip 2 is lower than the same bar of strip 7.")
def two(c):
    page(c, FULL, 2.7)
    for x0, words, p in ((0.3, "strip 7", NA), (7.0, "strip 2", K)):
        x1 = x0 + 6.1
        bars(c, (x0, 1.0, x1, 5.6), p, 270, groups=(1, 7), numbers=[eV(v) for v in p])
        fence(c, x0 + 6.1 / 8, 1.0, 3.4, f"{p[1] / p[0]:.1f} times", pos="above")
        c.text(((x0 + x1) / 2, 0.45), words)
        c.text((x0, 6.4), "Price (eV)", pos="right", gap=0)
