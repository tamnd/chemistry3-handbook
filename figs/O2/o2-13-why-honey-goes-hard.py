"""O2, Chapter 13, fig:sug-honey-hard. Honey before and after: glucose goes into crystals with one molecule of water each, and fructose stays."""

import numpy as np
from _o2_13 import CENTRE, GREY, HONEY, IN, OUT, arrow, page, polar, say, tint

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.0


def sugar(c, p, sides, colour, turn=0.0):
    """A small ring: six corners for glucose, five for fructose."""
    c.polygon([tuple(np.asarray(p) + 0.23 * polar(turn + 360 / sides * k)) for k in range(sides)], color=colour, width=1.3, fill=tint(colour, 0.6))


def drop(c, p):
    c.circle(p, 0.09, color=IN, width=0.7, fill=tint(IN, 0.7))


@figure("o2-13-why-honey-goes-hard", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two boxes. Before: brown six-cornered rings, green five-cornered rings and small blue drops of water lie mixed in yellow liquid. After: the brown rings stand in rows, each with one blue drop, and make two pale crystals. The green rings and the rest of the water stay in the liquid between them.")
def honey(c):
    page(c, FULL, H)
    for x0 in (0.1, 7.7):
        c.rounded_rect(x0, 1.45, x0 + 5.65, 7.0, 0.2, color=GREY, width=1.2, fill=tint(HONEY, 0.72), layer=FILL)
    rng = np.random.default_rng(11)
    kinds = [(6, OUT)] * 18 + [(5, CENTRE)] * 18 + [(0, IN)] * 26
    done = []
    for sides, colour in kinds:
        r = 0.3 if sides else 0.13
        for _ in range(4000):
            p = rng.uniform((0.45, 1.8), (5.4, 6.65))
            if all(np.hypot(*(p - q)) > r + s for q, s in done):
                break
        done.append((p, r))
        sugar(c, p, sides, colour, rng.uniform(0, 60)) if sides else drop(c, p)
    held = []
    for x, y in ((8.2, 4.35), (10.75, 2.0)):
        c.polygon([(x - 0.35, y - 0.35), (x + 2.05, y - 0.35), (x + 2.35, y + 1.85), (x - 0.05, y + 1.85)], color=GREY, width=1.0, fill="white")
        for j in range(3):
            for i in range(3):
                p = np.array([x + 0.12 + 0.68 * i + 0.1 * j, y + 0.68 * j])
                sugar(c, p, 6, OUT, 30)
                drop(c, p + (0.35, 0.24))
        held.append((x - 0.6, y - 0.6, x + 2.6, y + 2.1))
    done = []
    for sides, colour in [(5, CENTRE)] * 18 + [(0, IN)] * 8:
        r = 0.3 if sides else 0.13
        for _ in range(4000):
            p = rng.uniform((8.05, 1.8), (13.0, 6.65))
            if all(np.hypot(*(p - q)) > r + s for q, s in done) and not any(a < p[0] < d and b < p[1] < e for a, b, d, e in held):
                done.append((p, r))
                sugar(c, p, sides, colour, rng.uniform(0, 60)) if sides else drop(c, p)
                break
        else:
            raise ValueError("no room for all molecules")
    arrow(c, (5.95, 4.2), (7.5, 4.2), "months")
    say(c, 2.92, 1.05, "clear honey")
    say(c, 10.52, 1.05, "hard honey")
    for x, sides, colour, words in ((1.6, 6, OUT, "glucose"), (5.4, 5, CENTRE, "fructose"), (9.4, 0, IN, "water")):
        sugar(c, (x, 0.38), sides, colour, 30 if sides == 6 else 18) if sides else drop(c, (x, 0.38))
        say(c, x + 0.4, 0.38, words, pos="right")
