"""P7, Chapter 2, fig:sit-stronger-bridge. The rest at the border against the strength of the bridge."""

from _p7 import STRUT, page
from _p7_02 import NEWER, henderson
from _p7_numbers import MOLAR

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W = 0.9 * FULL


def rest(c, table):
    return henderson({"H+": 0.1, "Cl-": 0.1}, {"K+": c, "Cl-": c}, table)


assert [round(rest(c, NEWER), 1) for c in (0.1001, 0.3, 1, 2)] == [26.8, 16.6, 9.1, 6.4]


@figure("p7-02-stronger-bridge", size=(W, 2.5), kind="graph",
        alt="The voltage between acid of 0.1 moles in a litre and potassium chloride, against the strength of the chloride. Both curves "
            "start near 27 millivolts at 0.1, fall steeply to about 9 at 1 mole in a litre, and end at 4.7 and 3.8 millivolts at "
            "4.16.")
def bridge(c):
    page(c, W, 2.5)
    f = ph.Frame(c, (0, 4.4), (0, 30), box=(1.2, 1.15, 10.2, 5.5))
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 5, 10, 15, 20, 25, 30), over=0.15)
    xs = [0.1 * (41.6) ** (k / 200) for k in range(201)]
    f.curve((xs, [rest(x + 1e-9, NEWER) for x in xs]))
    f.curve((xs, [rest(x + 1e-9, MOLAR) for x in xs]), color="ink", dash="dashed")
    c.text(f(4.16, rest(4.16, NEWER)) + (0.08, 0.1), "4.7", pos="right", color="accent", gap=1)
    c.text(f(4.16, rest(4.16, MOLAR)) + (0.08, -0.15), "3.8", pos="right", gap=1)
    c.segment(f(1.7, 21), f(2.2, 21), color="accent", width=1.2)
    c.text(f(2.25, 21), STRUT + "newer values", pos="right", gap=1)
    c.segment(f(1.7, 17.5), f(2.2, 17.5), width=1.2, dash="dashed")
    c.text(f(2.25, 17.5), STRUT + "the bricks of 1920", pos="right", gap=1)
    c.text((1.1, 5.8), STRUT + "voltage of the border, mV", pos="above right", gap=0)
    c.text((5.7, 0.45), STRUT + "potassium chloride, mol/L")
