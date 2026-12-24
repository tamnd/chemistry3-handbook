"""P7, Chapter 3, fig:com-limit-tested. The gap of the cell of Bates and Bower against the root of the molality."""

import math

from _p7 import STRUT, measured, page
from _p7_03 import REACH, gaps, names, thick
from _p7_numbers import heat

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DOTS = [(math.sqrt(m), g) for m, g in gaps()]
WARM = 1000 * heat()


def line(x, a=0.0):
    """The gap in mV by the law, for the root x of the molality: 2 kT/e times minus ln gamma."""
    return WARM * REACH / (thick(x * x) + a) if x else 0.0


assert round(line(math.sqrt(0.001)), 2) == 1.91 and round(line(math.sqrt(0.1)), 1) == 19.1 and round(line(math.sqrt(0.1), 0.5), 1) == 12.6


@figure("p7-03-limit-tested", size=(FULL, 2.85), kind="graph",
        alt="The gap in millivolts against the root of the molality, from 0 to 0.32. Eight dots rise from 1.8 to 11.7. A straight line from zero to "
            "19.1 passes close to the first dots and then lies above them. A dashed curve ends at 12.6 and lies near all the dots.")
def tested(c):
    page(c, FULL, 2.85)
    f = ph.Frame(c, (0, 0.32), (0, 20), box=(1.5, 1.35, 11.2, 6.1))
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3), yticks=(0, 5, 10, 15, 20), over=0.15)
    names(c, f, r"$\sqrt{m}$, with $m$ in mol/kg", "gap, mV", down=0.85, up=0.25)
    xs = [0.32 * k / 100 for k in range(101)]
    f.curve((xs, [line(x) for x in xs]), width=1.4)
    f.curve((xs, [line(x, 0.5) for x in xs]), color="ink", dash="dashed", width=1.0)
    measured(c, [f(x, g) for x, g in DOTS])
    c.text(f(0.2, 14.4), STRUT + "limiting law", color="accent", pos="left", gap=0)
    c.text(f(0.315, 13.9), STRUT + "with a size", pos="left", gap=0)
    c.text(f(0.225, 7.2), STRUT + "measured", pos="right", gap=0)
