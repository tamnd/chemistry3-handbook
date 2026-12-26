"""A3, Chapter 9, fig:clm-twice. The distance and the width of two peaks against the length of the column."""

from _a3_09 import FIRST, SECOND, math, np, page, plot, span, spot, words
from chb.figlib import FULL, figure

H = 3.1


@figure("a3-09-twice-as-long", size=(FULL, H), kind="graph",
        alt="Two curves against the length of the column from zero to four times. The distance of the two peaks is a straight line, 2 at twice the "
            "length and 4 at four times. The width is a root curve, 1.41 at twice the length and 2 at four times. At twice the length an arrow marks "
            "the ratio, 1.41.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (1.3, 1.35, 9.4, 7.0), (0, 4.3), (0, 4.4), range(5), range(5), x="length of the column", y="times as large", grid=True)
    t = np.linspace(0, 4.2, 200)
    c.path(f.pts(t, t), color=FIRST, width=2.0)
    c.path(f.pts(t, np.sqrt(t)), color=SECOND, width=2.0, dash="densely dashed")
    words(c, *spot(f, 2.55, 3.35), "distance", FIRST, "left")
    words(c, *spot(f, 2.95, 1.3), "width", SECOND, "right")
    for x in (1, 2, 4):
        c.circle(spot(f, x, x), 0.08, fill=FIRST, color=FIRST)
        c.circle(spot(f, x, math.sqrt(x)), 0.09, fill="white", color=SECOND, width=1.4)
    span(c, spot(f, 2, 1.46), spot(f, 2, 1.94), "ink", 1.1)
    for k, (n, a) in enumerate(((1, "1.00"), (2, "1.41"), (4, "2.00"))):
        y = 5.4 - 1.3 * k
        words(c, 9.9, y, f"{n} ×" if n > 1 else "1 ×", "mutedtext", "right")
        words(c, 10.9, y, "the gap is", pos="right")
        words(c, 13.2, y, a, pos="left")
    words(c, 9.9, 6.4, "length", "mutedtext", "right")
