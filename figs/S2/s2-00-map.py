"""S2, Front matter, fig:s2-map. Eleven doors and a dashed way from door to door."""

import numpy as np
from _s2 import _s1, page
from _s2_00 import CM, INK, Art, droplet, fit, small
from _s2_03 import ice
from _s2_11 import way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-00-map", size=(FULL, 3.6), kind="drawing",
        alt="Eleven doors in three rows, and a dashed way goes from door to door. Behind them are a puddle, a block of ice in its water, ice with "
            "the shape of a star, an iceberg, a cloud, a wet can, a clear box with drops under its lid, a snowflake, a hill of water, an apple, and "
            "the Earth in a ring of arrows. At the end of the way stands the drop with its smile.")
def map(c):
    page(c, FULL, 3.6)
    a, h = Art(c), CM * 3.6
    _s1.ground(c, 0.05, 0.05, 13.4, h - 0.05, wall="#FFF6E3")
    rows, w = 3, 2.55
    place = [(0.5 + 3.32 * (i if j != 1 else 3 - i), h - 2.95 - 2.95 * j) for j in range(rows) for i in range(4)]
    names = ("puddle", "melt", "star", "iceberg", "cloud", "condense", "rain", "snowflake", "hill", "apple", "cycle")
    colours = ("#FDEBD0", "#E3F0FA", "#E9F4E4", "#FBE6EE")
    foot = [np.array([x + w / 2, y - 0.17]) for x, y in place]
    turns = []
    for k in range(11):
        p, q = foot[k], foot[k + 1]
        if abs(p[1] - q[1]) < 0.01:
            d = 1 if q[0] > p[0] else -1
            way(c, [p + (0.45 * d, 0), q - (0.45 * d, 0)], dashed=True, width=2.6, head=0.17)
        else:
            turns.append(p)
    for k, (x, y) in enumerate(place[:11]):
        t = np.linspace(0, np.pi, 30)
        arch = [(x, y), (x + w, y), *[(x + w / 2 + w / 2 * np.cos(u), y + 1.75 + 0.8 * np.sin(u)) for u in t]]
        a.shape(arch, colours[k % 4], "#7A4B22", 3.2)
        b = (x + 0.42, y + 0.18, x + w - 0.42, y + 1.72)
        if names[k] == "star":
            fit(c, b, lambda q: ice(q, "star"))
        else:
            small(c, b, names[k])
        a.dot((x + w / 2, y + 2.1), 0.3, INK, None)
        c.text((x + w / 2, y + 2.1), rf"\textbf{{{k + 1}}}", color="white", size="large")
    for p in turns:
        way(c, [p + (0, 0.14), p - (0, 0.3)], width=2.6, head=0.17)
    x, y = place[11]
    droplet(Art(c, (x + w / 2, y + 0.85)), 0.72)
