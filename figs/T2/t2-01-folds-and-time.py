"""T2, Chapter 1, fig:stw-folds-and-time. The time of the clock after 0 to 12 folds of a cup of 8 cm. On screen the interactive stw-folds-and-time."""

from _t2 import GREY, SUGAR, says, tint, words
from _t2_01 import BACK, DAY, MARK, clock, graph, math, page

from chb.figlib import FULL, figure

TIME = [clock(0.08 / 2**n) for n in range(13)]
LINES = ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (DAY, "1 day"))
assert round(TIME[0] / DAY) == 71 and round(TIME[5] / 60) == 100 and round(TIME[10], 1) == 5.9 and round(TIME[12], 1) == 0.4


@figure("t2-01-folds-and-time", size=(FULL, 3.0), kind="graph",
        alt="Points that fall on a straight line over the number of folds, on an axis of time in powers of ten. Without a fold it is "
            "71 days, after 5 folds 100 minutes, after 10 folds 6 seconds, after 12 folds less than half a second.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.9, 1.5, 9.2, 6.4), (-0.4, 12.6), (-1, 7.2), [0, 2, 4, 6, 8, 10, 12], [], "number of folds", "time of the clock")
    for t, name in LINES:
        c.segment(g(-0.4, math.log10(t)), g(12.6, math.log10(t)), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, 1.8, g(0, math.log10(t))[1], name, pos="left")
    c.path([g(n, math.log10(t)) for n, t in enumerate(TIME)], color=tint(SUGAR, 0.5), width=1.0)
    for n, t in enumerate(TIME):
        c.circle(g(n, math.log10(t)), 0.095, fill=SUGAR, color=SUGAR, width=0.5, layer=MARK)
    words(c, 9.7, 6.05, "folds, layer, time", pos="right")
    for i, (n, layer_, time) in enumerate(((0, "8 cm", "71 days"), (3, "1 cm", "27 h"), (5, "2.5 mm", "100 min"), (10, "0.08 mm", "6 s"), (12,
            "0.02 mm", "0.4 s"))):
        words(c, 9.7, 5.45 - 0.55 * i, f"{n}: {layer_}, {time}", pos="right", colour=SUGAR)
    says(c, 13.2, 0.3, "computed")
