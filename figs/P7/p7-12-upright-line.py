"""P7, Chapter 12, fig:pou-upright-line. A border without electrons."""

from _p7 import page
from _p7_12 import HEM_FILL, IRON, field, form, paper, say

from chb.figlib import figure

W = 4.5
assert round(IRON["up"], 2) == 1.37


@figure("p7-12-upright-line", size=(W, 2.75), kind="graph",
        alt="The upper part of the map, potential from 0.6 to 1.4 volts. An upright line at pH 1.37 parts dissolved iron with three charges, on the left, from solid iron oxide Fe2O3, on the right.")
def upright(c):
    page(c, W, 2.75)
    f = paper(c, (1.5, 1.2, 10.9, 6.2), y=(0.6, 1.4), yt=(0.6, 0.8, 1.0, 1.2, 1.4))
    x = IRON["up"]
    field(c, f, [(x, 0.6), (14, 0.6), (14, 1.4), (x, 1.4)], HEM_FILL)
    c.segment(f(x, 0.6), f(x, 1.4), width=1.8, color="accent")
    form(c, f(x / 2, 1.05), r"$\mathbf{Fe^{3+}}$")
    form(c, f(8, 1.05), r"$\mathbf{Fe_2O_3}$, a solid")
    say(c, f(x + 0.15, 0.72), "pH 1.37 at each potential", pos="right", gap=2, color="accent")
