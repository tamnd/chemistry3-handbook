"""P1, Chapter 6, fig:orb-level-table. The places for electrons in the levels 1 to 4."""

from _p1_06 import SHADE, page

from chb.figlib import FULL, boxes, figure

SIDE = 0.5


@figure("p1-06-level-table", size=(FULL, 2.1), kind="orbital",
        alt="Four rows of boxes with an arrow up and an arrow down in each box. Level 1 has one box, 1s, and 2 places. Level "
            "2 has 2s and three boxes 2p, 8 places. Level 3 has 1, 3 and 5 boxes, 18 places. Level 4 has 1, 3, 5 and 7 "
            "boxes, 32 places.")
def levels(c):
    page(c, 13.46, 5.3)
    for n in range(1, 5):
        y, x, places = 0.75 + 1.05 * (n - 1), 1.55, 0
        c.label((0.2, y + SIDE / 2), f"n = {n}", pos="right", gap=0)
        for l in range(n):
            for k in range(2 * l + 1):
                c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y + SIDE), (x, y + SIDE)], fill="white", width=0.7)
                boxes.spin(c, x + SIDE / 2, y + SIDE / 2, "ud", SIDE)
                x += SIDE
                places += 2
            c.text((x - SIDE * (2 * l + 1) / 2, y - 0.24), f"{n}{'spdf'[l]}", pos="center", gap=0, size="footnotesize", color=SHADE)
            x += 0.32
        assert places == 2 * n * n
        c.text((11.4, y + SIDE / 2), f"{places} places", pos="right", gap=0)
