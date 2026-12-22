"""F1, Chapter 7, fig:req-generator. The inside of a technetium generator, after its label (dailymed2026b)."""

import random

from _f1_07 import A, B

from chb.figlib import FULL, figure, tint

WATER = "#7FA6BF"


@figure("f1-07-generator", size=(FULL, 3.5), kind="apparatus",
        alt="A cut through a lead pot. In its middle stands a small glass column with grains that hold molybdenum. A thin tube "
            "comes from a bottle of salt water on top into the column, and another one leads from its lower end up into an "
            "empty bottle in a lead shield of its own. Arrows show the way of the water.")
def generator(c):
    # the pot of lead, in section
    c.path([(0, 0), (11.4, 0), (11.4, 7.4), (0, 7.4)], closed=True, width=0.9, fill="#9AA0A6")
    c.path([(3.4, 2.0), (8.0, 2.0), (8.0, 7.4), (3.4, 7.4)], closed=True, width=0.7, fill="white")
    # the column
    x0, x1 = 4.7, 6.3
    c.path([(x0, 2.9), (x1, 2.9), (x1, 6.3), (x0, 6.3)], closed=True, width=1.2, fill=tint(WATER, 0.65))
    dice = random.Random(7)
    for i in range(6):
        for j in range(9):
            x, y = x0 + 0.2 + 0.24 * i + 0.1 * (j % 2), 3.12 + 0.27 * j
            c.circle((x, y), 0.12, width=0.3, fill="#E7DCC8")
            if dice.random() < 0.62:
                c.circle((x + 0.09, y + 0.09), 0.055, width=0, color=None, fill=A if dice.random() < 0.62 else B)
    # the two tubes and the two bottles
    c.path([(5.5, 6.3), (5.5, 7.0), (3.0, 7.0), (3.0, 9.0)], width=2.6, color="ink")
    c.path([(5.5, 6.3), (5.5, 7.0), (3.0, 7.0), (3.0, 9.0)], width=1.4, color=tint(WATER, 0.4))
    c.path([(5.5, 2.9), (5.5, 2.4), (7.3, 2.4), (7.3, 7.0), (8.6, 7.0), (8.6, 9.0)], width=2.6, color="ink")
    c.path([(5.5, 2.9), (5.5, 2.4), (7.3, 2.4), (7.3, 7.0), (8.6, 7.0), (8.6, 9.0)], width=1.4, color=tint(WATER, 0.4))
    c.path([(2.1, 8.5), (3.9, 8.5), (3.9, 10.9), (2.1, 10.9)], closed=True, width=1.1, fill="white")
    c.path([(2.13, 8.53), (3.87, 8.53), (3.87, 10.2), (2.13, 10.2)], closed=True, color=None, fill=tint(WATER, 0.6))
    c.path([(7.2, 8.0), (10.0, 8.0), (10.0, 11.4), (7.2, 11.4)], closed=True, width=0.8, fill="#9AA0A6")
    c.path([(7.7, 8.5), (9.5, 8.5), (9.5, 10.9), (7.7, 10.9)], closed=True, width=1.1, fill="white")
    c.path([(7.73, 8.53), (9.47, 8.53), (9.47, 9.2), (7.73, 9.2)], closed=True, color=None, fill=tint(B, 0.7))
    c.arrow((1.3, 10.3), (1.3, 8.4), color="ink", width=1.0)
    c.arrow((10.7, 8.4), (10.7, 10.3), color="ink", width=1.0)
    for p, q, one, two in (((9.5, 10.4), (12.2, 10.6), "empty bottle, without air:", "it pulls the water through"),
                           ((10.0, 8.5), (12.2, 8.4), "lead around the bottle", ""),
                           ((6.2, 5.0), (12.2, 5.9), "column: grains of", "aluminium oxide"),
                           ((9.7, 3.2), (12.2, 3.2), "pot of lead,", "38 mm thick or more")):
        c.helper(p, q)
        c.text((12.4, q[1]), one, pos="right", gap=0)
        if two:
            c.text((12.4, q[1] - 0.75), two, pos="right", gap=0)
    c.text((0.0, 11.5), "salt water, 0.9 percent", pos="right", gap=0)
    for y, colour, words in ((1.2, A, "molybdenum, held by the grains"), (0.4, B, "technetium, goes with the water")):
        c.circle((12.65, y), 0.13, width=0, color=None, fill=colour)
        c.text((13.0, y), words, pos="right", gap=0)
    c.view(-0.1, 20.6, -0.2, 11.9)
