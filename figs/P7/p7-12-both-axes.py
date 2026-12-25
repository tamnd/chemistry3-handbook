"""P7, Chapter 12, fig:pou-both-axes. Down, and later to the right."""

from _p7 import page
from _p7_12 import form, middle, paper, say

from chb.figlib import MARK, figure

W = 4.77
FREE, HELD, PH, LATER = -0.453, -0.536, 7.0, 10.5
assert round(FREE - HELD, 3) == 0.083


@figure("p7-12-both-axes", size=(W, 3.0), kind="graph",
        alt="A part of the map of iron. A pipe begins at pH 7 and -0.453 volts in the field of dissolved iron. A full arrow goes down to -0.536 volts. A dashed arrow goes from there to the "
            "right, into the field of magnetite.")
def both(c):
    page(c, W, 3.0)
    f = paper(c, (1.6, 1.2, 11.5, 6.8), y=(-0.8, 0.0), yt=(-0.8, -0.6, -0.4, -0.2, 0), x=(4, 12), xt=(4, 6, 8, 10, 12))
    middle(c, f, width=1.2)
    for e in (FREE, HELD):
        c.circle(f(PH, e), 0.1, color="accent", fill="accent", layer=MARK)
    c.arrow(f(PH, FREE - 0.02), f(PH, HELD + 0.018), color="accent", width=1.6)
    c.arrow(f(PH + 0.15, HELD), f(LATER, HELD), color="accent", width=1.6, dash="dashed")
    say(c, f(PH - 0.1, FREE), "before", pos="left", gap=3)
    say(c, f(PH - 0.1, HELD + 0.005), "with zinc, in minutes", pos="left", gap=3)
    say(c, f(LATER + 0.05, HELD), "later", pos="right", gap=2)
    form(c, f(5.2, -0.25), r"$\mathbf{Fe^{2+}}$")
    form(c, f(9.2, -0.45), r"$\mathbf{Fe_3O_4}$")
    form(c, f(10.4, -0.2), r"$\mathbf{Fe_2O_3}$")
    form(c, f(6, -0.7), r"$\mathbf{Fe}$, safe")
