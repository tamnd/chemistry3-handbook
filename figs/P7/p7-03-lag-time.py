"""P7, Chapter 3, fig:com-lag-time. How long a cloud needs to form again, and how long an ion walks through it."""

import math

from _p7 import STRUT, page
from _p7_03 import names
from _p7_numbers import F, R, T, cloud

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MOLAR = 75e-4                                                             # S m^2/mol, the mean of the two ions of potassium chloride
D = R * T * MOLAR / F**2
WALK = MOLAR / F * 100                                                    # m/s in a field of 1 V/cm


def lag(m):
    return cloud(m) ** 2 / (2 * D)


assert round(1e9 * lag(0.01), 1) == 2.3 and 1e4 < cloud(0.1) / WALK / lag(0.1)


@figure("p7-03-lag-time", size=(FULL, 2.85), kind="graph",
        alt="Two straight falling lines on scales of powers of ten, against the concentration from 0.0001 to 0.1 mol/L. The time in which a cloud forms "
            "again falls from 230 to 0.23 nanoseconds. The time in which an ion walks one Debye length in 1 V/cm falls from 0.4 to 0.01 "
            "milliseconds, far above it.")
def times(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (-4, -1), (-10, -2), box=(1.9, 1.35, 9.3, 6.05))
    f.axes("", "", "", "", xticks=(-4, -3, -2, -1), xticklabels=("0.0001", "0.001", "0.01", "0.1"), yticks=(-9, -6, -3), yticklabels=(r"1\ \mathrm{ns}", r"1\ \mathrm{\upmu s}", r"1\ \mathrm{ms}"),
           over=0.15)
    names(c, f, "concentration, mol/L", "time", down=0.85, up=0.25)
    xs = [-4, -1]
    f.curve((xs, [math.log10(cloud(10**x) / WALK) for x in xs]), color="ink", dash="dashed", width=1.3)
    f.curve((xs, [math.log10(lag(10**x)) for x in xs]), width=1.5)
    c.circle(f(-2, math.log10(lag(0.01))), 0.08, color="accent", fill="accent")
    c.text(f(-2, math.log10(lag(0.01))), "2.3 ns", pos="above right", gap=2)
    c.text(f(-0.96, math.log10(cloud(0.1) / WALK)), STRUT + "walk through the cloud", pos="right", gap=0)
    c.text(f(-0.96, math.log10(lag(0.1))), STRUT + "form it again", pos="right", color="accent", gap=0)
