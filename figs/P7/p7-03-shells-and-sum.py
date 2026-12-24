"""P7, Chapter 3, fig:com-shells-and-sum. The charge of each shell, and the sum of the shells."""

import math

from _p7 import ANION, STRUT, page, tint
from _p7_03 import inside, names

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


@figure("p7-03-shells-and-sum", size=(FULL, 2.6), kind="graph",
        alt="Two graphs against the distance in Debye lengths, from 0 to 6. Left: the charge of each shell rises from zero to a top at 1 and falls "
            "slowly. The part up to 1 is shaded, 26 percent. Right: the sum of the shells goes from 0 down to -1, with dots at -0.26, -0.59, "
            "-0.80 and -0.96 for 1, 2, 3 and 5 Debye lengths.")
def shells(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (0, 6), (0, 0.4), box=(1.2, 1.35, 6.0, 5.4))
    f.axes("", "", "", "", xticks=range(7), yticks=(0, 0.1, 0.2, 0.3, 0.4), over=0.15)
    names(c, f, r"$r/\lambda_\mathrm{D}$", "charge of a shell", down=0.85, up=0.25)
    top = f.fn(lambda x: x * math.exp(-x), 0, 1)
    c.path([*top, f(1, 0)], closed=True, color=None, fill=tint(ANION, 0.72), layer=BACK)
    f.curve(lambda x: x * math.exp(-x), 0, 6)
    c.segment(f(1, 0), f(1, math.exp(-1)), width=0.8, dash="dashed")
    c.text(f(1.35, 0.365), STRUT + "the top, at one Debye length", pos="right", gap=0)
    c.text(f(0.56, 0.07), "26 %".replace(" %", r"\,\%"))
    g = ph.Frame(c, (0, 6), (-1, 0), box=(8.0, 1.35, 12.8, 5.4))
    g.axes("", "", "", "", xticks=range(7), yticks=(-1, -0.75, -0.5, -0.25, 0), over=0.15)
    names(c, g, r"$r/\lambda_\mathrm{D}$", "charge up to the distance", down=0.85, up=0.25)
    g.curve(lambda x: -inside(x), 0, 6)
    for x in (1, 2, 3, 5):
        c.circle(g(x, -inside(x)), 0.075, color="accent", fill="accent")
        c.text(g(x, -inside(x)), f"$-{inside(x):.2f}$", pos="above right", gap=2)
