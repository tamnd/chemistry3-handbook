"""F3, Chapter 9, fig:fit-through-the-mean-point. Each point that moves turns or lifts the line about its mean point."""

from _f3_09 import HAND, HAND_X, HAND_Y, LINE, READ, dots, fit, frame, near, straight

from chb.figlib import FULL, figure

UP = 40


def moved(i):
    y = list(HAND_Y)
    y[i] += UP
    return y, fit(HAND_X, y)


LAST, MIDDLE = moved(4), moved(2)
assert near(LAST[1].b, 1.749, 3) and near(MIDDLE[1].b, 1.408, 3) and near(LAST[1].ym, 133.2, 6)
assert near(LAST[1].b - HAND.b, 0.305, 3) and near(MIDDLE[1].b - HAND.b, -0.036, 3)
assert all(near(m.at(m.xm), m.ym, 6) for m in (HAND, LAST[1], MIDDLE[1]))


@figure("f3-09-through-the-mean-point", size=(FULL, 2.5), panels=2, cols=2, kind="graph",
        alt="Two graphs of the five points with the best line dashed. Left the third point, near the middle, has moved up by 40 "
            "seconds: the new line is a little higher and nearly parallel. Right the last point has moved up by 40: the "
            "new line is clearly steeper. A cross marks the mean point, and it lies on every line.")
def through_the_mean_point(*cs):
    for c, i, (ys, m) in zip(cs, (2, 4), (MIDDLE, LAST), strict=True):
        f = frame(c, (0, 180), (0, 280), (0, 0, 5.6, 4.6), x="x", y="y", xticks=(0, 40, 80, 120, 160),
                  yticks=(0, 100, 200))
        straight(f, HAND.a, HAND.b, 6, 178, dash="dashed", color="muted", width=0.9)
        straight(f, m.a, m.b, max(0, -m.a / m.b), 173)
        dots(f, HAND_X, ys)
        f.point(HAND_X[i], HAND_Y[i], color=READ, r=2.4, hollow=True)
        c.arrow(f(HAND_X[i], HAND_Y[i] + 6), f(HAND_X[i], ys[i] - 5), color="ink", width=0.8)
        p = f(m.xm, m.ym)
        for s in (-1, 1):
            c.segment((p[0] - 0.13, p[1] - 0.13 * s), (p[0] + 0.13, p[1] + 0.13 * s), color=LINE, width=1.3)
