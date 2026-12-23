"""O1, Chapter 5, fig:trn-steric. The two nearest hydrogen atoms of the ends of butane, drawn at their full size."""

import numpy as np
from _o1_05 import DEAR, chain, page, words

from chb.figlib import FULL, figure, tint

COLOURS = "real"
H, RADIUS, SCALE = 2.2, 1.20, 0.72                 # the radius of a hydrogen atom that is not bonded to its neighbour, in ångströms
BONDS = ((0, 1), (1, 2), (2, 3), *((0, k) for k in (4, 5, 6)), (1, 7), (1, 8), (2, 9), (2, 10), *((3, k) for k in (11, 12, 13)))


def nearest(xyz):
    return min((round(float(np.linalg.norm(xyz[i] - xyz[j])), 6), i, j) for i in (4, 5, 6) for j in (11, 12, 13))


def lens(p, q, r):
    """The area that two circles of radius r about p and q have in common."""
    d = np.linalg.norm(q - p)
    t = np.arccos(d / 2 / r)
    u = np.arctan2(*(q - p)[::-1])
    one = [p + r * np.array([np.cos(a), np.sin(a)]) for a in np.linspace(u - t, u + t, 30)]
    two = [q - r * np.array([np.cos(a), np.sin(a)]) for a in np.linspace(u - t, u + t, 30)]
    return one + two


@figure("o1-05-steric-as-overlap", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Butane at the turn angles 180, 60 and 0 degrees, each with the two nearest hydrogen atoms of its ends drawn as spheres "
            "of radius 1.20 ångströms. At 180 degrees the spheres are far from each other. At 60 and at 0 degrees they overlap.")
def steric(c):
    page(c, FULL, H)
    for x, turn, name in ((2.45, 180, "anti"), (7.2, 60, "gauche"), (11.4, 0, "eclipsed")):
        xyz = chain([turn])
        gap, i, j = nearest(xyz)
        ex = (xyz[j] - xyz[i]) / gap
        ey = xyz[[i, j]].mean(0) - xyz[:4].mean(0)
        if turn == 180:
            ey = xyz[1] - xyz[0]
        ey = ey - np.dot(ey, ex) * ex
        ey = ey / np.linalg.norm(ey)
        flat = SCALE * np.stack([(xyz - xyz[[i, j]].mean(0)) @ ex, (xyz - xyz[[i, j]].mean(0)) @ ey], axis=1)
        flat = flat + np.array([x, 3.35 if turn == 180 else 4.1])
        depth = (xyz @ np.cross(ex, ey))
        p, q = flat[i], flat[j]
        for s in (p, q):
            c.circle(s, SCALE * RADIUS, fill=tint(DEAR, 0.85), color=DEAR, width=0.9)
        if gap < 2 * RADIUS:
            c.path(lens(p, q, SCALE * RADIUS), closed=True, fill=tint(DEAR, 0.35), color=None)
        for a, b in BONDS:
            c.segment(flat[a], flat[b], color="ink" if max(a, b) < 4 else "muted", width=1.6 if max(a, b) < 4 else 1.0)
        for n in sorted(range(14), key=lambda m: depth[m]):
            c.circle(flat[n], 0.17 if n < 4 else 0.1, fill="#41444B" if n < 4 else "white", color="ink", width=0.8)
        words(c, x, 0.45, f"{name}: {gap:.2f} Å")
