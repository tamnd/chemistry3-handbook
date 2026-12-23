"""A1, Chapter 11, fig:cal-take-away. The line of Pontius is taken away in three steps."""

from _a1_11 import STRUT, W, best, dots, page, plot, pontius

from chb.figlib import FULL, figure

X, Y = pontius()
P, Q, *_ = best(X, Y)
STEPS = ((0.0, "nothing taken away", (0, 2.4), (0, 1, 2), None), (0.99, "99 percent of the line", (-0.005, 0.024), (0, 0.01, 0.02), None),
         (1.0, "the whole line", (-0.005, 0.005), (-0.004, 0, 0.004), ("$-0.004$", "0", "0.004")))


@figure("a1-11-take-the-line-away", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three plots of the same forty points. First the points as they are, a straight line up to 2.2. Then 99 percent of the line is taken away, the scale goes to 0.02, and the row of points waves a "
            "little. At last the whole line is gone, the scale goes from -0.005 to 0.005, and an arch is left.")
def away(c):
    page(c, FULL, 2.3)
    for k, (part, words, yr, yt, yl) in enumerate(STEPS):
        x0 = 0.95 + 4.55 * k + (0.1 if k == 2 else 0)
        f = plot(c, (x0, 1.2, x0 + 3.2, 4.85), (0, 3.1), yr, (0, 1, 2, 3), yt, "load", "", yl=yl)
        z = Y - part * (P + Q * X)
        f.curve(lambda t, a=1 - part: a * (P + Q * t), 0, 3.1, color="ink", width=1.1)
        dots(f, X, z, r=0.06)
        c.text((x0 + 1.5, 5.45), STRUT + words)
        if k < 2:
            c.arrow((x0 + 3.3, 5.05), (x0 + 3.95, 5.05), color="muted", width=1.4)
    assert W > 13
