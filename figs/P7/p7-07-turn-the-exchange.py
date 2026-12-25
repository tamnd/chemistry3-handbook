"""P7, Chapter 7, fig:btv-turn-the-exchange. What the exchange current does to the curve, and what the transfer coefficient does."""

from _p7 import OXIDIZED, REDUCED, STRUT, page
from _p7_07 import butler_volmer, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LEFT = ((1.0, "accent", "solid", 82, "1"), (0.1, OXIDIZED, "dash dot", 199, "0.1"), (0.001, REDUCED, "dashed", 200, "0.001"))
RIGHT = ((0.3, REDUCED, "dashed"), (0.5, "accent", "solid"), (0.7, OXIDIZED, "dash dot"))
assert round(0.001 * butler_volmer(0.2), 2) == 0.05


def inside(fun, low, high, top):
    """The points of the curve that stay between minus top and top."""
    xs = [low + (high - low) * k / 400 for k in range(401)]
    xs = [x for x in xs if abs(fun(x)) <= top]
    return xs, [fun(x) for x in xs]


@figure("p7-07-turn-the-exchange", size=(FULL, 2.9), kind="graph",
        alt="Two panels, current density against the overpotential. Left, from minus 200 to 200 millivolts, exchange currents of 1, 0.1 and 0.001: the "
            "first curve leaves the axis at once, the second later, and the third stays flat over the whole range. Right, from minus 80 to 80 "
            "millivolts, transfer coefficients of 0.3, 0.5 and 0.7: the three curves touch at zero with one slope. With 0.3 the "
            "curve is steeper at the right, with 0.7 at the left.")
def turn(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (-200, 200), (-5, 5), box=(1.05, 1.25, 6.2, 6.2))
    f.axes("", "", "", "", xticks=(-200, -100, 0, 100, 200), yticks=(-4, -2, 0, 2, 4), over=0.12)
    names(c, f, r"$\eta$, mV", r"$j$, mA/cm²", down=0.85, up=0.2)
    c.segment(f(-200, 0), f(200, 0), width=0.6)
    for j0, ink, dash, _, _ in LEFT:
        f.curve(inside(lambda v, j0=j0: j0 * butler_volmer(v / 1000), -200, 200, 5), color=ink, dash=dash, width=1.5)
    c.text(f(72, 4.3), STRUT + r"$j_0 = 1$", pos="left", color="accent", gap=0)
    c.text(f(150, 2.4), STRUT + r"0.1", pos="left", color=OXIDIZED, gap=3)
    c.text(f(198, 0.05), STRUT + r"0.001", pos="above left", color=REDUCED, gap=2)
    g = ph.Frame(c, (-80, 80), (-5, 5), box=(7.8, 1.25, 12.95, 6.2))
    g.axes("", "", "", "", xticks=(-80, -40, 0, 40, 80), yticks=(-4, -2, 0, 2, 4), over=0.12)
    names(c, g, r"$\eta$, mV", r"$j/j_0$", down=0.85, up=0.2)
    c.segment(g(-80, 0), g(80, 0), width=0.6)
    for a, ink, dash in RIGHT:
        g.curve(inside(lambda v, a=a: butler_volmer(v / 1000, a), -80, 80, 5), color=ink, dash=dash, width=1.5)
    c.text(g(48, 4.3), STRUT + r"$\alpha = 0.3$", pos="left", color=REDUCED, gap=0)
    c.text(g(64, 1.3), STRUT + "0.7", pos="right", color=OXIDIZED, gap=0)
    c.text(g(-48, -4.3), STRUT + r"$\alpha = 0.7$", pos="right", color=OXIDIZED, gap=0)
    c.text(g(-64, -1.3), STRUT + "0.3", pos="left", color=REDUCED, gap=0)
