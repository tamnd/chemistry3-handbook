"""P7, Chapter 3, fig:com-three-views-cloud. Salt water: what you see, the mean of many moments, the charge up to a distance."""

from _p7 import STRUT, ion, liquid, page, vessel
from _p7_03 import haze, inside, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


@figure("p7-03-three-views-cloud", size=(FULL, 2.45), kind="three-views",
        alt="Left: a glass with a clear liquid. Middle: a plus ion with a haze of minus charge, dark near the ion and fading outwards, and a "
            "dashed ring at one Debye length. Right: a curve of the charge of the haze up to the distance r. It starts at 0, is at -0.26 at "
            "one Debye length, at -0.59 at two, and goes to -1.")
def three(c):
    page(c, FULL, 2.45)
    y0 = 1.35
    liquid(c, 0.5, y0, 3.0, 4.4)
    vessel(c, 0.5, y0, 3.0, 5.2)
    c.text((1.75, 0.45), STRUT + "you see")
    haze(c, 5.95, 3.35, 0.78, out=2.7)
    c.circle((5.95, 3.35), 0.78, width=0.9, dash="dashed")
    ion(c, 5.95, 3.35, 1, 0.2)
    c.arrow((7.75, 5.35), (6.52, 3.96), width=0.7)
    c.label((7.7, 5.5), r"r = \lambda_\mathrm{D}", pos="center")
    c.text((5.95, 0.45), STRUT + "the mean of many moments")
    f = ph.Frame(c, (0, 5.2), (-1.0, 0), box=(9.6, 1.45, 12.8, 4.95))
    f.axes("", "", "", "", xticks=(1, 2, 3, 4, 5), yticks=(-1, -0.5, 0), yticklabels=["-1", "-0.5", "0"], over=0.15)
    names(c, f, "", "charge of the haze", up=0.2)
    f.curve(lambda u: -inside(u), 0, 5.2)
    c.circle(f(1, -inside(1)), 0.08, color="accent", fill="accent")
    c.text(f(1.1, -0.24), "$-0.26$", pos="right", gap=1)
    c.label((11.2, 0.45), r"r/\lambda_\mathrm{D}", pos="center")
