"""O1, Chapter 5, fig:trn-bent-bonds. The clouds of a straight C-C bond, and of the three bent bonds of cyclopropane."""

import math

import numpy as np
from _o1_05r import COLD, DEAR, page, tint, unit, words

from chb.figlib import FULL, figure

H = 2.15
INNER = 104                                 # the angle between the two clouds of one carbon atom
SIDE = 2.35


def lobe(c, p, d, length, wide):
    """A drop from the atom p along d."""
    d = unit(d)
    n = np.array([-d[1], d[0]])
    t = np.linspace(0, 2 * math.pi, 48)
    pts = [p + length * (1 - math.cos(a)) / 2 * d + wide * math.sin(a) * math.sin(a / 2) ** 1.2 * n for a in t]
    c.path(pts, closed=True, fill=tint(COLD, 0.72), color=COLD, width=0.8)


def atom(c, p):
    c.circle(p, 0.13, n=24, color="ink", fill="ink")


@figure("o1-05-bent-bonds", size=(FULL, H), aspect="auto", kind="orbital",
        alt="On the left two carbon atoms of ethane: two drops of charge meet on the straight line between the atoms. On the right "
            "the triangle of cyclopropane: at each carbon atom two drops open by 104 degrees, wider than the corner of 60, so that they "
            "meet outside the lines between the atoms.")
def bent_bonds(c):
    page(c, FULL, H)
    a, b = np.array([1.7, 3.0]), np.array([1.7 + SIDE, 3.0])
    c.segment(a, b, color="muted", width=0.9, dash="dashed")
    lobe(c, a, b - a, 1.5, 0.42), lobe(c, b, a - b, 1.5, 0.42)
    atom(c, a), atom(c, b)
    words(c, 2.9, 1.1, "ethane: the clouds meet")
    words(c, 2.9, 0.6, "on the line")
    o = np.array([9.6, 2.75])
    r = SIDE / math.sqrt(3)
    p = [o + r * np.array([math.cos(math.radians(90 - 120 * k)), math.sin(math.radians(90 - 120 * k))]) for k in range(3)]
    for k in range(3):
        c.segment(p[k], p[(k + 1) % 3], color="muted", width=0.9, dash="dashed")
    for k in range(3):
        out = math.atan2(*(o - p[k])[::-1])
        for s in (1, -1):
            t = out + s * math.radians(INNER / 2)
            lobe(c, p[k], (math.cos(t), math.sin(t)), 1.55, 0.42)
    for q in p:
        atom(c, q)
    for deg, rr, ink, name in ((60, 0.62, DEAR, r"$60^\circ$"),):
        t = np.radians(np.linspace(-90 - deg / 2, -90 + deg / 2, 20))
        c.path([p[0] + rr * np.array([math.cos(v), math.sin(v)]) for v in t], color=ink, width=1.0)
        c.text(p[0] + (0, -0.95), name, color=ink)
    words(c, 9.6, 1.1, "cyclopropane: the clouds meet")
    words(c, 9.6, 0.6, "outside the line")
