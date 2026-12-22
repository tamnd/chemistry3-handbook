"""F1, Chapter 5, fig:are-current-and-charge. A current that decays, and the charge that has passed."""

from _f1_05 import AREA, CURVE, GAP, TAU, charge, current

from chb.figlib import WIDE, figure, tint
from chb.figlib import physics as ph


@figure("f1-05-current-and-charge", size=(WIDE, 3.5), kind="graph",
        alt="Two graphs over 40 minutes, one above the other. Above, the current falls from 0.50 to 0.01 ampere. The area of the "
            "first ten minutes is green, 190 coulombs. Below, the charge rises from zero towards a dashed line at 300 coulombs. "
            "At ten minutes it is 190 coulombs, and the tangent there has the slope 0.18 coulombs in each second.")
def current_and_charge(c):
    ts = [20.0 * i for i in range(121)]
    f = ph.Frame(c, (0, 40), (0, 0.55), box=(0, 5.3, 11.5, 9.2))
    c.polygon([f(0, 0), *(f(t / 60, current(t)) for t in ts if t <= TAU), f(10, 0)], fill=tint(AREA, 0.6), color="none", width=0)
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), over=0.3)
    c.curve([f(t / 60, current(t)) for t in ts], color=CURVE, width=1.6)
    c.point(f(10, current(TAU)), color=GAP, r=2.6)
    c.text(f(10, current(TAU)), "0.18 A", pos="above right", color=GAP, gap=3)
    c.text(f(5, 0.11), "190 C", pos="center", color=AREA)
    c.text((11.5, 8.49), "current (A)", pos="left", color=CURVE, gap=0)
    g = ph.Frame(c, (0, 40), (0, 340), box=(0, 0, 11.5, 4.0))
    g.axes("", "", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 100, 200, 300), over=0.3)
    c.segment(g(0, 300), g(40, 300), color="muted", width=0.9, dash="dashed")
    c.curve([g(t / 60, charge(t)) for t in ts], color=AREA, width=1.6)
    w = 480.0                                          # s, half of the tangent
    c.segment(g(10 - w / 60, charge(TAU) - w * current(TAU)), g(10 + w / 60, charge(TAU) + w * current(TAU)), color=GAP, width=1.0)
    c.point(g(10, charge(TAU)), color=GAP, r=2.6)
    c.text(g(11, 160), "slope 0.18 C/s", pos="right", color=GAP, gap=3)
    c.text((11.5, 0.6), "charge that has passed (C)", pos="left", color=AREA, gap=0)
    c.text((11.5, -1.25), "time (min)", pos="left", gap=0)
