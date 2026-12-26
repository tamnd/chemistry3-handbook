"""P7, Chapter 8, fig:wal-opening-squid-trace. Fifteen fibres at rest and at the top of a signal, and the shape of one signal through their
mean values (our curve, with a rise that is 630 V/s at its steepest place)."""

import math

from _p7 import CATION, GREY, STRUT, measured, page
from _p7_08 import names, table

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = [(-float(r["rest_mV"]), float(r["overshoot_mV"]), -float(r["rest_mV"]) - float(r["after_mV"])) for r in table("fifteen-fibres")]
REST, TOP, LOW = (sum(r[k] for r in ROWS) / len(ROWS) for k in range(3))
assert len(ROWS) == 15 and [round(v) for v in (REST, TOP, LOW)] == [-48, 40, -62]
RISE = math.pi / 2 * (TOP - REST) / 630                                       # ms, for a rise like half a cosine wave
assert round(RISE, 2) == 0.22


def one(t):
    """Our curve in mV at the time t in ms."""
    marks = ((1.0, REST), (1.0 + RISE, TOP), (1.9, LOW), (4.4, REST))
    if t <= marks[0][0]:
        return REST
    for (a, p), (b, q) in zip(marks, marks[1:], strict=False):
        if t <= b:
            return p + (q - p) * (1 - math.cos(math.pi * (t - a) / (b - a))) / 2
    return REST


@figure("p7-08-opening-squid-trace", size=(FULL, 3.1), kind="graph",
        alt="Two graphs with the same axis of voltage, from minus 80 to plus 60 millivolts. Left: fifteen pairs of dots. The lower dots, at rest, lie "
            "between minus 40 and minus 53, the upper dots, at the top of the signal, between plus 32 and plus 47. Right: one signal in time. The line "
            "is flat at minus 48, rises steeply to plus 40, falls below the start to minus 62, and comes back within about 3 milliseconds.")
def opening(c):
    page(c, FULL, 3.1)
    ticks = (-80, -40, 0, 40)
    f = ph.Frame(c, (0, 16), (-80, 60), box=(1.2, 1.3, 6.2, 6.7))
    f.axes("", "", "", "", xticks=(5, 10, 15), yticks=ticks, xat=-80, over=0.12)
    names(c, f, "number of the fibre", "inside minus outside, mV", down=0.85, up=0.22)
    for k, (rest, top, _) in enumerate(ROWS):
        c.segment(f(k + 1, rest), f(k + 1, top), color="light", width=1.0)
    measured(c, [f(k + 1, r[0]) for k, r in enumerate(ROWS)], GREY, 0.085)
    measured(c, [f(k + 1, r[1]) for k, r in enumerate(ROWS)], CATION, 0.085)
    c.text(f(8, 52), STRUT + "top of the signal", color=CATION)
    c.text(f(8, -64), STRUT + "at rest", color="mutedtext")
    g = ph.Frame(c, (0, 5), (-80, 60), box=(7.7, 1.3, 12.9, 6.7))
    g.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5), yticks=ticks, xat=-80, over=0.12)
    names(c, g, "time, ms", "", down=0.85)
    c.segment(g(0, 0), g(5, 0), color=GREY, width=0.8, dash="dashed")
    ts = [0.01 * k for k in range(501)]
    g.curve((ts, [one(t) for t in ts]), color="accent", width=2.0)
    c.text(g(1.55, 40), STRUT + "one signal", pos="right", gap=0)
    c.text(g(1.55, 24), STRUT + "(our curve)", pos="right", gap=0, color="mutedtext")
