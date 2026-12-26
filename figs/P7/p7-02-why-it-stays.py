"""P7, Chapter 2, fig:sit-why-it-stays. What one microampere does to two electrodes in an hour."""

import math

from _p7 import STRUT, page
from _p7_numbers import F, heat

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FINER = 50_000


def zinc(minutes):
    """The change in mV: 50 mL with 1e-6 mol/L of zinc ions, one microampere that makes more of them."""
    return 1000 * heat() / 2 * math.log(1 + 1e-6 * 60 * minutes / (2 * F) / 5e-8)


def silver(minutes):
    """The change in mV: 5 mL with 3 mol/L of chloride, one microampere that sets more of it free."""
    return -1000 * heat() * math.log(1 + 1e-6 * 60 * minutes / F / 15e-3)


assert round(zinc(60), 1) == 4.1 and round(-1e6 * silver(60)) == 64 and 5.9e4 < -zinc(60) / silver(60) < 6.6e4


@figure("p7-02-why-it-stays", size=(FULL, 2.7), kind="graph",
        alt="Left: the change of the potential in millivolts over 60 minutes. The curve of zinc in thin solution rises to 4.1 and the "
            "line of silver chloride stays at zero. Right: silver chloride in nanovolts. The line falls from zero to -64 in 60 "
            "minutes.")
def stays(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 60), (0, 5), box=(1.0, 1.25, 7.2, 5.75))
    f.axes("", "", "", "", xticks=range(0, 61, 10), yticks=range(6), over=0.15)
    f.curve(zinc, 0, 60)
    f.curve(silver, 0, 60, color="ink", dash="dashed", width=1.6)
    c.text(f(33, 3.0), STRUT + "zinc, thin solution", pos="left", color="accent", gap=0)
    c.text(f(30, 0.08), STRUT + "silver chloride", pos="above", gap=2)
    c.text((0.9, 6.1), STRUT + "change, mV", pos="above right", gap=0)
    c.text((4.1, 0.45), STRUT + "minutes")
    box = (9.4, 1.25, 13.0, 1.25 + 4.5 / 5 * 80e-6 * FINER)
    g = ph.Frame(c, (0, 60), (-80, 0), box=box)
    g.axes("", "", "", "", xticks=(0, 20, 40, 60), yticks=(-80, -60, -40, -20, 0), over=0.15)
    g.curve(lambda t: 1e6 * silver(t), 0, 60, color="ink", dash="dashed", width=1.6)
    c.text((9.3, box[3] + 0.3), STRUT + "silver chloride, nV", pos="above right", gap=0)
    c.text((11.2, 0.45), STRUT + "minutes")
