"""I2, Chapter 4, fig:cfs-three-views. Blue copper sulfate in three views."""

import random

from _i2_04 import formula, tint
from _i2_complex import ball, centre, plain

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"


@figure("i2-04-three-views-blue-copper", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of blue copper sulfate. What you see: blue grains in a closed dish. What the particles do: a copper with four water near it, "
            "and an oxygen of a sulfate above and below, a little further away. What the symbols say: the formula of the crystal, with four water "
            "in the bracket and one outside.")
def three_views_blue_copper(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    rng = random.Random(4)
    for k in range(34):
        x, y = 1.6 + 6.8 * rng.random(), 2.8 + 2.0 * rng.random() * (0.4 + 0.6 * (k % 3) / 2)
        a, b = 0.35 + 0.3 * rng.random(), 0.25 + 0.2 * rng.random()
        see.polygon([(x - a, y - 0.2 * b), (x - 0.3 * a, y + b), (x + a, y + 0.5 * b), (x + 0.5 * a, y - b)],
                    fill=tint("#1D4ED8", 0.15 + 0.4 * rng.random()), color="#1E3A8A", width=0.7)
    see.path([(1.2, 5.6), (1.2, 2.3), (8.8, 2.3), (8.8, 5.6)], width=1.3)
    see.path([(0.9, 5.6), (0.9, 6.3), (9.1, 6.3), (9.1, 5.6)], width=1.3)
    see.text((5, 1.5), "a blue salt", pos="center", color="muted")
    see.text((5, 0.6), "in a closed dish", pos="center", color="muted")
    o = (5, 5.1)
    near = ((2.8, 5.7), (7.2, 4.5), (3.7, 3.5), (6.3, 6.7))
    for p in near:
        plain(do, o, p, 0.8, 0.75)
        ball(do, p, "H2O", 0.8)
    for p in ((5.0, 8.2), (5.0, 2.1)):
        do.segment((5.0, 5.1 + (0.85 if p[1] > 5 else -0.85)), (5.0, p[1] - (0.6 if p[1] > 5 else -0.6)), width=0.9, dash="dashed")
        ball(do, p, "O", 0.6)
    centre(do, o, "Cu", 0.8)
    do.text((5, 0.6), "near and less near", pos="center", color="muted")
    symbols.label((5, 6.1), formula(r"[Cu(H_2O)_4]SO_4"), pos="center")
    symbols.label((5, 5.0), formula(r"\cdot H_2O"), pos="center")
    symbols.text((5, 3.0), "four water are held,", pos="center", color="muted")
    symbols.text((5, 2.1), "one stands apart", pos="center", color="muted")
