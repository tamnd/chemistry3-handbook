import math

from _p8 import EDGE, GREY, HEAD, REPEL, STRUT, TAIL, WATER, page, tint
from _p8_curve import arc

from chb.figlib import FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-slow-it-down", size=(FULL, 2.4), kind="drawing",
        alt="Three pictures. A small and a large drop, each with a coat of molecules, and a short arrow between them. A small and a "
            "large drop with red dots inside that cannot leave. Six drops of one size with no arrow.")
def slow(c):
    page(c, FULL, 2.4)
    y = 3.4
    drop = lambda x, q, r: c.circle((x, q), r, color=EDGE, width=1.2, fill=tint(WATER, 0.65), layer=FILL)  # noqa: E731
    for x0 in (0.4, 4.9):
        for x, r in ((x0 + 0.75, 0.42), (x0 + 2.75, 0.85)):
            drop(x, y, r)
            if x0 < 1:
                n = round(2 * math.pi * r / 0.24)
                for i in range(n):
                    a = 360 * i / n
                    c.segment(arc(x, y, r - 0.02, a, 0)[0], arc(x, y, r - 0.2, a, 0)[0], color=TAIL, width=1.0, layer=MARK)
                    c.circle(arc(x, y, r + 0.05, a, 0)[0], 0.075, color=None, fill=HEAD, layer=MARK)
            else:
                for i in range(7):
                    q = arc(x, y, 0.62 * r if i else 0, 60 * i, 0)[0]
                    c.circle(q, 0.075, color=None, fill=REPEL, layer=MARK)
        c.arrow((x0 + 1.32, y), (x0 + 1.72, y), color=EDGE, width=1.4, layer=MARK)
    for i in range(3):
        for j in range(2):
            drop(10.1 + 1.2 * i, y - 0.6 + 1.2 * j, 0.45)
    for x, a, b in ((2.3, "a coat", "little gets through"), (6.8, "a prisoner", "cannot leave the drop"), (11.3, "one size", "no difference at the start")):
        c.text((x, 5.35), STRUT + a)
        c.text((x, 1.2), STRUT + b, color=GREY)
