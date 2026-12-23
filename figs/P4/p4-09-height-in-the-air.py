"""P4, Chapter 9, fig:alo-height-in-the-air. The opening at three heights: each with the curve of its temperature."""

from _p4_09 import CURVE, FULL, HOT, COOL, FORMED, INK, SMALL, air, frame, limits, math, opening, page, powers, text

from chb.figlib import figure

H = 2.9
MONTH = 86400 * 365.25 / 12
WHERE = ((0, "the ground, 15 °C", "78 s", HOT), (12, "12 km, −57 °C", "10 months", COOL), (30, "30 km, −47 °C", "3 months", FORMED))
WAITS = [1 / opening(air(h)[1], air(h)[0]) for h in (0, 12, 30)]
assert (round(WAITS[0]), round(WAITS[1] / MONTH), round(WAITS[2] / MONTH)) == (78, 10, 3)
assert [round(opening(air(h)[1], air(h)[0]) / limits(air(h)[0])[1], 2) for h in (0, 12, 20, 30, 40)] == [0.66, 0.64, 0.48, 0.24, 0.09]


@figure("p4-09-height-in-the-air", size=(FULL, H), kind="graph",
        alt="The constant against the pressure, both on powers of ten, with three curves. The curve of the ground lies highest, and its dot is near the level part. The curves of 30 and 12 kilometres lie more than "
            "four powers of ten lower. The dot of 12 kilometres is near the level part, and the dot of 30 kilometres is on the slope.")
def heights(c):
    page(c, FULL, H)
    f = frame(c, (1, 7), (-10, -1), (1.7, 0.95, 8.6, 6.5))
    xt, xl = powers(1, 7, 2)
    yt, yl = powers(-10, -2, 2)
    f.axes("p", "k", r"\mathrm{Pa}", r"\mathrm{s}^{-1}", xticks=xt, xticklabels=xl, yticks=yt, yticklabels=yl, over=0.3)
    for (h, words, wait, col), y in zip(WHERE, (-1.9, -7.6, -5.4), strict=True):
        t, p = air(h)
        pts = f.curve(lambda x, t=t: math.log10(opening(10 ** x, t)), 1, 7, color=col, width=1.8)
        c.circle(f(math.log10(p), math.log10(opening(p, t))), 0.11, n=30, color=col, fill=col)
        text(c, 9.1, f(0, y)[1], words, col, "right", gap=0, size=SMALL)
        text(c, 9.1, f(0, y)[1] - 0.42, "waits " + wait, col, "right", gap=0, size=SMALL)
        assert len(pts)
    assert INK and CURVE
