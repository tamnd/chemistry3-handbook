"""P7, Chapter 9, fig:way-root-of-the-speed. The limiting current of a gold disc against the root of its speed, for three values of pH."""

import math

from _p7 import STRUT, page
from _p7_09 import SPEEDS, names, oxygen

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

SERIES = {ph_: oxygen("limits", pH=ph_) for ph_ in ("10.097", "10.458", "10.904")}


def slope(js):
    """The mean of the current over the root of the speed."""
    return sum(j / math.sqrt(n) for j, n in zip(js, SPEEDS, strict=True)) / 7


SLOPES = {k: slope(js) for k, js in SERIES.items()}
assert max(abs(j / math.sqrt(n) / SLOPES[k] - 1) for k, js in SERIES.items() for j, n in zip(js, SPEEDS, strict=True)) < 0.08
assert round(10 ** (10.904 - 10.097), 1) == 6.4 and round(SLOPES["10.904"] / SLOPES["10.097"], 1) == 6.5


@figure("p7-09-root-of-the-speed", size=(FULL, 3.2), kind="graph",
        alt="The limiting current density against the root of the speed, 0 to 50. Three rows of seven dots at the speeds 400 to 2500 turns in a minute, each near a straight line through zero. At 2500 turns "
            "the dots stand at 0.33 for pH 10.1, at 0.73 for pH 10.5 and at 2.18 milliamperes for each square centimetre for pH 10.9.")
def root(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 52), (0, 2.4), box=(1.5, 1.35, 10.6, 7.0))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 0.5, 1, 1.5, 2), over=0.12)
    names(c, f, "root of the turns in a minute", r"limiting current density, mA/cm$^2$", down=0.9, up=0.2)
    for k, js in SERIES.items():
        c.segment(f(0, 0), f(52, 52 * SLOPES[k]), color="accent", width=1.7)
        for j, n in zip(js, SPEEDS, strict=True):
            f.point(math.sqrt(n), j)
        c.text(f(52, 52 * SLOPES[k]), STRUT + f"pH {float(k):.1f}", pos="right", gap=6)
