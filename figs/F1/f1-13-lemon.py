"""F1, Chapter 13, fig:num-lemon. A glass of lemon juice that foams, a spoon of baking soda, and a strip of indicator paper."""

import math
import random

from chb.figlib import FULL, figure, tint

JUICE, FOAM = "#E8D36B", "#FBF6DC"
STRIP = ("#C0392B", "#DD7A32", "#E3B93A", "#A9B84A", "#5E9A54", "#3B7F78")


@figure("f1-13-lemon", size=(FULL, 2.9), kind="drawing",
        alt="On the left half a lemon and a spoon with white powder. In the middle a tall glass that is one third full of yellow "
            "juice, with foam up to two thirds. On the right a strip of indicator paper beside a scale of six colours from "
            "red, pH 1, to green, pH 6.")
def lemon(c):
    rng = random.Random(13)
    # the glass
    c.polygon([(8.05, 0.2), (11.55, 0.2), (11.75, 2.9), (7.85, 2.9)], fill=JUICE, color="none", width=0)
    c.polygon([(7.85, 2.9), (11.75, 2.9), (11.92, 5.2), (11.2, 5.5), (10.3, 5.25), (9.5, 5.55), (8.5, 5.3), (7.68, 5.2)],
              fill=FOAM, color="none", width=0)
    for _ in range(70):
        x, y = rng.uniform(8.1, 11.5), rng.uniform(3.05, 5.05)
        c.circle((x, y), rng.uniform(0.08, 0.2), width=0.5, color="#B79F3C", fill="white")
    for _ in range(16):
        c.circle((rng.uniform(8.4, 11.2), rng.choice((0.6, 0.85, 2.3, 2.6)) + rng.uniform(-0.1, 0.1)), 0.07, width=0.5, color="#9A8427", fill="white")
    c.path([(7.4, 8.0), (8.0, 0.0), (11.6, 0.0), (12.2, 8.0)], width=1.4)
    # half a lemon
    c.circle((2.2, 1.5), 1.5, width=1.0, fill="#E9C93A")
    c.circle((2.2, 1.5), 1.32, width=0.5, fill="#FBF3CF", color="#C9AF3A")
    for k in range(9):
        a0, a1 = math.radians(40 * k + 4), math.radians(40 * k + 36)
        pts = [(2.2 + 0.16 * math.cos((a0 + a1) / 2), 1.5 + 0.16 * math.sin((a0 + a1) / 2))]
        pts += [(2.2 + 1.16 * math.cos(a0 + (a1 - a0) * t / 6), 1.5 + 1.16 * math.sin(a0 + (a1 - a0) * t / 6)) for t in range(7)]
        c.polygon(pts, fill="#F0DC73", color="#C9AF3A", width=0.4)
    # the spoon with soda, held over the glass
    c.path([(1.2, 8.6), (5.6, 7.35)], width=3.2, color="#8A8F94")
    c.polygon([(5.5, 7.35), (5.9, 6.75), (6.8, 6.5), (7.6, 6.75), (7.8, 7.2)], fill="#B9BEC3", color="ink", width=0.8)
    c.polygon([(5.75, 7.32), (6.2, 7.75), (6.8, 7.85), (7.3, 7.6), (7.65, 7.22)], fill="white", color="ink", width=0.7)
    # the strip and its scale
    c.polygon([(14.2, 3.4), (14.75, 3.4), (14.75, 8.2), (14.2, 8.2)], fill="#FBFAF4", color="ink", width=0.8)
    c.polygon([(14.2, 3.4), (14.75, 3.4), (14.75, 4.7), (14.2, 4.7)], fill=STRIP[1], color="ink", width=0.8)
    for k, colour in enumerate(STRIP):
        y = 7.35 - 1.05 * k
        c.polygon([(16.2, y), (17.4, y), (17.4, y + 0.85), (16.2, y + 0.85)], fill=colour, color="ink", width=0.5)
        c.text((17.8, y + 0.42), str(k + 1), pos="right", gap=0)
    c.text((16.8, 8.75), "pH", pos="center")
    c.text((2.2, 3.7), "lemon", pos="center")
    c.text((1.0, 9.2), "baking soda, one spoon after the other", pos="right", gap=0)
    c.text((9.8, 1.6), "juice", pos="center")
    c.helper((11.6, 4.3), (12.6, 4.3))
    c.text((12.5, 4.95), "foam:", pos="right", gap=0)
    c.text((12.5, 4.3), "$\\mathrm{CO_2}$", pos="right", gap=0)
    c.text((14.47, 2.8), "indicator paper", pos="center")
    c.view(0.4, 19.0, -0.2, 9.6)
