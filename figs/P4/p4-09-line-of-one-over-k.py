"""P4, Chapter 9, fig:alo-line-of-one-over-k. The plot of 1/k against 1/p: a line in a small window, and a bend in a wide one."""

from _p4_09 import CURVE, FULL, INK, KINF, HOT, SMALL, frame, math, opening, page, text

from chb.figlib import figure

H = 2.8
A, B = 1 / opening(1e5), 1 / opening(3e4)
SLOPE = (B - A) / (1 / 3e4 - 1e-5)
PROMISE = A - SLOPE * 1e-5
assert (round(1 / PROMISE, 3), round(KINF, 4)) == (0.052, 0.0703)


@figure("p4-09-line-of-one-over-k", size=(FULL, H), kind="graph",
        alt="One over the constant against one over the pressure, twice. Left, a small range: the curve and a dashed line through two of its points are hardly different. Right, a range ten times as wide: the "
            "curve bends away below the line, and on the left axis it ends at 14 seconds, while the line ends at 19.")
def one_over(c):
    page(c, FULL, H)
    for box, xr, yr, xt, yt, words in (((1.2, 1.2, 5.2, 5.7), (0.8, 3.6), (20, 30), (1, 2, 3), (20, 25, 30), "a small window"),
                                       ((7.7, 1.2, 11.7, 5.7), (0, 36), (0, 110), (0, 10, 20, 30), (0, 50, 100), "ten times as wide")):
        f = frame(c, xr, yr, box)
        f.axes("", r"1/k", "", r"\mathrm{s}", xticks=xt, yticks=yt, over=0.25)
        c.segment(f(xr[0], PROMISE + SLOPE * xr[0] * 1e-5), f(min(xr[1], (yr[1] - PROMISE) / SLOPE * 1e5), min(yr[1], PROMISE + SLOPE * xr[1] * 1e-5)), color=HOT, width=1.1, dash="dashed")
        f.curve(lambda x: 1 / KINF if x == 0 else 1 / opening(1e5 / x), xr[0], xr[1], color=CURVE, width=2.0)
        for x, y in ((1, A), (1e5 / 3e4, B)):
            c.circle(f(x, y), 0.08, n=30, color=CURVE, fill=CURVE)
        text(c, (box[0] + box[2]) / 2, 0.25, r"$1/p$ in $10^{-5}\,\mathrm{Pa}^{-1}$", INK, size=SMALL)
        text(c, (box[0] + box[2]) / 2 + 0.4, 6.45, words, INK, size=SMALL)
    text(c, *f(24.5, 92), "the line", HOT, "left", gap=0, size=SMALL)
    text(c, *f(20, 45), "the curve", CURVE, "right", gap=0, size=SMALL)
    text(c, *f(9.5, 21), "meets the axis at 19 s", HOT, "right", gap=0, size=SMALL)
    text(c, *f(9.5, 11), "meets the axis at 14 s", CURVE, "right", gap=0, size=SMALL)
    assert math
