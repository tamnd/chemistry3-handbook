"""M3, Chapter 9, fig:lum-pore. What goes straight through 1 mm of aluminium oxide with one thousandth of pores, against the size of the pores."""

import math

from _m3_09 import BLUE, GREEN, RED, curve, page, plot, pore, says, words

from chb.figlib import FULL, figure

H = 3.0
COLOURS = "real"


@figure("m3-09-pore-size-and-colour", size=(FULL, H), aspect="auto", kind="graph",
        alt="The light that goes straight through a plate, in percent, against the width of the pores from 5 nanometres to 10 micrometres, for blue, green and red light. All curves start near 100 percent, fall "
            "to zero between 100 nanometres and 1 micrometre, and rise again to about 70 percent at 10 micrometres. In the fall blue comes first and red last.")
def pores(c):
    page(c, FULL, H)
    box = (1.4, 1.25, 12.2, 6.4)
    lo, hi = math.log10(5), 4

    def show(u):
        return f"{round(10**u)} nm" if u < 3 else f"{round(10 ** (u - 3))} µm"

    at = plot(c, box, (lo, hi), (0, 100), (1, 2, 3, 4), (0, 20, 40, 60, 80, 100), "width of the pores", "light that goes straight through, in percent", grid=True, tick=show)
    for w, ink in ((0.45, BLUE), (0.55, GREEN), (0.65, RED)):
        curve(c, at, lambda u, w=w: 100 * pore(w, 10**u), lo, hi, colour=ink, width=1.8, n=260)
    y = 5.75
    for w, name, ink in ((450, "blue", BLUE), (550, "green", GREEN), (650, "red", RED)):
        c.segment((5.85, y), (6.45, y), color=ink, width=2.0)
        words(c, 6.6, y, f"{name}, {w} nm", pos="right", gap=0)
        y -= 0.45
    says(c, 13.3, 0.25, "computed for round pores", pos="left")
