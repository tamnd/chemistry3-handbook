"""S15, Chapter 2, fig:doz-lab-foil-pieces. What stands on the table for the lab with the foil."""

from _s15 import MARK, page, pocket_scale
from _s15_02 import words

from chb.figlib import FULL, figure, tint

FOIL = "#94A3B8"


@figure("s15-02-lab-foil-pieces", size=(FULL, 1.9), kind="drawing",
        alt="The things of the lab: four square pieces of foil, one with 10 cm written at its side, a ruler, a pair of scissors with the words for the adult, "
            "and a pocket scale with a folded piece of foil and the display 0.43 g.")
def things(c):
    page(c, FULL, 1.9)
    for k in range(4):
        x, y = 1.2 + 0.36 * k, 1.55 + 0.3 * k
        c.path([(x, y), (x + 2.0, y), (x + 2.0, y + 2.0), (x, y + 2.0)], closed=True, width=0.7, fill=tint(FOIL, 0.62))
    c.text((1.1, 2.55), "10 cm", pos="left", gap=0, color=MARK)
    c.text((2.2, 1.2), "10 cm", pos="center", color=MARK)
    c.path([(4.75, 1.55), (5.35, 1.55), (5.35, 4.45), (4.75, 4.45)], closed=True, width=0.8, fill=tint("#CA8A04", 0.7))
    for k in range(29):
        y = 1.6 + 0.1 * k
        c.segment((4.75, y), (4.75 + (0.28 if k % 5 == 0 else 0.16), y), width=0.4)
    x, y = 7.55, 2.75                               # the scissors
    for s in (-1, 1):
        c.path([(x + s * 0.1, y), (x + s * 0.42, y + 1.75), (x - s * 0.08, y + 0.1)], closed=True, width=0.7, fill=tint("ink", 0.7))
        c.circle((x + s * 0.42, y - 0.75), 0.36, width=2.2, color="#B45309")
        c.segment((x - s * 0.02, y + 0.02), (x + s * 0.26, y - 0.45), width=2.2, color="#B45309")
    c.circle((x, y + 0.06), 0.06, fill="ink", width=0.4)
    top = pocket_scale(c, 11.35, 1.5, "0.43 g", w=3.2)
    c.path([(10.55, top), (12.15, top), (12.3, top + 0.35), (10.7, top + 0.35)], closed=True, width=0.7, fill=tint(FOIL, 0.62))
    c.segment((10.6, top + 0.17), (12.2, top + 0.17), color="muted", width=0.5)
    for u, t in ((2.4, ["four pieces of foil"]), (5.05, ["a ruler"]), (7.55, ["scissors,", "for the adult"]), (11.35, ["a pocket scale"])):
        words(c, u, 0.65, t, pos="center")
