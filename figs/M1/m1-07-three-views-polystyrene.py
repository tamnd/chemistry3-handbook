"""M1, Chapter 7: three views polystyrene."""

import numpy as np
from _m1_07 import GREY, ONE, brackets, page, tint, unit, wave, words

from chb.figlib import FULL, figure, molecules


H = 2.0


@figure("m1-07-three-views-polystyrene", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three pictures side by side. Left a clear cup. Middle a piece of a chain as a zigzag with five rings, one at every second carbon atom, and a wavy "
            "line at both ends. Right the unit CH2 and CH with a ring, between two brackets, with the letter n.")
def views(c):
    page(c, FULL, H)
    for x, t in ((1.7, "a cup"), (6.55, "a piece of one chain"), (11.95, "the short formula")):
        words(c, x, 0.35, t, "mutedtext")
    a, b, y0, y1 = 0.75, 1.0, 1.1, 4.2
    m = 1.7
    c.polygon([(m - a, y0), (m + a, y0), (m + b, y1), (m - b, y1)], fill=tint(ONE, 0.93), color="ink", width=1.1)
    c.path([(m - b + 0.18, y1 - 0.25), (m - a + 0.16, y0 + 0.25)], color="white", width=2.6)
    t = np.linspace(0, 2 * np.pi, 60)
    c.path([(m + b * np.cos(s), y1 + 0.2 * np.sin(s)) for s in t], color="ink", width=1.1, closed=True, fill="white")
    for k in (1, 2, 3):
        y = y0 + 0.75 * k
        r = a + (b - a) * (y - y0) / (y1 - y0)
        c.path([(m + r * np.cos(s), y + 0.16 * np.sin(s)) for s in np.linspace(np.pi, 2 * np.pi, 30)], color=GREY, width=0.6)
    s, x = 0.56, 3.55
    places = [(x + s * k, 2.6 + (0.34 if k % 2 else 0)) for k in range(12)]
    c.path(places, color="ink", width=0.9)
    wave(c, places[0], places[1])
    wave(c, places[-1], places[-2])
    r = 0.44
    for k in range(1, 12, 2):
        px, py = places[k]
        if k == 11:
            break
        c.segment((px, py), (px, py + 0.5), color="ink", width=0.9)
        ring = [(px + r * np.sin(np.pi * j / 3), py + 0.5 + r - r * np.cos(np.pi * j / 3)) for j in range(6)]
        c.path(ring, color="ink", width=0.9, closed=True)
        c.circle((px, py + 0.5 + r), 0.24, n=40, color="ink", width=0.7)
    unit(c, molecules.structure("structures/styrene.yaml"), (11.9, 1.9), n="", bond=0.72)
    brackets(c, 10.85, 0.95, 12.95, 4.45, "n")
