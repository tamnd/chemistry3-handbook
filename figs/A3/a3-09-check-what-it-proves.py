"""A3, Chapter 9, fig:clm-check-proves. A drink, and the times of two known substances."""

from _a3_09 import FIRST, GREY, THIRD, hills, model, page, plot, spot, words
from chb.figlib import FULL, figure

H = 2.6


@figure("a3-09-check-what-it-proves", size=(FULL, H), kind="graph",
        alt="One trace from 0 to 9 minutes. Peaks stand at 2.2, 3.6 and 5.0 minutes. A dashed line marks the time of the known substance X at 5.0 "
            "minutes, where a peak stands. A second dashed line marks the time of the known substance Y at 7.0 minutes, where the trace is flat.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (0.8, 1.35, 12.9, 5.1), (0, 9), (0, 1.2), range(0, 10), x="minutes")
    hills(c, f, (0, 9), [(1.2, 0.05, 0.2, 0, GREY), (2.2, 0.07, 0.75, 0, GREY), (3.6, 0.09, 0.35, 0, GREY), (5.0, 0.11, 0.9, 0, FIRST)])
    for x, name, ink in ((5.0, "X", FIRST), (7.0, "Y", THIRD)):
        c.segment(spot(f, x, 0), (spot(f, x, 0)[0], 5.35), color=ink, width=1.1, dash="dashed")
        words(c, spot(f, x, 0)[0], 5.75, f"known {name}", ink)
    model(c, 13.0, 6.25)
