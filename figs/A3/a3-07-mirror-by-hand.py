"""A3, Chapter 7, fig:ift-mirror-by-hand. The mirror has gone 1.25 micrometres, one wave is a quarter late, and half of the light arrives."""

import numpy as np
from _a3_07 import (
    BEAM,
    ONE,
    TWO,
    bright,
    curve,
    foothold,
    frame,
    line,
    mirror,
    page,
    say,
    tint,
)
from chb.figlib import FULL, figure


@figure("a3-07-mirror-by-hand", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A mirror on a scale stands at 1.25 micrometres. Below it are two waves of 10 micrometres; the second is late by 2.5 micrometres. On the right a bar shows that half of the light arrives.")
def mirror_by_hand(c):
    page(c, FULL, 2.9)
    way = 1.25
    g = frame(c, (0, 10), (0, 1), (1.0, 5.6, 9.6, 6.6))
    foothold(c, g, (0, 2, 4, 6, 8, 10))
    say(c, 9.85, 5.6, "way of the mirror,", pos="right", small=True, hue="muted")
    say(c, 9.85, 5.2, "micrometres", pos="right", small=True, hue="muted")
    mirror(c, g(way, 0)[0], 6.15, 0.95)
    c.arrow((g(way, 0)[0] + 0.45, 6.15), (g(way, 0)[0] + 1.5, 6.15), color="ink", width=1.1)
    for y, late, hue, words in ((3.7, 0, ONE, "from the mirror that stands"), (1.65, 2 * way, TWO, "from the mirror that moves")):
        h = frame(c, (0, 30), (-1, 1), (1.0, y - 0.6, 9.6, y + 0.6))
        line(c, h, 0, 0, 30, 0)
        curve(c, h, lambda t, s=late: np.cos(2 * np.pi * (t - s) / 10), hue, 1.7)
        say(c, 9.6, y + 0.88, words, pos="left", small=True, hue=hue)
        c.segment((h(10 + late, 0)[0], y - 0.6), (h(10 + late, 0)[0], y + 0.75), color=hue, width=0.9, dash="dashed")
    x0, x1 = h(10, 0)[0], h(12.5, 0)[0]
    c.segment((x0, 0.75), (x0, 3.1), color=ONE, width=0.9, dash="dashed")
    c.arrow((x0, 0.8), (x1, 0.8), color="ink", width=1.0)
    say(c, x1 + 0.15, 0.8, "late by 2.5 micrometres (not the scale above)", pos="right", small=True)
    share = float(bright(1000, 2e-4 * way))
    c.polygon([(11.2, 1.0), (12.2, 1.0), (12.2, 1.0 + 3.0 * share), (11.2, 1.0 + 3.0 * share)], fill=tint(BEAM, 0.5), color=None, width=0)
    c.polygon([(11.2, 1.0), (12.2, 1.0), (12.2, 4.0), (11.2, 4.0)], fill=None, color="ink", width=1.1)
    say(c, 11.7, 4.35, "light", small=True)
    say(c, 12.4, 4.0, "all", pos="right", small=True, hue="muted")
    say(c, 12.4, 1.0 + 3 * share, "half", pos="right", small=True)
    say(c, 12.4, 1.0, "none", pos="right", small=True, hue="muted")
