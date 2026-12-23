"""P3, Chapter 13, fig:sqz-ideal-real-measured. Two computed curves up to 1000 atmospheres and the four measured points."""

from _p3_13 import ATM, GOLD, HOT, PLUM, ROSE, dot, page, ph, points, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
LOW = [1] + [5 * k for k in range(1, 21)]
FAR = [100 + 20 * k for k in range(46)]
END = [100 * share(HOT, 1000 * ATM, real) for real in (False, True)]
assert [round(v) for v in END] == [52, 64]


@figure("p3-13-ideal-real-measured", size=(FULL, 3.4), kind="graph",
        alt="The share of ammonia at 450 degrees Celsius against the pressure up to 1000 atmospheres. The curve for ideal "
            "gases ends at 52 percent, the curve for real gases at 64. Both are dashed beyond 100 atmospheres. The four "
            "measured points of 1923 lie at the lower left, at or below 100 atmospheres.")
def ideal_real_measured(c):
    page(c, FULL, 3.4)
    f = ph.Frame(c, (0, 1000), (0, 70), box=(1.6, 1.05, 10.8, 7.8))
    f.axes("p", "\\text{ammonia}", "atm", "percent", xticks=(0, 200, 400, 600, 800, 1000), yticks=(0, 10, 20, 30, 40, 50, 60, 70))
    for real, colour, name in ((False, GOLD, "ideal gases"), (True, PLUM, "real gases")):
        f.curve((LOW, [100 * share(HOT, p * ATM, real) for p in LOW]), color=colour, width=1.8)
        c.path([f(p, 100 * share(HOT, p * ATM, real)) for p in FAR], color=colour, width=1.5, dash="dashed")
        words(c, f(1000, END[real]), name, pos="right", color=colour, gap=5)
    c.segment(f(100, 0), f(100, 70), color="muted", width=0.9)
    words(c, f(110, 64), "no measured point from here on", pos="right", color="mutedtext", gap=0)
    for t, p, y in points():
        if t == 450:
            dot(c, f(p, y), ROSE, r=0.1)
    words(c, f(110, 9), "1923", pos="right", color=ROSE, gap=2)
