"""F3, Chapter 9, fig:fit-unequal-votes. The clock with equal bars, and with a bar three times as long at the last point."""

from _f3_09 import HAND, HAND_X, HAND_Y, LINE, READ, dots, frame, near, straight, wfit

from chb.figlib import FULL, figure

BARS = [[10] * 5, [10] * 4 + [30]]
EQUAL, THIRD = (wfit(HAND_X, HAND_Y, u) for u in BARS)
assert near(EQUAL.b, HAND.b, 9) and near(EQUAL.a, HAND.a, 9)          # equal bars give the old line back
assert near(THIRD.b, 1.590, 3) and near(THIRD.a, -16.9, 1) and near(THIRD.xm, 75.5, 1)


@figure("f3-09-unequal-votes", size=(FULL, 2.7), panels=2, cols=2, kind="graph",
        alt="Left: the five points of the clock with bars of 10 seconds each and the best line, slope 1.44. Right: the last point has a "
            "bar of 30 seconds. The new line is steeper, 1.59, and passes above the last point; the old line is dashed.")
def unequal_votes(*cs):
    for c, bars, w, name in zip(cs, BARS, (EQUAL, THIRD), ("equal bars", "the last bar three times as long"), strict=True):
        f = frame(c, (0, 185), (-20, 280), (0, 0, 5.8, 4.4), x="x", y="y", xticks=(0, 40, 80, 120, 160), yticks=(0, 50, 100, 150, 200, 250), xat=-20,
                  grid=False)
        if w is THIRD:
            straight(f, HAND.a, HAND.b, 5, 183, color="muted", width=0.8, dash="dashed")
        straight(f, w.a, w.b, 13, 182)
        f.errorbars(HAND_X, HAND_Y, yerr=bars, color=READ, r=2.4, cap=4)
        dots(f, HAND_X, HAND_Y)
        c.label(f(8, 255), f"B = {w.b:.2f}", pos="right", color=LINE, gap=0)
        c.caption = name
