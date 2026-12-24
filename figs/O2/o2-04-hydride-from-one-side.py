"""O2, Chapter 4, fig:gri-one-side-3d. Pyruvate with a hydride over the face that the ring of NADH covers, from the side and from the hydride."""

import math

import numpy as np
from _o2 import IN, page, tint
from _o2_04 import rec, say, slab

from chb import molecule as mo
from chb.figlib import FULL, figure, models

H = 2.75


def lying(places):
    """Pyruvate with its middle carbon atom at (0, 0, 0) and its flat part level. From above the way oxygen, COO, CH3 is clockwise, so the
    upper face is the *Re* face: a hydrogen atom that comes from there makes the *S* form, L-lactate. y is up and z comes to the reader."""
    p = np.asarray(places, float) - np.asarray(places[1], float)
    u = p[2] / np.linalg.norm(p[2])                      # to oxygen, the right of the page
    up = np.cross(p[3], u)
    up /= np.linalg.norm(up)
    q = np.stack([p @ u, p @ up, p @ np.cross(u, up)], axis=1)
    turn = [math.atan2(q[k, 2], q[k, 0]) for k in (2, 3, 0)]                          # z to the reader: the angle grows clockwise from above
    way = [(t - turn[0]) % (2 * math.pi) for t in turn]
    if not way[0] < way[1] < way[2]:
        raise ValueError("from above the three groups do not go round clockwise")
    return q


@figure("o2-04-hydride-from-one-side", size=(FULL, H), kind="molecule-3d",
        alt="Left a model of pyruvate that lies flat, with the ring of NADH as a plate above it and a hydride between them. An arrow goes from the hydride down to the middle carbon atom. Right the same "
            "molecule seen from the hydride: oxygen at the right, COO at the lower left, CH3 at the upper left, and a round arrow that goes clockwise.")
def one_side(c):
    page(c, FULL, H)
    m = rec("pyruvate")
    q = lying(mo.solid(m)[1])
    x, y, s = 3.7, 2.4, 0.9

    def at(tilt, x, y, p):
        v = models.view(np.asarray(p, float), 0, tilt)
        return x + s * v[0], y + s * v[1]

    def draw(tilt, x, y):
        v = models.view(q, 0, tilt)
        mid = (v.max(axis=0) + v.min(axis=0)) / 2
        models.molecule(c, m, 0, tilt, s, (x + s * mid[0], y + s * mid[1]), xyz=q)

    draw(28, x, y)
    slab(c, x, 6.3, 4.4, 0.75, IN, "ring of NADH", lean=0.55)
    h = at(28, x, y, (0, 2.9, 0))
    c.circle(h, 0.33, color=IN, width=1.1, fill=tint(IN, 0.8))
    c.label(h, r"\mathrm{H^-}", pos="center", color=IN)
    c.arrow((h[0], h[1] - 0.4), (h[0], h[1] - 1.45), color=IN, width=1.5)
    say(c, x, 0.3, "from the side", "mutedtext")
    x, y = 9.6, 3.55
    draw(90, x, y)
    r = 2.75
    t = np.linspace(math.radians(-18), math.radians(-98), 40)
    c.path([(x + r * math.cos(a), y + r * math.sin(a)) for a in t], color="#86198F", width=1.3, arrow="->")
    t = np.linspace(math.radians(-166), math.radians(-215), 40)
    c.path([(x + r * math.cos(a), y + r * math.sin(a)) for a in t], color="#86198F", width=1.3, arrow="->")
    say(c, x, 6.55, "seen from the hydride", "mutedtext")
    say(c, x, 0.3, "clockwise: O, COO, CH$_3$", "mutedtext")
