"""O2, Chapter 5, fig:acy-intermediate-turn. Flat, tetrahedral, flat: three moments, the still picture of interactive/intermediate-turn."""

import math

import numpy as np
from _o2_05 import FILL, IN, OUT, page, words

from chb.figlib import FULL, MARK, figure, models, tint

H = 2.7
UP = np.array([0.0, 1.0, 0.0])
TETRA = math.degrees(math.acos(-1 / 3))
TURN, TILT = 10, 30


def places(p):
    """The three old neighbours O, R and Z and the partner N round the carbon atom, at p = 0 (flat), 1 (tetrahedral) and 2 (flat again), and all between."""
    def round_(axis, flat, theta):
        t = math.radians(theta)
        return math.cos(t) * axis + math.sin(t) * flat
    low = [np.array([math.cos(math.radians(a)), 0.0, math.sin(math.radians(a))]) for a in (0, 120, 240)]
    here = min(p, 1)
    old = [round_(UP, e, 90 + (TETRA - 90) * here) for e in low]
    out = {"O": old[0], "R": old[1], "Z": old[2], "N": UP}
    if p > 1:
        z = old[2]
        for k in "ORN":
            e = out[k] - (out[k] @ z) * z
            out[k] = round_(z, e / np.linalg.norm(e), TETRA + (90 - TETRA) * (p - 1))
    far = {"O": 1.3, "R": 1.45, "N": 1.45 + 1.15 * (1 - here), "Z": 1.45 + 1.15 * max(p - 1, 0)}
    return {k: far[k] * out[k] for k in out}


def angle(a, b):
    return math.degrees(math.acos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))


INK = {"O": "#B91C1C", "R": "#4B5563", "Z": OUT, "N": IN, "C": "#0F6868"}
NAME = {"O": "O", "R": "R", "Z": "OR", "N": "OH", "C": "C"}


@figure("o2-05-intermediate-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Three drawings with balls, seen a little from above. Left: the carbon atom lies in one plane with O, R and OR, 120 degrees between them, and OH stands above it with a "
            "dashed line. Middle: four single bonds, the three old neighbours have bent down, 109.5 degrees. Right: O, R and OH lie in one plane with the carbon atom, 120 degrees, "
            "and OR is on its way out with a dashed line.")
def three(c):
    page(c, FULL, H)
    s = 0.95
    for x, p, title in ((2.3, 0, "flat, and OH comes"), (6.9, 1, "tetrahedral"), (11.6, 2, "flat again, OR goes")):
        spot = places(p) | {"C": np.zeros(3)}
        see = {k: models.view(v, TURN, TILT) for k, v in spot.items()}
        at = {k: np.array([x, 3.35]) + s * v[:2] for k, v in see.items()}
        loose = {0: "N", 2: "Z"}.get(p)
        for k in sorted((k for k in see if k != "C"), key=lambda k: see[k][2]):
            near = see[k][2] > 0
            layer = MARK if near else FILL
            d = (at[k] - at["C"]) / np.linalg.norm(at[k] - at["C"])
            n = np.array([-d[1], d[0]]) * 0.06
            if k == loose:
                c.segment(at["C"], at[k], color=INK[k], width=1.1, dash="dashed", layer=layer)
            elif k == "O" and p != 1:
                for sign in (-1, 1):
                    c.segment(at["C"] + sign * n, at[k] + sign * n, color="ink", width=1.4, layer=layer)
            else:
                c.segment(at["C"], at[k], color="ink", width=1.6, layer=layer)
        for k in sorted(see, key=lambda k: see[k][2]):
            r = 0.3 if k == "C" else 0.36
            c.circle(at[k], r, n=60, fill=tint(INK[k], 0.8), color=INK[k], width=1.1, layer=MARK)
            t = r"$\mathrm{O^-}$" if k == "O" and p == 1 else NAME[k]
            words(c, *at[k], t, INK[k])
        deg = angle(spot["O"], spot["R"])
        assert abs(deg - (TETRA if p == 1 else 120)) < 1e-9
        words(c, x, 0.98, title)
        words(c, x, 0.45, f"O, C, R: {deg:.1f}°" if p == 1 else f"O, C, R: {deg:.0f}°", "muted")
    for x in (4.45, 8.75):
        c.path([(x, 3.35), (x + 0.6, 3.35)], width=1.2, arrow="->")
