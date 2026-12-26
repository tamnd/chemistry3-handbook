"""P7, Chapter 12, fig:pou-first-line. The first border on an empty map."""

from _p7 import page
from _p7_12 import IRON, METAL_FILL, field, form, paper, say

from chb.figlib import figure

W = 4.5
assert round(IRON["fe"], 3) == -0.586


@figure("p7-12-first-line", size=(W, 2.75), kind="graph",
        alt="An empty map, pH from 0 to 14 and potential from -1 to 1.4 volts. One level line at -0.586 volts parts metal, below, from dissolved iron with two charges, above.")
def first(c):
    page(c, W, 2.75)
    f = paper(c, (1.5, 1.2, 10.9, 6.2))
    e = IRON["fe"]
    field(c, f, [(0, -1), (14, -1), (14, e), (0, e)], METAL_FILL)
    c.segment(f(0, e), f(14, e), width=1.8, color="accent")
    form(c, f(7, -0.79), r"$\mathbf{Fe}$, metal")
    form(c, f(7, 0.2), r"$\mathbf{Fe^{2+}}$, dissolved")
    say(c, f(0.3, e + 0.02), "−0.586 V at each pH", pos="above right", gap=2, color="accent")
