"""T2, Chapter 1, fig:stw-opening-striped-glass. One glass of 8 cm in front of slanted stripes, four times in three days; the
heights are the clock for sugar."""

from _t2 import SUGAR, WATER, says, words
from _t2_01 import DAY, glass, math, page, reach, steep, striped

from chb.figlib import FULL, figure

SCALE = 0.62                                                       # cm on the page for 1 cm of water
DEPTH, SYRUP = 8.0, 1.3                                            # cm
TIMES = ((60, "at the start", ""), (3600, "after 1 hour", "2 mm"), (DAY, "after 1 day", "9 mm"), (3 * DAY, "after 3 days", "16 mm"))
assert [round(1000 * reach(t)) for t, _, _ in TIMES[1:]] == [2, 9, 16]


@figure("t2-01-opening-striped-glass", size=(FULL, 3.3), kind="drawing",
        alt="Four drawings of the same glass in front of a page with slanted stripes: at the start, after one hour, after one day and "
            "after three days. The zone in which the stripes are bent gets wider and its edge climbs by 2, 9 and 16 millimetres.")
def views(c):
    page(c, FULL, 3.3)
    y = 1.75
    for i, (t, name, climb) in enumerate(TIMES):
        x = 0.62 + 3.3 * i
        striped(c, x, y, 2.1, SCALE * DEPTH, lambda v, t=t: 0.6 * math.tanh(steep(v / SCALE / 100, t, SYRUP / 100) / 60), water=WATER)
        glass(c, x, y, 2.1, SCALE * DEPTH + 0.35)
        words(c, x + 1.05, 1.25, name)
        edge = y + SCALE * (SYRUP + 100 * reach(t) * (t > 60))
        c.segment((x - 0.32, y + SCALE * SYRUP), (x + 2.42, y + SCALE * SYRUP), color=SUGAR, width=0.7, dash="dashed")
        if climb:
            c.segment((x + 2.1, edge), (x + 2.55, edge), color=SUGAR, width=1.3)
            words(c, x + 1.05, 0.72, "up by " + climb, colour=SUGAR)
        else:
            words(c, x + 1.05, 0.72, "edge of the syrup", colour=SUGAR)
    says(c, 13.2, 0.25, "computed")
