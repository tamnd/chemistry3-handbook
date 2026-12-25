"""P7, Chapter 10, fig:duk-cobalt-distances. The distance of the two cobalt peaks at six scan speeds."""

from _p7 import STRUT, page
from _p7_10 import COBALT, cobalt_peaks, measured, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DOTS = [(float(v), 1000 * (p[2] - p[0])) for v, p in cobalt_peaks().items()]
assert [round(y) for _, y in DOTS] == [71, 74, 78, 84, 86, 96] and len(COBALT) == 6


@figure("p7-10-cobalt-distances", size=(FULL, 2.9), kind="graph",
        alt="The distance of the peaks in millivolts against the scan speed. Six dots climb from 71 at 0.2 volt in a second to 96 at 2 volts in a second. A dashed level line stands at 57.6.")
def distances(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 2.2), (0, 110), box=(1.5, 1.25, 12.6, 6.2))
    f.axes("", "", "", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 20, 40, 60, 80, 100), over=0.12)
    names(c, f, "scan speed, V/s", "distance of the peaks, mV", down=0.85, up=0.2)
    c.segment(f(0, 57.6), f(2.2, 57.6), color="ink", width=1.6, dash="dashed")
    measured(c, [f(*p) for p in DOTS], r=0.1)
    for (x, y), pos in zip(DOTS, ("above",) * 6, strict=True):
        c.text(f(x, y), f"{y:.0f}", pos=pos, gap=5)
    c.text(f(2.15, 50), STRUT + "a fast couple, 57.6 mV", pos="left", gap=0)
