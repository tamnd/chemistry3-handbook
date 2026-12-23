"""O1, Chapter 13, fig:oxy-ring-turn. Oxirane and oxolane to one scale, the still picture of interactive/ring-of-three-turn. The places of the
atoms come from the records; the bent bonds of the small ring are a model."""

import math

import numpy as np
from _o1_13 import OUT, lines, page, record, words

from chb import molecule as mo
from chb.figlib import FULL, figure, models

H = 2.5
SCALE, BULGE = 1.05, 0.14           # centimetres and angstroms


def angles(name, ring):
    p = np.array(mo.solid(record(name))[1])
    out = []
    for k, i in enumerate(ring):
        u, v = p[ring[k - 1]] - p[i], p[ring[(k + 1) % len(ring)]] - p[i]
        out.append(math.degrees(math.acos(u @ v / np.linalg.norm(u) / np.linalg.norm(v))))
    return out


SMALL, LARGE = angles("oxirane", [0, 1, 2]), angles("oxolane", [0, 1, 2, 3, 4])
assert 57 < min(SMALL) and max(SMALL) < 64 and 99 < min(LARGE) and max(LARGE) < 112


@figure("o1-13-ring-of-three-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Two molecules as balls and sticks to one scale. Left: oxirane, a ring of three, with bent bonds that bulge out of the triangle and angles near 60 degrees. Right: oxolane, a "
            "ring of five with straight bonds and angles from 102 to 108 degrees.")
def ring_of_three_turn(c):
    page(c, FULL, H)
    turn, tilt, at = 25.0, -15.0, (3.2, 3.6)
    mol = record("oxirane")
    full, places = mo.solid(mol)
    p = np.array(places)
    put = lambda q: tuple(models._place(q, turn, tilt, at, SCALE)[0])
    mid = p[:3].mean(axis=0)
    t = np.linspace(0.2, 0.8, 30)
    parts = models.pieces(c, mol, turn, tilt, SCALE, at)
    parts = [q for k, q in enumerate(parts) if k >= len(full.bonds) or max(full.bonds[k].a, full.bonds[k].b) > 2]
    assert all(b.order == 1 for b in full.bonds)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        m = (p[i] + p[j]) / 2
        out = (m - mid) / np.linalg.norm(m - mid)
        bow = p[i] + t[:, None] * (p[j] - p[i]) + (4 * BULGE * t * (1 - t))[:, None] * out
        parts.append((-9, lambda i=i, j=j: c.segment(put(p[i]), put(p[j]), color="muted", width=0.7, dash="dashed")))
        parts.append((float(models.view(m, turn, tilt)[2]), lambda bow=bow: c.polyline([put(q) for q in bow], color=OUT, width=2.6)))
    c.fixed = 1.0
    models._paint(parts)
    models.molecule(c, record("oxolane"), 25.0, 20.0, SCALE, (9.9, 3.75))
    words(c, 3.2, 0.75, "oxirane")
    words(c, 9.9, 0.75, "oxolane")
    words(c, 3.2, 0.25, f"angles {min(SMALL):.0f} to {max(SMALL):.0f}°", "mutedtext")
    words(c, 9.9, 0.25, f"angles {min(LARGE):.0f} to {max(LARGE):.0f}°", "mutedtext")
    lines(c, 5.9, 4.6, ["bent bonds,", "a model"], OUT)

