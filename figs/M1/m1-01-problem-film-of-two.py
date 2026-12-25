"""M1, Chapter 1, fig:btl-problem-film-of-two. A film of two layers, seen from its edge."""

from _m1_01 import ONE, THREE, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

W = FULL * 0.95


@figure("m1-01-problem-film-of-two", size=(W, 1.3), kind="apparatus",
        alt="Two layers on top of each other, seen from the edge. The thin upper layer is PET, 12 micrometres. The thicker lower layer is soft polyethylene, x micrometres.")
def film(c):
    page(c, W, 1.3)
    a, b, y0, y1, y2 = 2.6, 10.2, 0.4, 2.2, 2.75
    c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=tint(ONE, 0.78), color=ONE, width=1.0, layer=FILL)
    c.polygon([(a, y1), (b, y1), (b, y2), (a, y2)], fill=tint(THREE, 0.6), color=THREE, width=1.0, layer=FILL)
    words(c, (a + b) / 2, (y0 + y1) / 2, "soft polyethylene, 0.92 g/cm³")
    words(c, (a + b) / 2, (y1 + y2) / 2, "PET, 1.38 g/cm³")
    for lo, hi, t in ((y0, y1, "$x$"), (y1, y2, "12 µm")):
        c.arrow((b + 0.35, lo), (b + 0.35, hi), color="ink", width=0.8)
        c.arrow((b + 0.35, hi), (b + 0.35, lo), color="ink", width=0.8)
        words(c, b + 0.6, (lo + hi) / 2, t, pos="right")
