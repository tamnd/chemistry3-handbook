"""F2, Chapter 9, fig:tlc-one-spot-three-reasons. One spot, three explanations, and a test for each."""

from _f2_09 import page
from _f2_09_plate import plate, tint

from chb.figlib import FULL, figure

CARDS = (("It is one substance.", "Test it again in", "another way: it must", "pass each time."),
         ("Two climb alike.", "Run a plate in", "another liquid.", ""),
         ("One is not seen.", "Use another lamp", "or a stain, and put", "more on a plate."))


@figure("f2-09-one-spot-three-reasons", size=(FULL, 2.5), kind="map",
        alt="A plate with one spot, and arrows to three cards. It is one substance: test it again in another way, it must pass each time. Two climb alike: run a plate in another liquid. One is not seen: use another lamp or a stain, and put more on a plate.")
def one_spot(c):
    page(c, FULL, 2.5)
    k = 0.056
    plate(c, (0.3, 1.1), k, w=28, spots=[(14, 24)])
    c.text((0.3 + 14 * k, 0.6), "one spot", gap=0)
    for i, (head, *lines) in enumerate(CARDS):
        y = 4.3 - 2.05 * i
        c.path([(2.9, y), (6.5, y), (6.5, y + 1.8), (2.9, y + 1.8)], closed=True, fill=tint("#5C7FA3", 0.86), color="#5C7FA3", width=1.0)
        c.text((4.7, y + 0.9), head, gap=0)
        c.arrow((2.0, 3.2), (2.8, y + 0.9), width=1.3)
        c.arrow((6.6, y + 0.9), (7.5, y + 0.9), width=1.3)
        rows = [w for w in lines if w]
        c.path([(7.6, y), (13.2, y), (13.2, y + 1.8), (7.6, y + 1.8)], closed=True, fill="white", color="muted", width=0.9)
        for j, w in enumerate(rows):
            c.text((10.4, y + 0.9 + 0.24 * (len(rows) - 1) - 0.48 * j), w, gap=0, size="small")
