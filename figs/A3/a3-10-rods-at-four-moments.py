"""A3, Chapter 10: rods at four moments."""

from _a3_10 import ANALYTE, GREY, INK, WRONG, ion, page, tint, words
from chb.figlib import FULL, figure


@figure("a3-10-rods-at-four-moments", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Four drawings of the ends of four rods, two at the left and right, two above and below. First the left and right rods "
            "are plus and the others minus, and the arrows on an ion point inwards from the sides and outwards to the top and "
            "bottom. A quarter of a swing later there is no field. After half a swing all signs and arrows are the other way round. "
            "After three quarters there is no field again.")
def rods_at_four_moments(c):
    page(c, FULL, 2.0)
    for k, t in enumerate(("start", "1/4 of a swing", "1/2", "3/4")):
        x, y, s = 1.75 + 3.32 * k, 2.95, (1, 0, -1, 0)[k]
        for dx, dy, f in ((-1.15, 0, s), (1.15, 0, s), (0, 1.15, -s), (0, -1.15, -s)):
            px, py = x + dx, y + dy
            ink = WRONG if f > 0 else ANALYTE if f < 0 else GREY
            c.circle((px, py), 0.42, fill=tint(ink, 0.8), color=INK, width=0.9)
            if f:
                c.segment((px - 0.17, py), (px + 0.17, py), color=ink, width=1.6)
                if f > 0:
                    c.segment((px, py - 0.17), (px, py + 0.17), color=ink, width=1.6)
                ux, uy = dx / 1.15, dy / 1.15
                a, b = (0.62, 0.22) if f > 0 else (0.22, 0.62)
                c.arrow((x + a * ux, y + a * uy), (x + b * ux, y + b * uy), color=INK, width=1.3)
            else:
                words(c, px, py, "0", "mutedtext")
        ion(c, x, y, 0.13)
        words(c, x, 0.6, t)
