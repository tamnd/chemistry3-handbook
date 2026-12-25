"""P7, Chapter 7, fig:btv-data-two-ends. The slopes of the fuel cell against the mean current."""

import math

from _p7 import STRUT, measured, page
from _p7_07 import line, loads, names, steps

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = [(round(j, 3), round(u)) for j, u in loads()]                       # as the table of the lab prints them
POINTS = steps(ROWS)
K, B = line([p for p in POINTS if p[0] < 1])
assert len(POINTS) == 14 and [round(s) for _, s in POINTS][:3] == [77, 99, 128] and round(POINTS[-1][1]) == 443


@figure("p7-07-data-two-ends", size=(FULL, 3.0), kind="graph",
        alt="The slope of each step in millivolts for a factor of ten, from 0 to 450, against the mean current density from 0 to 1.8 amperes for each square "
            "centimetre. Fourteen filled dots rise from 77 to 443. A straight line starts at 80 and follows the dots up to 1 ampere. Beyond that "
            "the dots lie above the line, more and more.")
def ends(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 1.8), (0, 470), box=(1.5, 1.3, 11.6, 6.4))
    f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5), yticks=(0, 100, 200, 300, 400), over=0.15)
    names(c, f, "mean current density of the step, A/cm²", "slope of the step, mV for a factor of ten", down=0.85, up=0.2)
    c.segment(f(0, B), f(0.95, B + 0.95 * K), color="accent", width=1.5)
    c.segment(f(0.95, B + 0.95 * K), f(1.75, B + 1.75 * K), color="accent", width=1.2, dash="dashed")
    measured(c, [f(j, s) for j, s in POINTS])
    c.text(f(0.03, 50), STRUT + f"{B:.0f} mV", pos="right", color="accent", gap=0)
    c.text(f(1.1, 165), STRUT + f"resistance {K / math.log(10) / 1000:.3f} ohm cm²", pos="right", color="accent", gap=0)
    c.text(f(1.4, 400), STRUT + "something else", pos="left", gap=0)
    c.text(f(1.4, 365), STRUT + "grows here", pos="left", gap=0)
    assert round(B) == 80 and round(K / math.log(10) / 1000, 3) == 0.058
