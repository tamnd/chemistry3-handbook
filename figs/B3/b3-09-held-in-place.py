"""B3, Chapter 9, fig:rbs-held-in-place. The hill in two parts, heat and order, without and with the ribosome. A sketch; only the difference is measured."""

import math

from _b3 import EDGE, GREY, RNA, page, tint
from _b3_01 import lines, words
from _b3_09 import LARGE, ONE, TWO
from chb.figlib import FULL, figure

HEAT, ORDER = "#C2410C", "#1D4ED8"


def pair(c, p, q, a, b):
    """Two partners with their active ends."""
    for (x, y), w, ink in ((p, a, ONE), (q, b, TWO)):
        u = (x + 0.62 * math.cos(w), y + 0.62 * math.sin(w))
        c.segment((x, y), u, color=ink, width=6.0)
        c.circle(u, 0.13, fill="#FBBF24", color="#92400E", width=0.9)


@figure("b3-09-held-in-place", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Left many pairs of molecules in water with their ends in all directions, and one pair in a pocket where the ends meet. Right two bars for the hill. The part for heat is about the same in both, and the part for order is large in water and small on the ribosome.")
def held(c):
    page(c, FULL, 3.3)
    words(c, 3.1, 8.0, "free in water")
    c.rounded_rect(0.2, 4.55, 6.1, 7.6, 0.14, fill="#EEF6FC", color=tint(EDGE, 0.5), width=0.8)
    for (px, py, a), (qx, qy, b) in (((0.8, 6.7, 1.2), (1.9, 5.9, 2.6)), ((3.0, 6.2, 3.9), (4.0, 6.9, 5.2)), ((2.6, 5.1, 0.2), (4.4, 5.3, 1.9)), ((5.3, 6.3, 2.3), (5.4, 5.1, 0.6))):
        pair(c, (px, py), (qx, qy), a, b)
    words(c, 3.1, 3.85, "held by the ribosome")
    c.rounded_rect(0.9, 0.45, 5.3, 3.45, 0.5, fill=tint(LARGE, 0.88), color=tint(LARGE, 0.35), width=1.2)
    c.polygon([(1.9, 0.45), (1.9, 1.7), (2.6, 2.6), (3.6, 2.6), (4.3, 1.7), (4.3, 0.45)], fill="white", color=tint(LARGE, 0.35), width=1.2)
    pair(c, (2.55, 1.35), (3.65, 1.35), 1.05, math.pi - 1.05)
    x, y = 7.6, 1.0
    c.arrow((x, y), (x, 7.7), color=EDGE, width=1.1)
    words(c, x - 0.1, 8.0, "height of the hill", "right")
    for u, heat, order, name in ((8.4, 2.3, 4.1, "in water"), (10.6, 2.6, 0.55, "on the ribosome")):
        for a, b, ink in ((0, heat, HEAT), (heat, heat + order, ORDER)):
            c.polygon([(u, y + a), (u + 1.3, y + a), (u + 1.3, y + b), (u, y + b)], fill=tint(ink, 0.55), color=ink, width=1.0)
        words(c, u + 0.65, y - 0.3, name)
    c.segment((x, y), (13.2, y), color=EDGE, width=1.1)
    words(c, 9.05, y + 1.15, "heat")
    words(c, 9.05, y + 4.35, "order")
    words(c, 11.25, y + 1.3, "heat")
    words(c, 11.25, y + 2.87, "order")
    c.segment((9.8, y + 6.4), (12.6, y + 6.4), color=GREY, width=0.8, dash="dashed")
    c.arrow((12.35, y + 6.35), (12.35, y + 3.2), color=EDGE, width=1.2, both=True)
    lines(c, 11.15, y + 5.1, ["42 kJ/mol", "at 25 \u00b0C"])
    _ = RNA
