"""A2, Chapter 14, fig:cld-order. The seven steps and their minutes, to scale."""

from _a2 import CARBON, INFRARED, MASS, PROTON, WRONG, page, tint
from _a2_14 import words
from _a2_ideas import box, link

from chb.figlib import FULL, figure

H = 2.5


@figure("a2-14-order-of-work", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Seven boxes in a row: formula, rings, groups, carbon count, proton pieces, joints, test. Brackets above them say: list, count, join, attack."
            " Below them a bar of fifty minutes is cut into seven parts of 4, 3, 6, 8, 12, 10 and 7 minutes.")
def order_of_work(c):
    page(c, FULL, H)
    steps = ((("mass and", "formula"), 4, MASS), (("rings,", "double", "bonds"), 3, MASS), (("groups",), 6, INFRARED), (("carbon", "count"), 8, CARBON),
             (("proton", "pieces"), 12, PROTON), (("joints",), 10, "#C2410C"), (("test",), 7, WRONG))
    assert sum(m for _, m, _ in steps) == 50
    w, at, before = 13.36 / 7, 0.05, None
    for k, (say, minutes, ink) in enumerate(steps):
        x = 0.05 + w * (k + 0.5)
        now = box(c, x, 3.95, w - 0.28, 1.35, list(say), ink, strong=k == 5)
        words(c, x - w / 2 + 0.32, 4.95, f"{k + 1}", ink)
        if before:
            link(c, before, now, gap=0.02)
        before = now
        long = 13.36 * minutes / 50
        c.polygon([(at, 0.75), (at + long, 0.75), (at + long, 1.6), (at, 1.6)], color=ink, width=1.0, fill=tint(ink, 0.8))
        words(c, at + long / 2, 1.17, str(minutes))
        c.path([(x, 3.22), (x, 2.8), (at + long / 2, 2.1), (at + long / 2, 1.66)], color=ink, width=0.7, dash="dashed")
        at += long
    words(c, 6.73, 0.35, "minutes, 50 together")
    for a, b, say in ((0, 3, "make the list"), (3, 5, "count the pieces"), (5, 6, "join"), (6, 7, "attack")):
        c.path([(0.05 + w * a + 0.15, 5.4), (0.05 + w * a + 0.15, 5.55), (0.05 + w * b - 0.15, 5.55), (0.05 + w * b - 0.15, 5.4)], color="ink", width=0.9)
        words(c, 0.05 + w * (a + b) / 2, 5.9, say)
