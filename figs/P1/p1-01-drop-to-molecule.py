"""P1, Chapter 1, fig:ato-drop-to-molecule. Four windows into a drop of water, each a hundred times narrower."""

import math

import numpy as np
from _p1_01 import GRAIN, MARK, NA

from chb.figlib import FULL, figure, tint

DROP = (6 * 0.050 / math.pi) ** (1 / 3) * 1e-2                     # m, the diameter of a ball of 0.050 mL
ROOM = (18.015 / 0.997 / NA) ** (1 / 3) * 1e-2                     # m, the edge of the room of one molecule
assert f"{DROP * 1e3:.1f}" == "4.6" and f"{ROOM * 1e9:.2f}" == "0.31"
assert f"{1.2742e7 / DROP * ROOM:.1f}" == "0.9"                    # m, a molecule in a drop as large as the Earth
WATER, W, GAP = tint(MARK, 0.88), 2.95, 0.42


def crowd(n, r, seed=4, rounds=1500):
    """Places of n molecules in a window of width W. They begin at random and push each other apart."""
    p = np.random.default_rng(seed).random((n, 2)) * (W - 2 * r) + r
    for _ in range(rounds):
        d = p[:, None] - p[None]
        dist = np.hypot(d[..., 0], d[..., 1]) + np.eye(n)
        over = np.maximum(2.14 * r - dist, 0) * (1 - np.eye(n))
        p = np.clip(p + 0.3 * (d / dist[..., None] * over[..., None]).sum(axis=1), r, W - r)
    return p


@figure("p1-01-drop-to-molecule", size=(FULL, 2.1), kind="particles",
        alt="Four square windows. The first, 4.6 millimetres wide, has a whole drop of water. The second, 46 micrometres, "
            "has a tiny grain in smooth water. In the third, 460 nanometres, the grain fills the window. The fourth, 4.6 "
            "nanometres, is full of molecules of water, about fifteen side by side.")
def drop_to_molecule(c):
    x = [k * (W + GAP) for k in range(4)]
    c.circle((x[0] + W / 2, W / 2), W / 2, fill=WATER, color=MARK, width=0.9)
    for k in (1, 2, 3):
        c.path([(x[k], 0), (x[k] + W, 0), (x[k] + W, W), (x[k], W)], closed=True, fill=WATER, color=None)
    size = 0.424e-6 / (DROP / 1e4) * W                             # the grain of Perrin in the third window
    c.circle((x[1] + W / 2 + 0.05, W / 2), size / 200, fill=GRAIN, color=GRAIN, width=0.4)
    c.circle((x[2] + W / 2, W / 2), size / 2, fill=tint(GRAIN, 0.35), color=None)
    c.text((x[1] + W / 2 - 0.1, W / 2 + 0.45), "a grain")
    c.text((x[2] + W / 2 - 0.1, W / 2), "the grain")
    n, step = round((DROP / 1e6 / ROOM) ** 2), ROOM / (DROP / 1e6) * W
    assert 210 < n < 225
    r, rnd = 0.36 * step, np.random.default_rng(9)
    for px, py in crowd(n, 0.5 * step):
        a = 2 * math.pi * rnd.random()
        for s in (-1, 1):
            b = a + s * math.radians(52.2)
            c.circle((x[3] + px + 0.95 * r * math.cos(b), py + 0.95 * r * math.sin(b)), 0.6 * r, fill="white", width=0.25)
        c.circle((x[3] + px, py), r, fill=tint("#C30503", 0.3), width=0.25)
    for k, words in enumerate(("4.6 mm", "46 µm", "460 nm", "4.6 nm")):
        if k:
            c.path([(x[k], 0), (x[k] + W, 0), (x[k] + W, W), (x[k], W)], closed=True, width=0.9)
            m = (x[k - 1] + W / 2 + 0.05 * (k == 2), W / 2) if k < 3 else (x[2] + 0.95 * W, 0.95 * W)
            for y in (0, W):
                c.segment(m, (x[k], y), color=MARK, width=0.5, dash="dashed")
        c.text((x[k] + W / 2, -0.35), words)
