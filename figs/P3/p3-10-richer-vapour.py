"""P3, Chapter 10, fig:mix-richer-vapour. The liquid line and the vapour line of an ideal pair, with steps between them."""

from _p3 import page
from _p3_10 import FIRST, SECOND, pl, tint

from chb.figlib import FULL, figure

W, H = 0.9 * FULL, 2.9
PA, PB = 127.2, 172.6                  # mmHg, dibromopropane and dibromoethane


def liquid(z):
    return PA + (PB - PA) * z


def richer(z):
    """The share of B in the vapour over a liquid with the share z."""
    return z * PB / liquid(z)


def vapour(y):
    return 1 / (y / PB + (1 - y) / PA)


@figure("p3-10-richer-vapour", size=(W, H), kind="graph",
        alt="Pressure against the mole fraction of dibromoethane, from 0 to 1. The liquid line is straight from 127 to 173 "
            "millimetres of mercury. The vapour line hangs a little below it. A staircase starts at a liquid with 0.20. Four steps "
            "across to the vapour line, each followed by a step up to the liquid line, lead to 0.46.")
def richer_vapour(c):
    page(c, W, H)
    f = pl.Frame(c, (0, 1), (120, 180), box=(1.3, 0.9, 10.6, 6.5))
    f.axes("", "p", "", "mmHg", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(120, 140, 160, 180))
    up, down = f.fn(liquid), f.fn(vapour)
    c.path(list(up) + list(down)[::-1], color=None, closed=True, fill=tint(SECOND, 0.88))
    c.path(up, color=SECOND, width=1.2)
    c.path(down, color=FIRST, width=1.2, dash="dashed")
    z = 0.2
    c.segment(f(z, 120), f(z, liquid(z)), color="ink", width=0.7, dash="dashed")
    for _ in range(4):
        y = richer(z)
        c.arrow(f(z, liquid(z)), f(y, liquid(z)), color="ink", width=0.9)
        c.arrow(f(y, liquid(z)), f(y, liquid(y)), color="ink", width=0.9)
        z = y
    c.segment(f(z, liquid(z)), f(z, 120), color="ink", width=0.7, dash="dashed")
    c.text(f(0.2, 120) + (0.08, 0.55), "start, 0.20", pos="right")
    c.text(f(z, 120) + (0.08, 0.55), f"after four steps, {z:.2f}", pos="right")
    c.text(f(0.62, liquid(0.62)) + (-0.15, 0.15), "liquid", pos="above left", color=SECOND)
    c.text(f(0.8, vapour(0.8)) + (0.15, -0.1), "vapour", pos="below right", color=FIRST)
    c.text((5.95, 0.12), "mole fraction of 1,2-dibromoethane")
