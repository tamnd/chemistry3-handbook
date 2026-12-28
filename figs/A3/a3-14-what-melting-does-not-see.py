"""A3, Chapter 14: what melting does not see."""

from _a3_14 import (
    ANALYTE,
    DISTURB,
    INK,
    WATER,
    end,
    hatch,
    hill,
    leaning,
    page,
    tint,
    words,
)
from chb.figlib import FULL, figure


@figure("a3-14-what-melting-does-not-see", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two cups with a melting solid. On the left orange squares are spread in the melt between the crystals, and the hill "
            "beside it leans to the left. On the right a hatched grain of sand lies on the bottom, the melt is clean, and the hill "
            "beside it is sharp.")
def what_melting_does_not_see(c):
    page(c, FULL, 2.6)
    for x0, x, t in ((0.3, 0.02, "strangers in the melt"), (7.0, 0.0012, "a grain of sand")):
        c.polygon([(x0, 1.0), (x0 + 3.2, 1.0), (x0 + 3.2, 4.4), (x0, 4.4)], fill=WATER, color=None, layer=0)
        c.path([(x0, 5.0), (x0, 1.0), (x0 + 3.2, 1.0), (x0 + 3.2, 5.0)], color=INK, width=1.4)
        words(c, x0 + 1.6, 5.75, t)
        for a, b in ((0.8, 3.5), (2.3, 3.75), (1.6, 2.6)):
            for i in range(3):
                for j in range(2):
                    c.circle((x0 + a - 0.25 + 0.27 * i, b + 0.27 * j), 0.13, fill=tint(ANALYTE, 0.4), color=ANALYTE, width=0.7, layer=3)
        q = (x0 + 3.55, 2.0)
        c.path([(q[0], q[1] + 2.4), q, (q[0] + 2.5, q[1])], color=INK, width=0.9)
        top = leaning(x, end(x))
        c.path([(q[0] + (t - 384) * 0.185, q[1] + (2.1 if x > 0.01 else 2.3) * v / top) for t, v in hill(x, 385)], color=ANALYTE, width=1.6)
        words(c, q[0] + 1.25, 1.6, "temperature")
    for a, b in ((0.7, 1.4), (1.5, 1.75), (2.5, 1.45), (2.75, 2.6), (0.65, 2.45), (1.6, 3.25), (2.85, 3.3)):
        x, y = 0.3 + a, b
        c.polygon([(x - 0.14, y - 0.14), (x + 0.14, y - 0.14), (x + 0.14, y + 0.14), (x - 0.14, y + 0.14)], fill=tint(DISTURB, 0.6), color=DISTURB, width=0.9, layer=3)
        c.segment((x - 0.14, y - 0.14), (x + 0.14, y + 0.14), color=DISTURB, width=0.7, layer=3)
    hatch(c, 8.0, 1.03, 9.3, 1.75)
    words(c, 1.9, 0.45, "the hill leans")
    words(c, 8.6, 0.45, "the hill looks pure")
