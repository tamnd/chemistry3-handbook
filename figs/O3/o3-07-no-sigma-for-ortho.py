"""O3, Chapter 7, fig:ham-no-ortho. Flat nitrobenzoic acids with the real sizes of the atoms: only in ortho the two groups touch."""

import math

import numpy as np
from _o3_07 import FULL, GREY, OUT, PULL, RICH, figure, page, say, tint

SIZE = {"C": 1.70, "H": 1.10, "N": 1.55, "O": 1.52}       # van der Waals radii in angstrom
TONE = {"C": GREY, "H": "#CBD5E1", "N": PULL, "O": RICH}
K = 0.40                                                 # centimetres for one angstrom


def way(deg):
    a = math.radians(deg)
    return np.array([math.cos(a), math.sin(a)])


def acid(place):
    """The atoms of the flat molecule in angstrom: (symbol, place, part). The acid group stands above."""
    atoms, guest = [], {"ortho": 30, "meta": -30, "para": -90}[place]
    for k in range(6):
        atoms.append(("C", 1.39 * way(90 - 60 * k), "ring"))
        if 90 - 60 * k not in (90, guest):
            atoms.append(("H", 2.47 * way(90 - 60 * k), "ring"))
    c7 = 2.88 * way(90)
    out = 1 if place == "ortho" else -1
    atoms += [("C", c7, "acid"), ("O", c7 + 1.21 * way(90 - 60 * out), "acid"), ("O", c7 + 1.31 * way(90 + 60 * out), "acid"),
              ("H", c7 + 1.31 * way(90 + 60 * out) + 0.97 * way(90), "acid")]
    n = 2.86 * way(guest)
    return atoms + [("N", n, "guest"), ("O", n + 1.22 * way(guest + 62), "guest"), ("O", n + 1.22 * way(guest - 62), "guest")]


def lens(a, ra, b, rb):
    """The outline of the part that two circles share."""
    pts = [a + ra * way(t) for t in range(0, 360, 3)] + [b + rb * way(t) for t in range(0, 360, 3)]
    pts = [p for p in pts if np.linalg.norm(p - a) <= ra + 1e-6 and np.linalg.norm(p - b) <= rb + 1e-6]
    m = np.mean(pts, axis=0)
    return sorted(pts, key=lambda p: math.atan2(p[1] - m[1], p[0] - m[0]))


@figure("o3-07-no-sigma-for-ortho", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Three flat nitrobenzoic acids with the atoms drawn in their real sizes. In para and in meta there is free room between the nitro "
            "group and the acid group. In ortho the circles of the two groups overlap, and the shared part is dark red.")
def no_ortho(c):
    page(c, FULL, 2.3)
    for x, place in ((2.2, "para"), (6.4, "meta"), (10.9, "ortho")):
        at = lambda p, x=x: (x + K * p[0], 2.95 + K * p[1])
        atoms = acid(place)
        for s, p, _ in atoms:
            c.circle(at(p), K * SIZE[s], fill=tint(TONE[s], 0.65), color=TONE[s] if s != "H" else GREY, width=0.5)
        near = [(s, p, t, q) for s, p, u in atoms for t, q, v in atoms
                if u == "acid" and v == "guest" and np.linalg.norm(p - q) < SIZE[s] + SIZE[t] - 0.05]
        assert bool(near) == (place == "ortho"), (place, len(near))
        for s, p, t, q in near:
            c.polygon([at(r) for r in lens(p, SIZE[s], q, SIZE[t])], fill=OUT, color=OUT, width=0.5)
        say(c, x, 0.35, r"\textit{" + place + "}")
    say(c, 13.25, 5.45, "the shared part: no room", OUT, "left")
