"""O1, Chapter 12, fig:rad-gomberg. The story of 1900: what was looked for, what was seen, and the word that was printed."""

import numpy as np
from _o1_12 import arrow, page, put, skeletal, words

from chb.figlib import FULL, figure

H = 2.35


def flask(c, x, y, colour, air=False):
    c.polygon([(x - 0.92, y + 0.06), (x + 0.92, y + 0.06), (x + 0.5, y + 1.3), (x - 0.5, y + 1.3)], fill=colour, color=None)
    c.path([(x - 0.22, y + 2.5), (x - 0.22, y + 1.95), (x - 0.98, y + 0.1), (x - 0.9, y), (x + 0.9, y), (x + 0.98, y + 0.1), (x + 0.22, y + 1.95),
            (x + 0.22, y + 2.5)], color="ink", width=1.1)
    if air:
        arrow(c, (x + 0.75, y + 3.0), (x + 0.08, y + 2.35), "muted")
    else:
        c.polygon([(x - 0.24, y + 2.3), (x + 0.24, y + 2.3), (x + 0.28, y + 2.75), (x - 0.28, y + 2.75)], fill="#8B95A1", color="ink", width=0.8)


@figure("o1-12-gomberg-1900", size=(FULL, H), aspect="auto", kind="story",
        alt="Three pictures. First: the molecule he looked for, two carbon atoms with three benzene rings each. Second: a closed flask with a "
            "yellow solution. Third: a flask that is open to the air, with a solution without colour. The drawing of one carbon with three "
            "rings and one dot stands beside the yellow flask.")
def gomberg(c):
    page(c, FULL, H)
    for x, _, t in ((2.2, 0, "what he looked for"), (7.1, 0, "what he had"), (12.0, 0, "with air")):
        words(c, x, 0.45, t)
    # what he looked for: two carbons with three rings each, as rounds
    for s in (-1, 1):
        p = (2.2 + 0.55 * s, 3.2)
        for a in (90, 90 - 75 * s, -90):
            q = (p[0] + 1.05 * np.cos(np.radians(a)), p[1] + 1.05 * np.sin(np.radians(a)))
            hexagon(c, q, 0.48)
            c.segment(p, (p[0] + 0.57 * np.cos(np.radians(a)), p[1] + 0.57 * np.sin(np.radians(a))), color="ink", width=1.0)
    c.segment((1.65, 3.2), (2.75, 3.2), color="ink", width=1.6)
    flask(c, 6.0, 1.25, "#F6D860")
    d = put(c, lambda cc, p: skeletal(cc, "triphenylmethyl-radical", p, bond=0.55), 7.1, 3.15)
    flask(c, 12.0, 1.25, "#EEF3F7", air=True)
    words(c, 12.7, 4.6, "air", "mutedtext")
    arrow(c, (10.3, 2.4), (10.8, 2.4), "muted")


def hexagon(c, p, r):
    a = np.radians(np.arange(30, 390, 60))
    c.polygon([(p[0] + r * np.cos(t), p[1] + r * np.sin(t)) for t in a], fill="white", color="ink", width=0.9)
    q = [(p[0] + 0.72 * r * np.cos(t), p[1] + 0.72 * r * np.sin(t)) for t in a]
    for k in (0, 2, 4):
        c.segment(q[k], q[k + 1], color="ink", width=0.8)
