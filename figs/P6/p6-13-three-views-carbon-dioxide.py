"""P6, Chapter 13, fig:nei-three-views. The tube, the molecules, the grid."""

from _p6_13 import (
    BACK,
    FULL,
    GREY,
    MARK,
    SMALL,
    STORE,
    cos,
    marks,
    page,
    pi,
    places,
    random,
    sheet,
    sin,
    tint,
    words,
)
from chb.figlib import elements, figure


@figure("p6-13-three-views-carbon-dioxide", size=(FULL, 2.6), kind="three-views",
        alt="Three views. What you see: a tube with a line between liquid and vapour. What the molecules do: many near to each "
            "other below, few and far apart above. What you count: a grid of squares, below mostly full, above mostly empty.")
def f(c):
    page(c, FULL, 2.6)
    for x, a, b in ((2.0, "what you see", "a line in a tube"), (6.6, "what the molecules do", "near or far apart"),
                    (11.3, "what you count", "full or empty places")):
        words(c, x, 6.2, a)
        words(c, x, 5.78, b, size=SMALL, color=GREY)
    for x in (4.15, 9.05):
        c.segment((x, 0.2), (x, 6.3), color=GREY, width=0.5)
    shade = "#5B8DB8"
    for y0, y1, k in ((0.6, 2.9, 0.4), (2.9, 5.1, 0.88)):
        c.path([(1.3, y0), (2.7, y0), (2.7, y1), (1.3, y1)], closed=True, color=None, fill=tint(shade, k), layer=BACK)
    c.segment((1.3, 2.9), (2.7, 2.9), width=1.6)
    c.rounded_rect(1.18, 0.48, 2.82, 5.22, 0.4, color=STORE, width=3.0)
    rnd = random.Random(8)
    spots = places(3, 24, 4.75, 0.75, 8.45, 2.75, 0.44) + places(5, 4, 4.9, 3.4, 8.3, 4.9, 1.1)
    for x, y in spots:
        w = rnd.uniform(0, pi)
        u, v = 0.13 * cos(w), 0.13 * sin(w)
        for k in (-1, 1):
            elements.atom(c, (x + k * u, y + k * v), "O", r=0.085, show="none")
        elements.atom(c, (x, y), "C", r=0.095, show="none", layer=MARK)
    lower = marks(("DDDDDD", "DDLDDD", "DDDDDD", "DDDDLD"))
    upper = marks(("LLLLLL", "LDLLLL", "LLLLLL", "LLLLDL"))
    sheet(c, 9.65, 0.55, 0.55, upper + lower, n=6)
