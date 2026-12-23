"""A1, Chapter 2, fig:sep-air-back. A dry powder on an open pan gets heavier while one looks at it."""

import math

from _a1_02 import ANALYTE, GREY, STRUT, TITRANT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.3


def gain(t):
    return 32 * (1 - math.exp(-t / 6.58))


assert round(gain(10)) == 25 and round(gain(1)) == 5


@figure("a1-02-air-takes-back", size=(FULL, H), aspect="auto", kind="graph",
        alt="The gain of the mass of one gram of dry powder, in milligrams, against the time in minutes. On an open pan it rises fast at first, to 5 milligrams after one minute "
            "and 25 after ten. In a closed weighing glass it stays at zero.")
def back(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 12), (0, 30), box=(1.4, 1.05, 12.6, 5.1))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(0, 10, 20, 30), grid=True)
    c.text((1.6, 5.5), STRUT + "gain, mg", pos="right", color="mutedtext")
    c.text((7.0, 0.25), STRUT + "minutes on the balance", color="mutedtext")
    f.curve(gain, 0, 12, color=ANALYTE, width=2.0)
    c.segment(f(0, 0.25), f(12, 0.25), color=TITRANT, width=2.0)
    for t in (1, 10):
        p = f(t, gain(t))
        c.circle(p, 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
        c.text((p[0] + 0.1, p[1] - 0.05), STRUT + f"{round(gain(t))} mg after {t} min", pos="below right", color=ANALYTE)
    c.text(f(4.2, 21.5), STRUT + "open pan", pos="left", color=ANALYTE)
    c.text(f(8.0, 3.2), STRUT + "closed weighing glass", color=TITRANT)
    assert GREY
