"""B2, Chapter 9: summary nitrogen."""

import math

from _b2_09 import INK, METAL, NITROGEN, amino, ball, hand, page, phosphate, tint, words
from chb.figlib import FULL, figure


@figure("b2-09-summary-nitrogen", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four panels. Hands, the helper takes an amino group. Disguise, glutamine with two nitrogen atoms in the blood. Circle, "
            "ornithine, citrulline and arginine with urea leaving. Price, four signs of phosphate bonds for one urea.")
def summary_nitrogen(c):
    page(c, FULL, 2.5)
    for k, t in enumerate(("hands", "disguise", "circle", "price")):
        x = 0.2 + 3.3 * k
        c.rounded_rect(x, 0.2, x + 3.14, 5.35, 0.15, color=METAL, width=0.8, fill="white")
        words(c, x + 1.57, 5.75, rf"\textbf{{{t}}}")
    hand(c, 1.0, 2.6, False, 1.3)
    hand(c, 2.55, 2.6, True, 1.3)
    words(c, 1.77, 1.5, "takes and gives")
    words(c, 1.77, 1.08, "one amino group")
    c.polygon([(3.5, 2.0), (6.64, 2.0), (6.64, 4.1), (3.5, 4.1)], fill=tint("#DC2626", 0.93), color=None)
    c.rounded_rect(4.0, 2.65, 6.1, 3.4, 0.3, color=NITROGEN, width=1.2, fill="white")
    words(c, 4.95, 3.0, "glutamine")
    ball(c, 5.55, 3.42)
    ball(c, 5.97, 3.42)
    words(c, 5.07, 1.5, "two N in the blood,")
    words(c, 5.07, 1.08, "and no ammonia")
    x, y, r = 8.37, 3.15, 0.95
    for a0, a1 in ((60, -15), (-45, -135), (195, 120)):
        pts = [(x + r * math.cos(math.radians(a0 + (a1 - a0) * i / 40)), y + r * math.sin(math.radians(a0 + (a1 - a0) * i / 40))) for i in range(41)]
        c.path(pts[:-1], color=INK, width=1.4)
        c.arrow(pts[-3], pts[-1], color=INK, width=1.4)
    words(c, x, y + r + 0.05, "ornithine")
    words(c, x + 0.7, y - 0.5, "citrulline")
    words(c, x - 0.75, y - 0.5, "arginine")
    c.arrow((x - 0.9, y + 0.4), (x - 1.1, y + 1.3), color=NITROGEN, width=1.4)
    words(c, x - 0.95, y + 1.6, "urea", NITROGEN)
    words(c, x, 1.5, "two N go in,")
    words(c, x, 1.08, "and urea leaves")
    for i in range(4):
        phosphate(c, 10.85 + 0.55 * i, 3.4, 0.2, "")
    words(c, 11.67, 2.6, "one urea", NITROGEN)
    words(c, 11.67, 1.5, "about an eighth of")
    words(c, 11.67, 1.08, "the gain of alanine")
