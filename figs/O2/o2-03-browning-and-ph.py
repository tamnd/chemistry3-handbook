"""O2, Chapter 3, fig:imi-lab-brown. Left the bars of Figure 8 of Liu and others, 2018, as points. Right the model of the first step for histidine
and the free part of its amino group. The points are read from data/O2/browning-ph/extract/browning.csv."""

import csv
import pathlib

from _o2_03 import CENTRE, FULL, IN, axes, figure, free, lines, math, np, page, rate, top, words

H = 2.75
BROWN, HISTIDINE = "#7C4A1E", 9.12
DATA = pathlib.Path(__file__).parents[2] / "data/O2/browning-ph/extract/browning.csv"


@figure("o2-03-browning-and-ph", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs against the pH from 3 to 10. Left: eight measured points of the absorbance with their error bars. They rise from 0.15 to "
            "0.71, and no point is lower than the one before it. Right, on a scale of powers of ten: the free part of the amine is a straight line that "
            "climbs by one power of ten for each step of the pH and bends near 9; the rate of the model is flat from 4 to 8 and falls after that.")
def browning(c):
    page(c, FULL, H)
    with open(DATA, newline="", encoding="utf-8") as f:
        rows = [tuple(float(v) for v in r.values()) for r in csv.DictReader(f)]
    ticks = range(3, 11)
    at = axes(c, (1.25, 1.2, 6.15, 6.0), (2.6, 10.4), (0, 0.85), ticks, [(v, f"${v}$") for v in (0, 0.2, 0.4, 0.6, 0.8)], "pH at the start", "absorbance at 420 nm")
    for x, y, e in rows:
        c.segment(at(x, y - e), at(x, y + e), color=BROWN, width=0.8)
        c.circle(at(x, y), 0.075, color=BROWN, fill=BROWN)
    words(c, *at(4.9, 0.72), "measured", BROWN)
    say = [(-k, "$1$" if not k else f"$10^{{-{k}}}$") for k in range(0, 8)]
    at = axes(c, (8.05, 1.2, 12.95, 6.0), (2.6, 10.4), (-7.2, 0.6), ticks, say, "pH", "part of the largest value")
    x = np.linspace(3, 10, 141)
    t = rate(top(HISTIDINE), HISTIDINE)
    c.path([at(p, math.log10(free(p, HISTIDINE) / free(10, HISTIDINE))) for p in x], color=IN, width=1.6)
    c.path([at(p, math.log10(rate(p, HISTIDINE) / t)) for p in x], color=CENTRE, width=1.6)
    words(c, *at(5.4, -0.75), "first step, model", CENTRE)
    q = at(7.4, -4.6)
    lines(c, q[0], q[1], ("free part of", "the amine"), IN, "right")
