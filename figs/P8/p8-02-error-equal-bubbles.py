import math

from _p8 import EDGE, GLASS, GREY, REPEL, STRUT, page
from _p8_curve import arc, bubble

from chb.figlib import FULL, MARK, figure

COLOURS = "real"
W = 0.3  # half width of the tube


@figure("p8-02-error-equal-bubbles", size=(FULL, 2.6), kind="drawing",
        alt="Left, crossed out: a tube with two equal bubbles at its ends. Right: the same tube with one large bubble at the right end and "
            "only a flat cap of film at the left end. A dashed circle shows that the cap has the radius of the large bubble.")
def equal(c):
    page(c, FULL, 2.6)
    y = 4.3
    for x0, words, ink in ((0.4, "the guess", REPEL), (7.2, "what happens", EDGE)):
        a, b = x0 + 1.1, x0 + 4.6
        c.path([(a - W, y - 0.7), (a - W, y + W), (b + W, y + W), (b + W, y - 0.7)], color=GLASS, width=1.8)
        c.path([(a + W, y - 0.7), (a + W, y - W), (b - W, y - W), (b - W, y - 0.7)], color=GLASS, width=1.8)
        c.text((x0 + 2.85 + (1.1 if x0 > 1 else 0), 5.6), STRUT + words, color=ink)
        if x0 < 1:
            r = 1.0
            for x in (a, b):
                bubble(c, x, y - 0.7 - math.sqrt(r * r - W * W), r)
            c.segment((a + 0.5, 0.9), (b - 0.5, 3.8), color=REPEL, width=2.4, layer=MARK + 1)
            c.segment((a + 0.5, 3.8), (b - 0.5, 0.9), color=REPEL, width=2.4, layer=MARK + 1)
        else:
            r = 1.26  # the same amount of film as two bubbles of 0.89 would hold in volume, drawn by eye
            d = math.sqrt(r * r - W * W)
            bubble(c, b, y - 0.7 - d, r)
            t = math.degrees(math.asin(W / r))
            c.path(arc(a, y - 0.7 + d, r, -90 - t, -90 + t), color=EDGE, width=2.4, layer=MARK)
            c.circle((a, y - 0.7 + d), r, color=GREY, width=0.8, dash="dashed")
            c.text((a, 2.6), STRUT + "a flat cap,")
            c.text((a, 2.15), STRUT + "the same radius")
