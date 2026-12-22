"""F3, Chapter 13, fig:con-lab-clay-balls. Two ways to the volume of a ball of clay: two books and a ruler, and the water that rises."""

from _f3_13 import FIXED, OTHER, READ, tint

from chb.figlib import FULL, figure

CLAY = "#B98A62"
WATER = "#CFE0EC"


@figure("f3-13-lab-clay-balls", size=(FULL, 2.7), kind="apparatus",
        alt="Two drawings. (a) A ball of clay stands between two books that stand upright, and a ruler lies in front of them. The width is the distance of the "
            "two books. (b) A narrow cup with a strip of tape as a mark. The ball lies on the bottom, the water stands above the mark, and a syringe draws the "
            "water off until it is back at the mark.")
def lab_clay_balls(c):
    c.text((0, 6.1), "(a) with two books", pos="right", gap=0)
    y0, r, left = 1.2, 1.15, 2.0
    right = left + 2 * r
    c.segment((0, y0), (6.3, y0), width=0.8)
    for a, b, spine in ((left - 0.9, left, "left"), (right, right + 0.9, "right")):
        c.polygon([(a, y0), (b, y0), (b, 5.3), (a, 5.3)], fill=tint(OTHER, 0.55), color=OTHER, width=0.8)
        for k in range(1, 6):
            x = a + 0.15 * k
            c.segment((x, y0 + 0.12), (x, 5.18), color="white", width=0.5)
    c.circle((left + r, y0 + r), r, fill=CLAY, color=OTHER, width=0.8)
    c.polygon([(0.5, 0.45), (5.9, 0.45), (5.9, 1.05), (0.5, 1.05)], fill="white", color="ink", width=0.7)
    for k in range(27):
        x = 0.7 + 0.19 * k
        c.segment((x, 1.05), (x, 0.75 if k % 5 == 0 else 0.88), width=0.4)
    c.arrow((left + r, 3.95), (left, 3.95), color=FIXED, width=0.9)
    c.arrow((left + r, 3.95), (right, 3.95), color=FIXED, width=0.9)
    c.label((left + r, 4.3), "D", pos="center", color=FIXED)
    c.text((3.15, 0.05), "ruler", pos="center")
    # the cup
    c.text((7.6, 6.1), "(b) with water", pos="right", gap=0)
    a, b, y = 8.0, 10.9, 0.6
    high, mark = 4.55, 3.7
    c.polygon([(a, y), (b, y), (b, high), (a, high)], fill=WATER, color="none", width=0)
    c.circle((9.45, y + r), r, fill=CLAY, color=OTHER, width=0.8)
    c.path([(a, 5.3), (a, y), (b, y), (b, 5.3)], width=1.1)
    c.segment((a, high), (b, high), color=READ, width=1.0)
    c.segment((a - 0.12, mark), (a + 0.55, mark), color=FIXED, width=2.2)
    c.text((a - 0.2, mark), "mark", pos="left", gap=0, color=FIXED)
    # the syringe
    s = 10.35
    c.segment((s, 4.1), (s, 4.95), width=1.0)
    c.polygon([(s - 0.3, 4.95), (s + 0.3, 4.95), (s + 0.3, 6.1), (s - 0.3, 6.1)], fill="white", color="ink", width=0.8)
    c.polygon([(s - 0.3, 4.95), (s + 0.3, 4.95), (s + 0.3, 5.4), (s - 0.3, 5.4)], fill=WATER, color="ink", width=0.5)
    c.segment((s, 5.4), (s, 6.45), width=1.0)
    c.segment((s - 0.3, 6.45), (s + 0.3, 6.45), width=1.2)
    c.text((s + 0.55, 5.6), "syringe", pos="right", gap=0)
    c.text((11.1, 4.55), "after the ball", pos="right", gap=0, color=READ)
    c.view(0, 13.3, -0.2, 6.6)
