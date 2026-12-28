"""The structures of M2, Chapter 4: cells, places and the colours of the three jobs (packing, small hole, large hole).

    TYPES["rutile"]                                           # a Type with cell, balls (the packing) and guests (what fills the holes)
    model(c, (x, y), 1.3, "rutile", "poly")                   # one model of the drawer: "ball", "room" or "poly"

Places are shares of the edges. All cells are of the records that `record` names, with the edge a as the unit of length.
"""

import itertools
import math
from dataclasses import dataclass, field

import numpy as np
from _m2_poly import *  # noqa: F403
from _m2_poly import CUBE, FCC, LARGE, SMALL, Solid, el

HEX = ((1, 0, 0), (-0.5, math.sqrt(3) / 2, 0))


@dataclass
class Type:
    name: str                       # the usual name
    formula: str
    record: str
    balls: list                     # the places of the stack
    guests: list                    # the places of the guests
    ball: str                       # symbol of the stack
    guest: str                      # symbol of the guests
    near: float                     # distance guest to ball, in units of a
    colour: str                     # of the polyhedra round the guests
    cell: tuple = CUBE
    turn: float = 20
    tilt: float = 13
    radii: tuple = field(default=(0.3, 0.2))            # of ball and guest, in units of a, for touching balls


def hexcell(ca):
    return (*HEX, (0, 0, ca))


def tetra(ca):
    return ((1, 0, 0), (0, 1, 0), (0, 0, ca))


EIGHT = [tuple(p) for p in itertools.product((0.25, 0.75), repeat=3)]
FOUR = [(0.25, 0.25, 0.25), (0.75, 0.75, 0.25), (0.75, 0.25, 0.75), (0.25, 0.75, 0.75)]
MIDDLES = [(0.5, 0, 0), (0, 0.5, 0), (0, 0, 0.5), (0.5, 0.5, 0.5)]
TWO_OF_HEX = [(1 / 3, 2 / 3, 0.25), (2 / 3, 1 / 3, 0.75)]
X = 0.3051
RUTILE_O = [tuple(v % 1 for v in p) for p in [(X, X, 0), (-X, -X, 0), (0.5 + X, 0.5 - X, 0.5), (0.5 - X, 0.5 + X, 0.5)]]

TYPES = {
    "salt": Type("rock salt", "NaCl", "9003308", list(FCC), MIDDLES, "Cl", "Na", 0.5, LARGE, radii=(181 / 564.01, 102 / 564.01)),
    "nias": Type("nickel arsenide", "NiAs", "9008902", TWO_OF_HEX, [(0, 0, 0), (0, 0, 0.5)], "As", "Ni", 242.8 / 360.2, LARGE, hexcell(1.391),
                 radii=(0.47, 0.19)),
    "sphalerite": Type("sphalerite", "ZnS", "9000107", list(FCC), FOUR, "S", "Zn", math.sqrt(3) / 4, SMALL, radii=(184 / 540.9, 60 / 540.9)),
    "wurtzite": Type("wurtzite", "ZnS", "1100044", [(1 / 3, 2 / 3, 0), (2 / 3, 1 / 3, 0.5)], [(1 / 3, 2 / 3, 0.375), (2 / 3, 1 / 3, 0.875)],
                     "S", "Zn", 0.612, SMALL, hexcell(math.sqrt(8 / 3)), radii=(0.48, 0.15)),
    "fluorite": Type("fluorite", r"CaF$_2$", "2300449", list(FCC), EIGHT, "Ca", "F", math.sqrt(3) / 4, SMALL, radii=(112 / 546.4, 131 / 546.4)),
    "lithia": Type("lithium oxide", r"Li$_2$O", "4121514", list(FCC), EIGHT, "O", "Li", math.sqrt(3) / 4, SMALL, radii=(142 / 461.4, 59 / 461.4)),
    "cdi2": Type("cadmium iodide", r"CdI$_2$", "9009138", TWO_OF_HEX, [(0, 0, 0)], "I", "Cd", 298.5 / 424, LARGE, hexcell(1.612),
                 radii=(0.49, 0.2)),
    "rutile": Type("rutile", r"TiO$_2$", "9004141", RUTILE_O, [(0, 0, 0), (0.5, 0.5, 0.5)], "O", "Ti", 0.428, LARGE, tetra(295.9 / 459.3),
                   radii=(136 / 459.3, 60.5 / 459.3)),
    "caesium": Type("caesium chloride", "CsCl", "9008789", [(0, 0, 0)], [(0.5, 0.5, 0.5)], "Cl", "Cs", math.sqrt(3) / 2, "#5B21B6",
                    radii=(0.44, 0.42)),
    "diamond": Type("diamond", "C", "9011997", list(FCC), FOUR, "C", "C", math.sqrt(3) / 4, SMALL, radii=(0.2165, 0.2165)),
    "reo3": Type("rhenium trioxide", r"ReO$_3$", "1010031", [(0.5, 0, 0), (0, 0.5, 0), (0, 0, 0.5)], [(0, 0, 0)], "O", "Re", 0.5, LARGE,
                 radii=(0.36, 0.14)),
}


def every(places, lo, hi, eps=1e-6):
    """All places of the crystal in the box from lo to hi, with those on the walls."""
    out = []
    for p in places:
        rng = [range(math.floor(lo[i]) - 1, math.ceil(hi[i]) + 2) for i in range(3)]
        for s in itertools.product(*rng):
            q = np.asarray(p, float) + s
            if all(lo[i] - eps <= q[i] <= hi[i] + eps for i in range(3)):
                out.append(q)
    return out


def company(t, g, slack=1.07):
    """The balls round the guest at g: the corners of its polyhedron."""
    cell = np.asarray(t.cell, float)
    out = []
    for p in t.balls:
        for s in itertools.product(range(-3, 4), repeat=3):
            q = np.asarray(p, float) + np.floor(g) + s
            if np.linalg.norm((q - g) @ cell) < t.near * slack:
                out.append(q)
    return out


def put(s, t, how, lo=(0, 0, 0), hi=(1, 1, 1), box=True, r=None, show="none", opacity=0.62, colour=None, guests=None, width=0.8):
    """Put the piece of the crystal t from lo to hi into the scene s."""
    metal = guests if guests is not None else every(t.guests, lo, hi)
    if how == "poly":
        for g in metal:
            s.body(company(t, g), colour or t.colour, opacity=opacity, width=width)
        if box:
            s.box(corner=lo, steps=np.diag(np.asarray(hi, float) - lo), width=0.6)
        return
    a, b = r or (t.radii if how == "room" else (0.12, 0.08))
    for p in every(t.balls, lo, hi):
        s.ball(p, t.ball, a, show=show)
    for p in metal:
        s.ball(p, t.guest, b, show=show)
    if box and how != "room":
        s.box(corner=lo, steps=np.diag(np.asarray(hi, float) - lo), width=0.6)


__all__ = [*__import__("_m2_poly").__all__, "EIGHT", "FOUR", "HEX", "MIDDLES", "TYPES", "X", "Type", "company", "every", "hexcell", "np", "put", "tetra"]
_ = (el, Solid)
