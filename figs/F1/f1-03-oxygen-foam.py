"""F1, Chapter 3, fig:bal-oxygen-foam. Hydrogen peroxide drops into permanganate in acid: the violet goes and oxygen comes off."""

import random

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them


@figure("f1-03-oxygen-foam", size=(FULL, 2.3), kind="apparatus",
        alt="Three conical flasks in a laboratory. The first holds a violet liquid. Into the second a dropper lets a clear liquid fall: the violet is "
            "paler, and gas bubbles rise. The third holds a liquid as clear as water, and a few last bubbles.")
def oxygen_foam(c):
    rng = random.Random(4)
    for k, (colour, words, n) in enumerate((("#9A4590", "(a) permanganate and acid", 0), ("#D2A9CC", "(b) peroxide drops in", 34),
                                            ("#E8F2F9", "(c) no colour is left", 7))):
        x = 16.0 * k
        p = ch.glass.conical_flask(c, (x, 0), 250, 110, colour)
        for _ in range(n):
            y = rng.uniform(0.6, p.level - 0.2)
            c.circle((x + rng.uniform(-2.6, 2.6), y), rng.uniform(0.12, 0.26), n=14, color="ink", width=0.5, fill="white")
        if k == 1:
            for i in range(9):
                c.circle((x - 2.5 + 0.63 * i, p.level + 0.12), 0.3, n=16, color="ink", width=0.5, fill="white")
            top = p.port("mouth")[1]
            c.path([(x - 0.18, top + 1.0), (x - 0.42, top + 2.0), (x - 0.42, top + 5.0), (x + 0.42, top + 5.0), (x + 0.42, top + 2.0),
                    (x + 0.18, top + 1.0)], closed=True, fill="white", width=0.9)
            c.path([(x - 0.7, top + 5.0), (x + 0.7, top + 5.0), (x + 0.55, top + 7.4), (x - 0.55, top + 7.4)], closed=True, fill="muted", width=0.9)
            for dy in (0.4, -2.0):
                c.circle((x, top + dy), 0.17, n=14, color="ink", width=0.5, fill="white")
        c.text((x, -1.3), words, pos="center")
        if k < 2:
            c.arrow((x + 6.6, 5), (x + 9.4, 5), width=1.2)
    c.segment((-5.5, -0.1), (37.5, -0.1), color="muted", width=0.8)
