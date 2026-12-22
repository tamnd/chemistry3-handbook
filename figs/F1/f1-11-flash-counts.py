"""F1, Chapter 11, fig:cha-flash-counts. The 2608 intervals of Rutherford and Geiger, and the law with one number put in."""

from _f1_11 import HEAVY, LIGHT
from _f1_11b import FLASHES, INTERVALS, bars, poisson

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-flash-counts", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for the number of intervals with 0 to 14 flashes. They rise from 57 at no flash to 532 at four flashes and fall to 1 at 14. "
            "Dots for the law lie near the tops of all bars. The largest gap is at eight flashes, 45 against 68.")
def flash_counts(c):
    law = [2608 * x for x in poisson(FLASHES, 14)]
    pl.plot_frame(c, -0.7, 14.7, 0, 600, x=r"\text{flashes in 7.5 s}", y=r"\text{intervals}", xticks=range(0, 15, 2), yticks=(0, 200, 400, 600),
                  grid=False)
    bars(c, INTERVALS, tint(LIGHT, 0.25))
    c.points(list(enumerate(law)), color=HEAVY, r=2.8)
    assert round(law[8]) == 68 and INTERVALS[8] == 45 and all(abs(a - b) < 2.9 * b ** 0.5 for a, b in zip(INTERVALS[:11], law[:11], strict=True))
    c.points([(9.6, 520)], color=HEAVY, r=2.8)
    c.text((9.6, 520), "expected for the mean 3.87", pos="right", gap=6)
    c.polygon([(9.3, 415), (9.9, 415), (9.9, 460), (9.3, 460)], fill=tint(LIGHT, 0.25), color="none", width=0)
    c.text((9.6, 437), "counted", pos="right", gap=10)
