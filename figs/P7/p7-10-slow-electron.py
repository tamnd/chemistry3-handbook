"""P7, Chapter 10, fig:duk-slow-electron. One couple with three different rates of the crossing."""

from _p7 import STRUT, page
from _p7_10 import draw, duck, names, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-10-slow-electron", size=(FULL, 3.4), kind="graph",
        alt="Three ducks, the current density in microamperes for each square centimetre against the potential from minus 300 to 300 millivolts. Dashed, fast: peaks 57 millivolts apart. Solid, a race number of 1: 100 millivolts "
            "apart and a little lower. Dotted, a race number of 0.1: 271 millivolts apart, lower and broader.")
def slow(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (-300, 300), (-190, 250), box=(1.5, 1.25, 12.6, 7.5))
    f.axes("", "", "", "", xticks=(-300, -200, -100, 0, 100, 200, 300), yticks=(-100, 0, 100, 200), over=0.12)
    names(c, f, "potential past the middle, mV", r"current density, µA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    for lam, colour, dash, width, heads in ((None, "ink", "dashed", 1.5, (0, 0)), (1, "accent", "solid", 2.2, (0.36, 0.42)), (0.1, "#B45309", "dotted", 2.4, (0, 0))):
        curve, n = duck(0.1, -300, 300, slow=lam)
        curve = [(x, 1000 * y) for x, y in curve]
        draw(c, f, curve, n, colour=colour, width=width, dash=dash, heads=heads)
        for p in (max(curve, key=lambda p: p[1]), min(curve, key=lambda p: p[1])):
            spot(c, f, *p, r=0.07, colour=colour)
    c.text(f(18, 212), STRUT + "fast", pos=135, gap=4)
    c.text(f(75, 200), r"$\Lambda = 1$", pos=45, gap=4, color="accent")
    c.text(f(165, 180), r"$\Lambda = 0.1$", pos=45, gap=4, color="#B45309")
