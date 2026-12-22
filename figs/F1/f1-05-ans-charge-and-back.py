"""F1, Chapter 5, fig:are-ans-charge-and-back. A charge and its current, one below the other."""

import math

from _f1_05 import AREA, CURVE, trapezoids

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


def charge_of(t):
    return 40 * (1 - math.exp(-t / 50))


def current_of(t):
    return 0.8 * math.exp(-t / 50)


@figure("f1-05-ans-charge-and-back", size=(WIDE, 3.4), kind="graph",
        alt="Two graphs, one below the other, against the time from 0 to 200 seconds. Above, the charge climbs from zero, steeply at first, and comes near "
            "to 40 coulombs. At 100 seconds it is 34.6. Below, the current falls from 0.80 ampere towards zero. Its area up to 100 "
            "seconds is shaded and is 34.6 coulombs.")
def ans_charge_and_back(c):
    assert round(charge_of(100), 1) == 34.6 and abs(trapezoids(current_of, 2000, 0, 100) - charge_of(100)) < 1e-4
    ts = [2 * i for i in range(101)]
    f = ph.Frame(c, (0, 205), (0, 46), box=(0, 4.6, 11.6, 8.0))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200), xticklabels=("",) * 5, yticks=(0, 20, 40), over=0.3)
    c.curve([f(t, charge_of(t)) for t in ts], color=AREA, width=1.8)
    c.point(f(100, charge_of(100)), color=AREA, r=2.8)
    c.text(f(103, 26), "34.6 C", pos="right", color=AREA, gap=0)
    c.text((0.1, 8.6), "charge (C)", pos="right", gap=0)
    g = ph.Frame(c, (0, 205), (0, 0.92), box=(0, 0, 11.6, 3.0))
    c.polygon([g(0, 0), *(g(t, current_of(t)) for t in ts if t <= 100), g(100, 0)], fill=tint(AREA, 0.65), color="none", width=0)
    g.axes("", "", "", "", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.4, 0.8), over=0.3)
    c.curve([g(t, current_of(t)) for t in ts], color=CURVE, width=1.8)
    c.text(g(36, 0.2), "34.6 C", pos="center", color=AREA)
    c.text((0.1, 3.6), "current (A)", pos="right", gap=0)
    c.text((11.6, -1.25), "time (s)", pos="left", gap=0)
