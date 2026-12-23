"""P3, Chapter 12, fig:ext-problem-which-valley. Four roads A to B with different ends."""

import math

from _p3_12 import GIBBS, RT, page, ph, tint, valley, words

from chb.figlib import FULL, figure

COLOURS = "real"
CURVES = (("a", -4, 0.0), ("b", -1.5, 0.3), ("c", 1.5, 0.3), ("d", 4, 0.0))
assert [round(math.exp(-g / RT), 2) for _, g, _ in CURVES] == [5.02, 1.83, 0.55, 0.2]


@figure("p3-12-problem-which-valley", size=(FULL, 3.0), kind="graph",
        alt="Four curves of the Gibbs energy against the share x of B. All start at 0 for pure A and dip. Curve a ends at minus 4 kJ, b at minus 1.5, c at plus "
            "1.5 and d at plus 4.")
def which(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 1), (-5, 5), box=(1.5, 0.95, 10.3, 6.6))
    f.axes("x", "G_\\mathrm{sys}", "", "kJ", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(-4, -2, 0, 2, 4), over=0.25)
    c.segment(f(0, 0), f(1, 0), width=0.7)
    for name, g, k in CURVES:
        f.curve(lambda x, g=g: valley(x, g), 0, 1, color=tint(GIBBS, k) if k else GIBBS, width=1.8, n=300)
        words(c, f(1, g), name, pos="right", color=GIBBS, gap=5)
