"""M1, Chapter 7: branch by a bite."""

import numpy as np
from _m1_07 import ONE, page, scheme, wave, way, words

from chb.figlib import FULL, figure


H = 2.4


@figure("m1-07-branch-by-a-bite", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: the end of a chain is bent to a ring, and its first carbon atom with a dot takes a hydrogen atom from the fifth one. Middle: the dot is at the "
            "fifth carbon atom, and the four others hang there as a short branch. Right: the chain has gone on from the fifth carbon atom, with the branch "
            "of four carbon atoms on its back.")
def bite(c):
    page(c, FULL, H)
    name = "polyethylene-end-bites"
    d, at = scheme(c, name, 1, 0.35, 3.3, bond=0.8, rest=(7,), letters=(1,), glow=(1,))
    middle = np.mean([at(k) for k in (1, 2, 3, 4, 5)], axis=0)
    for k in (1, 2, 3, 4, 5):
        u = (at(k) - middle) / np.linalg.norm(at(k) - middle) if k < 5 else np.array([-0.95, 0.1])
        words(c, *(at(k) + (0.65 if k == 1 else 0.3) * u), str(k), "mutedtext")
    x = way(c, d.box[2] + 0.55, 3.2, 0.8)
    e, to = scheme(c, name, 2, x + 0.45, 3.2, bond=0.72, rest=(7,), glow=(5,))
    for k in (1, 2, 3, 4):
        words(c, to(k)[0] + (0.26 if k in (2, 4) else -0.28), to(k)[1], str(k), "mutedtext")
    x = way(c, e.box[2] + 0.4, 3.2, 0.8)
    s = 0.58
    places = [(x + 0.4 + s * k, 1.75 + 0.36 * (k % 2)) for k in range(8)]
    c.path(places, color="ink", width=0.9)
    wave(c, places[0], places[1])
    wave(c, places[-1], places[-2])
    a = places[3]
    limb = [a, (a[0], a[1] + 0.72), (a[0] + s, a[1] + 1.08), (a[0] + s, a[1] + 1.8), (a[0] + 2 * s, a[1] + 2.16)]
    c.path(limb, color=ONE, width=1.4)
    words(c, a[0] + s, 0.75, "the chain goes on")
    words(c, a[0] + s, 4.75, "short branch", ONE)
    words(c, d.box[0] + 1.3, 5.55, "bite", "mutedtext")
    words(c, to(5)[0] + 0.1, 5.55, "electron on the back", "mutedtext")
