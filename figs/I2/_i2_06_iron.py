"""One molecule of [Fe(phen)2(NCS)2] at 15 K, twice: with four single electrons (COD 2300187, made by light) and with none (COD 2300188).

    atoms(0.0)                       # the molecule with low spin, 1.0 is the one with high spin
    draw(c, (3, 3), 1.0, turn=30, tilt=12)

The places are in pm with the iron at zero, computed from the two crystals of the Crystallography Open Database and rounded to 1 pm. A half turn
about the axis y brings the molecule on itself, so one half of it stands here. The hydrogen atoms are left out.
"""

import math

from _i2_04 import seen
from _i2_06 import HUE, tint

HALF = (                                       # name, place with high spin, place with low spin
    ("N", (55, 141, -144), (36, 136, -133)),
    ("C", (-114, 211, 216), (-88, 215, 202)),
    ("S", (-196, 308, 318), (-161, 325, 299)),
    ("N1", (-2, -159, 155), (-15, -137, 142)),
    ("N2", (213, -42, 39), (194, -15, 44)),
    ("C2", (-235, -143, -128), (-220, -113, -135)),
    ("C12", (-318, 15, 19), (-299, 49, 9)),
    ("C11", (-450, -22, -8), (-431, 17, -25)),
    ("C10", (-474, -124, -99), (-458, -81, -117)),
    ("C9", (-364, -188, -161), (-349, -150, -176)),
    ("C8", (-380, -296, -254), (-363, -255, -274)),
    ("C7", (-272, -353, -314), (-254, -314, -328)),
    ("C6", (-139, -308, -283), (-121, -277, -289)),
    ("C1", (-120, -204, -190), (-105, -178, -190)),
    ("C5", (-24, -364, -343), (-4, -335, -341)),
    ("C4", (99, -314, -310), (118, -290, -296)),
    ("C3", (108, -211, -215), (124, -192, -196)),)
HUES = {"F": HUE["Fe"], "N": "#1D4ED8", "C": "#475569", "S": "#A16207"}
SIZE = {"F": 0.27, "N": 0.15, "C": 0.12, "S": 0.17}


PM = {0.0: ((193.7, "NCS"), (198.0, "phen"), (199.3, "phen")), 1.0: ((208.3, "NCS"), (220.1, "phen"), (221.6, "phen"))}    # each stands twice


def atoms(share):
    """All atoms as (letter, place in pm). The share 0 is the low spin, 1 the high spin; between them the places are mixed in proportion."""
    one = [(name[0], tuple(b + share * (a - b) for a, b in zip(high, low, strict=True))) for name, high, low in HALF]
    return [("F", (0.0, 0.0, 0.0)), *one, *((n, (-x, y, -z)) for n, (x, y, z) in one)]


def bonds(places):
    """Pairs of atoms that touch: up to 172 pm, and up to 235 pm at the iron."""
    return [(i, j) for i in range(len(places)) for j in range(i) if math.dist(places[i][1], places[j][1]) < (172 if j else 235)]


def distances(share):
    """The six distances from the iron to nitrogen in pm, the short ones first."""
    return sorted(math.hypot(*p) for n, p in atoms(share) if n == "N")


def draw(c, o, share, turn=30.0, tilt=12.0, scale=0.0062):
    """The molecule from the back to the front; gives the places on the page."""
    held = atoms(share)
    at = [seen(p, turn, tilt) for _, p in held]
    spot = [(o[0] + scale * x * (1 + z / 3500), o[1] + scale * y * (1 + z / 3500)) for x, y, z in at]
    parts = [(at[k][2], "atom", k) for k in range(len(held))]
    parts += [((at[i][2] + at[j][2]) / 2 - 8, "bond", (i, j)) for i, j in bonds(held)]
    for z, what, k in sorted(parts, key=lambda p: p[0]):
        pale = 0.0 if z > -60 else 0.35
        if what == "bond":
            iron = k[1] == 0
            c.segment(spot[k[0]], spot[k[1]], color=tint(HUES["F"] if iron else "#475569", pale), width=3.0 if iron else 1.7)
        else:
            kind = held[k][0]
            c.circle(spot[k], SIZE[kind] * (1 + z / 2500), fill=tint(HUES[kind], 0.45 + pale / 2), color=tint(HUES[kind], pale), width=1.0)
    return spot


def check():
    for share, row in PM.items():
        assert all(abs(a - b[0]) < 0.8 for a, b in zip(distances(share)[::2], row, strict=True)), distances(share)
        assert len(bonds(atoms(share))) == 42
    print("The iron of Chapter 6: checked")


if __name__ == "__main__":
    check()
