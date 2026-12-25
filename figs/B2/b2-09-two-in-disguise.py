"""B2, Chapter 9: two in disguise."""

from _b2_09 import BOOKS, GREY, INK, NITROGEN, ball, carbon, lines, page, tint, words
from chb.figlib import FULL, figure


@figure("b2-09-two-in-disguise", size=(FULL, 2.85), aspect="auto", kind="drawing",
        alt="On the left a box for a muscle and on the right a box for the liver, with the blood as a band between them. A "
            "glutamine with two nitrogen atoms and an alanine with one go from left to right. Glucose goes back from right to left. "
            "In the liver the nitrogen goes into urea.")
def two_in_disguise(c):
    page(c, FULL, 2.85)
    c.rect((2.9, 0.6), (10.5, 6.5), color=None, fill=tint("#DC2626", 0.93)) if hasattr(c, "rect") else c.polygon([(2.9, 0.6), (10.5, 0.6), (10.5, 6.5), (2.9, 6.5)], fill=tint("#DC2626", 0.93), color=None)
    words(c, 6.7, 6.8, "the blood", GREY)
    for x, t in ((1.55, "muscle"), (11.85, "liver")):
        c.rounded_rect(x - 1.35, 0.6, x + 1.35, 6.5, 0.25, color=INK, width=1.2, fill=tint(GREY, 0.94))
        words(c, x, 6.8, t, GREY)
    for y, t, n in ((5.4, "glutamine", 2), (3.3, "alanine", 1)):
        c.arrow((3.1, y), (10.3, y), color=NITROGEN, width=1.8)
        c.rounded_rect(5.4, y - 0.36, 8.0, y + 0.36, 0.3, color=NITROGEN, width=1.2, fill="white", layer=2)
        words(c, 6.45 if n == 2 else 6.55, y, t)
        for k in range(n):
            ball(c, 7.75 + 0.42 * k - 0.1 * n, y + 0.36)
    c.arrow((10.3, 1.4), (3.1, 1.4), color=BOOKS["carbon"], width=1.4)
    c.rounded_rect(5.6, 1.05, 7.8, 1.75, 0.3, color=BOOKS["carbon"], width=1.2, fill="white", layer=2)
    words(c, 6.7, 1.4, "glucose")
    lines(c, 1.55, 5.6, ["glutamate", "and ammonia"])
    lines(c, 1.55, 3.5, ["pyruvate", "takes a group"])
    words(c, 1.55, 1.4, "glycolysis")
    lines(c, 11.85, 5.6, ["water cuts", "the end off"])
    lines(c, 11.85, 3.5, ["pyruvate", "is left"])
    words(c, 11.85, 1.4, "new glucose")
