"""B3, Chapter 5, fig:dmg-not-yet. What can still be mended, and what cannot."""

from _b3 import RIGHT, WRONG, page
from _b3_05 import words
from _b3_ideas import box, link
from chb.figlib import FULL, figure


@figure("b3-05-damage-is-not-yet-a-mutation", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three boxes in a row: a damaged letter, a wrong pair, and two sound letters with another text. Arrows for copying lead to the right. Arrows for repair lead back from the first two to the sound pair G with C. From the third box no arrow leads back.")
def damage_is_not_yet_a_mutation(c):
    page(c, FULL, 2.3)
    a = box(c, 1.55, 1.35, 2.5, 1.2, ["sound", "G with C"], RIGHT)
    b = box(c, 5.1, 1.35, 2.5, 1.2, ["damage", "oG with C"], "#B45309")
    d = box(c, 8.65, 1.35, 2.5, 1.2, ["wrong pair", "oG with A"], "#B45309")
    e = box(c, 12.1, 1.35, 2.3, 1.2, ["mutation", "T with A"], WRONG, strong=True)
    for p, q in ((a, b), (b, d), (d, e)):
        link(c, p, q)
    for x, t in ((3.32, "oxygen"), (6.87, "copying"), (10.42, "copying")):
        words(c, x, 0.4, t, colour="mutedtext")
    for x, high in ((5.1, 3.1), (8.65, 4.2)):
        c.path([(x, 2.05), (x, high), (1.55 + (0.35 if high < 4 else -0.35), high), (1.55 + (0.35 if high < 4 else -0.35), 2.05)], color=RIGHT, width=1.6, arrow="->")
        words(c, x - 0.15, high + 0.28, "repair", "left", RIGHT)
    words(c, 12.1, 2.9, "nothing looks")
    words(c, 12.1, 2.45, "wrong any more")
