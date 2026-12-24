"""B1, Chapter 5, fig:fld-inside. Ubiquitin (1UBQ): the path of the chain and the oily side chains near the centre."""

import numpy as np
from _b1 import OILY, PLUS, POLAR, STRUT, page, tint
from _b1_05 import tube, turned, ubiquitin
from chb.figlib import FULL, figure

COLOURS = "real"
TURN, TILT, SCALE = 0, 0, 0.215
X, Y = 6.7, 3.75
INNER = (43, 67, 26, 5, 30, 27, 69, 50, 41, 23, 15, 3, 56, 17, 61, 13, 44)      # the 17 side chains nearest to the centre
OTHER = {27: ("lysine 27", PLUS), 41: ("glutamine 41", POLAR)}


@figure("b1-05-oily-inside", size=(FULL, 3.0), kind="molecule-3d",
        alt="The path of ubiquitin as a grey tube around a heap of ochre balls. The balls are the atoms of 15 oily side chains, and they fill the middle. Two side chains near them are not oily: lysine 27 and glutamine 41, "
            "drawn in blue and green.")
def draw(c):
    page(c, FULL, 3.0)
    ca, side, far, _ = ubiquitin()
    assert set(sorted(range(1, 77), key=lambda k: far[k - 1])[:17]) == set(INNER)
    parts, tags = [], {}
    balls = [(n, name, a, p) for (n, name), atoms in side.items() if n in INNER for a, p in atoms.items() if a not in ("N", "C", "O", "CA")]
    depth = [turned(p, TURN, TILT)[2] for *_, p in balls]
    low, high = min(depth), max(depth)
    for (n, _, _, p), z in zip(balls, depth):
        a, b, _ = turned(p, TURN, TILT)
        colour = OTHER[n][1] if n in OTHER else OILY
        near = (z - low) / (high - low)
        q = np.array([X + SCALE * a, Y + SCALE * b])
        parts.append((z, lambda q=q, colour=colour, near=near: (
            c.circle(q, 0.3, n=36, fill=tint(colour, 0.68 - 0.4 * near), color=colour, width=0.7),
            c.circle(q + (-0.09, 0.1), 0.06, n=16, fill="white", color=None))))
        if n in OTHER and z > tags.get(n, (-99, q))[0]:
            tags[n] = z, q
    on = tube(c, ca, X, Y, TURN, TILT, SCALE, colour="#4B5563", width=3.4, extra=parts)
    for n, place in ((27, (10.3, 2.9)), (41, (10.3, 4.1))):
        c.segment((place[0] - 0.05, place[1]), tags[n][1], color="ink", width=0.7)
        c.text(place, STRUT + OTHER[n][0], pos="right", gap=2)
    for k, words, place in ((1, "amino end, 1", (3.0, 2.0)), (76, "acid end, 76", (10.3, 6.0))):
        s = 1 if place[0] < X else -1
        c.segment((place[0] + 0.05 * s, place[1]), on(ca[k - 1])[:2], color="muted", width=0.7)
        c.text(place, STRUT + words, pos="left" if s > 0 else "right", gap=2)
